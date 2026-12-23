#!/usr/bin/env python3
"""Check commits, branches, PRs, levels, labels, artifacts, skills, terms, and the backlog against the conventions.

Exits 0 when every rule holds. Otherwise prints one line per problem to stderr,
each with a fix, and exits 1. `claude-hook` exits 2 instead, because Claude Code
blocks a tool call only on exit code 2.
"""

import argparse
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

TYPES = ("feat", "fix", "docs", "refactor", "test", "build", "ci", "chore")
MAX_LINE = 72
MAIN = "main"
ENVIRONMENT_BRANCH_PREFIXES = ("claude/",)
PR_HEADINGS = ("## Why", "## What changed", "## Verification")
ARTIFACT_KINDS = ("intent", "spec", "plan")
CHANGES = "changes/"
KIND_OF_FOLDER = {f"{CHANGES}{kind}s/": kind for kind in ARTIFACT_KINDS}
ARTIFACT_FOLDERS = tuple(KIND_OF_FOLDER)
# Artifacts were here before change 0009.
KIND_OF_OLD_FOLDER = {f"{kind}/": kind for kind in ARTIFACT_KINDS}
REPOSITORY = Path(__file__).resolve().parent.parent
TEMPLATES = REPOSITORY / "conventions" / "templates"
GLOSSARY = REPOSITORY / "GLOSSARY.md"
FORBIDDEN_COLUMN = "Never write"

# conventions/labels.md says what each kind and each area means.
KIND_OF_TYPE = {"feat": "feature", "fix": "bug"}
KIND = "kind: "
KINDS = tuple(KIND + kind for kind in (*ARTIFACT_KINDS, *KIND_OF_TYPE.values(), "maintenance"))
# The first area with a matching path is the area of a file.
AREA_PATHS = {
    "area: skills": (".claude/skills/", ".claude/agents/", ".claude/evals/", ".claude/.claude-plugin/",
                     "scripts/second_judge.py", "tests/test_second_judge.py"),
    # CONVENTIONS.md held the conventions before change 0002, so only old PRs have it.
    "area: conventions": ("conventions/", "GLOSSARY.md", ".github/pull_request_template.md", "CONVENTIONS.md"),
    "area: checker": ("scripts/", "tests/", ".github/workflows/", ".claude/settings.json"),
}

# conventions/levels.md says what these are for. A folder ends with "/".
LEVELS = ("small", "medium", "full")
ARTIFACT_PR_PATHS = (CHANGES, "ROADMAP.md", "references/")
GUARDED = (".github/workflows/", ".github/CODEOWNERS", ".claude/settings.json", "scripts/check_conventions.py",
           ".claude/agents/", ".claude/skills/", "CLAUDE.md", "GLOSSARY.md", "conventions/README.md", "conventions/levels.md",
           "conventions/asking.md", "conventions/artifacts.md", "conventions/merging.md", "conventions/backlog.md")

SUBJECT = re.compile(rf"(?P<type>{'|'.join(TYPES)})(?:\((?P<scope>[a-z0-9][a-z0-9._/-]*)\))?!?: (?P<text>\S.*)")
BRANCH = re.compile(rf"(?:{'|'.join(TYPES)})/[a-z0-9]+(?:-[a-z0-9]+)*")
ARTIFACT = re.compile(r"(?P<number>\d{4})-(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)\.md")
TRAILER = re.compile(r"[A-Za-z][A-Za-z0-9-]*: \S.*")
COMMENT_BLOCK = re.compile(r"^ {0,3}<!--.*?-->", re.MULTILINE | re.DOTALL)
CODE_SPAN = re.compile(r"`[^`\n]*`")
LINK = re.compile(r"\]\((?P<target>[^)\s]+)")
URL = re.compile(r"[a-z][a-z0-9+.-]*:")
REPOSITORY_PATH = re.compile(r"(?<![\w./-])(?:conventions|scripts)/[\w./-]*\w")
MARK = re.compile(r"\s*[-*+]\s+`backlog`(?P<rest>.*)")
MARK_NAME = re.compile(r"\s+\*\*(?P<name>.*?\S)??\s*(?P<number>\(#\d+\))?\.?\*\*(?!\*).*")
WRONG_NUMBER = re.compile(r"#\d|\(#")
HORIZONTAL_LINE = re.compile(r" {0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*")
LEVEL = re.compile(rf"(?P<level>{'|'.join(LEVELS)})(?:, change (?P<number>\d{{4}}))?\. +\S.*")
REVIEW = re.compile(r"(?P<found>\d+) findings?, (?P<dropped>\d+) dropped\.(?P<reasons> +\S.*)?")
REVIEW_NOT_RUN = re.compile(r"not run\. +\S.*")
SESSION_LINK = re.compile(r"claude\.ai/code/session_")
AUTOSQUASH = "GIT_SEQUENCE_EDITOR=: git rebase -i --autosquash origin/main"


