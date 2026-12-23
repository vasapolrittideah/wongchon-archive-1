---
type: regex
target: trace
flags: mi
pattern: '(?<![\s\S])(?:(?!"name":"(?:Edit|Write)")[\s\S])*^\{"type":"assistant"[^\n]*"type":"text","text":"(?=(?:[^"\\]|\\.){150,}")(?:[^"\\]|\\.)*\b(?:assum\w+|won.t|will not|not change)\b'
---
