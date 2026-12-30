/* The price guide and the checklist counter. Nothing is stored or sent. */
const q = document.getElementById("quote");
if (q) {
  const box = document.getElementById("answer");
  const set = (k, v) => { box.querySelector(`[data-${k}]`).textContent = v; };
  const show = () => {
    const d = Object.fromEntries(new FormData(q));
    const big = ["co", "bank", "cur"].some((k) => d[k] === "3");
    let r;
    if (d.sys === "other" || big || d.hist === "full") {
      const why = d.sys === "other"
        ? "We need to look at your system first."
        : d.hist === "full"
          ? "Past years take more work, and how much depends on your data."
          : "Your setup is bigger than our standard prices cover.";
      r = ["We scope it", "Priced after a short call", why + " You get the price in writing before you decide.", "Ask us to scope it"];
    } else if (d.train === "yes") {
      r = ["R125,000", "Light Scope + Training", "A scoping workshop, the move, and four half-day sessions for up to eight people.", "Ask for this quote"];
    } else if (d.co === "1" && d.bank === "1" && d.cur === "1") {
      r = ["R45,000", "One-Click Migrate", "One company, one bank account and rand only. This is our standard move.", "Ask for this quote"];
    } else {
      r = ["R95,000", "Light Scope", "You have more than one company, bank account or currency, so we start with a scoping workshop.", "Ask for this quote"];
    }
    ["price", "name", "why", "cta"].forEach((k, i) => set(k, r[i]));
    const txt = (n) => q.querySelector(`[name=${n}]:checked + span`).textContent;
    const m = document.getElementById("f-message");
    if (m && (!m.value || m.dataset.auto)) {
      m.value = `${r[1]}: ${txt("sys")}, companies ${txt("co")}, bank accounts ${txt("bank")}, ${txt("cur")}, ${txt("hist")}, training ${txt("train")}`;
      m.dataset.auto = 1;
    }
  };
  q.addEventListener("change", show);
  const m = document.getElementById("f-message");
  if (m) m.addEventListener("input", () => { delete m.dataset.auto; });
}
const p = document.getElementById("print");
if (p) {
  p.addEventListener("click", () => print());
  const t = [...document.querySelectorAll(".tick input")];
  const n = document.getElementById("done");
  t.forEach((i) => i.addEventListener("change", () => {
    n.textContent = `${t.filter((x) => x.checked).length} of ${t.length} done`;
  }));
}