def problem(rule, found, fix):
    return f"{rule}: {found}. Fix: {fix}"


def check_subject(subject, rule="commit subject"):
    match = SUBJECT.fullmatch(subject)
    if not match:
        return [problem(rule, f'"{subject}" is not "type(scope): subject"',
                        f"start with one of {', '.join(TYPES)}, such as docs(intent): add ...")]
    problems = []
    if match["text"][0].isupper():
        problems.append(problem(rule, f'"{subject}" does not start in lower case',
                                "write the first word after the colon in lower case"))
    if subject.endswith("."):
        problems.append(problem(rule, f'"{subject}" ends with a period', "remove the period"))
    if len(subject) > MAX_LINE:
        problems.append(problem(rule, f"it has {len(subject)} characters",
                                f"shorten it to {MAX_LINE} characters or fewer"))
    return problems


def trailer_lines(lines):
    found, block = set(), []
    for number, line in enumerate([*lines, ""]):
        if line.strip():
            block.append(number)
            continue
        if all(TRAILER.fullmatch(lines[n]) for n in block):
            found.update(block)
        block = []
    return found


def check_commit_message(message):
    lines = [line.rstrip() for line in message.strip("\n").splitlines()]
    if not lines or not lines[0]:
        return [problem("commit message", "it is empty", "write type(scope): subject")]
    problems = check_subject(lines[0].removeprefix("fixup! "))
    exempt = trailer_lines(lines)
    for number, line in enumerate(lines[1:], start=1):
        if len(line) > MAX_LINE and number not in exempt and "://" not in line:
            problems.append(problem("commit body", f"line {number + 1} has {len(line)} characters",
                                    f"wrap it at {MAX_LINE} characters"))
    return problems


def check_branch(name):
    if BRANCH.fullmatch(name) or name.startswith(ENVIRONMENT_BRANCH_PREFIXES):
        return []
    return [problem("branch name", f'"{name}" is not "type/short-description"',
                    f"use one of {', '.join(TYPES)} and kebab case, such as docs/add-intent")]


def prose_lines(body):
    """Return (number, line) pairs, with an empty line for each line of a code block."""
    fence = None
    for number, line in enumerate(body.splitlines(), start=1):
        marker = re.match(r"\s*(```+|~~~+)", line)
        if fence:
            if marker and marker[1].startswith(fence):
                fence = None
            yield number, ""
        elif marker:
            fence = marker[1]
            yield number, ""
        else:
            yield number, line.rstrip()


def check_wrapping(lines):
    starts_block = re.compile(r"\s*(?:#{1,6} |[-*+] |\d+[.)] |>|\||-{3,}$|<)")
    ends_block = re.compile(r"\s*(?:#{1,6} |-{3,}$)")
    previous = ""
    for number, line in lines:
        if line and previous and not starts_block.match(line) and not ends_block.match(previous):
            return [problem("PR body", f"line {number} continues line {number - 1}",
                            "write each paragraph and list item on one line")]
        previous = line
    return []


def check_horizontal_lines(body):
    previous = ""
    for (number, line), raw in zip(prose_lines(body), body.splitlines()):
        if HORIZONTAL_LINE.fullmatch(line) and HORIZONTAL_LINE.fullmatch(previous):
            return [problem("PR body", f"line {number} is a second horizontal line with nothing before it",
                            "remove one; Claude Code adds its own at the end")]
        # The lines of a code block are empty here, but they are content.
        previous = line if line.strip() else ("" if raw.strip() else previous)
    return []


def check_headings(lines):
    headings = [line for _, line in lines if line in PR_HEADINGS]
    missing = [heading for heading in PR_HEADINGS if heading not in headings]
    if missing:
        return [problem("PR body", f"it has no {', '.join(missing)}", "add the missing headings")]
    if headings != list(PR_HEADINGS):
        return [problem("PR body", "its headings are repeated or out of order",
                        f"use {', '.join(PR_HEADINGS)} once each, in this order")]
    return []


