// Light table: what moves and is drawn in this theme. Loaded only when it is chosen.
(() => {
  const d = document, h = d.documentElement, $ = (s) => d.querySelector(s), ours = () => h.dataset.skin === "table", calm = matchMedia("(prefers-reduced-motion:reduce)");
  const F = { c: "var(--table-fc)", y: "var(--table-fy)", p: "var(--table-fp)", o: "var(--table-fo)" }, MAIN = { "merge-pdf": "cy", "split-pdf": "p", "compress-pdf": "op", "sign-pdf": "yp", "redact-pdf": "c", "pdf-to-word": "cp", "watermark-pdf": "yc", "protect-pdf": "op", "ocr-pdf": "cp" };
  const Q = ["42px 4px 4px 4px", "4px 4px 46px 4px", "50%", "4px 50% 50% 50%"], KEY = "pb-table", eo = "cubic-bezier(.4,.1,.25,1)", eio = "cubic-bezier(.6,0,.3,1)";
  const keep = (v) => { try { v ? (sessionStorage[KEY] = JSON.stringify(v)) : sessionStorage.removeItem(KEY); } catch {} }, kept = () => { try { return JSON.parse(sessionStorage[KEY] || "null"); } catch { return null; } };

  /** The number of tools, big on the film of each group. It is an attribute, so the page keeps its own words. */
  const count = () => { for (const s of d.querySelectorAll(".drawers summary>span:not([data-table-n])")) { const n = /\d+/.exec(s.querySelector("small")?.textContent || ""); if (n) s.dataset.tableN = n[0]; } };

  /* ---- From page to page ---- */
  const box = (e) => { const r = e?.getBoundingClientRect(); return r && r.width && r.bottom > 0 && r.top < innerHeight ? { x: r.left + r.width / 2, y: r.top + r.height / 2, w: r.width, h: r.height } : null; };
  /** The films a link lies on: where they are and which colours. */
  const from = (a) => { const p = a.closest(".paper") && $(".tools9 a[aria-pressed=true]"); a = p || a; const t = a.dataset.t, nine = a.closest(".tools9"), dr = a.closest(".drawers details"); return { t, b: box(a), c: nine ? MAIN[t] : dr ? "cyop"[[...dr.parentNode.children].indexOf(dr) % 4] : "" }; };
  let pressed = null;
  addEventListener("click", (e) => { const a = e.target.closest?.("a[href]"); if (a && ours()) pressed = { ...from(a), at: Date.now() }; }, true);
  const tool = () => !!$("#tool"), home = () => !!d.body?.classList.contains("home"), at = (u) => { try { return new URL(u).pathname; } catch { return ""; } };
  addEventListener("pageswap", (e) => {
    if (!ours() || !e.viewTransition) return;
    if (calm.matches || $("#papers:not([hidden]) li")) { keep(); return e.viewTransition.skipTransition(); } // files go with it: nothing in between
    const here = tool() ? { b: box($(".top>i")) } : {}, p = pressed && Date.now() - pressed.at < 4e3 ? pressed : null;
    keep({ b: p?.b || here.b || null, c: p?.c || "", t: tool() ? location.pathname : p?.t, k: tool() ? "tool" : home() ? "home" : "page", u: location.pathname });
  });
  const pose = (x, y, w, hh, r) => `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) rotate(${r}deg) scale(${(w / 100).toFixed(3)},${(hh / 100).toFixed(3)})`;
  addEventListener("pagereveal", (e) => {
    const was = kept(); keep(); const v = e.viewTransition; if (!v) return;
    if (!ours() || calm.matches) return v.skipTransition();
    v.types?.add("table"); v.ready.catch(() => {}); v.finished.catch(() => {});
    const W = innerWidth, H = innerHeight, D = Math.hypot(W, H), ph = W < H, back = was?.k === "tool" && !tool();
    let end = tool() ? box($(".top>i")) : null; if (back && was.u) end = box([...d.querySelectorAll(".tools9 a")].find((a) => at(a.href) === was.u));
    const st = was?.b || { x: W / 2, y: H * 1.1, w: 120, h: 120 }, own = (was?.c || MAIN[back ? at(was.u).split("/").at(-2) : ""] || "").split(""), cs = [...new Set([...own, ..."cypo"])];
    // where each film lies while the pages change places: together they cover the table
    const mid = ph ? [[.4, .34, W * 1.5, H * .86, -9], [.68, .76, W * 1.45, H * .8, 12], [.98, .3, W * 1.05, W * 1.5, -20], [.04, .92, W * 1.2, W * 1.2, 18]] : [[.25, .48, W * .56, H * 1.3, -10], [.8, .5, W * .56, H * 1.36, 12], [.54, .06, W * .6, W * .5, -22], [.52, 1, W * .62, W * .54, 20]];
    const g = d.createElement("div"); g.className = "table-go"; g.setAttribute("aria-hidden", "true");
    const runs = mid.map(([mx, my, mw, mh, r], i) => {
      const f = d.createElement("i"), x = mx * W, y = my * H, a = Math.atan2(y - H / 2, x - W / 2); f.style.cssText = `background:${F[cs[i]]};border-radius:${Q[i]}`; g.append(f);
      const out = i || !end ? pose(W / 2 + Math.cos(a) * D * 1.15, H / 2 + Math.sin(a) * D * 1.15, mw * .8, mh * .8, r + 26) : pose(end.x, end.y, end.w, end.h, 0), fly = !i || i < own.length;
      return [f, [{ transform: fly ? pose(st.x, st.y, st.w * .8, st.h * .8, i ? 7 : -7) : pose(W / 2 + Math.cos(a) * D * 1.1, H / 2 + Math.sin(a) * D * 1.1, mw * .8, mh * .8, r - 30), easing: eo }, { transform: pose(x, y, mw, mh, r), offset: .44, easing: eio }, { transform: out, opacity: 1, offset: i || !end ? 1 : .86 }, ...(i || !end ? [] : [{ transform: out, opacity: 0, offset: 1 }])], { duration: 520, delay: i * 14, fill: "both" }];
    });
    h.append(g); for (const [f, k, o] of runs) f.animate(k, o);
    const off = () => g.remove(); v.finished.then(off, off); setTimeout(off, 1400);
  });

  const on = () => { if (ours()) count(); else { for (const g of d.querySelectorAll(".table-go")) g.remove(); for (const s of d.querySelectorAll("[data-table-n]")) delete s.dataset.tableN; } };
  if (d.readyState === "loading") d.addEventListener("DOMContentLoaded", on); else on();
  addEventListener("pb-skin", on);
})();
