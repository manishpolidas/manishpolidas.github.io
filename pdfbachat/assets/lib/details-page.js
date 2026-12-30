// The page "My details" (my-details). The data is in details.js. Look: details.css.
import { el } from "./core.js";
function mount(root) { root.append(el("div.plate.work.md", {}, el("section.step", {}, el("h2", {}, "Your details")))); }
export default { "my-details": { mount } };