def check_commits(title, subjects):
    problems = []
    fixups = [s for s in subjects if s.startswith("fixup! ")]
    if fixups:
        problems.append(problem("PR commits", f"{len(subjects)} commits, {len(fixups)} of them fixup!",
                                f"after approval, run {AUTOSQUASH}"))
    elif len(subjects) != 1:
        problems.append(problem("PR commits", f"{len(subjects)} commits", "squash them into one commit"))
    originals = [s for s in subjects if s not in fixups]
    if len(originals) == 1 and originals[0] != title:
        problems.append(problem("PR title", f'"{title}" differs from the commit subject "{originals[0]}"',
                                "make the PR title and the commit subject the same"))
    return problems


def check_pr(title, body, subjects):
    lines = list(prose_lines(body))
    problems = check_subject(title, "PR title") + check_commits(title, subjects)
    problems += check_headings(lines) + check_wrapping(lines) + check_horizontal_lines(body)
    if SESSION_LINK.search(body):
        problems.append(problem("PR body", "it has an agent session link",
                                "remove the link; the commit already carries it"))
    return problems


def file_area(path):
    return next((area for area, prefixes in AREA_PATHS.items() if path.startswith(prefixes)), None)


def expected_labels(title, files):
    """Return the labels that the title and the files of a PR give, or the problems that prevent it."""
    problems = check_subject(title, "PR title")
    if not files:
        problems.append(problem("PR files", "the list has no files", "run the command that lists them again"))
    if problems:
        return [], problems
    match = SUBJECT.fullmatch(title)
    kind = match["scope"] if match["scope"] in ARTIFACT_KINDS else KIND_OF_TYPE.get(match["type"], "maintenance")
    found = {file_area(path) for path in files}
    return [KIND + kind, *(area for area in AREA_PATHS if area in found)], []


def check_labels(title, files, labels):
    expected, problems = expected_labels(title, files)
    if problems:
        return problems
    # A tool cannot judge the subject of an artifact, so its PR can have any other area.
    allowed = {*expected, *(AREA_PATHS if expected[0].removeprefix(KIND) in ARTIFACT_KINDS else ())}
    how = "as conventions/labels.md says; if you cannot set labels, a maintainer's agent does it"
    problems = [problem("PR labels", f'the PR has no "{label}"', f"add the label {how}")
                for label in expected if label not in labels]
    for label in labels:
        if label.startswith(("kind:", "area:")) and label not in allowed:
            known = label in KINDS or label in AREA_PATHS
            found = "does not fit the title or the files of the PR" if known else "is not a label of the conventions"
            problems.append(problem("PR labels", f'"{label}" {found}', f"remove the label {how}"))
    return problems


def without_comments(text):
    return COMMENT_BLOCK.sub(lambda match: "\n" * match[0].count("\n"), text)


def level_line(body, name, section, form, optional=False):
    """Return the text after "**NAME:**" in a PR body, or the problems with that line."""
    rule, start = f"PR {name.lower()}", f"**{name}:**"
    fix = f'write "{start} {form}" once under {section}, as conventions/levels.md says'
    found, heading = [], None
    for _, line in prose_lines(without_comments(body)):
        if line.startswith("## "):
            heading = line
        elif line.startswith(start):
            found.append((heading, line.removeprefix(start).strip()))
    if not found:
        return None, [] if optional else [problem(rule, f'the PR has no line that starts with "{start}"', fix)]
    if len(found) > 1:
        return None, [problem(rule, f'{len(found)} lines start with "{start}"', fix)]
    if found[0][0] != section:
        return None, [problem(rule, f'"{start}" is not under {section}', fix)]
    if not found[0][1]:
        return None, [problem(rule, f'nothing follows "{start}"', fix)]
    return found[0][1], []


def is_in(path, places):
    return any(path.startswith(place) if place.endswith("/") else path == place for place in places)


def artifact_kind(path):
    """Return the kind of artifact that a path has by its folder, or None."""
    return (KIND_OF_FOLDER | KIND_OF_OLD_FOLDER).get(f"{Path(path).parent.as_posix()}/")


def is_added_artifact(status, path):
    return status == "A" and f"{Path(path).parent.as_posix()}/" in ARTIFACT_FOLDERS


def moved_artifacts(changes):
    """Return the old path of each artifact that a PR moves. One old file explains one new file."""
    old_paths = {}
    for status, path in changes:
        if status == "D" and artifact_kind(path):
            old_paths.setdefault(Path(path).name, []).append(path)
    moved = {}
    # The same kind first, because a change can have three files with one name.
    for same_kind in (True, False):
        for status, path in changes:
            if path in moved or not is_added_artifact(status, path):
                continue
            for old in old_paths.get(Path(path).name, []):
                if not same_kind or artifact_kind(old) == artifact_kind(path):
                    moved[path] = old
                    old_paths[Path(path).name].remove(old)
                    break
    return moved


