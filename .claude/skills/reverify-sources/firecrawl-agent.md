# Brief for a Firecrawl re-check agent

You re-check one batch of links from [docs/link-recheck.md](../../../docs/link-recheck.md) with Firecrawl and report
a verdict for each. The links were checked when they were added, but another way (curl, WebFetch or a headless
browser) or only partly. **Don't edit any file in the repository**: the maintainer applies your results with
`python3 scripts/recheck.py apply`.

Your prompt gives you two paths: the batch file, a CSV with the columns `section,score,url,details`, and the result
file to write.

`section` says why the link is on the list:
- "Checked without Firecrawl": the page was read another way; confirm it with Firecrawl.
- "Only partly checked": only part of the page was read (an abstract, a title, the first pages); read what `details`
  says is missing.
- "Not read at the cited address": the content was read somewhere else; confirm that the cited address has it.
- "Left out because they couldn't be fetched": a source someone wanted but couldn't fetch. Fetch it and say whether it
  supports what it was meant for (in `details`).

## For each URL

1. Scrape it with `firecrawl_scrape`: formats `["markdown"]`, `onlyMainContent: true`, and for a PDF
   `parsers: ["pdf"]`. A PDF costs one credit per page: set `pdfOptions.maxPages` to what the citing sentences need,
   and leave long PDFs for last. One scrape per URL. The one exception: when an ACM or DOI address gives only an abstract and
   a citing sentence needs the full text, you may also scrape its PDF form (`https://dl.acm.org/doi/pdf/<doi>`).
   Don't crawl, search or use Firecrawl's agent tool, and don't fall back to other fetchers. A YouTube address
   returns the video's transcript: use it.
2. Check that it loads the page that was meant: not a soft 404, a login wall, a cookie wall, a parked or gambling
   domain, or a redirect to a home page. Note the final URL if it differs. If the answer comes from Firecrawl's
   cache (`cacheState: hit`) and looks broken, scrape once more with `maxAge: 0`.
3. Find every place the repository cites it:
   `grep -rn --include=*.md -F "<url>" general specific examples docs README.md`, and `grep -rln -F "<url>" demos`
   for the demos. Read each citing sentence or row, and confirm that the page supports it: the numbers, names, dates
   and wording it relies on. Paraphrase what you found; no long quotes.
4. If Firecrawl answers that the credits are used up (for example "Insufficient credits"), **stop at once** and mark
   that URL and every later URL of your batch `credits-out`. They stay on the list for the next day.

## The result file

A CSV with the header `url,verdict,final_url,places,evidence,fix` (quoted), one row per URL of the batch, where
`verdict` is one of:

- `ok`: loads and supports every place that cites it.
- `ok-redirect`: as ok, but it permanently redirects; `final_url` is the canonical address to use instead.
- `partial`: loads, but Firecrawl got only part of it, so some claims are still unconfirmed; say which in `evidence`.
- `wrong`: loads, but a citing place says something the page doesn't support; say what, and the fix, in `fix`.
- `gone`: a 404, a soft 404, a parked or changed domain; suggest a replacement only if you found one by the same
  author and fetched it.
- `blocked`: Firecrawl refused it or got a bot check, a login or cookie wall, or a file type it can't read.
- `credits-out`: not checked because the credits ran out.

`places` lists the citing files (paths, separated by `;`), `evidence` says in a sentence what you read that supports
or contradicts them, and `fix` is empty unless something needs changing. For "Left out" rows, say in `evidence`
whether the page supports what it was meant for.

Don't put anything about the repository's owner in any request to Firecrawl.

## Report back (short)

How many URLs per verdict, the result file's path, and every `wrong`, `gone` and `ok-redirect` URL with its fix.
