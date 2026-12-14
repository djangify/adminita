// Tests for the show/hide menu button in adminita-tailwind.js (run with `npm test`).
const { test } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { JSDOM } = require("jsdom");

const SCRIPT = fs.readFileSync(
  path.join(__dirname, "../../adminita/static/adminita/adminita-tailwind.js"),
  "utf8"
);
const KEY = "adminita-sidebar-hidden";

const HTML = `<aside id="sidebar" class="-translate-x-full"></aside>
<div id="sidebar-overlay" class="hidden"></div>
<div id="main-content"><button id="sidebar-toggle"></button></div>`;

async function load({ width = 1200, hidden = false } = {}) {
  const dom = new JSDOM(`<!doctype html><body>${HTML}</body>`, {
    url: "http://localhost/admin/",
    runScripts: "outside-only",
  });
  const { window } = dom;
  window.innerWidth = width;
  // The page <head> applies the saved choice before the script runs.
  if (hidden) window.document.documentElement.classList.add("sb-hidden");
  window.eval(SCRIPT);
  if (window.document.readyState === "loading") {
    await new Promise((r) => window.document.addEventListener("DOMContentLoaded", r));
  } else {
    window.document.dispatchEvent(new window.Event("DOMContentLoaded"));
  }
  return window;
}
const button = (w) => w.document.getElementById("sidebar-toggle");
const isHidden = (w) => w.document.documentElement.classList.contains("sb-hidden");

test("computer: the button hides the menu, then shows it, and remembers", async () => {
  const w = await load();
  button(w).click();
  assert.equal(isHidden(w), true);
  assert.equal(w.localStorage.getItem(KEY), "1");
  assert.equal(button(w).getAttribute("aria-expanded"), "false");
  button(w).click();
  assert.equal(isHidden(w), false);
  assert.equal(w.localStorage.getItem(KEY), "0");
  assert.equal(button(w).getAttribute("aria-expanded"), "true");
});

test("computer: a menu left hidden can be brought back", async () => {
  const w = await load({ hidden: true });
  assert.equal(button(w).getAttribute("aria-expanded"), "false");
  button(w).click();
  assert.equal(isHidden(w), false);
});

test("phone: the button slides the menu over the page and saves nothing", async () => {
  const w = await load({ width: 390 });
  button(w).click();
  assert.equal(w.document.getElementById("sidebar").classList.contains("-translate-x-full"), false);
  assert.equal(w.document.getElementById("sidebar-overlay").classList.contains("hidden"), false);
  assert.equal(isHidden(w), false);
  assert.equal(w.localStorage.getItem(KEY), null);
});