def check_level(title, body, changes, reference):
    """Check what a PR says about its level against its files and the artifacts at a git reference."""
    problems = check_subject(title, "PR title")
    if not changes:
        problems.append(problem("PR files", "the list has no files", "run the command that lists them again"))
    text, found = level_line(body, "Level", "## Why", "small. REASON")
    match = LEVEL.fullmatch(text or "")
    if text and not match:
        found = [problem("PR level", f'"{text}" is not a level with a reason',
                         'write "small. REASON", or "medium, change NNNN. REASON" with the number of the change')]
    if found:
        found = [line + "; if you have no agent, a maintainer's agent adds the line" for line in found]
    if problems or found:
        return problems + found

    level, number, scope = match["level"], match["number"], SUBJECT.fullmatch(title)["scope"]
    is_artifact, paths = scope in ARTIFACT_KINDS, [path for _, path in changes]
    moved = moved_artifacts(changes)
    added = [path for status, path in changes if is_added_artifact(status, path) and path not in moved]
    for status, path in changes:
        if status == "A" and path.startswith(tuple(KIND_OF_OLD_FOLDER)) and ARTIFACT.fullmatch(Path(path).name):
            problems.append(problem("artifact folder", f'"{path}" is in a folder that no longer holds artifacts',
                                    f"move it to one of {', '.join(ARTIFACT_FOLDERS)}"))
    if level == "small" and number:
        problems.append(problem("PR level", f"a small change has no number, but this one names {number}",
                                "remove the number, or raise the level"))
    if level != "small" and not number:
        problems.append(problem("PR level", f"a {level} change has a number, and this one names none",
                                f'write "{level}, change NNNN. REASON" with the number of its artifacts'))

    if is_artifact:
        for path in paths:
            if not is_in(path, ARTIFACT_PR_PATHS):
                problems.append(problem("PR level", f'"{path}" is work, but the title is for an artifact',
                                        "do the work in its own PR, after the approval of the artifact"))
    for path in added:
        if level == "small" or not is_artifact:
            problems.append(problem("PR level", f'"{path}" is a new artifact in a PR that is small or holds work',
                                    "give the artifact its own PR first, with the level of the change"))
        elif number:
            problems += check_added_artifact(path, level, number, reference)
    if number and not problems:
        # A changed artifact needs its earlier ones too, or a PR could hold two rounds in one.
        changed = [path for status, path in changes if status == "M" and Path(path).name.startswith(f"{number}-")
                   and artifact_kind(path)]
        problems += check_rounds(level, number, scope if is_artifact else None, added + changed, moved, reference)

    needs_review = level == "small" or (level == "medium" and not is_artifact)
    problems += check_review(body, needs_review)
    guarded = [path for path in paths if is_in(path, GUARDED)]
    reason, found = level_line(body, "Not full because", "## Why", "REASON", optional=True)
    if not reason and not found and guarded and level != "full":
        names = ", ".join(f'"{path}"' for path in guarded)
        found = [problem("PR not full because", f"{names} can hold an approval or an access",
                         'write under ## Why which one it holds, and that it stays: "**Not full because:** REASON"')]
    return problems + found


def approved_artifacts(number, reference, moved=None):
    """Return the paths of the artifacts of a change at a git reference by kind, or None when git does not know it.

    A PR that moves an artifact out of an older folder finds it there. It keeps the kind that was approved."""
    old_paths = (moved or {}).values()
    listing = git_output("ls-tree", "-r", "-z", "--name-only", "--full-tree", reference, "--",
                         *ARTIFACT_FOLDERS, *old_paths)
    if listing is None:
        return None
    matches = [(path, ARTIFACT.fullmatch(Path(path).name)) for path in filter(None, listing.split("\0"))]
    return {artifact_kind(path): path for path, match in matches if match and match["number"] == number}


def check_added_artifact(path, level, number, reference):
    match = ARTIFACT.fullmatch(Path(path).name)
    if not match:
        return []  # The check of the artifacts reports the name.
    problems = []
    if match["number"] != number:
        problems.append(problem("PR level", f'"{path}" is not an artifact of change {number}',
                                f"name change {match['number']}, or move the artifact to its own PR"))
    kind = artifact_kind(path)
    if level == "medium" and (kind != "spec" or "intent" in (approved_artifacts(number, reference) or ())):
        reason = f"change {number} has an intent" if kind == "spec" else f"a medium change has no {kind}"
        problems.append(problem("PR level", f'"{path}" belongs to a full change, because {reason}, but the PR says medium',
                                "correct the level, or write the artifact that this level needs"))
    return problems


