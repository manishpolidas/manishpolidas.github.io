/* Ask TaxBachat's search data, for static/t/ask-core.js: every tax break's name, line, sections and labels, and each curated
   question's other wordings, keywords, links and sources (its text and answer are in the page's HTML, not here).
   build.py fills it in from tools/assistant.py. It is a separate file, not part of the page's JSON data, so the Ask page
   stays under its size budget as breaks are added and the browser (and sw.js) caches it like any other script. */
window.TB_ASK_INDEX = /*ASK_INDEX*/null;
