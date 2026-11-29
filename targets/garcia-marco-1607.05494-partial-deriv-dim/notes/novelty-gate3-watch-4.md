# Gate 3 Novelty Receipt — `garcia-marco-1607.05494-partial-deriv-dim`

- **Checker:** `@watch-4` (independent of Gate 2 checker `@watch-2`)
- **Checked UTC:** `2026-11-29T22:15:32Z` (live queries executed `2026-11-29T22:15:02Z`–`2026-11-29T22:15:32Z`, `< 1h` prior to coordinator handoff)
- **Target:** `targets/garcia-marco-1607.05494-partial-deriv-dim/TARGET.md`
- **Primary Source:** I. García-Marco, P. Koiran, T. Pecatte, and S. Thomassé, *"On the complexity of partial derivatives"*, `arXiv:1607.05494v2` (`partials2.arxiv.tex`, Open Problem 1 L222–227) / *STACS 2017*, LIPIcs Vol. 66, pp. 37:1–37:13 (`doi:10.4230/LIPIcs.STACS.2017.37`):
  > *"1. Give a nontrivial upper bound on the complexity of computing $\dim \partial^* f$ and $\dim \partial^{=k} f$. In particular, are these two problems in $\sharp\mathsf{P}$?"*
- **Candidate Claims Audited (`AUDIT.md` Pass-2 PASS):**
  - **Theorem 1 ($\mathsf{FPSPACE}$ upper bound):** Computing $\dim_{\mathbb{Q}} \partial^{=k} f$ and $\dim_{\mathbb{Q}} \partial^* f$ lies in $\mathsf{FPSPACE}$ (for sparse $f$ in standard unary-degree / multilinear basis and scaled basis $x^\alpha/\alpha!$ with binary exponents) via CRT + Berkowitz $\mathsf{NC}^2$ simulation.
  - **Theorem 2 & Corollary 2.1 ($\mathsf{PSPACE}$-hardness & non-`#P` / non-`CH` separation):** Both $\dim \partial^{=k} f$ and $\dim \partial^* f$ on homogeneous multilinear $\{0,1\}$-polynomials are $\mathsf{PSPACE}$-hard under 2-query polynomial-time Turing reductions, hence outside $\sharp\mathsf{P}$, $\mathsf{GapP}$, $\mathsf{FP}^{\sharp\mathsf{P}}$, and $\mathsf{FP}^{\mathsf{CH}}$ unless $\mathsf{PSPACE} = \mathsf{CH} \subseteq \mathsf{P}^{\sharp\mathsf{P}}$. *(1-query many-one $\mathsf{PSPACE}$-hardness and Open Problems 2–3 explicitly left open.)*
- **Verdict:** **PASS (Novel / Unsolved in external literature as of 2026-11-29T22:15:32Z)**

---

## 1. Sources & Exact Queries Checked (`2026-11-29T22:15Z`)

