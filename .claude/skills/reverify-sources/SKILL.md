---
name: reverify-sources
description: Re-verify the oldest or failing sources in this Procedural Generation Guidelines repository. Checks that each page still exists and still says what the guidelines cite it for, then updates its verified date, or fixes the rules and replaces the source when it changed or was retired. Use when asked to re-check, refresh or audit sources, when CI reports broken, retired or stale sources, or for periodic maintenance.
argument-hint: "[number of sources, default 20 | URL]"
---

# Re-verify sources

Sources drift. Pages move, get retired, or change their advice (for example, a game update changes how its worlds are generated). Each source in `sources.csv` has a `verified` date, the last time someone confirmed the page still supports what the guidelines cite it for.

## 1. Pick the batch

- If the user named URLs, use those.
- Then the links in [docs/link-recheck.md](../../../docs/link-recheck.md): links that couldn't be checked the usual way when they were added, for example because a site blocks automated requests or the fetching tool was unavailable. Delete each row once its link is checked.
- Otherwise start with the parked pages: the URLs in the "Temporarily unavailable" part of `exclude` in `lychee.toml`. The link checks skip them, so only this re-check notices when they're back.
- Then run `python3 scripts/verify_sources.py` and take every BROKEN, RETIRED, SUSPECT, MOVED and UNREACHABLE source. MOVED means a permanent redirect (301 or 308): the link still works, but should point to the new address. UNREACHABLE means the site didn't answer properly: no DNS record, a timeout, a TLS error or a server error (HTTP 408 or 502–504). It doesn't fail the script, because outages are usually temporary, so this re-check is where they get followed up: try it again, and if it still fails, handle it as a broken page.
- Then fill the batch from `python3 scripts/verify_sources.py --stale --max-age 0`, oldest first. Default batch size: 20.

## 2. Check each source

1. Find where it's cited: its "Used in" files in `SOURCES.md`, or `grep -rn "<url>" general specific examples demos`.
2. Fetch the page. Confirm the final URL is the same page, not a home, 404 or "deprecated" page.
3. For each place it's cited, read the rule or entry and confirm the page **still says that**. Quote the supporting passage to yourself.

If the page is there:

- **Still supports everything**: set its `verified` column in `sources.csv` to today's date (YYYY-MM-DD).
- **Content changed**: reword the affected rules to match, or find a better source. Follow the `add-guideline` skill for new sources (verify, score). A rule keeps its ID when reworded.
- **It redirects permanently (MOVED)**: handle it as a moved page, in step 1 below.

If the page is broken, retired or missing, go through these steps in order, and stop at the first that applies:

1. **Look for a new address first.** Moving is the most common reason a page disappears, much more common than a page being retired, so don't park or remove a page until you have looked. Check:
   - redirects, and the site's home or news page for a move notice
   - whether other links to the same site broke too, which means the whole site moved, for example to a new domain or from GitHub to Codeberg
   - the project's repository README, or the archived repository's notice, for a new home
   - the site's own search or sitemap, and a web search for the page's title

   If you find the page at a new address, it **moved**. Update the link in the guideline files and `sources.csv`, keep its `#anchor`, and read the new page before relying on it. A new address can be less specific than the old page: rfc-editor.org, for example, redirects `/rfc/rfc9110` to an info page without the RFC's text, so link the full text, `/rfc/rfc9110.html`, instead. When a whole site moved, update all of its links in one go and check that each new address loads.
2. **Retired, with a successor or an equivalent**: the site marks the page as retired or names a successor, or another current official page covers the same points. Replace it, after reading the replacement.
3. **It may come back**: for example, only one language edition is gone, search engines still list the page, an older version of it still exists, or the site gives no retirement notice. Don't remove it. Keep it cited and park its exact URL in the "Temporarily unavailable" part of `exclude` in `lychee.toml`, with today's date and the reason.
4. **Nothing else applies**: ask the repository owner before removing the entry or the rule. A removed rule's ID is retired automatically and never reused.

For parked pages:

- **Back again**: check it as above, and remove it from the "Temporarily unavailable" list.
- **Still gone**: look for a new address again, as in step 1, since sites often move after a pause.
- **Parked for three months or more**: list it in your summary and ask the repository owner whether to keep waiting, cite another source or remove the entry.

Never update a `verified` date without reading the page.

## Working through the re-check list with Firecrawl

[docs/link-recheck.md](../../../docs/link-recheck.md) holds more than a thousand links, and Firecrawl's credits come as a daily allowance of about 80 web pages, which resets at about 16:23 UTC. A PDF costs one credit per page, so a few long papers can use up the day; the batches put web pages first. So the list is worked through a day at a time:

1. Make the day's batches: `python3 scripts/recheck.py batches <temporary folder> --count 3`. It writes up to three batch files of 30 links, in priority order, and leaves out Reddit and the rows that Firecrawl has already tried.
2. Give each batch to a subagent (a general-purpose one, not Fable) with [firecrawl-agent.md](firecrawl-agent.md) as its brief, the batch file and a result file in the same folder. Start them together; each stops when the credits run out.
3. Apply the results: `python3 scripts/recheck.py apply <date> <result files>`. Links that hold get the date and leave the list; the others get a note and are printed.
4. Fix what was printed, as in section 2: reword a `wrong` citation to what the page says, move an `ok-redirect` link to its new address, look for a new address for a `gone` page. Then list the fixed links in a result file of your own with the verdict `ok`, and apply it too. `partial` and `blocked` rows keep their note for a person to read another way.
5. Run the checks in section 3, then commit and push.

Reddit: Firecrawl's scrape refuses reddit.com. Read a post with the Alexandria provider `scrapecreators`, capability `reddit/post-comments`, and a subreddit with `reddit/subreddit-posts`.

## 3. Finish

```bash
python3 scripts/rank.py fix
python3 scripts/check_citations.py
python3 scripts/rank.py check
```

Summarise per source: verified unchanged, updated (what changed and in which rule IDs), replaced, parked or unparked, and any removal the owner needs to decide on.