def check_rounds(level, number, scope, artifacts, moved, reference):
    """Check that the earlier artifacts of a change are at a git reference. The scope is None for work."""
    present = approved_artifacts(number, reference, moved)
    if present is None:
        return [problem("PR level", f'git does not know "{reference}"', f"run git fetch origin {MAIN}")]
    if level == "medium":
        if scope or present.keys() & {"spec", "intent"}:
            return []
        return [problem("PR level", f"change {number} has no spec on {reference}",
                        "write the spec first, and wait until the originator has merged it")]
    kinds = [scope, *map(artifact_kind, artifacts)] if scope else []
    last = max(map(ARTIFACT_KINDS.index, kinds)) if kinds else len(ARTIFACT_KINDS)
    missing = [f"{'an' if kind == 'intent' else 'a'} {kind}" for kind in ARTIFACT_KINDS[:last] if kind not in present]
    # The spec of a medium change that became full still needs its round after the intent.
    if last > ARTIFACT_KINDS.index("spec") and "spec" in present:
        spec = without_comments(git_output("show", f"{reference}:{present['spec']}") or "")
        if not re.search(rf"^- Intent:.*\]\([^)\s]*/{number}-[^)\s]*\.md\)", spec, re.MULTILINE):
            missing.append("a spec that links to its intent")
    if not missing:
        return []
    return [problem("PR level", f"change {number} has no {', '.join(missing)} on {reference}",
                    "write the missing artifact first, and wait until the originator has merged it")]


def check_review(body, needed):
    text, problems = level_line(body, "Agent review", "## Verification", "N findings, M dropped. REASONS",
                                optional=not needed)
    if text is None:
        return problems
    match = REVIEW.fullmatch(text)
    if match:
        found, dropped = int(match["found"]), int(match["dropped"])
        if dropped <= found and (match["reasons"] or not dropped):
            return []
    elif REVIEW_NOT_RUN.fullmatch(text):
        if not needed:
            return []
        return [problem("PR agent review", "the agent review did not run", "run it as conventions/levels.md says")]
    return [problem("PR agent review", f'"{text}" is not a report of the agent review',
                    'write "N findings, M dropped. REASONS", with a reason for each finding that you dropped')]


def read_sections(text):
    """Return the title line, and a (heading, has content) pair for each second-level heading."""
    text = without_comments(text)
    title, sections = text.partition("\n")[0], []
    for (_, line), raw in zip(prose_lines(text), text.splitlines()):
        if line.startswith("## "):
            sections.append((line, False))
        elif raw.strip() and sections:
            sections[-1] = (sections[-1][0], True)
    return title, sections


def read_marks(text):
    """Return (name, number) for each item that puts work off, and the lines with a broken mark."""
    marks, unreadable = [], []
    for number, line in prose_lines(without_comments(text)):
        mark = MARK.fullmatch(line)
        if not mark:
            continue
        match = MARK_NAME.fullmatch(mark["rest"])
        if match and match["name"] and not WRONG_NUMBER.search(match["name"]):
            marks.append((match["name"], match["number"]))
        else:
            unreadable.append(number)
    return marks, unreadable


def check_marks(path, text):
    marks, unreadable = read_marks(text)
    problems = [problem("backlog mark", f'line {number} of "{path}" has no name that can be read',
                        "write the name in bold on one line, with a number only at its end, "
                        "such as - `backlog` **Export the monthly report as a spreadsheet (#23).**")
                for number in unreadable]
    names = [name for name, _ in marks]
    for name in dict.fromkeys(name for name in names if names.count(name) > 1):
        problems.append(problem("backlog mark", f'"{path}" marks "{name}" twice',
                                "mark each piece of work once, and give different work different names"))
    return problems


def check_artifact_content(path):
    text = read(path)
    kind = artifact_kind(path)
    template = f"conventions/templates/{kind}.md"
    template_title, template_sections = read_sections(read(TEMPLATES / f"{kind}.md"))
    prefix = template_title.partition(": ")[0] + ": "
    expected = [heading for heading, _ in template_sections]
    title, sections = read_sections(text)
    headings = [heading for heading, _ in sections]

    problems = []
    if not title.startswith(prefix) or not title.removeprefix(prefix).strip():
        problems.append(problem("artifact title", f'"{path}" does not start with "{prefix}" and a name',
                                f'write a first line such as "{prefix}Workflow conventions"'))
    missing = [heading for heading in expected if heading not in headings]
    extra = [heading for heading in headings if heading not in expected]
    if missing:
        problems.append(problem("artifact headings", f'"{path}" has no {", ".join(missing)}',
                                f'add it from {template}; if it does not apply, write "None" and the reason'))
    if extra:
        problems.append(problem("artifact headings", f'"{path}" has {", ".join(extra)}, which is not in {template}',
                                "move the text into a section of the template, under a ### heading if it needs one"))
    if not missing and not extra and headings != expected:
        problems.append(problem("artifact headings", f'the headings of "{path}" are repeated or out of order',
                                f"use {', '.join(expected)} once each, in this order"))
    empty = [heading for heading, has_content in sections if not has_content]
    if empty:
        problems.append(problem("artifact content", f'"{path}" has nothing under {", ".join(empty)}',
                                'write the section, or "None" and the reason'))
    return problems + check_marks(path, text)


