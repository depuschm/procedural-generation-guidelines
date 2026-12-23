#!/usr/bin/env python3
"""Build the documentation website with Zensical.

Stages the repository's Markdown into build/site-src/, then builds build/site/:

- README.md becomes the home page, and SKILL.md files become their skill's index page. On the site,
  the home page starts with a grid of cards, one per area (AREA_ICONS), generated from the indexes,
  and drops the README's link to the site. GitHub shows README.md without the cards, whose icons
  it couldn't render.
- Relative links to files that aren't part of the site (CSV files, scripts, LICENSE, …)
  are rewritten to their GitHub URLs, so no link breaks.
- Every rule gets an anchor, and rule IDs in RULES.md and the checklists link to it.
- Every row of RULES.md gets an anchor too, so RULES/#ID is a permanent link to each rule. Links to
  a rule ID on a page that no longer holds the rule are sent to its current page by
  assets/rule-links.js, using assets/rule-index.json. Links to a retired rule go to its entry in
  the "Retired IDs" list of RULES.md.
- The checklists are left out of search, because they repeat the rules of the guideline files.
- The abbreviations in GLOSSARY.md become tooltips on every page.
- Each general topic, content type and example gets an icon in the sidebar (NAV_ICONS). The icons
  are set in front matter here, not in the source files, where GitHub would show it as a table.
- The navigation is generated from the indexes, so new files, content types and examples appear
  automatically.
- The demos in demos/ are copied to the site as they are, and assets/demos.js turns every
  <div class="demo" data-demo="..."> block into the live demo when the reader scrolls to it
  (see demos/README.md and CONTRIBUTING.md).
- "View source" links point at the repository file, also for pages the build renames.

Usage: python3 scripts/build_site.py [--serve]    (needs `pip install zensical`)
"""

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
STAGE = BUILD / "site-src"
INCLUDES = BUILD / "includes"
REPO_URL = "https://github.com/depuschm/procedural-generation-guidelines"
LINK = re.compile(r"(\]\()([^)\s]+)(\))")
RULE_LINE = re.compile(r"^(\s*- `\d+` )`([A-Z][A-Z0-9]*(?:-[A-Z][A-Z0-9]*)*-\d+)`", re.M)
SCORE_ITEM = re.compile(r"^(\s*- )`(\d+)` ", re.M)
SCORES_CSS = """/* Score chips, coloured by level (see RANKING.md). */
.score { display: inline-block; min-width: 1.6em; padding: 0 .35em; border-radius: .6em; font-size: .75em;
  font-weight: 700; text-align: center; line-height: 1.6; vertical-align: .1em; color: #fff; }
.score-high { background: #2e7d32; }
.score-mid { background: #1565c0; }
.score-low { background: #757575; }
"""
ID_CELL = re.compile(r"(?<![\[\w])`([A-Z][A-Z0-9]*(?:-[A-Z][A-Z0-9]*)*-\d+)`(?!\])")
RULES_ROW = re.compile(r"^\| `([A-Z][A-Z0-9]*(?:-[A-Z][A-Z0-9]*)*-\d+)` \|", re.M)
RETIRED_ITEM = re.compile(r"^- `([A-Z][A-Z0-9]*(?:-[A-Z][A-Z0-9]*)*-\d+)`:", re.M)
# The lucide "mountain-snow" icon (ISC License, https://lucide.dev/license), the same icon as the logo.
FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" fill="none" stroke="#4051b5" stroke-linecap="round" \
stroke-linejoin="round" stroke-width="2" viewBox="0 0 24 24"><path d="m8 3 4 8 5-5 5 15H2z"/><path d="M4.14 \
15.08q3.93-2.355 7.86.42c2.74 1.94 5.49 2 8.23.19"/></svg>
"""
# Sidebar icons from the Lucide set bundled with Zensical, for general topics (by file), content
# types and examples (by folder). Pages without an entry get the default icon of their kind.
NAV_ICONS = {
    "general/taxonomy.md": "lucide/layers",
    "general/randomness.md": "lucide/dices",
    "general/noise.md": "lucide/waves",
    "general/density-functions.md": "lucide/square-function",
    "general/reading-list.md": "lucide/library",
    "general/cellular-automata.md": "lucide/grid-2x2",
    "general/sampling.md": "lucide/hexagon",
    "general/constraint-solving.md": "lucide/puzzle",
    "general/grammars.md": "lucide/sprout",
    "general/agents.md": "lucide/footprints",
    "general/search-based.md": "lucide/dna",
    "general/simulation.md": "lucide/cloud-rain",
    "general/machine-learning.md": "lucide/brain",
    "general/showcase.md": "lucide/sparkles",
    "terrain": "lucide/mountain",
    "caves": "lucide/pickaxe",
    "dungeons": "lucide/castle",
    "space": "lucide/telescope",
    "items": "lucide/sword",
    "vegetation": "lucide/tree-pine",
    "cities": "lucide/building-2",
    "quests": "lucide/scroll-text",
    "animation": "lucide/person-standing",
    "textures": "lucide/palette",
    "meshes": "lucide/shapes",
    "characters": "lucide/users",
    "behaviour": "lucide/brain",
    "dialogue-and-text": "lucide/message-square-text",
    "sound-and-music": "lucide/music",
    "puzzles": "lucide/puzzle",
    "platformer-levels": "lucide/rabbit",
    "bullet-patterns": "lucide/bomb",
    "game-design": "lucide/dices",
    "ecosystems-and-economies": "lucide/coins",
    "derived-content": "lucide/history",
    "minecraft": "lucide/cuboid",
    "terraria": "lucide/trees",
    "starbound": "lucide/earth",
    "dead-cells": "lucide/flask-round",
    "rimworld": "lucide/tent",
    "borderlands": "lucide/target",
    "ftl": "lucide/rocket",
    "deep-rock-galactic": "lucide/drill",
    "left-4-dead": "lucide/biohazard",
    "factorio": "lucide/factory",
    "townscaper": "lucide/house",
    "ultima-online": "lucide/crown",
    "rain-world": "lucide/umbrella",
    "path-of-exile": "lucide/diamond",
    "shadow-of-mordor": "lucide/axe",
    "rogue-legacy": "lucide/door-open",
    "infinite-craft": "lucide/combine",
    "infinite-alchemy": "lucide/beaker",
    "assassins-creed-odyssey": "lucide/amphora",
    "black-and-white": "lucide/paw-print",
    "towerfall": "lucide/bow-arrow",
    "touhou": "lucide/flower",
    "rrootage": "lucide/ship",
    "petz": "lucide/dog",
    "hytale": "lucide/blocks",
    "dorfromantik": "lucide/tractor",
    "tetris": "lucide/arrow-down-to-line",
    "tiny-glade": "lucide/toy-brick",
    "from-dust": "lucide/droplet",
    "plants-vs-zombies": "lucide/bean",
    "the-swindle": "lucide/vault",
    "nier-automata": "lucide/ear",
    "gavel": "lucide/gavel",
    "puzzlescript": "lucide/braces",
    "gvgai": "lucide/gamepad",
    "super-meat-boy-forever": "lucide/shuffle",
    "killer-instinct": "lucide/ghost",
    "portal-2": "lucide/audio-lines",
    "curveship": "lucide/quote",
    "heat-signature": "lucide/scan-eye",
    "skiddy": "lucide/snowflake",
    "metadrive": "lucide/car",
    "blaseball": "lucide/nut",
    "ropossum": "lucide/scissors",
    "music-vae": "lucide/piano",
    "hedgewars": "lucide/squirrel",
    "parsec47": "lucide/tornado",
    "vcmi": "lucide/split",
    "really-bad-chess": "lucide/chess-queen",
    "tracery": "lucide/text-quote",
    "wavefunctioncollapse": "lucide/layout-grid",
    "markovjunior": "lucide/replace",
    "danmokou": "lucide/sigma",
    "azgaars-fantasy-map-generator": "lucide/atom",
    "taisei-project": "lucide/asterisk",
    "abundant-music": "lucide/list-music",
    "textworld": "lucide/book-key",
    "chasm": "lucide/lamp",
    "a-rogue-dream": "lucide/cloud-moon",
    "material-maker": "lucide/brick-wall",
    "data-games": "lucide/club",
    "musical-dice-games": "lucide/dice-5",
    "data-adventures": "lucide/library-big",
    "speedtree": "lucide/tree-palm",
    "around-the-world": "lucide/globe-2",
    "stargen": "lucide/circle-dot-dashed",
    "sapling-tree-gen": "lucide/tree-deciduous",
    "context-free": "lucide/spline",
    "king-of-dragon-pass": "lucide/beef",
    "traveller": "lucide/dice-6",
    "spaceship-generator": "lucide/plane",
    "identicons": "lucide/fingerprint",
    "generative-fm": "lucide/headphones",
    "wobbledogs": "lucide/bone",
    "avida": "lucide/test-tubes",
    "sir-you-are-being-hunted": "lucide/fence",
    "xcom-2": "lucide/box-select",
    "the-sapling": "lucide/leaf",
    "wolframtones": "lucide/music-4",
    "picbreeder": "lucide/image-plus",
    "gaia-sky": "lucide/sun-moon",
    "boxoban": "lucide/square-stack",
    "crafter": "lucide/tent-tree",
    "gdmc": "lucide/trophy",
    "simcity": "lucide/building",
    "xland": "lucide/brain-circuit",
    "remnants-of-the-precursors": "lucide/sun-medium",
    "facegen": "lucide/smile",
    "gunroar": "lucide/ship-wheel",
    "evolved-virtual-creatures": "lucide/bug-play",
    "star-ruler-2": "lucide/sun-dim",
    "obstacle-tower": "lucide/key-square",
    "baba-is-yall": "lucide/grip",
    "procthor": "lucide/sofa",
    "infinigen": "lucide/flower-2",
    "noctis": "lucide/satellite",
    "returnal": "lucide/eclipse",
    "freeorion": "lucide/waypoints",
    "arnis": "lucide/map-pinned",
    "makehuman": "lucide/scan-face",
    "procgen-benchmark": "lucide/graduation-cap",
    "sandspiel": "lucide/paintbrush",
    "a-robot-named-fight": "lucide/lock-keyhole-open",
    "audiosurf": "lucide/audio-waveform",
    "talakat": "lucide/sparkle",
    "star-wars-galaxies": "lucide/land-plot",
    "threes": "lucide/layers-plus",
    "versu": "lucide/messages-square",
    "mario-gpt": "lucide/file-text-sparkles",
    "space-station-14": "lucide/wrench",
    "the-riftbreaker": "lucide/hard-hat",
    "invisible-inc": "lucide/venetian-mask",
    "for-honor": "lucide/move-3d",
    "barotrauma": "lucide/anchor",
    "battle-for-wesnoth": "lucide/castle",
    "openra": "lucide/flip-horizontal-2",
    "oasis": "lucide/film",
    "vintage-story": "lucide/mountain",
    "nuclear-throne": "lucide/radiation",
    "rift-wizard": "lucide/wand-sparkles",
    "arc-raiders": "lucide/bot",
    "halo": "lucide/list-tree",
    "monkey-island-2": "lucide/sailboat",
    "left-4-dead-2": "lucide/shirt",
    "watch-dogs-legion": "lucide/users-round",
    "into-the-breach": "lucide/shield",
    "darkest-dungeon": "lucide/flame-kindling",
    "wildermyth": "lucide/feather",
    "brotato": "lucide/shopping-basket",
    "delver": "lucide/grid-2x2",
    "balatro": "lucide/spade",
    "vampire-survivors": "lucide/hourglass",
    "hades": "lucide/door-closed",
    "risk-of-rain-2": "lucide/zap",
    "kkrieger": "lucide/boxes",
    "openttd": "lucide/train-front",
    "keeperrl": "lucide/wand-sparkles",
    "veloren": "lucide/trees",
    "cataclysm-dda": "lucide/biohazard",
    "screeps": "lucide/code",
    "civilization": "lucide/globe",
    "unciv": "lucide/pyramid",
    "openxcom": "lucide/radar",
    "freeciv": "lucide/scroll",
    "mindustry": "lucide/cog",
    "luanti": "lucide/blocks",
    "obsidian": "lucide/hammer",
    "0-ad": "lucide/shield-half",
    "age-of-empires": "lucide/flag",
    "hyperrogue": "lucide/infinity",
    "shattered-pixel-dungeon": "lucide/flask-conical",
    "tales-of-maj-eyal": "lucide/book-open",
    "examples/families.md": "lucide/git-fork",
    "realm-of-the-mad-god": "lucide/map",
    "the-binding-of-isaac": "lucide/grid-3x3",
    "spelunky": "lucide/gem",
    "cube-world": "lucide/box",
    "no-mans-sky": "lucide/orbit",
    "dwarf-fortress": "lucide/shovel",
    "noita": "lucide/flame",
    "caves-of-qud": "lucide/landmark",
    "diablo": "lucide/skull",
    "spore": "lucide/dna",
    "elite": "lucide/rocket",
    "rogue": "lucide/swords",
    "nethack": "lucide/terminal",
    "unexplored": "lucide/key-round",
    "enter-the-gungeon": "lucide/crosshair",
    "slay-the-spire": "lucide/layers-3",
    "angband": "lucide/mountain-snow",
    "dungeon-crawl-stone-soup": "lucide/soup",
    "brogue": "lucide/droplets",
    "cogmind": "lucide/cpu",
}
DEFAULT_TOPIC_ICON = "lucide/file-text"
DEFAULT_CONTENT_ICON = "lucide/shapes"
DEFAULT_EXAMPLE_ICON = "lucide/gamepad-2"
# The cards at the top of the site's home page: General, each layer of specific/README.md, the
# examples, the demos, the checklists and the skills. An area that isn't listed here gets
# DEFAULT_AREA_ICON.
AREA_ICONS = {
    "General": "lucide/compass",
    "Game bits": "lucide/gem",
    "Game space": "lucide/mountain",
    "Game systems": "lucide/network",
    "Game scenarios": "lucide/route",
    "Game design": "lucide/puzzle",
    "Derived content": "lucide/newspaper",
    "Examples": "lucide/gamepad-2",
    "Demos": "lucide/mouse-pointer-click",
    "Checklists": "lucide/list-checks",
    "AI skills": "lucide/sparkles",
}
DEFAULT_AREA_ICON = "lucide/layers"
# A no-break space keeps each separator on the line of the link before it.
SEPARATOR = "\u00a0· "
LIST_LINK = re.compile(r"^- \[([^\]]+)\]\(([^)\s]+)\)")
SKILL_ROW = re.compile(r"^\| \[`([^`]+)`\]\(([^)\s]+)\)")
DEMOS_CSS = """/* Embedded demos (demos/README.md). Until a demo loads, its link shows as a dashed box. */
.md-typeset .demo { margin: 1.5em 0; }
.md-typeset .demo iframe { display: block; width: 100%; height: 560px; border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: .4rem; background: var(--md-default-bg-color); }
.md-typeset .demo.demo-live > p { display: none; }
.md-typeset .demo:not(.demo-live) > p { padding: .8em 1em; border: 1px dashed var(--md-default-fg-color--lighter); border-radius: .4rem; }
"""
DEMOS_JS = """// Turn every <div class="demo" data-demo="name"> block into the live demo when the reader scrolls
// near it. The demo runs in a frame, opened at data-step and limited to data-steps, with the site's
// theme. Demos post their height (demos/README.md), and the frame is sized to it.
(function () {
  // The site's root folder, worked out once, when this script first loads with a page. With instant
  // navigation the theme swaps in the next page without a reload, but #__config keeps the base of the
  // first page (".", "../.." ...), so resolving it against a later page's address would point to a
  // demos/ folder that doesn't exist and show a 404 until the reader reloads.
  var base = (function () {
    var config = document.getElementById("__config");
    return new URL((config ? JSON.parse(config.textContent).base : ".") + "/", location.href);
  })();
  function siteBase() { return base; }
  function theme() {
    return document.body.getAttribute("data-md-color-scheme") === "slate" ? "dark" : "light";
  }
  function address(block) {
    var params = new URLSearchParams(block.dataset.hash || "");
    if (block.dataset.seed) params.set("seed", block.dataset.seed);
    if (block.dataset.step) params.set("step", block.dataset.step);
    if (block.dataset.steps) params.set("steps", block.dataset.steps);
    params.set("embed", "1");
    params.set("theme", theme());
    // Where the reader is: the full demo offers a way back to exactly this embed (DEMO_BACK_JS).
    return new URL("demos/" + block.dataset.demo + ".html?" + origin(block.id) + "#" + params.toString(), siteBase()).href;
  }
  // "?from=<this page>#<anchor>&fromtitle=<its title>", which a demo turns into a "Back to" link.
  function origin(anchor) {
    var from = new URLSearchParams();
    from.set("from", location.pathname + (anchor ? "#" + anchor : ""));
    var heading = document.querySelector(".md-content h1"), title = document.title;
    if (heading) {  // the heading's text without its permalink anchor
      var copy = heading.cloneNode(true);
      Array.prototype.forEach.call(copy.querySelectorAll(".headerlink"), function (a) { a.remove(); });
      title = copy.textContent;
    }
    from.set("fromtitle", title.trim());
    return from.toString();
  }
  // Plain links to a demo, such as those in "Start here" and in the demo tables, carry the same
  // address, so the full demo can return to the link it was opened from. Each such link gets a
  // stable anchor (#demo-link-1, ... in page order); coming back, the page scrolls to it.
  function demoLink(link) {
    if (link.closest(".demo")) return false;  // an embed's own link: the embed handles it
    var url;
    try { url = new URL(link.getAttribute("href"), location.href); } catch (error) { return false; }
    var demos = new URL("demos/", siteBase()).pathname;
    return url.origin === location.origin && url.pathname.indexOf(demos) === 0 && /\\.html$/.test(url.pathname);
  }
  function markDemoLinks() {
    var count = 0;
    document.querySelectorAll(".md-content a[href]").forEach(function (link) {
      if (demoLink(link) && !link.id) link.id = "demo-link-" + (++count);
    });
    var target = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (target && /^demo-link-/.test(target.id)) target.scrollIntoView({ block: "center" });
  }
  ["pointerdown", "focusin", "mouseover"].forEach(function (type) {
    document.addEventListener(type, function (event) {
      var link = event.target.closest && event.target.closest("a[href]");
      if (!link || !demoLink(link)) return;
      var url = new URL(link.getAttribute("href"), location.href);
      url.search = "?" + origin(link.id);
      link.href = url.href;
    }, true);
  });
  function load(block) {
    if (block.querySelector("iframe")) return;
    var frame = document.createElement("iframe");
    frame.title = "Interactive demo: " + (block.textContent || block.dataset.demo).trim();
    frame.src = address(block);
    block.appendChild(frame);
    block.classList.add("demo-live");
  }
  window.addEventListener("message", function (event) {
    if (!event.data || event.data.type !== "pgg-demo:height") return;
    document.querySelectorAll(".demo iframe").forEach(function (frame) {
      if (frame.contentWindow === event.source) frame.style.height = Math.ceil(event.data.height) + 2 + "px";
    });
  });
  var observer = "IntersectionObserver" in window ? new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) { observer.unobserve(entry.target); load(entry.target); }
    });
  }, { rootMargin: "600px 0px" }) : null;
  function scan() {
    markDemoLinks();
    document.querySelectorAll(".demo[data-demo]:not(.demo-live)").forEach(function (block) {
      if (observer) observer.observe(block); else load(block);
    });
  }
  // When the reader switches the site's theme, switch the demos too, keeping their current state.
  new MutationObserver(function () {
    document.querySelectorAll(".demo iframe").forEach(function (frame) {
      try {
        var params = new URLSearchParams(frame.contentWindow.location.hash.slice(1));
        if (params.get("theme") === theme()) return;
        params.set("theme", theme());
        frame.contentWindow.location.hash = params.toString();
      } catch (error) { /* not loaded yet: it gets the theme from its address */ }
    });
  }).observe(document.body, { attributes: true, attributeFilter: ["data-md-color-scheme"] });
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(scan);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", scan);
  else scan();
})();
"""
DEMO_BACK_JS = """<script>
// Added by scripts/build_site.py to the demos on the website (the files in demos/ don't have it).
// An embedded demo knows which page and embed it sits in (?from=...&fromtitle=..., set by
// assets/demos.js). "Open full demo" then opens the full demo in the same tab and carries that
// address along, and the full demo shows a "Back to <page>" link that returns to the same embed.
// The address is only used when it points into this website, so it can't send readers elsewhere.
(function () {
  var query = new URLSearchParams(location.search);
  var from = query.get("from"), title = query.get("fromtitle") || "the page";
  var back = null;
  try {
    var url = new URL(from, location.href);
    if (from && url.origin === location.origin && /^https?:$/.test(url.protocol)) back = url.href;
  } catch (error) { back = null; }
  if (!back) return;
  function carry(link) {
    var target = new URL(link.getAttribute("href"), location.href);
    target.search = "?" + new URLSearchParams({ from: from, fromtitle: title }).toString();
    link.href = target.href;
    link.target = "_top";
  }
  ["pointerdown", "focusin", "mouseover"].forEach(function (type) {
    document.addEventListener(type, function (event) {
      var link = event.target.closest && event.target.closest("a[href]");
      if (!link) return;
      // "Open full demo", and links to the other demos, keep the way back to the page.
      var target;
      try { target = new URL(link.getAttribute("href"), location.href); } catch (error) { return; }
      var sibling = target.origin === location.origin && /\\.html$/.test(target.pathname) &&
        target.pathname.replace(/[^/]*$/, "") === location.pathname.replace(/[^/]*$/, "");
      if (link.hasAttribute("data-open-full") || sibling) carry(link);
    }, true);
  });
  document.addEventListener("DOMContentLoaded", function () {
    if (new URLSearchParams(location.hash.slice(1)).get("embed") === "1") return;
    var link = document.createElement("a");
    link.href = back;
    link.className = "pgg-back";
    link.textContent = "\u2190 Back to " + title;
    var style = document.createElement("style");
    style.textContent = ".pgg-back{display:inline-block;margin:12px 0 0 16px;padding:4px 12px;border:1px solid currentColor;" +
      "border-radius:999px;font:14px/1.5 system-ui,sans-serif;color:inherit;opacity:.8;text-decoration:none}" +
      ".pgg-back:hover,.pgg-back:focus-visible{opacity:1;text-decoration:underline}";
    document.head.appendChild(style);
    document.body.insertBefore(link, document.body.firstChild);
  });
})();
</script>
"""
RULE_LINKS_JS = """// Keep old links to a rule working after the rule moves to another page: if the address ends
// in a rule ID (#GODOT-16) that isn't on this page, look up the rule's current page and go there.
(function () {
  var id = decodeURIComponent(location.hash.slice(1));
  if (!/^[A-Z][A-Z0-9]*(-[A-Z][A-Z0-9]*)*-[0-9]+$/.test(id) || document.getElementById(id)) return;
  var base = new URL(JSON.parse(document.getElementById("__config").textContent).base + "/", location.href);
  fetch(new URL("assets/rule-index.json", base))
    .then(function (response) { return response.json(); })
    .then(function (pages) { if (pages[id] !== undefined) location.replace(new URL(pages[id] + "#" + id, base)); });
})();
"""


def site_pages():
    """Map repository paths to staged paths for every page on the site."""
    pages = {Path("README.md"): Path("index.md")}
    for name in ("RANKING.md", "SOURCES.md", "RULES.md", "GLOSSARY.md", "CONTRIBUTING.md"):
        pages[Path(name)] = Path(name)
    for folder in ("general", "specific", "examples", "checklists", "docs/decisions"):
        for path in sorted((ROOT / folder).rglob("*.md")):
            relative = path.relative_to(ROOT)
            if not any(part.startswith("_") for part in relative.parts):
                pages[relative] = relative
    for path in sorted((ROOT / "skills").glob("*/*.md")):
        relative = path.relative_to(ROOT)
        pages[relative] = relative.with_name("README.md") if path.name == "SKILL.md" else relative
    pages[Path("demos/README.md")] = Path("demos/README.md")
    if (ROOT / "evals" / "README.md").exists():
        pages[Path("evals/README.md")] = Path("evals/README.md")
    return pages


def demo_files():
    """The demos, which the site serves as they are."""
    return sorted((ROOT / "demos").glob("*.html"))


def icon_svg(name):
    """The inline SVG of a theme icon such as lucide/compass, from the installed Zensical theme."""
    try:
        # The theme's own lookup, which Zensical's emoji extension uses too. Since Zensical 0.1,
        # the theme and its icons are in the zensical_ui package.
        from zensical_ui import get_theme_dir
    except ImportError:
        sys.exit("Zensical 0.1 or later is not installed: run pip install -r requirements.txt")
    svg = Path(get_theme_dir()) / ".icons" / f"{name}.svg"
    if not svg.exists():
        sys.exit(f"Icon {name} not found in the Zensical theme: pick another in AREA_ICONS")
    return svg.read_text(encoding="utf-8").strip()


def heading_slug(heading):
    """The anchor that the toc extension gives a heading."""
    return re.sub(r"[\s-]+", "-", re.sub(r"[^\w\s-]", "", heading).strip().lower())


def sections(text):
    """Map each heading of a Markdown file (## or ###) to the lines under it."""
    found, current = {}, None
    for line in text.split("\n"):
        if line.startswith(("## ", "### ")):
            current = line.lstrip("#").strip()
            found[current] = []
        elif current:
            found[current].append(line)
    return found


def heading_groups(part):
    """[(group, list lines)]: one per "###" heading of an index, or a single unnamed group when it has none."""
    groups = [("", [])]
    for line in part.split("\n"):
        if line.startswith("### "):
            groups.append((line[4:].strip(), []))
        elif LIST_LINK.match(line):
            groups[-1][1].append(line)
    return [group for group in groups if group[1]]


def example_groups(text):
    """[(group, list lines)] under "## Examples" in examples/README.md: one per "###" genre heading."""
    return heading_groups(text.split("\n## Examples\n", 1)[1].split("\n## ", 1)[0])


def areas():
    """(title, link, body) for each card of the home page, with repository-relative links."""
    def links(lines, folder):
        return SEPARATOR.join(f"[{m.group(1)}]({folder}{m.group(2)})" for line in lines if (m := LIST_LINK.match(line)))

    general = sections((ROOT / "general" / "README.md").read_text(encoding="utf-8"))
    found = [("General", "general/README.md", links(general["Topics"], "general/"))]
    specific = (ROOT / "specific" / "README.md").read_text(encoding="utf-8")
    for heading in re.findall(r"^### (.+)$", specific, re.M):
        lines = sections(specific)[heading]
        found.append((heading, f"specific/README.md#{heading_slug(heading)}", links(lines, "specific/")))
    examples = [line for _, members in example_groups((ROOT / "examples" / "README.md").read_text(encoding="utf-8"))
                for line in members]
    found.append(("Examples", "examples/README.md", links(examples, "examples/")))
    demos = (ROOT / "demos" / "README.md").read_text(encoding="utf-8")
    demo_links = SEPARATOR.join(f"[{m.group(1)}](demos/{m.group(2)})" for m in re.finditer(r"^\| \[([^\]]+)\]\(([^)\s]+\.html)\)", demos, re.M))
    found.append(("Demos", "demos/README.md", demo_links))
    readme = sections((ROOT / "README.md").read_text(encoding="utf-8"))
    intro = next(line for line in readme["Checklists"] if line.strip())
    found.append(("Checklists", "#checklists", intro.split(". ")[0].rstrip(".") + "."))
    skills = SEPARATOR.join(f"[`{m.group(1)}`]({m.group(2)})" for line in readme.get("AI skills", []) if (m := SKILL_ROW.match(line)))
    if skills:
        found.append(("AI skills", "#ai-skills", skills))
    return found


def home_page(text):
    """The site's home page: README.md with the area cards after its tagline, without the link to the site."""
    cards = ['<div class="grid cards" markdown>', ""]
    for title_text, link, body in areas():
        icon = icon_svg(AREA_ICONS.get(title_text, DEFAULT_AREA_ICON))
        cards += [f'-   <span class="twemoji lg middle">{icon}</span> **[{title_text}]({link})**', "", "    ---", "", f"    {body}", ""]
    cards.append("</div>")
    paragraphs = [p for p in text.split("\n\n") if not p.startswith("**Read it as a website:**")]
    return "\n\n".join(paragraphs[:2] + ["\n".join(cards)] + paragraphs[2:])


def rewrite_links(text, source, staged, pages):
    """Point relative links at staged pages, or at GitHub for files that aren't on the site."""

    def replace(match):
        target = match.group(2)
        if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
            return match.group(0)
        path_part, _, fragment = target.partition("#")
        resolved = (ROOT / source.parent / path_part).resolve()
        try:
            repo_path = resolved.relative_to(ROOT)
        except ValueError:
            return match.group(0)
        anchor = f"#{fragment}" if fragment else ""
        if repo_path.parts[:1] == ("demos",) and repo_path.suffix == ".html":
            # Demos are copied to the site as they are, next to their staged pages, and Zensical
            # rewrites links to them for each page's address. Point the link at the staged copy.
            relative = Path(*[".."] * len(staged.parent.parts)) / repo_path if staged.parent.parts else repo_path
            return f"{match.group(1)}{relative.as_posix()}{anchor}{match.group(3)}"
        if repo_path in pages:
            relative = Path(*[".."] * len(staged.parent.parts)) / pages[repo_path] if staged.parent.parts else pages[repo_path]
            return f"{match.group(1)}{relative.as_posix()}{anchor}{match.group(3)}"
        kind = "tree" if resolved.is_dir() else "blob"
        return f"{match.group(1)}{REPO_URL}/{kind}/main/{repo_path.as_posix()}{anchor}{match.group(3)}"

    return LINK.sub(replace, text)


def link_rule_ids(text, staged, rule_pages):
    """In RULES.md and checklists, link each rule ID to its anchor in the guideline file."""

    def replace(match):
        rule_id = match.group(1)
        if rule_id not in rule_pages:
            return match.group(0)
        target = Path(*[".."] * len(staged.parent.parts)) / rule_pages[rule_id] if staged.parent.parts else rule_pages[rule_id]
        return f"[`{rule_id}`]({target.as_posix()}#{rule_id})"

    return ID_CELL.sub(replace, text)


def score_chips(text):
    """Turn the leading `N` of list items into a coloured chip."""

    def replace(match):
        score = int(match.group(2))
        level = "high" if score >= 9 else "mid" if score >= 6 else "low"
        return f'{match.group(1)}<span class="score score-{level}" title="Score {score} of 10">{score}</span> '

    return SCORE_ITEM.sub(replace, text)


FAMILY_TREE_JS = """// Draw the families of games (examples/families.md) as a Mermaid diagram with links: every game with
// a page of its own opens it, and two lists choose a family, by its first game or by any game in it.
// The build replaces the page's plain diagram with the data (data-tree).
(function () {
  var MERMAID = "https://unpkg.com/mermaid@12/dist/mermaid.min.js";
  var counter = 0;
  function theme() {
    return document.body.getAttribute("data-md-color-scheme") === "slate" ? "dark" : "neutral";
  }
  function withMermaid(done, failed) {
    if (window.mermaid && window.mermaid.render) return done(window.mermaid);
    var script = document.createElement("script");
    script.src = MERMAID;
    script.onload = function () { done(window.mermaid); };
    script.onerror = failed;
    document.head.appendChild(script);
  }
  function text(value) { return String(value).replace(/"/g, "#quot;"); }
  function node(id) { return "g_" + id.replace(/[^a-z0-9]/g, "_"); }
  function source(data, family, narrow) {
    var shown = {};
    data.games.forEach(function (game) { if (!family || game.family === family) shown[game.id] = "own"; });
    if (family) data.games.forEach(function (game) {
      if (shown[game.id] === "own") game.parents.forEach(function (parent) {
        if (!shown[parent[0]]) shown[parent[0]] = "other";
      });
    });
    var lines = [narrow ? "flowchart TB" : "flowchart LR"];
    data.families.forEach(function (group) {
      var members = data.games.filter(function (game) { return shown[game.id] && game.family === group.id; });
      if (!members.length) return;
      lines.push("  subgraph f_" + node(group.id) + ' ["Family of ' + text(group.name) + '"]');
      members.forEach(function (game) {
        lines.push("    " + node(game.id) + '["' + text(game.game) + "<br/>" + game.year + '"]');
      });
      lines.push("  end");
    });
    var linked = [], others = [];
    data.games.forEach(function (game) {
      if (!shown[game.id]) return;
      game.parents.forEach(function (parent) {
        if (shown[parent[0]]) lines.push("  " + node(parent[0]) + " -->|" + text(parent[1]) + "| " + node(game.id));
      });
      if (game.url) {
        lines.push("  click " + node(game.id) + ' "' + game.url + '" "' + text(game.game) + '"');
        linked.push(node(game.id));
      }
      if (shown[game.id] === "other") others.push(node(game.id));
    });
    lines.push("  classDef page stroke-width:3px");
    if (linked.length) lines.push("  class " + linked.join(",") + " page");
    lines.push("  classDef other stroke-dasharray:4 3");
    if (others.length) lines.push("  class " + others.join(",") + " other");
    return lines.join("\\n");
  }
  function draw(box) {
    var view = box.querySelector(".pgg-tree-view"), turn = ++counter;
    box.dataset.turn = turn;
    function failed() { view.textContent = "The drawing can't be loaded. The table below lists the same families."; }
    withMermaid(function (mermaid) {
      mermaid.initialize({ startOnLoad: false, securityLevel: "loose", theme: theme(), maxTextSize: 200000, maxEdges: 2000 });
      mermaid.render("pgg-tree-" + turn, source(box.treeData, box.dataset.family, view.clientWidth < 600)).then(function (result) {
        if (box.dataset.turn !== String(turn)) return;  // another family was chosen in the meantime
        view.innerHTML = result.svg;
        if (result.bindFunctions) result.bindFunctions(view);
        var svg = view.querySelector("svg"), natural = svg && svg.viewBox.baseVal && svg.viewBox.baseVal.width;
        if (natural) {  // shrink to fit, but keep the words readable: beyond 60% the view scrolls
          svg.style.maxWidth = "none";
          svg.style.width = Math.round(Math.max(Math.min(natural, view.clientWidth), natural * 0.6)) + "px";
        }
        view.scrollLeft = 0;
      }).catch(failed);
    }, failed);
  }
  function setup(box) {
    if (box.treeData) return;
    box.treeData = JSON.parse(box.getAttribute("data-tree"));
    var data = box.treeData, count = {}, bar = document.createElement("div");
    bar.className = "pgg-tree-filter";
    data.games.forEach(function (game) { count[game.family] = (count[game.family] || 0) + 1; });
    function list(label, options) {
      var field = document.createElement("label"), select = document.createElement("select");
      field.append(label + " ", select);
      options.sort(function (a, b) { return a.order - b.order || a.name.localeCompare(b.name); });
      options.forEach(function (option) { select.add(new Option(option.name, option.value)); });
      bar.appendChild(field);
      return select;
    }
    var families = list("Family of", data.families.map(function (group) {
      return { value: group.id, name: group.name + " (" + count[group.id] + " games)", order: 0 };
    }).concat([{ value: "", name: "All families in one large drawing", order: 1 }]));
    var games = list("or the family with", [{ value: "", name: "choose a game", order: 0 }].concat(data.games.map(function (game) {
      return { value: game.id, name: game.game, order: 1 };
    })));
    box.dataset.family = Object.keys(count).reduce(function (a, b) { return count[b] > count[a] ? b : a; });
    families.value = box.dataset.family;
    families.addEventListener("change", function () { games.value = ""; box.dataset.family = families.value; draw(box); });
    games.addEventListener("change", function () {
      var game = data.games.find(function (one) { return one.id === games.value; });
      if (!game) return;
      families.value = box.dataset.family = game.family;
      draw(box);
    });
    var view = document.createElement("div");
    view.className = "pgg-tree-view";
    box.appendChild(bar);
    box.appendChild(view);
    draw(box);
  }
  function scan() { document.querySelectorAll(".pgg-family-tree[data-tree]").forEach(setup); }
  new MutationObserver(function () {
    document.querySelectorAll(".pgg-family-tree").forEach(function (box) { if (box.treeData) draw(box); });
  }).observe(document.body, { attributes: true, attributeFilter: ["data-md-color-scheme"] });
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(scan);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", scan);
  else scan();
})();
"""

FAMILY_TREE_CSS = """
/* The families of games (examples/families.md): the lists that choose a family, and the diagram. */
.pgg-tree-filter { display: flex; flex-wrap: wrap; gap: .5rem 1.2rem; margin: .4rem 0 1rem; font-size: .75rem; }
.pgg-tree-filter label { display: flex; flex-wrap: wrap; align-items: center; gap: .4rem; min-width: 0; max-width: 100%; }
.pgg-tree-filter select { max-width: 100%; padding: .35em .6em; border: 1px solid var(--md-default-fg-color--lighter); border-radius: .2rem; background: var(--md-default-bg-color); color: var(--md-default-fg-color); font: inherit; }
.pgg-tree-view { overflow: auto; max-height: 80vh; }
.pgg-tree-view svg { height: auto; }
"""

TREE_BLOCK = re.compile(r"(<!-- lineage-tree -->\n)(.*?)(<!-- /lineage-tree -->)", re.S)


def family_tree_data(staged):
    """The families of games as JSON for FAMILY_TREE_JS, with links relative to the staged page."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("lineage", ROOT / "scripts" / "lineage.py")
    lineage = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lineage)
    rows = lineage.load()
    here = page_url(staged).rstrip("/")
    games = []
    for row in rows:
        url = None
        if row["page"]:
            url = os.path.relpath(page_url(Path(row["page"])).rstrip("/"), here).replace(os.sep, "/") + "/"
        parents = [[p.strip(), row["relation"]] for p in row["parents"].split(";") if p.strip()]
        games.append({"id": row["id"], "game": row["game"], "year": row["year"], "family": row["family"],
                      "url": url, "parents": parents})
    games.sort(key=lambda g: (g["year"], g["game"]))
    families = [{"id": family, "name": name} for family, name in lineage.family_names(rows).items()]
    return json.dumps({"families": families, "games": games}, ensure_ascii=False, separators=(",", ":"))


def family_tree(text, staged):
    """Put the drawing with links and lists in place of the plain diagram, which readers of the Markdown see."""
    import html
    data = html.escape(family_tree_data(staged), quote=True)
    return TREE_BLOCK.sub(lambda m: m.group(1) + f'\n<div class="pgg-family-tree" data-tree="{data}"></div>\n\n' + m.group(3), text)


def stage():
    if STAGE.exists():
        shutil.rmtree(STAGE)
    pages = site_pages()
    rule_pages = {}
    retired_pages = {}
    texts = {}
    for source, staged in pages.items():
        text = (ROOT / source).read_text(encoding="utf-8")
        if source == Path("README.md"):
            text = home_page(text)
        text = rewrite_links(text, source, staged, pages)
        if source.parts[0] in ("general", "specific", "examples"):
            # A stable anchor for every embed, so the full demo's "Back" link returns to it.
            counter = iter(range(1, 1000))
            text = re.sub(r'<div class="demo"(?![^>]*\bid=)', lambda m: f'<div class="demo" id="demo-{next(counter)}"', text)
            for match in RULE_LINE.finditer(text):
                rule_pages[match.group(2)] = staged
            text = RULE_LINE.sub(lambda m: f'{m.group(1)}<span id="{m.group(2)}"></span>`{m.group(2)}`', text)
            text = score_chips(text)
        if staged == Path("examples/families.md"):
            text = family_tree(text, staged)
        texts[staged] = text
    for staged, text in texts.items():
        if staged.name == "RULES.md":
            text = RULES_ROW.sub(lambda m: f'| <span id="{m.group(1)}"></span>`{m.group(1)}` |', text)
            for match in RETIRED_ITEM.finditer(text):
                retired_pages[match.group(1)] = staged
            text = RETIRED_ITEM.sub(lambda m: f'- <span id="{m.group(1)}"></span>`{m.group(1)}`:', text)
        if staged.name == "RULES.md" or staged.parts[0] == "checklists":
            text = link_rule_ids(text, staged, rule_pages)
        front_matter = ""
        if staged.parts[0] == "checklists":
            front_matter += "search:\n  exclude: true\n"
        if staged == Path("index.md"):
            # The home page has no sidebar navigation of its own, so give its cards the width.
            front_matter += "hide:\n  - navigation\n"
        icon = nav_icon(staged)
        if icon:
            front_matter += f"icon: {icon}\n"
        if front_matter:
            text = f"---\n{front_matter}---\n\n{text}"
        target = STAGE / staged
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    assets = STAGE / "assets"
    assets.mkdir(exist_ok=True)
    (assets / "scores.css").write_text(SCORES_CSS, encoding="utf-8")
    (assets / "favicon.svg").write_text(FAVICON_SVG, encoding="utf-8")
    (assets / "rule-links.js").write_text(RULE_LINKS_JS, encoding="utf-8")
    (assets / "demos.css").write_text(DEMOS_CSS + FAMILY_TREE_CSS, encoding="utf-8")
    (assets / "demos.js").write_text(DEMOS_JS, encoding="utf-8")
    (assets / "family-tree.js").write_text(FAMILY_TREE_JS, encoding="utf-8")
    for demo in demo_files():
        (STAGE / "demos").mkdir(parents=True, exist_ok=True)
        html = demo.read_text(encoding="utf-8")
        head = re.search(r"<head[^>]*>", html, re.I)
        if head:
            html = html[: head.end()] + "\n" + DEMO_BACK_JS + html[head.end():]
        (STAGE / "demos" / demo.name).write_text(html, encoding="utf-8")
    index = {rule_id: page_url(staged) for rule_id, staged in sorted({**retired_pages, **rule_pages}.items())}
    (assets / "rule-index.json").write_text(json.dumps(index, separators=(",", ":")) + "\n", encoding="utf-8")
    write_abbreviations()
    return pages


def write_abbreviations():
    """Turn the GLOSSARY.md table into abbreviation definitions, which Zensical appends to every page."""
    text = "\n".join(path.read_text(encoding="utf-8") for path in STAGE.rglob("*.md"))
    definitions = []
    for line in (ROOT / "GLOSSARY.md").read_text(encoding="utf-8").split("\n"):
        cells = [cell.strip() for cell in line.split("|")[1:-1]]
        if len(cells) == 3 and re.fullmatch(r"[A-Z][A-Z0-9]+", cells[0]):
            definitions.append(f"*[{cells[0]}]: {cells[1]}")
            # "ADRs" doesn't match "ADR", so define the plurals that the pages use.
            if re.search(rf"\b{cells[0]}s\b", text):
                definitions.append(f"*[{cells[0]}s]: {cells[1]}")
    INCLUDES.mkdir(parents=True, exist_ok=True)
    (INCLUDES / "abbreviations.md").write_text("\n".join(definitions) + "\n", encoding="utf-8")


def nav_icon(staged):
    """The sidebar icon of a general topic or a platform's main page; other pages get none."""
    parts = staged.parts
    if staged.as_posix() == "examples/families.md":
        return NAV_ICONS.get("examples/families.md")
    if len(parts) == 2 and parts[0] == "general" and staged.name != "README.md":
        return NAV_ICONS.get(staged.as_posix(), DEFAULT_TOPIC_ICON)
    if len(parts) == 3 and parts[0] == "specific" and staged.name == "README.md":
        return NAV_ICONS.get(parts[1], DEFAULT_CONTENT_ICON)
    if len(parts) == 3 and parts[0] == "examples" and staged.name == "README.md":
        return NAV_ICONS.get(parts[1], DEFAULT_EXAMPLE_ICON)
    return None


def page_url(staged):
    """The site URL of a staged page, relative to the site root."""
    if staged.name in ("index.md", "README.md"):
        folder = staged.parent.as_posix()
        return "" if folder == "." else folder + "/"
    return staged.with_suffix("").as_posix() + "/"


def title(path):
    for line in (STAGE / path).read_text(encoding="utf-8").split("\n"):
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def ordered_links(index):
    """Relative .md links in the order an index page lists them."""
    text = (STAGE / index).read_text(encoding="utf-8")
    found = []
    for target in re.findall(r"\]\(([^)#\s]+\.md)", text):
        path = (index.parent / target)
        normalised = Path(*[p for p in path.parts if p != "."])
        parts = []
        for part in normalised.parts:
            if part == ".." and parts:
                parts.pop()
            else:
                parts.append(part)
        candidate = Path(*parts)
        if (STAGE / candidate).exists() and candidate not in found:
            found.append(candidate)
    return found


def section(index, extra=()):
    """An index page followed by the pages it links to inside its folder, then any others."""
    folder = index.parent
    pages = [index]
    for path in list(ordered_links(index)) + sorted(extra):
        if path.parent == folder and path not in pages:
            pages.append(path)
    for path in sorted((STAGE / folder).glob("*.md")):
        relative = path.relative_to(STAGE)
        if relative not in pages:
            pages.append(relative)
    return pages


def toml_string(value):
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def nav_entry(label, pages):
    items = ", ".join(toml_string(p.as_posix()) for p in pages)
    return f"{{ {toml_string(label)} = [{items}] }}"


def navigation():
    entries = [f'{{ "Home" = "index.md" }}']
    entries.append(nav_entry("General", section(Path("general/README.md"))))
    # Content types: one sub-group per layer of the Hendrikx pyramid, the "###" headings of specific/README.md.
    index = Path("specific/README.md")
    layers = []
    for group, members in heading_groups((STAGE / index).read_text(encoding="utf-8")):
        folders = [Path(os.path.normpath(Path("specific") / LIST_LINK.match(line).group(2))) for line in members]
        folders = [nav_entry(title(folder), section(folder)) for folder in folders if (STAGE / folder).exists()]
        layers.append(f'{{ {toml_string(group)} = [{", ".join(folders)}] }}' if group else ", ".join(folders))
    entries.append(f'{{ "Content types" = [{", ".join([toml_string(index.as_posix())] + layers)}] }}')
    # Examples: one sub-group per genre heading of examples/README.md.
    index = Path("examples/README.md")
    groups = []
    for group, members in example_groups((STAGE / index).read_text(encoding="utf-8")):
        games = [Path(os.path.normpath(Path("examples") / LIST_LINK.match(line).group(2))) for line in members]
        games = [nav_entry(title(game), section(game)) for game in games if (STAGE / game).exists()]
        groups.append(f'{{ {toml_string(group)} = [{", ".join(games)}] }}' if group else ", ".join(games))
    families = [toml_string("examples/families.md")] if (STAGE / "examples" / "families.md").exists() else []
    entries.append(f'{{ "Examples" = [{", ".join([toml_string(index.as_posix())] + families + groups)}] }}')
    entries.append(f'{{ "Demos" = "demos/README.md" }}')
    checklists = sorted(p.relative_to(STAGE) for p in (STAGE / "checklists").glob("*.md"))
    checklists.sort(key=lambda p: (p.stem != "general", p.stem))
    if checklists:
        entries.append(nav_entry("Checklists", checklists))
    entries.append(nav_entry("Reference", [Path("RULES.md"), Path("SOURCES.md"), Path("GLOSSARY.md"), Path("RANKING.md")]))
    skills = sorted(p.relative_to(STAGE) for p in (STAGE / "skills").glob("*/README.md"))
    evals = [Path("evals/README.md")] if (STAGE / "evals" / "README.md").exists() else []
    if skills:
        entries.append(nav_entry("AI skills", skills + evals))
    entries.append(nav_entry("Decisions", section(Path("docs/decisions/README.md"))))
    entries.append(f'{{ "Contributing" = "CONTRIBUTING.md" }}')
    return "nav = [\n  " + ",\n  ".join(entries) + ",\n]\n"


def write_config():
    base = (ROOT / "zensical.toml").read_text(encoding="utf-8")
    generated = (
        'docs_dir = "site-src"\nsite_dir = "site"\nextra_css = ["assets/scores.css", "assets/demos.css"]\n'
        'extra_javascript = ["assets/rule-links.js", "assets/demos.js", "assets/family-tree.js"]\n' + navigation()
    )
    config = base.replace("[project]\n", "[project]\n" + generated, 1)
    snippets = f"pymdownx.snippets.base_path = [{toml_string(INCLUDES.as_posix())}]\n"
    config = config.replace("[project.markdown_extensions]\n", "[project.markdown_extensions]\n" + snippets, 1)
    path = BUILD / "zensical.toml"
    path.write_text(config, encoding="utf-8")
    return path


def fix_source_links(pages):
    """Point "view source" at the repository file for pages the build renames."""
    for source, staged in pages.items():
        html = BUILD / "site" / page_url(staged) / "index.html"
        if source == staged or not html.exists():
            continue
        text = html.read_text(encoding="utf-8")
        html.write_text(text.replace(f'{REPO_URL}/raw/main/{staged.as_posix()}"', f'{REPO_URL}/raw/main/{source.as_posix()}"'), encoding="utf-8")


def main():
    pages = stage()
    config = write_config()
    command = ["zensical", "serve" if "--serve" in sys.argv else "build", "--config-file", str(config)]
    if "--serve" in sys.argv:
        return subprocess.call(command)
    result = subprocess.call(command + ["--clean", "--strict"])
    if result == 0:
        fix_source_links(pages)
    return result


if __name__ == "__main__":
    sys.exit(main())
