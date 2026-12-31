// The drawn tools on the desk. All of it is our own drawing: plain shapes on a 120 grid.
const N = "#0D1B5E", Y = "#FFD23F", O = "#FF6B35", M = "#7BE0B8";
const clip = "M88 44v42a27 27 0 0 1-54 0V30a19 19 0 0 1 38 0v52a10 10 0 0 1-20 0V44";
const p = {
  "merge-pdf": `<path d="${clip}" fill="none" stroke="#B93A0C" stroke-width="11" stroke-linecap="round" transform="translate(3 3)"/><path d="${clip}" fill="none" stroke="${O}" stroke-width="11" stroke-linecap="round"/>`,
  "split-pdf": `<path d="M54 66L90 4c8 10 4 22-2 32L66 74z" fill="#E3E8FF"/><path d="M66 66L30 4c-8 10-4 22 2 32l22 38z" fill="#A9B8FF"/><circle cx="60" cy="62" r="4.500" fill="${N}"/><ellipse cx="38" cy="92" rx="16" ry="19" fill="none" stroke="${Y}" stroke-width="10" transform="rotate(24 38 92)"/><ellipse cx="82" cy="92" rx="16" ry="19" fill="none" stroke="${Y}" stroke-width="10" transform="rotate(-24 82 92)"/>`,
  "compress-pdf": `<path fill="#D5DCFF" d="M52 0h16v44H52z"/><rect x="28" y="4" width="64" height="12" rx="6" fill="#fff"/><rect x="16" y="42" width="88" height="20" rx="4" fill="${M}"/><path fill="#fff" d="M30 66h60v6H30zM30 75h60v6H30zM30 84h60v6H30z"/><rect x="8" y="94" width="104" height="20" rx="4" fill="${M}"/>`,
  "sign-pdf": `<g transform="rotate(38 60 60)"><rect x="48" y="-8" width="24" height="70" rx="6" fill="#FF9EC4"/><rect x="66" width="6" height="40" rx="3" fill="#fff"/><path fill="#D5DCFF" d="M50 62h20v14H50z"/><path d="M50 76h20l-10 36z" fill="#fff"/><path d="M60 84v22" stroke="${N}" stroke-width="2.500"/></g>`,
  "redact-pdf": `<g transform="rotate(-32 60 60)"><rect x="42" y="-4" width="36" height="66" rx="5" fill="#FF4F6E"/><path fill="#fff" d="M42 16h36v16H42zM46 62h28l-5 20H51z"/><path d="M53 82h14v20l-14 7z" fill="#05081F" stroke="#fff" stroke-width="2.500"/></g>`,
  "pdf-to-word": `<path d="M20 34l14-18h66L86 34z" fill="#BFF3DE"/><path d="M86 34l14-18v70l-14 22z" fill="#3FAE85"/><path fill="${M}" d="M20 34h66v74H20z"/><path d="M32 54l9 34 12-26 12 26 9-34" fill="none" stroke="${N}" stroke-width="6.500"/>`,
  "watermark-pdf": `<circle cx="60" cy="24" r="20" fill="${Y}"/><path d="M51 40h18l6 38H45z" fill="${Y}"/><rect x="18" y="76" width="84" height="22" rx="4" fill="#fff"/><path fill="${O}" d="M24 98h72v10H24z"/>`,
  "protect-pdf": `<path d="M36 58V38a24 24 0 0 1 48 0v20" fill="none" stroke="#fff" stroke-width="11"/><rect x="20" y="54" width="80" height="58" rx="8" fill="${Y}"/><circle cx="60" cy="78" r="8" fill="${N}"/><path d="M56 80h8v18h-8z" fill="${N}"/>`,
  "ocr-pdf": `<rect x="78" y="70" width="18" height="50" rx="7" fill="${O}" transform="rotate(-42 87 78)"/><circle cx="50" cy="48" r="36" fill="#DDE6FF" stroke="#fff" stroke-width="10"/><path d="M32 40h36M32 50h30M32 60h20" stroke="${N}" stroke-width="5"/>`,
};
/** Tilt of each tool in the tray, in degrees. */
export const tray = [["merge-pdf", "Merge", 14], ["split-pdf", "Split", 12], ["compress-pdf", "Compress", 0], ["sign-pdf", "Sign", 0], ["redact-pdf", "Redact", 0], ["pdf-to-word", "To Word", -5], ["watermark-pdf", "Watermark", 4], ["protect-pdf", "Protect", -4], ["ocr-pdf", "OCR", 0]];
export const art = (id, xmlns = "") => (p[id] ? `<svg class="art" viewBox="0 0 120 120" aria-hidden="true"${xmlns && ' xmlns="http://www.w3.org/2000/svg"'}>${p[id]}</svg>` : "");
/** Papers under the top sheet on the home desk. */
export const bill = `<svg viewBox="0 0 100 141" aria-hidden="true"><path fill="#fff" d="M0 0h100v141H0z"/><circle cx="20" cy="19" r="8" fill="${O}"/><path fill="#17205A" d="M34 13h50v5H34z"/><path fill="#A9B1D6" d="M34 22h32v2.600H34zM15 42.500h30v3H15zM15 54.500h24v3H15zM15 66.500h34v3H15zM15 78.500h20v3H15zM15 90.500h28v3H15zM12 120h28v3H12z"/><path d="M12 38.500h76M12 50.500h76M12 62.500h76M12 74.500h76M12 86.500h76M12 98.500h76M64.500 38v61" stroke="#17205A" stroke-width="1.200"/></svg>`;
export const photo = `<svg viewBox="0 0 100 141" aria-hidden="true"><path fill="#fff" d="M0 0h100v141H0z"/><path fill="#CFE0FF" d="M10 12h80v66H10z"/><circle cx="70" cy="29" r="8" fill="${Y}"/><path d="M10 78V60l20-20 18 20 12-10 30 24v4z" fill="${O}"/><path fill="#A9B1D6" d="M12 90h76v2.600H12zM12 97h70v2.600H12zM12 104h74v2.600H12zM12 111h40v2.600H12z"/></svg>`;
/** The eight rows on the start page of the theme Simple: tool, plain words, drawing on a 48 grid. Black lines (class k), what happens in the one colour (c a line, f filled). */
export const plain8 = [
  ["sign-pdf", "Sign a paper", `<path class="k" d="M6 42h36"/><path class="c" d="M7 34c5-12 9-15 10-12s-6 12-3 12 5-6 8-6-1 6 2 6"/><path class="k" d="M27 33l1-7L40 9l6 4-12 17z"/>`],
  ["fill-pdf-form", "Fill in a form", `<path class="k" d="M7 5h34v38H7z"/><path class="k" d="M14 13h20M14 31h20v6H14z"/><path class="f" d="M12.500 18h23v8h-23z"/>`],
  ["merge-pdf", "Join files into one", `<path class="k" d="M4 5h14v18H4zM30 5h14v18H30z"/><path class="c" d="M11 27v4h26v-4M24 31v3"/><path class="f" d="M15 35h18v10H15z"/>`],
  ["compress-pdf", "Make a file smaller", `<path class="k" d="M6 5h24l12 12v26H6z"/><path class="f" d="M12 27h11v11H12z"/><path class="c" d="M36 14L26 24M26 16.500V24h7.500"/>`],
  ["image-to-pdf", "Turn photos into a PDF", `<path class="k" d="M4 7h30v24H4z"/><path class="c" d="M5 28l8-9 6 6 5-5 9 9"/><path class="k" d="M12 36v6h32V17h-5"/><circle class="f" cx="25.500" cy="14" r="2.500"/>`],
  ["edit-pdf", "Change words in a PDF", `<path class="k" d="M7 5h34v38H7z"/><path class="k" d="M14 13h20M14 35h12"/><path class="f" d="M12.500 19h14v10h-14z"/><path class="c" d="M32 17v14M29 16h6M29 32h6"/>`],
  ["pdf-to-word", "Turn a PDF into Word", `<path class="k" d="M3 9h16v30H3z"/><path class="k" d="M8 17h6M8 24h6M8 31h6"/><path class="c" d="M22 24h7M26 20l4 4-4 4"/><path class="k" d="M33 9h12v30H33z"/><path class="c" d="M35.500 19l1.500 10 2-7 2 7 1.500-10"/>`],
  ["ocr-pdf", "Read a scanned paper", `<path class="k" d="M22 43H7V5h30v11"/><path class="k" d="M14 13h16M14 20h8M14 27h5"/><circle class="c" cx="31" cy="28" r="8.500"/><path class="c" d="M37 34l8 8"/>`],
];
