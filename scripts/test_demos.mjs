#!/usr/bin/env node
// Check every demo in demos/ against the demo contract (demos/README.md):
//   1. it loads without errors and reports its steps through window.pggDemo,
//   2. every step renders, and the same address gives identical pixels twice,
//   3. a different seed gives a different result,
//   4. embedded (embed=1) it hides the full-only parts, links to the full demo, posts its height,
//      and limits the step buttons to the `steps` range,
//   5. it doesn't scroll sideways on a 390-pixel-wide phone,
//   6. on the full page, the label is visible, and the Auto / Light / Dark switch stays at the top right,
//      however long the title,
//   7. a resize alone doesn't write the address again, and a new address that arrives during one isn't lost.
// Before that, a full run asks scripts/demos.py whether every demo says what it is (its label, demos/demos.csv).
// Several demos are checked at the same time, each in a browser of its own. A busy computer can make a
// sound demo look broken, so one that fails is checked again alone, and that result counts. The log
// still names it, because a fault that comes and goes looks the same.
// Usage: npm test [-- name ...]   (needs `npm ci`; in CI also `npx playwright install chromium`)
//        PGG_JOBS=1 npm test      one after another; by default up to 3, and one processor stays free

import { chromium } from "playwright";
import { spawnSync } from "node:child_process";
import { mkdtempSync, readdirSync, writeFileSync } from "node:fs";
import { availableParallelism, tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const DEMOS = join(ROOT, "demos");
const only = process.argv.slice(2);
const demos = readdirSync(DEMOS).filter((f) => f.endsWith(".html")).map((f) => f.slice(0, -5))
  .filter((name) => !only.length || only.includes(name));

const JOBS = Number(process.env.PGG_JOBS) || Math.max(1, Math.min(3, availableParallelism() - 1));
const COMPACT_MAX = 660; // px, collapsed embed at 700 px wide (demos/README.md)

if (!only.length) {
  const labels = spawnSync("python3", [join(ROOT, "scripts", "demos.py"), "check"], { encoding: "utf8" });
  console.log((labels.stdout + labels.stderr).trim());
  if (labels.status !== 0) process.exit(1);
}

const launch = () => chromium.launch(process.env.PGG_CHROMIUM ? { executablePath: process.env.PGG_CHROMIUM } : {});

async function open(page, demo, hash) {
  const url = pathToFileURL(join(DEMOS, `${demo}.html`)).href + "#" + hash;
  await page.goto("about:blank");
  await page.goto(url);
  await page.waitForFunction(() => window.pggDemo && window.pggDemo.rendered > 0, null, { timeout: 15000 });
  await page.waitForTimeout(50);
  return page.evaluate(() => ({
    info: { ...window.pggDemo },
    pixels: document.getElementById("view") && document.getElementById("view").toDataURL(),
    label: document.getElementById("view") && document.getElementById("view").getAttribute("aria-label"),
  }));
}

// Checks one demo and returns what is wrong with it.
async function check(browser, demo) {
  const problems = [];
  const fail = (demo, message) => problems.push(`${demo}: ${message}`);
  const context = await browser.newContext({ viewport: { width: 1100, height: 900 }, deviceScaleFactor: 1 });
  const page = await context.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });
  try {
    const first = await open(page, demo, "seed=test");
    const steps = first.info.steps;
    if (!Number.isInteger(steps) || steps < 1) fail(demo, `window.pggDemo.steps is ${steps}`);
    if (!first.pixels) fail(demo, "no <canvas id=\"view\">");
    if (!first.label) fail(demo, "the canvas has no aria-label");
    for (let step = 1; step <= steps; step++) {
      const a = await open(page, demo, `seed=test&step=${step}`);
      const b = await open(page, demo, `seed=test&step=${step}`);
      if (a.info.step !== step) fail(demo, `opened at step=${step}, but window.pggDemo.step is ${a.info.step}`);
      if (a.pixels !== b.pixels) fail(demo, `step ${step}: the same address gave different pixels`);
    }
    const x = await open(page, demo, `seed=alpha&step=${steps}`);
    const y = await open(page, demo, `seed=beta&step=${steps}`);
    if (x.pixels === y.pixels) fail(demo, "seeds 'alpha' and 'beta' gave identical pixels");

    // Embedded: inside a parent page, as the website shows it.
    const lo = Math.min(2, steps), hi = Math.min(3, steps);
    const embedded = await context.newPage();
    embedded.on("pageerror", (e) => errors.push("embedded: " + e.message));
    const src = pathToFileURL(join(DEMOS, `${demo}.html`)).href + `#seed=test&step=${lo}&steps=${lo}-${hi}&embed=1&theme=dark`;
    // The parent must be a file too: Chromium doesn't let other pages frame file:// addresses.
    const parent = join(mkdtempSync(join(tmpdir(), "pgg-demo-")), "parent.html");
    writeFileSync(parent, `<!DOCTYPE html><script>window.heights=[];addEventListener("message",e=>{if(e.data&&e.data.type==="pgg-demo:height")heights.push(e.data.height)})</script><iframe id="f" style="width:700px;height:400px" src="${src}"></iframe>`);
    await embedded.goto(pathToFileURL(parent).href);
    await embedded.waitForFunction(() => window.heights.length > 0, null, { timeout: 15000 }).catch(() => fail(demo, "embedded, it posted no pgg-demo:height message"));
    const frame = embedded.frames().find((f) => f.url().includes(`${demo}.html`));
    if (frame) {
      const result = await frame.evaluate(() => {
        const visible = (el) => !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length);
        const fullOnly = [...document.querySelectorAll("[data-full-only]")];
        return {
          fullOnly: fullOnly.length,
          shown: fullOnly.filter(visible).length,
          openFull: !!document.querySelector("[data-open-full]"),
          stepButtons: window.pggDemo && window.pggDemo.steps,
        };
      });
      if (!result.fullOnly) fail(demo, "nothing is marked data-full-only");
      if (result.shown) fail(demo, `embedded, ${result.shown} data-full-only element(s) are still visible`);
      if (!result.openFull) fail(demo, "embedded, there is no [data-open-full] link");

      // Compact: collapsed height limit at 700 px wide, and a working "More" toggle.
      await embedded.waitForTimeout(300);
      const collapsed = await embedded.evaluate(() => window.heights[window.heights.length - 1] || 0);
      if (collapsed > COMPACT_MAX) fail(demo, `embedded at 700 px wide, the collapsed layout is ${Math.round(collapsed)} px tall (at most ${COMPACT_MAX})`);
      const toggle = frame.locator("[data-more-toggle]");
      if (await toggle.count() !== 1) {
        fail(demo, "embedded, there isn't exactly one [data-more-toggle] button");
      } else {
        const before = await embedded.evaluate(() => window.heights.length);
        await toggle.click();
        await embedded.waitForTimeout(400);
        const after = await embedded.evaluate(() => ({ n: window.heights.length, h: window.heights[window.heights.length - 1] || 0 }));
        const state = await frame.evaluate(() => ({
          expanded: document.querySelector("[data-more-toggle]").getAttribute("aria-expanded"),
          hash: location.hash,
        }));
        if (state.expanded !== "true") fail(demo, "after clicking More, aria-expanded isn't \"true\"");
        if (!/(^#|&)more=1(&|$)/.test(state.hash)) fail(demo, "after clicking More, the address has no more=1");
        if (after.n <= before || after.h <= collapsed) fail(demo, "opening More posted no larger height");
      }
    } else {
      fail(demo, "the embedded frame didn't load");
    }
    await embedded.close();

    // The query string is the website's (?from=...): changing the demo's state must keep it.
    await page.goto(pathToFileURL(join(DEMOS, `${demo}.html`)).href + "?from=%2Fpage%2F%23demo-1#seed=test&step=1");
    await page.waitForFunction(() => window.pggDemo && window.pggDemo.rendered > 0, null, { timeout: 15000 });
    await page.keyboard.press("ArrowRight");
    await page.waitForTimeout(150);
    const search = await page.evaluate(() => location.search);
    if (search !== "?from=%2Fpage%2F%23demo-1") fail(demo, `changing the state dropped the query string (now "${search}")`);

    // Only a change of the demo's state may write the address. If a resize writes it too, an address
    // that arrives at that moment (a link, Back, a step chosen by the page around it) is lost.
    const sized = await context.newPage();
    sized.on("pageerror", (e) => errors.push("resized: " + e.message));
    await sized.addInitScript(() => {
      window.addressWrites = 0;
      const replace = history.replaceState.bind(history);
      history.replaceState = (...args) => { window.addressWrites++; replace(...args); };
      // Before the demo's own listeners: this address is there, but no hashchange has told of it yet.
      window.addEventListener("resize", () => {
        if (window.addressOnResize) { location.hash = window.addressOnResize; window.addressOnResize = ""; }
      });
    });
    await open(sized, demo, "seed=test&step=1");
    await sized.waitForTimeout(350); // some demos write their first address a moment after loading
    const writes = await sized.evaluate(() => window.addressWrites);
    await sized.setViewportSize({ width: 390, height: 844 });
    await sized.waitForTimeout(200);
    const needless = await sized.evaluate(() => window.addressWrites) - writes;
    if (needless) fail(demo, `a resize wrote the address again (${needless} time(s)), though nothing had changed`);
    if (steps > 1) {
      await sized.evaluate(() => { window.addressOnResize = "#seed=test&step=2"; });
      await sized.setViewportSize({ width: 1100, height: 900 });
      await sized.waitForFunction(() => window.pggDemo.step === 2, null, { timeout: 5000 })
        .catch(() => fail(demo, "a new address that arrived during a resize was lost"));
    }
    await sized.close();

    // The theme switch sits at the top right of the full page: at the header's right edge, and not
    // below the start of the title, even when a long title needs more than one line.
    const switchPlace = () => page.evaluate(() => {
      const button = document.querySelector("[data-theme-btn]"), title = document.querySelector("header h1");
      if (!button || !title) return null;
      const group = button.parentElement.getBoundingClientRect(), header = title.closest("header").getBoundingClientRect();
      return { right: header.right - group.right, below: group.top - title.getBoundingClientRect().top };
    });
    for (const width of [1024, 390]) {
      await page.setViewportSize({ width, height: 844 });
      await open(page, demo, "seed=test");
      const place = await switchPlace();
      if (!place) fail(demo, "the full page has no theme switch ([data-theme-btn]) or no header title");
      else if (place.right > 2 || place.below > 2)
        fail(demo, `at ${width} px wide, the theme switch isn't at the top right (${Math.round(place.right)} px from the right edge, ${Math.round(place.below)} px below the title)`);
    }

    // The label (scripts/demos.py) says what the demo is. A script of the demo's own must not hide it.
    if (!await page.locator(".demo-label").isVisible()) fail(demo, "the full page doesn't show its label");
    // Steps that turn to something else have dashed buttons, and only they.
    const dashed = await page.evaluate(() => {
      const extra = document.querySelector("[data-extra-steps]");
      const found = [...document.querySelectorAll("#steps > button")].flatMap((button, i) => getComputedStyle(button).borderTopStyle === "dashed" ? [i + 1] : []);
      return { wanted: extra ? extra.dataset.extraSteps : "", found: found.join(" ") };
    });
    if (dashed.wanted !== dashed.found) fail(demo, `the extra steps should be ${dashed.wanted || "none"}, but the dashed buttons are ${dashed.found || "none"}`);

    // Phone width: no sideways scrolling.
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    if (overflow > 1) fail(demo, `at 390 px wide, the page scrolls sideways by ${overflow} px`);
  } catch (error) {
    fail(demo, `test stopped: ${error.message.split("\n")[0]}`);
  }
  for (const message of errors) fail(demo, `error in the page: ${message}`);
  await context.close();
  return problems;
}

const queue = [...demos], again = [];
await Promise.all(Array.from({ length: Math.min(JOBS, demos.length) }, async () => {
  const browser = await launch();
  while (queue.length) {
    const demo = queue.shift();
    const found = await check(browser, demo);
    if (found.length) again.push({ demo, found });
    console.log(`checked ${demo}`);
  }
  await browser.close();
}));

const problems = [];
if (again.length) {
  const browser = await launch();
  for (const { demo, found } of again) {
    const alone = await check(browser, demo);
    problems.push(...alone);
    if (alone.length) continue;
    console.log(`note: ${demo} passed alone, but not beside others:`);
    for (const problem of found) console.log(`  ${problem}`);
  }
  await browser.close();
}

for (const problem of problems) console.log(problem);
if (problems.length) {
  console.log(`\n${problems.length} problem(s). See the demo contract in demos/README.md.`);
  process.exit(1);
}
console.log(`OK: ${demos.length} demo(s) follow the demo contract.`);
