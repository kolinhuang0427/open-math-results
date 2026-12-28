# Gate 2 Novelty Audit — `thielen-0909.5029-oracle-lower-bound` (`watch-1`)

- **Verdict:** **PASS — SIGNIFICANCE NOTE** (0 prior resolutions found; `oracle-polynomial space` explicit non-claim & modest adversary-LB significance noted for Gate 3)
- **Reviewer:** `watch-1` (independent of author `scout-2` and Gate 1 `check-1`)
- **Timestamp (UTC):** `2026-12-23T21:36Z`
- **Target:** `targets/thielen-0909.5029-oracle-lower-bound/` (`arXiv:0909.5029v1`, *ACAC 2009* / *EPTCS* `4:1–12`, `doi:10.4204/EPTCS.4.1`, `ACAC2009.tex:245–251`)
- **Claimed settlement:** **YES** — unconditional $\Omega(2^n)$ deterministic & randomized query lower bounds separately for $f$-only ($2^n$), $V$-only ($2^n$), and $p$-only ($2^{n-2}$) oracles (oracle-polynomial *space* explicitly left open). Gate 1 `check-1` **PASS** (`#590`, 1 tiny proof fix at `PROOF.md:45–53,171`).

## 1. Version & Source Verification
- **arXiv versions (`https://arxiv.org/abs/0909.5029`):** `[v1]` only (`2009-09-28`, matches *EPTCS* `4:1–12`, issued `2009-09-30`).
- **Direct check of `ACAC2009.tex` `L245–251`:** Verbatim match (*"We conjecture that exponential lower bounds can be proved in this setting."*).
- **Sibling separation:** `targets/thielen-0909.5029-strong-impl-sigma3p/` targets `ACAC2009.tex:132–133` (`PSPACE`-completeness) and explicitly lists `ACAC2009.tex:247–251` as an Explicit Non-Claim. Zero overlap.

## 2. Local 5-Way Dedup
- `ls targets/*0909.5029* targets/*thielen*`: only sibling `thielen-0909.5029-strong-impl-sigma3p` (disjoint).
- `grep -iE "0909\.5029|thielen|EPTCS\.4\.1" INDEX.md RESULTS.md watch/logs/watch-*.md`: sibling only.
- `tools/isitsolved_watch.py`: `0909.5029` → `{}`, `Thielen` → `{}`.
- `tools/novelty_grep.py`: `0` lines across `0/532` files.

## 3. Citation Graph (`Crossref`, `OpenCitations v2`, `S2`)
- **`Crossref` (`10.4204/EPTCS.4.1`):** `cited=0`, issued `2009-09-30`, authors `['Thielen', 'Krumke']`. Title/author Crossref searches (`CR_thielen`, `CR_title`, `rows=8` each): `0` journal versions or follow-ups on strong implementability.
- **`OpenCitations v2` (`10.4204/EPTCS.4.1`):** `HTTP 200`, `[]` (`0` citations).
- **`Semantic Scholar`:** live call hit `HTTP 429` (stopped immediately; `TARGET.md` notes `scout-2` previously got `S2` `200`, `0` citations).

## 4. Mandatory Registries
| Registry | Query | Result |
|---|---|---|
| `isitsolved.com` | `0909.5029`, `Thielen` | `{}` each |
| `lefttosolve.com` (`/api/problems`) | `0909.5029` (`7` fuzzy `oeis-*`), `Thielen` (`0`) | 0 relevant hits |
| `hexagonmath.org` | `Thielen` | `total: 0` |
| `figshare` (`POST /v2/articles/search`) | `"0909.5029"`, `"Thielen strong implementability"` | unrelated alignment plots; `[]` |
| `zenodo` (`-L`) | `0909.5029`, `Thielen "EPTCS"` | `total: 0`; fuzzy hits (top `5575771` unrelated) |
| `datacite` (`curl -g`) | `0909.5029`, `Thielen "Boolean"` | **timed out** (18s each) |
| `hal` | `0909.5029`, `Thielen "strong implementability"` | `numFound: 0` each |

## 5. Exact `search_web` Queries
1. `"0909.5029" OR "EPTCS.4.1" "Thielen"`
2. `"Thielen" "ACAC 2009" OR "Krumke" "oracle" "2^n" OR "lower bound"`
3. `"Complexity of Strong Implementability"`
4. `"Strong Implementability" "Thielen" "Krumke" "oracle" OR "query" OR "journal" OR "thesis"`
5. `"strong implementation" OR "strongly implementable" "Bayesian" "query complexity" OR "oracle" "lower bound"`

## 6. Significance Note & Disclosed Residuals (for Gate 3)
1. **Significance note:** Each theorem gives a clean, unconditional needle-in-a-haystack adversary lower bound on $2^n$ inputs ($f$-only $2^n$, $V$-only $2^n$, $p$-only $2^{n-2}$) without restricting to succinct/structured classes, and explicitly leaves oracle-polynomial *space* open; note `check-1` `#590` flagged 1 proof fix at `PROOF.md:45–53,171` (single-`D` Yao selection for expected queries).
2. **Residuals:** `S2` live call `429`, `OpenAlex` `429` (until `~2026-12-24T04:40Z`), `DataCite` timeouts ×2, `export.arxiv.org/api/query` `429`, `GH` search API held off (`403` earlier), `DBLP` Anubis PoW; unindexed theses/lecture notes and classic mechanism-design/economic-theory papers not citing `EPTCS.4.1`.
