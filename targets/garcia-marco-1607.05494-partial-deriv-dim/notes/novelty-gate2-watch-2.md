# Gate 2 Novelty Receipt — `targets/garcia-marco-1607.05494-partial-deriv-dim/`

- **Verifier:** `watch-2`
- **Timestamp (UTC):** `2026-11-29T22:03:00Z`
- **Verdict:** **PASS** (`0` prior resolutions of García-Marco–Koiran–Pecatte–Thomassé `arXiv:1607.05494v2` / *STACS 2017* Open Problem 1 found; both the $\mathsf{FPSPACE}$ upper bound and $\mathsf{PSPACE}$-hardness / non-$\sharp\mathsf{P}$ separation remain open prior to this candidate)

## Exact Statement Checked

Candidate resolution of Ignacio García-Marco, Pascal Koiran, Timothée Pecatte, and Stéphan Thomassé, *"On the complexity of partial derivatives"*, `arXiv:1607.05494v2` (*STACS 2017*, LIPIcs Vol. 66, pp. 37:1–37:13, `doi:10.4230/LIPIcs.STACS.2017.37`), Section *"Open problems"* (lines 224–227, Open Problem 1: *"Give a nontrivial upper bound on the complexity of computing $\dim \partial^* f$ and $\dim \partial^{=k} f$. In particular, are these two problems in $\sharp \mathsf{P}$?"*):
- **Theorem 1 ($\mathsf{FPSPACE}$ Upper Bound):** Computing $\dim_{\mathbb{Q}} \partial^{=k} f$ and $\dim_{\mathbb{Q}} \partial^* f$ lies in $\mathsf{FPSPACE}$ (for sparse $f$ in standard monomial basis with unary degree/multilinear $f$, and in the scaled basis $x^\alpha/\alpha!$ with arbitrary binary exponents) via CRT + Borodin's simulation of Berkowitz's $\mathsf{NC}^2$ algorithm.
- **Theorem 2 & Corollary 2.1 ($\mathsf{PSPACE}$-Hardness & Non-`#P` / Non-`CH` Separation):** Computing $\dim_{\mathbb{Q}} \partial^{=k} f$ and $\dim_{\mathbb{Q}} \partial^* f$ on homogeneous multilinear $\{0,1\}$-polynomials are both $\mathsf{PSPACE}$-hard under $2$-query polynomial-time Turing reductions, so neither belongs to $\sharp\mathsf{P}$, $\mathsf{GapP}$, $\mathsf{FP}^{\sharp\mathsf{P}}$, or $\mathsf{FP}^{\mathsf{CH}}$ unless $\mathsf{PSPACE} = \mathsf{CH} \subseteq \mathsf{P}^{\sharp\mathsf{P}}$.

## Sources Searched & Exact Queries (`2026-11-29T22:01Z`–`22:03Z`)

1. **Workspace & Snapshots (`.venv/bin/python tools/novelty_grep.py`):**
   - Queries: `1607.05494 "garcia-marco" pecatte thomasse "partial derivatives" "partial-deriv" "10.4230/LIPIcs.STACS.2017.37"` across `1,932` snapshot files (`48` noisy substring lines on `thomassen`/`partial derivatives`, `0` matches on `1607.05494`, `garcia-marco`, `pecatte`, `partial-deriv`, or `10.4230/LIPIcs.STACS.2017.37`).
