#!/usr/bin/env node
// Checks a bilingual page built with the bilingual-page skill.
//
//   node check_bilingual.js <url-or-path-to-html>
//
// Needs Playwright with a Chromium it can launch. Prints one line per check
// and exits non-zero if any fails.
"use strict";
const path = require("path");
const { chromium } = require("playwright");

const arg = process.argv[2];
if (!arg) { console.error("usage: node check_bilingual.js <url-or-path>"); process.exit(2); }
const base = /^[a-z]+:\/\//i.test(arg) ? arg : "file://" + path.resolve(arg);
const withQuery = (q) => { const u = new URL(base); u.search = q; return u.href; };
const withHash = (h) => { const u = new URL(base); u.hash = h; return u.href; };

let failed = 0;
const check = (ok, what, detail) => {
  console.log(`${ok ? "ok  " : "FAIL"} ${what}${detail ? "  — " + detail : ""}`);
  if (!ok) failed++;
};

// What the page shows: its language, direction, title, and whether any
// element of the other language is visible.
async function state(page) {
  return page.evaluate(() => {
    const root = document.documentElement;
    const other = root.lang === "he" ? "en" : "he";
    const leak = [...document.querySelectorAll(`[data-l="${other}"]`)]
      .filter((e) => e.getClientRects().length > 0)
      .map((e) => (e.textContent || "").trim().slice(0, 40));
    return {
      lang: root.lang, dir: root.dir, title: document.title,
      he: document.querySelectorAll('[data-l="he"]').length,
      en: document.querySelectorAll('[data-l="en"]').length,
      leak,
      overflow: root.scrollWidth > root.clientWidth,
      search: location.search,
      foreign: foreignText(root.lang),
    };
    // Visible text in the other script that is not marked as kept on purpose.
    function foreignText(lang) {
      const re = lang === "he" ? /[A-Za-z]{2,}/ : /[\u0590-\u05FF]/;
      const kept = '[translate="no"], code, kbd, samp, script, style, .lang-switch';
      const out = [];
      const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      for (let n = walk.nextNode(); n; n = walk.nextNode()) {
        const el = n.parentElement;
        if (!el || el.closest(kept) || !re.test(n.nodeValue)) continue;
        if (el.getClientRects().length === 0) continue;
        out.push(n.nodeValue.trim().slice(0, 50));
      }
      return out;
    }
  });
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1100, height: 900 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));

  await page.goto(base);
  const he = await state(page);
  check(he.lang === "he" && he.dir === "rtl", "bare address is Hebrew, right to left", `${he.lang}/${he.dir}`);
  check(he.he > 0 && he.he === he.en, "every Hebrew text has an English twin", `he=${he.he} en=${he.en}`);
  check(he.leak.length === 0, "no English visible in Hebrew", he.leak.join(" | "));
  check(he.foreign.length === 0, "no Latin-script text in the Hebrew version outside translate=\"no\"", he.foreign.join(" | "));
  const heTitle = he.title;

  await page.goto(withQuery("?lang=en"));
  const en = await state(page);
  check(en.lang === "en-US" && en.dir === "ltr", "?lang=en is American English (en-US), left to right", `${en.lang}/${en.dir}`);
  check(en.leak.length === 0, "no Hebrew visible in English", en.leak.join(" | "));
  check(en.foreign.length === 0, "no Hebrew text in the English version outside translate=\"no\"", en.foreign.join(" | "));
  check(en.title !== heTitle, "the title changes with the language", `"${heTitle}" / "${en.title}"`);

  await page.goto(withHash("#en"));
  const hash = await state(page);
  check(hash.lang === "en-US", "#en is accepted as English", hash.lang);

  await page.goto(base);
  await page.evaluate(() => { window.__noReload = true; });
  const enFlag = page.locator('[data-set-lang="en"]').first();
  check(await enFlag.count() > 0, "there is an English switch");
  const names = await page.evaluate(() =>
    ["he", "en"].map((l) => { const b = document.querySelector(`[data-set-lang="${l}"]`); return b ? b.innerText.trim() : ""; }));
  check(names[0] === "עברית" && names[1] === "English", "each button names its language in that language", names.join(" / "));
  await enFlag.click();
  let s = await state(page);
  const kept = await page.evaluate(() => window.__noReload === true);
  check(s.lang === "en-US" && s.search === "?lang=en" && kept,
    "the English flag switches in place and the address becomes ?lang=en", `${s.lang} ${s.search} reloaded=${!kept}`);
  await page.locator('[data-set-lang="he"]').first().click();
  s = await state(page);
  check(s.lang === "he" && s.search === "", "the Hebrew flag returns to the bare address", `${s.lang} "${s.search}"`);
  const pressed = await page.evaluate(() =>
    [...document.querySelectorAll("[data-set-lang]")].map((b) => b.getAttribute("data-set-lang") + "=" + b.getAttribute("aria-pressed")).join(" "));
  check(/he=true/.test(pressed) && /en=false/.test(pressed), "aria-pressed follows the language", pressed);

  for (const lang of ["he", "en"]) {
    const phone = await browser.newPage({ viewport: { width: 390, height: 844 } });
    await phone.goto(lang === "he" ? base : withQuery("?lang=en"));
    const p = await state(phone);
    check(!p.overflow, `no horizontal scroll at phone width (${lang})`);
    await phone.close();
  }

  check(errors.length === 0, "no script errors", errors.join(" | "));
  await browser.close();
  process.exit(failed ? 1 : 0);
})();
