/* Ask TaxBachat's break index: every tax break's name, line, sections and labels, for static/t/ask-core.js to search.
   build.py fills it in from tools/assistant.py. It is a separate file, not part of the page's JSON data, so the Ask page
   stays under its size budget as breaks are added and the browser (and sw.js) caches it like any other script. */
window.TB_ASK_INDEX = /*ASK_INDEX*/null;
