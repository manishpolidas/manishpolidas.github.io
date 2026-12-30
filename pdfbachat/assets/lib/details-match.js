// Which box of a form wants which of the person's details. Pure functions, no page. Built from words on forms, tested by _src/test-details.mjs.
/** boxes: [{id, label, name, k: "text"|"check"|"radio"|"drop"|"list", opts, max, comb, multi, page, near: other labels before it}] -> Map(id -> {k: key in details.js, v: the value ready to type, sure: true|false}) */
export function match(boxes, person) { return new Map(); }
/** One label -> the key it asks for, or "". For labels printed on a page and for boxes typed by hand. */
export function keyFor(label) { return ""; }
