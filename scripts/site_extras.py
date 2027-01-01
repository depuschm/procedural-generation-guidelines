"""What this website adds to the shared build_site.py (https://github.com/depuschm/guidelines-tooling): its icons,
the demos, the examples, the drawing of the families of games and the map of the learning paths.

The demos in demos/ are copied to the site as they are, and assets/demos.js turns every
<div class="demo" data-demo="..."> block into the live demo when the reader scrolls to it
(see demos/README.md and CONTRIBUTING.md).

build_site.py passes itself to the functions as `site`, so that they can use its functions."""

import html
import json
import os
import re
from pathlib import Path

import demos as demo_labels
import lineage
import paths as learning

ROOT = Path(__file__).resolve().parent.parent
SPECIFIC_LABEL = "Content types"
SPECIFIC_ICON = "lucide/shapes"
EXTRA_PAGES = ["demos/README.md"]
EXTRA_CSS = ["assets/demos.css"]
EXTRA_JAVASCRIPT = ["assets/demos.js", "assets/family-tree.js"]
# Sidebar icons from the Lucide set bundled with Zensical, for general topics (by file), content
# types and examples (by folder). Pages without an entry get the default icon of their kind.
NAV_ICONS = {
    "general/learning-paths.md": "lucide/route",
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
    "physarum": "lucide/chart-network",
    "particle-life": "lucide/magnet",
    "lenia": "lucide/bubbles",
    "deepmimic": "lucide/rotate-ccw",
    "worms": "lucide/eraser",
    "ecosystem": "lucide/shrimp",
    "structure-synth": "lucide/git-branch",
    "pixel-city": "lucide/building-complex",
    "soundodger": "lucide/metronome",
    "impossible-creatures": "lucide/squares-unite",
    "critter-crosser": "lucide/blend",
    "stalker": "lucide/user-round-search",
    "subnautica": "lucide/waves-ladder",
    "avorion": "lucide/unplug",
    "untitled-goose-game": "lucide/keyboard-music",
    "found-numbers": "lucide/scan-barcode",
    "offworld-trading-company": "lucide/chart-candlestick",
    "the-dungeoning": "lucide/lock-keyhole",
    "endless-web": "lucide/bed",
    "just-cause": "lucide/palmtree",
    "mario-gan": "lucide/sliders-horizontal",
    "cyberpunk-2077": "lucide/speech",
    "species-alre": "lucide/worm",
    "mapgen4": "lucide/brush",
    "dungeons-of-dredmor": "lucide/cheese",
    "tiny-wings": "lucide/rainbow",
    "genetic-images": "lucide/variable",
    "evolutionary-dungeon-designer": "lucide/layout-panel-left",
    "sentient-sketchbook": "lucide/pencil-ruler",
    "sonancia": "lucide/chart-spline",
    "angry-birds-levels": "lucide/weight",
    "subversion": "lucide/elevator",
    "love": "lucide/heart",
    "monaco-2": "lucide/briefcase",
    "keiki": "lucide/table",
    "outerra": "lucide/ruler",
    "universe-sandbox": "lucide/thermometer-sun",
    "return-of-the-obra-dinn": "lucide/eye",
    "ssx": "lucide/cable-car",
    "lone-echo": "lucide/hand",
    "flappy-bird": "lucide/bird",
    "rainbow-six-siege": "lucide/brick-wall-shield",
    "numberlink": "lucide/link-2",
    "super-hexagon": "lucide/torus",
    "euphoria": "lucide/hand-grab",
    "crosswords": "lucide/spell-check",
    "tanagra": "lucide/handshake",
    "roborosewater": "lucide/binary",
    "galactic-arms-race": "lucide/fan",
    "city-sample": "lucide/construction",
    "a-valley-without-wind": "lucide/align-vertical-distribute-center",
    "roboblitz": "lucide/shrink",
    "marvels-spider-man": "lucide/hotel",
    "star-citizen": "lucide/sunrise",
    "eve-online": "lucide/webhook",
    "set-card-game": "lucide/gallery-vertical-end",
    "slitherlink": "lucide/circle-dashed",
    "entombed": "lucide/rows-3",
    "minesweeper": "lucide/shield-alert",
    "nonograms": "lucide/table-2",
    "crisp-game-lib": "lucide/circle-dot",
    "ricochet-robots": "lucide/magnet",
    "boggle": "lucide/case-sensitive",
    "rush-hour": "lucide/square-parking",
    "roche-fusion": "lucide/hand-coins",
    "crossfire": "lucide/key",
    "vib-ribbon": "lucide/disc",
    "electric-sheep": "lucide/vote",
    "dominion": "lucide/store",
    "palapeli": "lucide/component",
    "strange-adventures": "lucide/coffee",
    "mahjong-solitaire": "lucide/layers-2",
    "keyforge": "lucide/wallet-cards",
    "endless-space-2": "lucide/share-2",
    "spilled-mushrooms": "lucide/turtle",
    "sea-of-thieves": "lucide/cloud",
    "overwatch-sound": "lucide/ear-off",
    "the-powder-toy": "lucide/circuit-board",
    "alttpr": "lucide/list-restart",
    "x-plane": "lucide/tickets-plane",
    "minihack": "lucide/school",
    "transport-fever": "lucide/tram-front",
    "deep-rock-galactic-survivor": "lucide/bug-off",
    "crossy-road": "lucide/egg",
    "the-crush-house": "lucide/clapperboard",
    "toejam-and-earl": "lucide/gift",
    "zarch": "lucide/wind",
    "captive": "lucide/hash",
    "phoenix-point": "lucide/fish-symbol",
    "frontier-elite-2": "lucide/galaxy",
    "covert-action": "lucide/search-check",
    "seven-cities-of-gold": "lucide/hard-drive",
    "lords-of-midnight": "lucide/chess-knight",
    "reigns": "lucide/chess-king",
    "kenken": "lucide/table-cells-merge",
    "starflight": "lucide/save",
    "populous": "lucide/arrow-up-down",
    "rescue-on-fractalus": "lucide/plane-takeoff",
    "pitfall": "lucide/joystick",
    "the-sentinel": "lucide/tower-control",
    "anno": "lucide/warehouse",
    "daggerfall": "lucide/milestone",
    "starfield": "lucide/caravan",
    "islands-of-insight": "lucide/grid-2x2-check",
    "80-days": "lucide/luggage",
    "altos-odyssey": "lucide/trending-down",
    "fallen-london": "lucide/drama",
    "race-the-sun": "lucide/sunset",
    "road-96": "lucide/signpost-big",
    "desert-golfing": "lucide/flag-triangle-right",
    "rhythm-doggo": "lucide/music-2",
    "tears-of-the-kingdom": "lucide/cable",
    "children-of-morta": "lucide/house-heart",
    "oath": "lucide/archive",
    "riders-republic": "lucide/bike",
    "dicey-dungeons": "lucide/dice-3",
    "mewgenics": "lucide/cat",
    "dirt-4": "lucide/gauge",
    "beat-hazard": "lucide/disc-3",
    "luck-be-a-landlord": "lucide/cherry",
    "alien-isolation": "lucide/octagon-alert",
    "darkest-dungeon-ii": "lucide/road",
    "cloud-gardens": "lucide/clover",
    "kerbal-space-program": "lucide/space",
    "minecraft-dungeons": "lucide/package-open",
    "moon-hunters": "lucide/stars",
    "downwell": "lucide/arrow-big-down",
    "eldritch": "lucide/door-closed-locked",
    "galak-z": "lucide/line-squiggle",
    "planet-coaster": "lucide/ferris-wheel",
    "abzu": "lucide/fish",
    "old-world": "lucide/tags",
    "remnant-ii": "lucide/train-track",
    "blue-prince": "lucide/house-plus",
    "knotwords": "lucide/whole-word",
    "luna-abyss": "lucide/moon",
    "the-big-forest": "lucide/panda",
    "loop-hero": "lucide/repeat",
    "guild-of-dungeoneering": "lucide/route-off",
    "everspace": "lucide/satellite-dish",
    "spyder": "lucide/bug",
    "star-of-providence": "lucide/moon-star",
    "carrion": "lucide/lasso",
    "astroneer": "lucide/earth-lock",
    "crab-champions": "lucide/shell",
    "7-days-to-die": "lucide/grid-2x2-plus",
    "procgen-arcana": "lucide/wand",
    "project-zomboid": "lucide/map-pin-house",
    "streets-of-rogue": "lucide/traffic-cone",
    "songs-of-conquest": "lucide/church",
    "wordle": "lucide/rectangle-ellipsis",
    "slay-the-spire-2": "lucide/unlink",
    "unexplored-2": "lucide/backpack",
    "pacific-drive": "lucide/car-front",
    "valheim": "lucide/anvil",
    "warframe": "lucide/panels-top-left",
    "core-keeper": "lucide/flashlight",
    "against-the-storm": "lucide/cloud-lightning",
    "mother-machine": "lucide/pen-tool",
    "curious-expedition": "lucide/signpost",
    "humankind": "lucide/map-plus",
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
    "sparklite": "lucide/recycle",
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
DEMOS_CSS = """/* Embedded demos (demos/README.md). Until a demo loads, its link shows as a dashed box. */
.md-typeset .demo { margin: 1.5em 0; }
.md-typeset .demo iframe { display: block; width: 100%; height: 560px; border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: .4rem; background: var(--md-default-bg-color); }
.md-typeset .demo.demo-live > p { display: none; }
.md-typeset .demo:not(.demo-live) > p { padding: .8em 1em; border: 1px dashed var(--md-default-fg-color--lighter); border-radius: .4rem; }
/* What a demo is: under every embed and in the overview (scripts/demos.py has the kinds). */
.md-typeset .demo { margin-bottom: .4em; }
.md-typeset .demo-kind { margin: 0 0 1.5em; text-align: right; line-height: 1; }
.md-typeset .kind-chip { display: inline-block; padding: .25em .8em; border-radius: 1em; font-size: .68rem; line-height: 1.4; white-space: nowrap; color: #fff; }
.md-typeset table:has(.kind-chip) td:nth-child(3) { min-width: 11rem; }
.md-typeset table:has(.kind-chip) th:first-child { min-width: 0; }
.md-typeset table:has(.kind-chip) :is(th, td) { padding-inline: .6rem; }
.md-typeset table:has(.kind-chip) td:nth-child(2) { min-width: 7rem; }
.md-typeset #archive + p + * th:first-child { min-width: 0; }
.md-typeset #archive + p + * :is(th, td) { padding-inline: .6rem; }
.md-typeset #archive + p + * td:nth-child(5) { min-width: 11rem; }
.md-typeset .kind-game { background: #2f6f3e; }
.md-typeset .kind-outline { color: inherit; outline: 1.5px dashed #2f6f3e; outline-offset: -1.5px; }
.md-typeset .kind-method { background: #2b5c9e; }
.md-typeset .kind-own { background: #8a5200; }
.md-typeset .kind-filter { display: flex; flex-wrap: wrap; gap: .5em; margin: 1em 0; }
.md-typeset .kind-filter button { padding: .3em 1em; border: 1px solid var(--md-default-fg-color--lighter); border-radius: 1em; font: inherit; font-size: .7rem; cursor: pointer; }
.md-typeset .kind-filter button[aria-pressed="true"] { background: var(--md-primary-fg-color); color: var(--md-primary-bg-color); border-color: transparent; }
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
  // The overview of all demos: buttons that show only the best demos, or the rows with one label.
  function addFilter() {
    var legend = document.querySelector(".md-content ul .kind-chip");
    if (!legend || document.querySelector(".kind-filter")) return;
    legend = legend.closest("ul");
    var rows = Array.prototype.map.call(document.querySelectorAll(".md-content table .kind-chip"), function (chip) {
      return { row: chip.closest("tr"), label: chip.textContent, score: Number(chip.closest("tr").cells[0].textContent) };
    });
    if (!rows.length) return;
    var bar = document.createElement("div");
    bar.className = "kind-filter";
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", "Show only some of the demos");
    ["All demos", "Best demos (9 and 10)"].concat(Array.prototype.map.call(legend.querySelectorAll(".kind-chip"), function (chip) { return chip.textContent; }))
      .forEach(function (label, index) {
        var button = document.createElement("button");
        button.type = "button";
        button.textContent = label;
        button.setAttribute("aria-pressed", String(!index));
        button.addEventListener("click", function () {
          bar.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", String(b === button)); });
          rows.forEach(function (r) { r.row.hidden = index === 1 ? r.score < 9 : index > 1 && r.label !== label; });
          // A topic without such a demo disappears with its heading and its line above the table.
          document.querySelectorAll(".md-content table").forEach(function (table) {
            if (!table.querySelector(".kind-chip")) return;
            var none = !table.querySelector("tbody tr:not([hidden])"), part = table;
            while (part.parentElement && !part.parentElement.matches(".md-typeset")) part = part.parentElement;
            for (; part; part = part.tagName === "H3" ? null : part.previousElementSibling) part.style.display = none ? "none" : "";
          });
        });
        bar.appendChild(button);
      });
    legend.parentNode.insertBefore(bar, legend.nextSibling);
  }
  function scan() {
    markDemoLinks();
    addFilter();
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
LEARNING_CSS = """
/* The learning paths (general/learning-paths.md) as lines with stations. */
.pgg-lines { margin: 1rem 0 .6rem; }
.pgg-line { --line: #3a78c2; margin: 0 0 1.1rem; }
.pgg-line-name { margin: 0 0 .3rem; font-size: .85rem; font-weight: 700; }
.md-typeset .pgg-line-name a { display: inline-block; padding: .1em .8em; border-radius: 1em; background: var(--line); color: #fff; text-decoration: none; }
.md-typeset .pgg-line-name a:hover, .md-typeset .pgg-line-name a:focus { color: #fff; text-decoration: underline; }
.md-typeset .pgg-line ol { display: flex; flex-wrap: wrap; gap: .7rem 0; margin: 0; padding: 0; list-style: none; }
.md-typeset .pgg-lines .pgg-line li { position: relative; flex: 0 0 5.7rem; margin: 0; padding: 0 .2rem; text-align: center; font-size: .66rem; line-height: 1.3; }
.pgg-line li::before { content: ""; position: absolute; top: .68rem; left: 0; right: 0; height: .22rem; background: var(--line); }
.pgg-line li:first-child::before { left: 50%; }
.pgg-line li:last-child::before { right: 50%; }
.md-typeset .pgg-line li a { position: relative; display: block; color: var(--md-default-fg-color); text-decoration: none; }
.md-typeset .pgg-line li a:hover, .md-typeset .pgg-line li a:focus { color: var(--md-accent-fg-color); text-decoration: underline; }
.pgg-stop { display: flex; align-items: center; justify-content: center; box-sizing: border-box; width: 1.5rem; height: 1.5rem; margin: 0 auto .25rem; border: .2rem solid var(--line); border-radius: 50%; background: var(--md-default-bg-color); color: var(--md-default-fg-color); font-size: .62rem; font-weight: 700; }
.pgg-easy { background: var(--line); color: #fff; }
.pgg-hard { border-style: double; }
.pgg-lines-key { display: flex; flex-wrap: wrap; gap: .3rem 1.1rem; font-size: .7rem; }
.pgg-lines-key span { display: inline-flex; align-items: center; gap: .35rem; }
.pgg-lines-key .pgg-stop { --line: #6b7280; width: 1rem; height: 1rem; margin: 0; border-width: .15rem; }
"""
LINE_COLOURS = {"short": "#b4481e", "worlds": "#2f7d4f", "levels": "#3a68b0", "stories": "#8a4fa3", "living": "#a3652a", "sound": "#1f7f86"}
GLANCE_BLOCK = re.compile(r"(<!-- glance -->\n)(.*?)(<!-- /glance -->)", re.S)
TREE_BLOCK = re.compile(r"(<!-- lineage-tree -->\n)(.*?)(<!-- /lineage-tree -->)", re.S)


def demo_files():
    """The demos, which the site serves as they are."""
    return sorted((ROOT / "demos").glob("*.html"))


def is_site_file(path):
    """Whether links to this repository file stay on the site, because write_assets copies the file there."""
    return path.parts[:1] == ("demos",) and path.suffix == ".html"


def subheadings_by_score(text, longest=1000):
    """Give each score a subheading and a table of its own in the long tables of SOURCES.md.

    The search index holds at most 131,072 positions for one section, and the list of further reading outgrew that.
    """
    def by_score(match):
        head, rows = match.group(1), match.group(2).splitlines()
        if len(rows) <= longest:
            return match.group(0)
        scores = {}
        for row in rows:
            scores.setdefault(row.split("|")[1].strip(), []).append(row)
        return "\n\n".join(f"### Score {score}\n\n{len(group)} sources.\n\n{head}" + "\n".join(group)
                           for score, group in scores.items()) + "\n"

    return re.sub(r"^(\| Score \|.*\n\| --- .*\n)((?:\| .*\n?)+)", by_score, text, flags=re.M)


def write_assets(site):
    """Add the files that the site needs besides the pages."""
    assets = site.STAGE / "assets"
    sources = site.STAGE / "SOURCES.md"
    sources.write_text(subheadings_by_score(sources.read_text(encoding="utf-8")), encoding="utf-8")
    overview = site.STAGE / "demos" / "README.md"
    overview.write_text(label_overview(overview.read_text(encoding="utf-8")), encoding="utf-8")
    (assets / "demos.css").write_text(DEMOS_CSS + FAMILY_TREE_CSS + LEARNING_CSS, encoding="utf-8")
    (assets / "demos.js").write_text(DEMOS_JS, encoding="utf-8")
    (assets / "family-tree.js").write_text(FAMILY_TREE_JS, encoding="utf-8")
    for demo in demo_files():
        (site.STAGE / "demos").mkdir(parents=True, exist_ok=True)
        page = demo.read_text(encoding="utf-8")
        head = re.search(r"<head[^>]*>", page, re.I)
        if head:
            page = page[: head.end()] + "\n" + DEMO_BACK_JS + page[head.end():]
        (site.STAGE / "demos" / demo.name).write_text(page, encoding="utf-8")


def heading_groups(site, part):
    """[(group, list lines)]: one per "###" heading of an index, or a single unnamed group when it has none."""
    groups = [("", [])]
    for line in part.split("\n"):
        if line.startswith("### "):
            groups.append((line[4:].strip(), []))
        elif site.LIST_LINK.match(line):
            groups[-1][1].append(line)
    return [group for group in groups if group[1]]


def example_groups(site, text):
    """[(group, list lines)] under "## Examples" in examples/README.md: one per "###" genre heading."""
    return heading_groups(site, text.split("\n## Examples\n", 1)[1].split("\n## ", 1)[0])


def family_tree_data(site, staged):
    """The families of games as JSON for FAMILY_TREE_JS, with links relative to the staged page."""
    rows = lineage.load()
    here = site.page_url(staged).rstrip("/")
    games = []
    for row in rows:
        url = None
        if row["page"]:
            url = os.path.relpath(site.page_url(Path(row["page"])).rstrip("/"), here).replace(os.sep, "/") + "/"
        parents = [[p.strip(), row["relation"]] for p in row["parents"].split(";") if p.strip()]
        games.append({"id": row["id"], "game": row["game"], "year": row["year"], "family": row["family"],
                      "url": url, "parents": parents})
    games.sort(key=lambda g: (g["year"], g["game"]))
    families = [{"id": family, "name": name} for family, name in lineage.family_names(rows).items()]
    return json.dumps({"families": families, "games": games}, ensure_ascii=False, separators=(",", ":"))


def family_tree(site, text, staged):
    """Put the drawing with links and lists in place of the plain diagram, which readers of the Markdown see."""
    data = html.escape(family_tree_data(site, staged), quote=True)
    return TREE_BLOCK.sub(lambda m: m.group(1) + f'\n<div class="pgg-family-tree" data-tree="{data}"></div>\n\n' + m.group(3), text)


def learning_map(site, text, staged):
    """Draw the learning paths as lines with stations in place of the table, which readers of the Markdown see."""
    known, titles = learning.ideas(), learning.demos()
    # As in the Markdown, relative to the file: the site builder turns this into the address on the site.
    demos = os.path.relpath("demos", staged.parent).replace(os.sep, "/")
    looks = {"1": "pgg-easy", "2": "pgg-longer", "3": "pgg-hard"}
    lines = []
    for path in learning.paths():
        stops = []
        for number, name in enumerate(path["ideas"], start=1):
            idea = known[name]
            hint = html.escape(f'{idea["says"]} Play: {titles[idea["demo"]]["title"]} ({learning.LEVELS[idea["level"]]})', quote=True)
            stops.append(f'<li><a href="{demos}/{idea["demo"]}.html{html.escape(learning.at_step(idea))}" title="{hint}">'
                         f'<span class="pgg-stop {looks[idea["level"]]}">{number}</span>{html.escape(idea["idea"])}</a></li>')
        lines.append(f'<div class="pgg-line" style="--line: {LINE_COLOURS[path["id"]]}"><p class="pgg-line-name"><a href="#{learning.slug(path["title"])}">'
                     f'{html.escape(path["title"])}</a></p><ol>{"".join(stops)}</ol></div>')
    key = "".join(f'<span><span class="pgg-stop {looks[level]}"></span>{label}</span>' for level, label in learning.LEVELS.items())
    block = f'<div class="pgg-lines">\n{"".join(lines)}\n<p class="pgg-lines-key">{key}</p>\n</div>\n\nTap a stop to play its demo.\n\n'
    return GLANCE_BLOCK.sub(lambda m: m.group(1) + "\n" + block + m.group(3), text)


def kind_chip(kind, label):
    return f'<span class="kind-chip kind-{kind}">{label}</span>'


def label_embeds(text):
    """Say under every embedded demo what it is."""
    kinds = {name: row["kind"] for name, row in demo_labels.rows().items()}

    def label(match):
        kind = kinds.get(match.group(2))
        return match.group(1) + (f'\n\n<p class="demo-kind">{kind_chip(kind, demo_labels.KINDS[kind][0])}</p>' if kind else "")

    return re.sub(r'(<div class="demo" [^>]*data-demo="([\w-]+)"[^>]*>\n.*?\n</div>)', label, text, flags=re.S)


def label_overview(text):
    """Colour the labels in the overview of all demos."""
    for kind, (label, *_) in demo_labels.KINDS.items():
        text = text.replace(f"| {label} |", f"| {kind_chip(kind, label)} |").replace(f"- **{label}** (", f"- {kind_chip(kind, label)} (")
    return text


def page_text(site, text, staged):
    """The text of a guideline page for the site."""
    text = label_embeds(text)
    # A stable anchor for every embed, so the full demo's "Back" link returns to it.
    counter = iter(range(1, 1000))
    text = re.sub(r'<div class="demo"(?![^>]*\bid=)', lambda m: f'<div class="demo" id="demo-{next(counter)}"', text)
    if staged == Path(learning.PAGE):
        text = learning_map(site, text, staged)
    return family_tree(site, text, staged) if staged == Path("examples/families.md") else text


def cards(site):
    """The cards of the home page between General and Checklists: (title, link, body)."""
    examples = [line for _, members in example_groups(site, (ROOT / "examples" / "README.md").read_text(encoding="utf-8"))
                for line in members]
    topics = re.findall(r"^### (.+)$", (ROOT / "demos" / "README.md").read_text(encoding="utf-8").split("<!-- /overview -->")[0], re.M)
    return site.specific_cards() + [
        ("Examples", "examples/README.md", site.card_links(examples, "examples/")),
        ("Demos", "demos/README.md", site.SEPARATOR.join(f"[{topic}](demos/README.md#{site.heading_slug(topic)})" for topic in topics)),
    ]


def page_icon(staged):
    """The sidebar icon of a page outside general/ and specific/, or None."""
    if staged.as_posix() == "examples/families.md":
        return NAV_ICONS.get("examples/families.md")
    if len(staged.parts) == 3 and staged.parts[0] == "examples" and staged.name == "README.md":
        return NAV_ICONS.get(staged.parts[1], DEFAULT_EXAMPLE_ICON)
    return None


def grouped_navigation(site, folder, groups):
    """One sub-group per named group of an index's list, with one entry per page folder."""
    entries = []
    for group, members in groups:
        pages = [Path(os.path.normpath(Path(folder) / site.LIST_LINK.match(line).group(2))) for line in members]
        pages = [site.nav_entry(site.title(page), site.section(page)) for page in pages if (site.STAGE / page).exists()]
        entries.append(site.nav_group(group, pages) if group else ", ".join(pages))
    return entries


def navigation(site):
    """The sections of the navigation between General and Checklists: the content types by layer of the Hendrikx
    pyramid (the ### headings of specific/README.md), the examples by genre, and the demos."""
    def index(name):
        return (site.STAGE / name).read_text(encoding="utf-8")

    layers = grouped_navigation(site, "specific", heading_groups(site, index("specific/README.md")))
    genres = grouped_navigation(site, "examples", example_groups(site, index("examples/README.md")))
    families = [site.toml_string("examples/families.md")] if (site.STAGE / "examples" / "families.md").exists() else []
    return [
        site.nav_group(SPECIFIC_LABEL, [site.toml_string("specific/README.md"), *layers]),
        site.nav_group("Examples", [site.toml_string("examples/README.md"), *families, *genres]),
        '{ "Demos" = "demos/README.md" }',
    ]
