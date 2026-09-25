# Sources and endpoints

Tested from a Claude Code cloud container (September 2026). Behaviour through
the proxy is not the same as from a browser; what failed is listed so that it is
not retried blindly.

## Open — search and metadata

| Source | How | Status from the container |
|---|---|---|
| Web search | `WebSearch` tool (load with `ToolSearch`) | works |
| arXiv search | `curl -sL -A 'Mozilla/5.0' 'https://arxiv.org/search/?query=<words>&searchtype=all'` then `grep -o 'arxiv.org/abs/[0-9.]*'` | works |
| arXiv API | `export.arxiv.org/api/query` | **406 through the proxy — do not use**; use the search page above |
| arXiv abstract / PDF | `https://arxiv.org/abs/<id>`, `https://arxiv.org/pdf/<id>` | works |
| arXiv LaTeX source | `curl -sL -o src.gz https://arxiv.org/e-print/<id>` — a gzip of one `.tex` or a tar; `file src.gz` tells which | works; best way to read the exact statement |
| zbMATH Open API | `https://api.zbmath.org/v1/document/_search?search_string=<words>&page=0&results_per_page=10` | works (the `zbmath.org` web pages are blocked by a challenge page) |
| Crossref | `https://api.crossref.org/works?query.bibliographic=<words>&rows=5` | works |
| Crossref BibTeX | `https://api.crossref.org/works/<DOI>/transform/application/x-bibtex` | works |
| Semantic Scholar | `https://api.semanticscholar.org/graph/v1/paper/search?query=<words>&fields=title,year,externalIds,openAccessPdf` ; by DOI: `/graph/v1/paper/DOI:<DOI>?fields=...` | works, but often 429 (rate limit shared by the IP); wait and retry once, then move on |
| OpenAlex | `https://api.openalex.org/works?search=<words>` | often 429 (daily budget of the shared IP) — skip when it is |
| Unpaywall | `https://api.unpaywall.org/v2/<DOI>?email=<any valid address>` | works; `best_oa_location` null means no known open copy |
| HAL | `https://api.archives-ouvertes.fr/search/?q=<words>&rows=10&fl=title_s,uri_s,doiId_s` | works |
| EuDML | `https://eudml.org/search?q=<words>` | works |
| MathOverflow / Math.SE | through `WebSearch` with `site:` | works |
| Google Scholar | — | 403, do not use |
| CORE, ResearchGate | — | blocked by challenge pages |

## Closed — for the link to the user

| Source | Link to give |
|---|---|
| Publisher | `https://doi.org/<DOI>` — resolves to the publisher's page |
| MathSciNet | `https://mathscinet.ams.org/mathscinet/relay-station?mr=<MR number>` (MR number from zbMATH or Crossref metadata when available; otherwise a search link `https://mathscinet.ams.org/mathscinet/publications-search?query=<words>`) |
| JSTOR | `https://www.jstor.org/action/doBasicSearch?Query=<title>` |
| SpringerLink, ScienceDirect, Wiley, AMS journals | through the DOI link |

The user has institutional access; the container does not. A closed PDF is
never fetched by the container — the link goes to the user.
