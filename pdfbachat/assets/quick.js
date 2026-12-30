// The small search window of the pages without a search field, opened with Ctrl+K, Cmd+K or "/". Loaded by app.js at the first press.
window.pbQuick = () => {
  const d = document, old = d.querySelector(".qk"); if (old) { const i = old.querySelector("input"); i.focus(); i.select(); return; }
  const { seek, yours, row } = window.pbSeek, was = d.activeElement, s = getSelection(), caret = was?.isContentEditable && s.rangeCount ? s.getRangeAt(0).cloneRange() : null, box = d.createElement("dialog");
  box.className = "plate dlg qk"; box.setAttribute("aria-labelledby", "qk-h");
  box.innerHTML = `<form role="search"><div class="qk-t"><h2 id="qk-h">Find a tool</h2><button class="btn ghost small" type="button">Close</button></div><div class="find"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M11 4.500a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM16 16l4.500 4.500"/></svg><input type="search" aria-labelledby="qk-h" placeholder="Try merge, 200 KB, Word" autocomplete="off" enterkeyhint="search"><ul class="hres" hidden></ul></div><p class="vh" role="status"></p></form>`;
  const q = box.querySelector("input"), res = box.querySelector("ul"), line = (n) => { const li = d.createElement("li"); li.append(n); return li; }, head = (t) => { const p = d.createElement("p"); p.className = "small"; p.textContent = t; return line(p); };
  const idle = async () => {
    const l = await yours(d.querySelector("#tool")?.dataset.tool).catch(() => []); if (q.value.trim()) return; const part = (t, f) => { const x = l.filter((y) => y[1] === f); return x.length ? [head(t), ...x.map((y) => line(row(y[0])))] : []; };
    res.replaceChildren(...(l.length ? [...part("Favourites", true), ...part("Used last", false)] : [head("Type what you need, such as merge or Word.")])); res.hidden = false;
  };
  seek(q, res, box.querySelector("[role=status]"), idle);
  box.querySelector("button").onclick = () => box.close();
  box.addEventListener("keydown", (e) => { if (e.key === "Escape" && !e.isComposing) { e.preventDefault(); e.stopPropagation(); box.close(); } }, true); // the first press would only empty the field
  box.addEventListener("click", (e) => { if (e.target === box || (e.target.closest("a") && !(e.ctrlKey || e.metaKey || e.shiftKey))) setTimeout(() => box.close()); }); // later: a link that is gone from the page goes nowhere
  box.onclose = () => { box.remove(); if (was?.isConnected && was !== d.body) was.focus({ preventScroll: true }); if (caret) { s.removeAllRanges(); s.addRange(caret); } };
  d.body.append(box); box.showModal(); q.focus(); idle();
};
