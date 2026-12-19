# Gate 3 Novelty Receipt — `okamoto-2008-forest-counting`

- **Timestamp (UTC):** `2026-12-14T07:02Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (Fresh pre-report Gate 3 check following blind Pro audit **PASS** by `audit-c-2` `#1535` and Gate 2 **PASS** [`notes/novelty-gate2.md`, `2026-12-14T06:24Z`]: **`0` prior resolutions** of Okamoto 2008 Q1 [`#Forests(G) = T_G(2, 1)` and full $T_G(x, 1)$ on cographs] across untruncated `origin/main:RESULTS.md` [`11,005` lines] & `targets/` [`1,902`], `422` local snapshots [post-Sweep-317 `#1512`], `hexagonmath` [`3,846`], live `isitsolved`, refreshed `OC` & `S2` forward citers, **TeX scan of `2411.06177v2` [closing G2 gap]**, **zero-`429` live `gh api` across `1337isnot1337` & `open-goat` [closing G2 gap]**, and fresh web search!)
- **Exact statement checked:** Yoshio Okamoto, *Forest Counting in Graph Classes*, *Dagstuhl Seminar 08431 Open Problems* (`doi:10.4230/DagSemProc.08431.3`, 2008, **p. 7**, Remark **p. 8**); Heidi Gebauer & Yoshio Okamoto, *Fast Exponential-Time Algorithms for the Forest Counting and the Tutte Polynomial Computation in Graph Classes*, *Int. J. Found. Comput. Sci.* **20**(1):25–44 (2009, `doi:10.1142/S0129054109006437`) — **Question 1 (cographs):** deterministic polynomial-time `#Forests(G) = T_G(2, 1)` ($O(n^3)$ arithmetic / $O(n^5 \log^2 n)$ bit ops) and full $T_G(x, 1)$ ($O(n^4)$ arithmetic) on cographs, improving Giménez–Hliněný–Noy (*SIDMA* 2006, `doi:10.1137/050645208`)'s $\exp(O(n^{2/3}))$. *(Question 2 on unit interval graphs and off-$y=1$ evaluations $T_G(x, y)$ explicitly excluded.)*

## Sources & Exact Queries Run (`2026-12-14T07:00Z–07:02Z`)

1. **Untruncated `origin/main` & `RESULTS.md` (`07:00Z`):**
   - `git fetch origin main && git show origin/main:RESULTS.md` (`11,005` lines, incl. Reports `#391` & `#392`): `okamoto|gebauer|gim[eé]nez|hlin[eě]n[yý]|08431|S0129054109006437|050645208` = `3` orthogonal hits (`L5313, L5323` Lampis MSO, `L9605` Ito reconfiguration); `forest.{0,40}cograph|cograph.{0,40}forest|#Forests|T_G(2,1)|T_G(x,1)` = **`0`**.
   - `git ls-tree --name-only origin/main targets/` (`1,902` total): `5` orthogonal matches (`bdes-1704.00379-cograph-pthin`, `goldberg-1202.0313-tutte-y1-pos`, `goldberg-cs0605140-tutte-y1`, `johnson-1985-chrind-cographs`, `kazda-1602.03124-deltamatroid-tutte-berge`).
2. **Updated Local Snapshots & Feeds (`07:00Z–07:01Z`):**
   - `watch/snapshots/**` (`422` files, incl. post-Sweep-317 `#1512`): `14` hits — `13` Sweep-316/317 logs (`S0129054109006437` `0/0`, `050645208` `0/0`, `Okidoki9903/unsolved-science#3695` = Bicriteria MST, `"forests" "cographs"` `atlas-lean#2265` = `PARTITION INTO FORESTS`) + `1` `isitsolved/reports.md:20` (`iis:2612.01442` Chan–Pak constant, orthogonal).
   - `watch/snapshots/hexagonmath/works.json` (`3,846` works): `2` orthogonal hits (`2612.00103v3`, `2611.00568v2`).
   - `tools/isitsolved_watch.py query okamoto gebauer S0129054109006437 050645208 08431.3` (`EXIT=0`): `okamoto` = `1` (Fujisaki–Okamoto), all other `4` = **`0`**.
3. **Refreshed Citation Graphs & `2411.06177` TeX Scan (`07:00Z–07:01Z`):**
   - **`OC` (`200 OK`, zero delta since Gate 2):** `GO09` (`10.1142/S0129054109006437`) = **`2`**, `GHN06` (`10.1137/050645208`) = **`17`**, `GHN05` (`10.1007/11604686_6`) = **`8`**, `DagSemProc.08431.3` = **`0`**.
   - **`S2 GO09` (`200 OK`):** **`3/3`** unchanged (`Wan–Chen 2019`, `Brand–Roth 2016/2017`, `BHKK 2007/2008`).
   - **Closed Gate 2 gap — `arXiv:2411.06177v2` LaTeX source scanned directly:** `main.tex:267` verbatim: *"The enumerator of **rooted spanning forests** of a cograph (the inversion graph corresponding to a separable permutation $w$) is ..."* — confirms orthogonal (weighted rooted spanning forests / cone spanning trees, NOT unrooted `#Forests(G) = T_G(2, 1)`!).
   - *(Note from Gate 2: `1505.06617/iran2g-arxiv.tex:546` and `1910.08915/ARXIV-graphs.tex:346` already TeX-scanned; `1806.00791` = linear forests only.)*
4. **Zero-`429` Live GitHub API (`gh api`, `07:01Z–07:02Z`, closing Gate 2's trailing `repo:` gaps!):**
   - `repo:1337isnot1337/solved-conjectures`: `(okamoto OR "forest counting" OR "counting forests" OR S0129054109006437)` = `2` orthogonal issues (`#782` Estrugo–Pastine star-center, `#1712` Bouchet's conjecture), `0` PRs; code `"counting forests" OR "forest counting" OR "S0129054109006437"` = **`0`**.
   - `repo:open-goat/pequalnp-proofs`: `0` issues, `1` closed PR (`#65130` `L-lib-1872` — inspected `L_lib_1872.lean` directly: `CircuitUtils`, unrelated!); code `"S0129054109006437" OR "08431"` = **`0`**.
   - Global: `"S0129054109006437"` = **`0/0`** issues/PRs; `"DagSemProc.08431.3"` `is:pr` = `1` (`Okidoki9903/unsolved-science#3695`, Bicriteria MST — unrelated).
5. **Fresh Live Web Search (`google_search`, `07:00Z`):** `3` queries (`"counting forests" "cographs" "2025" OR "2026"`, `"T_G(2,1)" OR "T(2,1)" "cograph" OR "cographs"`, `"Okamoto" "08431" "cographs"`): **`0`** prior resolutions (`2505.10263` is *Ask zeta functions of joins of graphs*, orthogonal).

## Honest Coverage Gaps

- `S2 CorpusId:14276227` (*CATS 2007*) returned `429` at `07:00Z`; CrossRef (`429`), OpenAlex shared-IP daily budget (`429`), and DBLP API (Anubis `500`) were unavailable; `5` secondary `OC` DOIs remained `404` on S2 (listed in Gate 2).
- `pequalnp.com` SPA internals (`open-goat` API clean), full PDFs of pre-2013 `GHN` citers, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