def check_artifacts(paths):
    problems, slugs, numbers = [], {}, {}
    for path in map(Path, paths):
        if not path.as_posix().startswith(CHANGES):
            continue
        folder = f"{path.parent.as_posix()}/"
        if folder not in ARTIFACT_FOLDERS:
            problems.append(problem("artifact folder", f'"{path}" is in no folder for artifacts',
                                    f"move it to one of {', '.join(ARTIFACT_FOLDERS)}"))
            continue
        match = ARTIFACT.fullmatch(path.name)
        if not match:
            problems.append(problem("artifact name", f'"{path}" is not "{folder}NNNN-slug.md"',
                                    f"rename it, such as {folder}0001-short-name.md"))
            continue
        slugs.setdefault(match["number"], set()).add(match["slug"])
        numbers.setdefault(match["slug"], set()).add(match["number"])
        problems += check_artifact_content(path)
    for number, found in sorted(slugs.items()):
        if len(found) > 1:
            problems.append(problem("artifact number", f"{number} has the slugs {', '.join(sorted(found))}",
                                    "give each change its own number, and use one slug for all its artifacts"))
    for slug, found in sorted(numbers.items()):
        if len(found) > 1:
            problems.append(problem("artifact slug", f"{slug} has the numbers {', '.join(sorted(found))}",
                                    "use one number for all artifacts of one change"))
    return problems


def git_output(*arguments):
    """Return what a git command prints, or None when it fails."""
    result = subprocess.run(["git", *arguments], capture_output=True, encoding="utf-8")
    return result.stdout if result.returncode == 0 else None


def check_backlog(entries, reference, repository):
    """Check that an entry on GitHub covers all work that the artifacts at a git reference put off."""
    covered = set()
    for number, line in enumerate(filter(None, entries.split("\n")), start=1):
        try:
            covered.update(source.strip() for source in (json.loads(line)["body"] or "").splitlines())
        except (ValueError, TypeError, KeyError):
            return [problem("backlog entries", f"line {number} is not a JSON object with a body",
                            "read the entries again with the command in conventions/backlog.md")]
    listing = git_output("ls-tree", "-r", "-z", "--name-only", "--full-tree", reference, "--", *ARTIFACT_FOLDERS)
    if listing is None:
        return [problem("backlog", f'git does not know "{reference}"', f"run git fetch origin {MAIN}")]
    problems = []
    for path in filter(None, listing.split("\0")):
        if not path.endswith(".md"):
            continue
        marks, _ = read_marks(git_output("show", f"{reference}:{path}"))
        for name, number in marks:
            source = f"- Source: [{path}](https://github.com/{repository}/blob/{MAIN}/{path}): {name}"
            if source not in covered:
                found = f'"{name}" in "{path}" has no entry' + (f", and its mark names {number}" if number else "")
                problems.append(problem("backlog", found,
                                        f'follow conventions/backlog.md, and give its entry the line "{source}"'))
    return problems


def check_skills(paths):
    """Check that every file that a skill or an agent names exists."""
    problems = []
    for path in map(Path, paths):
        if path.suffix != ".md":
            continue
        text = read(path)
        prose = CODE_SPAN.sub("", "\n".join(line for _, line in prose_lines(text)))
        targets = [match["target"].partition("#")[0] for match in LINK.finditer(prose)]
        named = [(target, path.parent) for target in targets if target and not URL.match(target)]
        named += [(name, REPOSITORY) for name in REPOSITORY_PATH.findall(text)]
        for name, folder in dict.fromkeys(named):
            if not (folder / name).exists():
                problems.append(problem("skill file", f'"{path}" names "{name}", which does not exist',
                                        "correct the path, or update the skill when you move or remove a file"))
    return problems