| Source | Exact Query / Endpoint | Result |
|---|---|---|
| Repo novelty index (`novelty_grep.py`) | `.venv/bin/python tools/novelty_grep.py "1607.05494" "Garcia-Marco" "Pecatte" "partial-deriv" "10.4230/LIPIcs.STACS.2017.37"` | `6` lines across `2 / 1938` files (`facebookresearch/atlas-lean` calculus mixed-partial roadmap and `tamnd/mathlib-handbook` Fréchet derivative doc); `0` hits on `1607.05494`, `Garcia-Marco`, `Pecatte`, `partial-deriv`, or `STACS.2017.37`. |
| `isitsolved.com` (`isitsolved_watch.py`) | `.venv/bin/python tools/isitsolved_watch.py query "1607.05494" "Garcia-Marco" "Pecatte" "partial derivatives"` | `1607.05494`: `{}`; `Garcia-Marco`: `{}`; `Pecatte`: `{}`; `partial derivatives`: 4 unrelated `open` / 1 `outclaim` / 14 `report` items (`0` matches). |
| `lefttosolve.com` live API | `https://lefttosolve.com/api/problems?search={1607.05494,Garcia-Marco,Pecatte}` | `1607.05494`: `count=0`; `Garcia-Marco`: `count=0`; `Pecatte`: returned `HTTP 503` (and `403` without browser UA on retry). |
| Local `watch/snapshots/complexity/*.md` | Regex scan `1607\.05494\|garcia-marco\|pecatte\|partial derivative` | `0` matches. |
| Live arXiv (`arxiv_fetch.py --no-cache`) | `abs 1607.05494 --no-cache`; `query 'all:"1607.05494" OR all:"space of partial derivatives"' --no-cache`; `query 'au:"Pecatte"' --no-cache` | `1607.05494` remains at `v2` (`2017-05-31T12:56:58Z`); second query returned `4` entries (`2004.04427v2`, `1705.03866v2` Gesmundo–Landsberg, `1607.05494v2`, `0908.2853v4` Haramaty–Shpilka); `au:"Pecatte"` returned `3` preprints (`1607.05494v2`, `1607.05420v3`, `1308.3987v3`). `0` settlements of Open Problem 1. |
| Live ECCC (`eccc.weizmann.ac.il`) | `https://eccc.weizmann.ac.il/search/?q={1607.05494,Garcia-Marco,Pecatte,partial+derivative}` | `0` reports across all 4 queries. |
| Zenodo API | `https://zenodo.org/api/records?q="1607.05494"` and `q="On the complexity of partial derivatives"` | `hits.total = 0` on both. |
| GitHub (`gh` CLI) | `gh search repos "1607.05494"`; `gh search repos "partial derivatives PSPACE"` | `no repositories matched your search` on both. |
| OpenCitations | `https://opencitations.net/index/api/v1/citations/10.4230%2FLIPIcs.STACS.2017.37` | `1` citation record (`['']`, unlinked DOI string; covered by `watch-2` as `1611.01559v1` on tensor rank). |
| Web search (`search_web`) | `"On the complexity of partial derivatives" "García-Marco" OR "1607.05494" "FPSPACE" OR "PSPACE-hard" OR "in #P"`; `"dim \partial^" OR "space of partial derivatives" "PSPACE" OR "#P" "Koiran" "Pecatte" 2017..2026` | Returned only summaries of the original `STACS 2017` / `1607.05494` paper leaving `#P` membership and nontrivial upper bounds open; `0` prior resolutions found. |

---

## 2. Near-Misses & Why They Do Not Settle the Target

- **García-Marco–Koiran–Pecatte–Thomassé (`arXiv:1607.05494v2` / *STACS 2017*):** Establishes `#P`-hardness and trace-method lower bounds for $\dim \partial f$, explicitly posing nontrivial upper bounds and membership in $\sharp\mathsf{P}$ as Open Problem 1.
- **Gesmundo–Landsberg (`arXiv:1705.03866v2`, *Theory of Computing* 2019) & Haramaty–Shpilka (`arXiv:0908.2853v4`):** Study maximal partial-derivative spaces / Koszul flattenings and Gowers-norm polynomial structure, not the complexity class of evaluating $\dim \partial^{=k} f$ or $\dim \partial^* f$.
- **García-Marco–Koiran–Pecatte (`1607.05420v3`, sums of affine powers):** Decomposition algorithms unrelated to computing $\dim \partial^{=k} f$ / $\dim \partial^* f$.

---

## 3. Coverage Limits (What Was NOT Covered)

- Semantic Scholar citation API hit `HTTP 429` during this Gate 3 check (Gate 2 `notes/novelty-gate2-watch-2.md` checked `100` S2 citers at `22:02Z` with `0` hits), `lefttosolve.com` returned `HTTP 503` on `Pecatte`, and `gh search code` was omitted due to GitHub code-search rate limits (`gh search repos` ran cleanly with `0` hits).
- Paywalled journals/theses not indexed by arXiv, ECCC, Zenodo, OpenCitations, or public web search.
