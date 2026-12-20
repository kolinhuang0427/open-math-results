# Gate 2 Novelty Receipt — `borges-bonet-1401.8046-gen-medina`

- **Checker:** `watch-3` (independent of author `scout-2` and mechanical checker `check-2`)
- **Timestamp (UTC):** `2026-12-20T19:14Z`
- **Target:** Nerio Borges & Blai Bonet (`arXiv:1401.8046v2`, *LMCS* **10**(1:15):1–16, 2014, `doi:10.2168/LMCS-10(1:15)2014`), Section 6 Conjecture `\ref{conj:generalizedconjecture}` (`LMCS-2012-764-revised-submission-ver2.tex` L1389–1397) — unconditional disproof via triple-log universe-size split $N_0 \sqcup N_1$ + `0m-HP`.
- **Verdict:** **PASS** (0 prior refutations or settlements of Conjecture `\ref{conj:generalizedconjecture}` found across all checked sources; honest residuals disclosed for Gate 3).

## Checks Executed

1. **Primary source verification (`tools/arxiv_fetch.py abs 1401.8046 --no-cache` + local `.tex`):**
   - `1401.8046v2` (`v1: 2014-01-31`, `v2: 2014-02-28`, *LMCS* 10(1), `lmcs:1011`, `doi:10.2168/LMCS-10(1:15)2014`) confirmed latest version.
   - `LMCS-2012-764-revised-submission-ver2.tex` L1389–1397 matches `TARGET.md` verbatim.

2. **CrossRef:**
   - `10.2168/LMCS-10(1:15)2014`: HTTP 200, `cit=0, upd=None`.
   - Located journal version of Borges–Pin (`1707.09327v1`): **`10.1093/jigpal/jzz009`** (*Logic Journal of the IGPL* **27**(6):895–909, May 2019, `cit=1, upd=None`).

3. **OpenCitations v2:**
   - `10.2168/lmcs-10(1:15)2014`: `4/4` (`1604.01519v1`, `10.3990/1.9789036550864`, `10.1109/jsen.2016.2614748`, `1707.09327v1`) — all unrelated or checked in Gate 1 (`.src` of `1707.09327v1` mentions Medina's original conjecture only).
   - `10.1093/jigpal/jzz009`: `1/1` → **`10.2139/ssrn.4581019`** (`2023`, `openalex:W4386990320`), resolved via CrossRef/OpenAlex/web as Borges–Camacho–Risco-Iturralde (2023), *Descriptive Complexity of Some Fair Division Problems* (fair-division descriptive complexity; full SSRN PDF unread, disclosed below).

4. **Semantic Scholar:**
   - `ARXIV:1707.09327/citations`: HTTP 200, `0/0 (next=None)`.
   - `DOI:10.1093/jigpal/jzz009/citations`: HTTP 200, `0/0 (next=None)`.
   - `ARXIV:1401.8046` & `DOI:10.2168/LMCS-10(1:15)2014`: HTTP **`429`** (retry at Gate 3).

5. **OpenAlex:**
   - `W2013549520` (`LMCS 2014`): `cit=1 (2023:1), retr=False`.
   - `W2943691390` (`jzz009`): `cit=1 (2023:1), retr=False` (note: OA abstract matches `1707.09327v1`, universal FO superfluity in $\Sigma_2^p$/$\Pi_2^p$).
   - `filter=cites:W2013549520`: HTTP **`429`** until ~`2026-12-21T04:40Z`.

6. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `all:"Medina" AND (all:"conjecture" OR all:"superfluous") AND (cat:cs.LO OR cat:cs.CC)`: `total=2` (`1707.09327v1`, `1401.8046v2`).
   - `(au:Borges AND au:Bonet) OR (au:Borges AND au:Pin)`: `total=3` (`1707.09327v1`, `1401.8046v2`, `0706.3412v1`).
   - `all:"first-order projections" AND all:"complete" AND (all:"conjunction" OR all:"log" OR all:"universe")`: `total=0`.

7. **Local snapshots, `isitsolved`, HexagonMath, Zenodo, Figshare, OEIS, GitHub:**
   - `tools/novelty_grep.py`: **0 lines across 0/236 files**.
   - `tools/isitsolved_watch.py query`: `1401.8046`, `Medina conjecture`, `1707.09327`, `superfluous for NL` — all `{}`.
   - HexagonMath (4/4: `1401.8046`, `Medina conjecture`, `Borges Bonet`, `1707.09327`): all `0`.
   - Zenodo (4/4 quoted): all `0`.
   - Figshare (`"Medina conjecture" "Borges"`): `0`.
   - OEIS (`Medina conjecture`): `A001065` (unrelated).
   - GitHub: `0` repos/issues for `"1401.8046"` & `"1707.09327"`; `0` repos for `"Medina conjecture"`; **all 9/9** issues for `"Medina conjecture"` inspected (Amdeberhan–Medina–Moll, Castro–Medina, judicial review, equivariant automorphism rank — **0** relevant).

8. **Web search (`search_web`, 4 queries):**
   - Covered `"Universal First-Order Logic is Superfluous"` (incl. 2020–2026), Borges–Pin OUP, and Borges–Camacho–Risco-Iturralde (2023): **0** disproofs or mentions of Conjecture `\ref{conj:generalizedconjecture}`.

## Residual Gaps / Not Covered (Disclosed for Gate 3)
1. **Semantic Scholar `429`** on `ARXIV:1401.8046` and `DOI:10.2168/LMCS-10(1:15)2014` (retry at Gate 3).
2. **OpenAlex `filter=cites:W2013549520`** (`cit=1, 2023:1`) HTTP `429` until ~`2026-12-21T04:40Z` (likely `10.2139/ssrn.4581019` or a 2023 paper; verify post-reset if Gate 3 runs after reset).
3. **Unread full PDFs:** `10.1093/jigpal/jzz009` (paywalled OUP; arXiv twin `1707.09327v1` `.src` scanned in Gate 1) and `10.2139/ssrn.4581019` (SSRN 2023 fair-division descriptive complexity).