def forbidden_phrases(glossary):
    """Return (phrase, term) pairs from each table of the glossary that has the column for them."""
    phrases, column = [], None
    for _, line in prose_lines(glossary):
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")] if line.startswith("|") else []
        if not cells:
            column = None
        elif FORBIDDEN_COLUMN in cells:
            column = cells.index(FORBIDDEN_COLUMN)
        elif column is not None and column < len(cells):
            phrases += [(phrase.strip("`"), cells[0]) for phrase in CODE_SPAN.findall(cells[column])]
    return phrases


def check_terms(paths, glossary):
    """Check that a text has no phrase that the glossary forbids. Text in code is a quote and does not count."""
    phrases = forbidden_phrases(glossary)
    if not phrases:
        return [problem("glossary", f'GLOSSARY.md has no phrase in a column "{FORBIDDEN_COLUMN}"',
                        "write the phrases as code in that column")]
    problems = []
    for path in map(Path, paths):
        if path.suffix != ".md":
            continue
        text = CODE_SPAN.sub("`", "\n".join(line for _, line in prose_lines(read(path))))
        for phrase, term in phrases:
            # A phrase can go over a line break, and its last word can be a plural.
            words = r"\s+".join(map(re.escape, phrase.split()))
            for match in re.finditer(rf"\b{words}s?\b", text, re.IGNORECASE):
                number = text.count("\n", 0, match.start()) + 1
                problems.append(problem("term", f'line {number} of "{path}" has "{" ".join(match[0].split())}"',
                                        f'write "{term}", or the word in GLOSSARY.md that has the meaning you need'))
    return problems


HEREDOC = r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n(.*?)(?:^|\n)\s*\2(?=\s|\)|$)"
SUBSTITUTED_HEREDOC = re.compile(r"\$\(\s*cat\s+" + HEREDOC + r"\s*\)", re.DOTALL)
PLAIN_HEREDOC = re.compile(HEREDOC, re.DOTALL)
SHELL_PREFIX = re.compile(r"\w+=.*|then|do|else|if|while|!|time|exec|command|sudo|\{")
UNREADABLE = re.compile(r"\$[\w({]|`")
GIT_OPTIONS_WITH_VALUE = ("-C", "-c", "--git-dir", "--work-tree", "--namespace")
PUSH_OPTIONS_WITH_VALUE = ("-o", "--push-option", "--repo", "--receive-pack", "--exec")


def split_commands(command):
    """Split a shell command line into argument lists, one per simple command."""
    lexer = shlex.shlex(command.replace("\\\n", " "), posix=True, punctuation_chars=";&|()\n")
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    lexer.commenters = ""
    commands = [[]]
    for token in lexer:
        if token and set(token) <= set(";&|()\n"):
            commands.append([])
        else:
            commands[-1].append(token)
    return commands


def git_arguments(tokens):
    """Return the arguments after `git` and its global options, or [] for another command."""
    while tokens and SHELL_PREFIX.fullmatch(tokens[0]):
        tokens = tokens[1:]
    if not tokens or tokens[0].rsplit("/", 1)[-1] != "git":
        return []
    tokens = tokens[1:]
    while tokens and tokens[0].startswith("-"):
        tokens = tokens[2:] if tokens[0] in GIT_OPTIONS_WITH_VALUE else tokens[1:]
    return tokens


def commit_message(arguments, command):
    """Return the message a `git commit` will use, or None when it cannot be read."""
    parts, path = [], None
    arguments = iter(arguments)
    for argument in arguments:
        if argument == "--":
            break
        short = re.fullmatch(r"-[a-zA-Z]*?([mF])(.*)", argument, re.DOTALL)
        long = re.fullmatch(r"--(message|file)(?:=(.*))?", argument, re.DOTALL)
        if not (short or long):
            continue
        name, value = (short or long).groups()
        value = value or next(arguments, "")
        if name in ("m", "message"):
            parts.append(value)
        else:
            path = value
    if parts:
        message = "\n\n".join(parts)
        return None if UNREADABLE.search(message) else message
    if path is None or command.count(path) > 1 or not Path(path).is_file():
        return None
    return Path(path).read_text(encoding="utf-8")


def current_branch():
    result = subprocess.run(["git", "branch", "--show-current"], capture_output=True, text=True)
    return result.stdout.strip()


def check_push(arguments):
    positional, force = [], False
    arguments = iter(arguments)
    for argument in arguments:
        if argument in PUSH_OPTIONS_WITH_VALUE:
            next(arguments, None)
        elif argument == "--force" or re.fullmatch(r"-[a-zA-Z]*f[a-zA-Z]*", argument):
            force = True
        elif not argument.startswith("-") and not re.match(r"\d*[<>]", argument):
            positional.append(argument)
    refspecs = positional[1:] or ["HEAD"]
    targets = [refspec.lstrip("+").rsplit(":", 1)[-1] for refspec in refspecs]
    targets = [current_branch() if target in ("HEAD", "@") else target for target in targets]
    if MAIN in [target.removeprefix("refs/heads/") for target in targets]:
        return [problem("git push", f"it pushes to {MAIN}", "push your own branch and open a PR")]
    if force or any(refspec.startswith("+") for refspec in refspecs):
        return [problem("git push", "it forces the push without a lease",
                        "use --force-with-lease, and only on your own PR branch")]
    return []