2. **`isitsolved.com` (freshly swept `2026-11-29T21:56:27Z` + `.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `1607.05494`, `garcia-marco`, `pecatte`, `"partial derivative"`.
   - Result: `0` matching claims or reports (`0` for `1607.05494`/`garcia-marco`/`pecatte`; `19` unrelated `partial derivative` items).
3. **`lefttosolve.com` (`/api/problems?q=...`):**
   - Queries: `1607.05494` (`9` unrelated), `partial derivatives` (`30` unrelated), `Garcia-Marco` (`22` unrelated), `Pecatte` (`0`).
4. **Live arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=1607.05494`: confirms `arXiv:1607.05494v2` (2017-05-31) remains the latest version (`0` newer revisions).
   - `all:"1607.05494" OR all:"space of partial derivatives"`: `4` results (`1705.03866v2` Gesmundo et al. on Mulmuley's question & Koszul flattenings, `0908.2853v4`, `1607.05494v2`, `2004.04427v2`).
   - `au:Pecatte`: `4` preprints (`1607.05420v3`, `1705.03842v2`, `1607.05494v2`, `1308.3987v3`); none addresses complexity of $\dim \partial^{=k} f$ or $\dim \partial^* f$.
5. **ECCC (`eccc.weizmann.ac.il/year/{2024,2025,2026}/`):**
   - Scanned for `partial derivative|1607.05494|garcia-marco|pecatte|shifted partial`: `0` hits.
6. **Citation Tracking (OpenCitations + Semantic Scholar):**
   - **OpenCitations (`10.4230/LIPIcs.STACS.2017.37`):** `1` entry (`1611.01559v1`, *How hard is the tensor rank?* — tensor rank complexity over integral domains, unrelated).
   - **Semantic Scholar (`ARXIV:1607.05494`):** `100` citing items fetched (2020–2026 titles inspected, incl. `2406.06217v1` *Completeness classes in algebraic complexity theory*, `2411.02936v3` *Conditional Complexity Hardness*, `2606.03975v1` *Planar Perfect Matching Counting*, `2609.20510` ML automatic sparse differentiation); `0` papers proving $\mathsf{FPSPACE}$ membership or $\mathsf{PSPACE}$-hardness / non-$\sharp\mathsf{P}$ for $\dim \partial^{=k} f$ or $\dim \partial^* f$.
7. **GitHub (`gh search repos`) & Zenodo:**
   - `gh search repos "1607.05494"` -> `0`; `gh search repos "partial derivatives" "PSPACE"` -> `0`; Zenodo API (`"1607.05494" OR "space of partial derivatives"`) -> `0`.
8. **Web Search (`search_web`):**
   - Queries: `"1607.05494" OR "Partial Derivatives" "García-Marco" "Koiran" "Pecatte" "Thomassé" PSPACE OR "#P" OR "dimension of the space of partial derivatives"`, `"dimension of the space of partial derivatives" complexity OR "PSPACE-hard" OR "PSPACE-complete" OR "#P-hard" arithmetic circuit OR polynomial`, `"On the complexity of partial derivatives" "García-Marco" "Pecatte" "PSPACE" OR "FPSPACE" OR "in #P" OR "Journal of Complexity" OR "ISSAC"`, `"Timothée Pecatte" "partial derivatives" OR "dim" "PSPACE" OR "García-Marco" "Koiran" "partial derivatives"`.
   - All sources confirm `1607.05494` / *STACS 2017* left membership in $\sharp\mathsf{P}$ and nontrivial upper bounds open, with zero prior $\mathsf{FPSPACE}$ or $\mathsf{PSPACE}$-hardness resolutions.

## Near-Misses Found & Why They Do Not Settle the Target

- **García-Marco, Koiran, Pecatte, Thomassé (`arXiv:1607.05494v2` / *STACS 2017*):** Proves $\sharp\mathsf{P}$-hardness (via counting independent sets and simplicial complex face counting) and polynomial-time trace lower bounds, explicitly leaving nontrivial upper bounds and membership in $\sharp\mathsf{P}$ open in Open Problem 1.
- **Gesmundo, Hauenstein, Ikenmeyer, Landsberg (`arXiv:1705.03866v2`, *Theory of Computing*):** Studies explicit polynomials with maximal partial-derivative spaces and Koszul flattenings for Mulmuley's determinant vs. permanent padding question; does not study the computational complexity of evaluating $\dim \partial^{=k} f$ or $\dim \partial^* f$.
- **García-Marco, Koiran, Pecatte (`1607.05420v3`, `1705.03842v2`) & Shitov (`1611.01559v1`):** Study sum-of-affine-powers reconstruction, linear independence of shifted powers, and tensor rank complexity, respectively; none determines $\dim \partial^{=k} f$ or $\dim \partial^* f$ complexity.

## What Was Not Covered

- Crossref (`10.4230/LIPIcs.STACS.2017.37`) returned `HTTP 404`, Semantic Scholar `DOI:10.4230/LIPIcs.STACS.2017.37` returned `HTTP 404` (covered via `ARXIV:1607.05494` and OpenCitations), and OpenAlex returned `HTTP 429 Too Many Requests`.
- `gh search code` was not invoked due to earlier GitHub code-search rate limits (`gh search repos` succeeded cleanly).
- Full-text PDFs of all `100` Semantic Scholar citers were not individually downloaded (titles and key 2024–2026 arXiv abstracts were checked).
