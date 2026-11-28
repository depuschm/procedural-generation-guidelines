# Links to re-check

Links that couldn't be checked the usual way when they were added. The usual way is fetching the page with Firecrawl and confirming that it supports what it's cited for.

On 2026-11-28 the Firecrawl credits ran out during the first content pass; the daily allowance renews on 2026-11-29 at about 16:23 UTC. Some sites also block every automated request. Links were then checked another way, or not at all, as listed below.

**To work through this list:** fetch each link with Firecrawl and read it. Confirm it still supports every place it's cited ([SOURCES.md](../SOURCES.md) lists where), then set its `verified` date in [sources.csv](../sources.csv) and delete its row here. If it doesn't hold, fix or replace the entry, following the [`reverify-sources`](../.claude/skills/reverify-sources/SKILL.md) skill. Remove a host from the exclusions in [lychee.toml](../lychee.toml) only once automated checks of it work again.

## Blocked for automated requests

These sites answer scripted requests with a bot check, so CI's link checks skip them (`exclude` in [lychee.toml](../lychee.toml)).

| URL | What happens | Checked so far | Cited for |
| --- | --- | --- | --- |
| https://accidentalnoise.sourceforge.net/minecraftworlds.html | Cloudflare 403 ("Just a moment…") for curl and headless Chromium, since 2026-11-28 | Read in full with Firecrawl on 2026-11-28, including all code listings | The terrain demo, density functions, terrain, caves, the Minecraft and Terraria comparisons |
| https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator | Firecrawl: "site not supported". curl and headless Chromium: 403 ("Checking your browser…") | Fetched with WebFetch on 2026-11-28: title "So you want to build a generator…", Kate Compton, 2016, the oatmeal passage in "Aesthetics: the toughest challenge", and the section names | The oatmeal problem (taxonomy, the demos' galleries), Compton's categories of generators |
| https://web.archive.org/ (any page) | Connection reset from the cloud environment, 2026-11-28 | — | The fallback for blocked or vanished pages |

## Checked without Firecrawl

| URL | How it was checked | Cited for |
| --- | --- | --- |
| https://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/ | curl on 2026-11-28; text read: odd-aligned rooms, maze flood fill, connectors, spanning tree from a random room, extra connectors, dead-end removal, the "artificially aligned look" | The Rooms and Mazes demo, dungeons |

## Only partly checked

| URL | What was checked, and what wasn't | Cited for |
| --- | --- | --- |
| https://www.youtube.com/watch?v=1-HIA6-LBJc | Firecrawl on 2026-11-28: title "Binding of Isaac: Room Generation Explained!", channel "Himsl Games". The video's content wasn't checked | The developer's own description of Isaac's floor generation (room-floors demo footer, The Binding of Isaac) |

## Left out because they couldn't be fetched

Sources that the first content pass wanted but couldn't read, so they aren't cited yet. Fetch them with Firecrawl. If one holds up, add it to the page named here with a score, and delete its row.

| URL | What happened | Meant for |
| --- | --- | --- |
| https://www.reddit.com/r/proceduralgeneration/ | Reported as unsupported by Firecrawl, but that may not have been tested directly. WebFetch blocked, and the JSON endpoint answered 403 | The reading list, under communities |
| jorisdormans.nl/pdf/dormans2010_AdventuresInLevelDesign.pdf (as reported; check the exact address) | 403, also for its Internet Archive copy. The ACM page of the same paper is cited, but only its abstract was read | Dungeons: the full text of Dormans' missions-and-spaces paper |
| Amit Patel's polygon map generation page on www-cs-students.stanford.edu | Answered 502 and 503. His Red Blob Games Voronoi maps tutorial is cited instead | Reading list, Realm of the Mad God |
| Danesh, the expressive-range tool | Its site answered 503, and its README doesn't describe the claims needed | Taxonomy: a tool for "How to check" |
| Sebastian Lague's procedural terrain video playlist | Its content couldn't be checked | Reading list, terrain |

## Not yet verified (from the first content pass)

Links the research agents couldn't fetch after the Firecrawl credits ran out. They're added here as the agents report.

| URL | Why it couldn't be fetched | Claim it supports | Page |
| --- | --- | --- | --- |