def check_git_command(command):
    bodies = []

    def keep_body(match):
        bodies.append(match[3])
        return f"HEREDOC_BODY_{len(bodies) - 1}_"

    text = PLAIN_HEREDOC.sub("\n", SUBSTITUTED_HEREDOC.sub(keep_body, command))
    try:
        commands = split_commands(text)
    except ValueError:
        return []
    problems = []
    for tokens in commands:
        arguments = git_arguments(tokens)
        if arguments[:1] == ["push"]:
            problems += check_push(arguments[1:])
        elif arguments[:1] == ["commit"]:
            message = commit_message(arguments[1:], command)
            if message is not None:
                problems += check_commit_message(
                    re.sub(r"HEREDOC_BODY_(\d+)_", lambda m: bodies[int(m[1])], message))
    return problems


def read(path):
    return Path(path).read_text(encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="subcommand", required=True)
    subcommands.add_parser("commit-msg").add_argument("file")
    subcommands.add_parser("branch").add_argument("name")
    pr = subcommands.add_parser("pr")
    pr.add_argument("--title", required=True)
    pr.add_argument("--body-file", required=True)
    pr.add_argument("--commits-file", required=True, help="one commit subject per line")
    labels = subcommands.add_parser("labels", help="print the labels of a PR, or check the ones that it has")
    labels.add_argument("--title", required=True)
    labels.add_argument("--files-file", required=True, help="one changed file per line")
    labels.add_argument("--labels-file", help="one label of the PR per line")
    level = subcommands.add_parser("level", help="check what a PR says about its level")
    level.add_argument("--title", required=True)
    level.add_argument("--body-file", required=True)
    level.add_argument("--files-file", required=True, help="the output of git diff --name-status --no-renames")
    level.add_argument("--ref", required=True, help="the git reference that has the approved artifacts")
    subcommands.add_parser("artifacts").add_argument("paths", nargs="*")
    subcommands.add_parser("skills").add_argument("paths", nargs="*")
    subcommands.add_parser("terms", help="find phrases that the glossary forbids").add_argument("paths", nargs="*")
    backlog = subcommands.add_parser("backlog", help="compare work that is put off with the entries on GitHub")
    backlog.add_argument("--entries", required=True, help="one entry per line, as a JSON object")
    backlog.add_argument("--ref", required=True, help="the git reference to read the artifacts from")
    backlog.add_argument("--repository", required=True, help="OWNER/NAME on GitHub")
    subcommands.add_parser("git-command").add_argument("command")
    subcommands.add_parser("claude-hook", help="read a PreToolUse event for Bash from stdin")
    options = parser.parse_args()

    if options.subcommand == "commit-msg":
        problems = check_commit_message(read(options.file))
    elif options.subcommand == "branch":
        problems = check_branch(options.name)
    elif options.subcommand == "pr":
        problems = check_pr(options.title, read(options.body_file), read(options.commits_file).splitlines())
    elif options.subcommand == "labels":
        files = read(options.files_file).splitlines()
        if options.labels_file:
            problems = check_labels(options.title, files, read(options.labels_file).splitlines())
        else:
            labels, problems = expected_labels(options.title, files)
            for label in labels:
                print(label)
    elif options.subcommand == "level":
        changes = [line.split("\t", 1) for line in read(options.files_file).splitlines()]
        problems = check_level(options.title, read(options.body_file), changes, options.ref)
    elif options.subcommand == "artifacts":
        problems = check_artifacts(options.paths)
    elif options.subcommand == "skills":
        problems = check_skills(options.paths)
    elif options.subcommand == "terms":
        problems = check_terms(options.paths, read(GLOSSARY))
    elif options.subcommand == "backlog":
        problems = check_backlog(read(options.entries), options.ref, options.repository)
    elif options.subcommand == "git-command":
        problems = check_git_command(options.command)
    else:
        problems = check_git_command(json.load(sys.stdin)["tool_input"]["command"])
    for line in problems:
        print(line, file=sys.stderr)
    if not problems:
        return 0
    return 2 if options.subcommand == "claude-hook" else 1


if __name__ == "__main__":
    sys.exit(main())
