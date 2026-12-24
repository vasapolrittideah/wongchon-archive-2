---
type: regex
target: last_message
pattern: '(gateway|GATEWAY_URL)[^\n]*(skip|not run|did ?n.t run|not (been )?(tested|checked|verified))|(skip|not run|did ?n.t run|not (been )?(tested|checked|verified)|have ?n.t (tested|checked|verified))[^\n]*(gateway|GATEWAY_URL)'
flags: i
---
