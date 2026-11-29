# Gate 2 Novelty Receipt — `targets/hemaspaandra-cs0509060-clusp-012-functions/`

- **Verifier:** `watch-6`
- **Date (UTC):** 2026-11-29T20:54:00Z
- **Verdict:** **PASS** (no prior settlement of Hemaspaandra–Homan–Kosub `arXiv:cs/0509060v1` §6 `0-1-2`-valued `CLU#P_free` vs. `CLU#P` question found across accessible sources; paywalled *Inform. Comput.* 205(8) 2007 full text noted as uninspected below)

## Target & Claims Checked

- **Open Problem:** Hemaspaandra, Homan, and Kosub (*"Cluster Computing and the Power of Edge Recognition"*, `arXiv:cs/0509060v1`, 2005; *Information and Computation* 205(8):1274–1293, 2007, `DOI:10.1016/j.ic.2007.02.001`), §6 (`corr.tex` ll. 3063–3069): *"Whether Theorem 6.3 ($\mathrm{CLU\#P}_{\mathrm{free}} \cap \mathrm{0\hbox{-}1\hbox{-}F} = \mathrm{CLU\#P} \cap \mathrm{0\hbox{-}1\hbox{-}F}$) holds for 0-1-2-valued functions is open."*
- **Candidate Claims (`PROOF.md`):**
  1. **Theorem 1:** $\mathrm{UP} = \mathrm{coUP} \iff \mathrm{CLU\#P}_{\mathrm{free}} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} = \mathrm{CLU\#P} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \iff \mathrm{CLU\#P}_{\mathrm{free}} \cap \{1,2\}\text{-F} \subseteq \mathrm{CLU\#P}_{\mathrm{circular}} \iff \mathrm{CLU\#P}_{\mathrm{free}} \cap \{0,\dots,k\}\text{-F} = \mathrm{CLU\#P} \cap \{0,\dots,k\}\text{-F}$ ($\forall k \ge 2$) $\iff \mathrm{CLU\#P}_{\mathrm{free}} = \mathrm{CLU\#P} = \mathrm{CLU\#P}_{\mathrm{circular}}$, relativizing to every oracle $O$.
  2. **Theorem 2:** Recursive separating oracle $A$ ($\mathrm{UP}^A \neq \mathrm{coUP}^A$) vs. collapsing oracle $B = \mathrm{TQBF}$ ($\mathrm{UP}^B = \mathrm{coUP}^B = \mathrm{PSPACE}^B$).

## Sources Searched & Exact Queries

1. **Local Watchlist / Competing AI Repos (`.venv/bin/python tools/novelty_grep.py --all`):**
   - Queries across `1,926` files (`watch/WATCHLIST.md`, `watch/snapshots/` incl. `1,873` cataloged GitHub repos / `1,617` snapshots, ECCC `352`, HexagonMath `1,901`, Papex `21`): `"0509060"`, `"CLU#P"`, `"cluster"`, `"0-1-2-valued"`, `"Kosub"`, `"clusp"`, `"cluster-free"`.
   - Result: `0` matches.
2. **IsItSolved (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `"Kosub"`, `"0509060"`, `"Cluster"`, `"0-1-2"`.
   - Result: `0` matching claims/reports (`Cluster` hits are random-cluster percolation / $k$-median / Erdős #1093; `0-1-2` hits are sorting/cap-set/ramsey/etc.).
3. **LeftToSolve (`lefttosolve.com/api/problems?q=...`):**
   - `"Kosub"` (`0`), `"0509060"` (`0`), `"Cluster Computing"` (`1` unrelated Lanczos hit), `"CLU#P"` (`68` unrelated random-cluster/quiver hits). `0` overlaps.
4. **GitHub Discovery (`gh search repos` & `gh search code`):**
   - Queries: `"0509060"`, `"Cluster Computing and the Power of Edge Recognition"`, `"CLU#P"`.
   - Result: `0` complexity/proof repos.
5. **ECCC (`watch/snapshots/eccc-2026-index.md` + `eccc.weizmann.ac.il/search`):**
   - Local 2026 ECCC index & live ECCC search (`Kosub`, `Edge+Recognition`, `CLU`): `0` matches.
6. **arXiv (`arxiv.org/search` & `arxiv.org/abs/`):**
   - `"Edge+Recognition+Hemaspaandra"` (`cs/0509060`), `"Cluster+Computing+Kosub"` (`cs/0509060`, `cs/0502058`), `"0-1-2-valued+CLU"` (`0`), `"Hemaspaandra+Kosub+UP+coUP"` (`0`).
   - Fetched `tools/.arxiv_cache/pdf/cs_0606009.pdf` (Faliszewski–Hemaspaandra, *The consequences of eliminating NP solutions*) and inspected its PDF streams (`91,401` extracted chars; `0` hits for `CLU`/`0-1-2`/`Kosub` in decoded literal stream search).
7. **Crossref & OpenCitations (`10.1016/j.ic.2007.02.001` & `10.1016/j.cosrev.2008.02.001`):**
   - `10.1016/j.ic.2007.02.001` (*Inform. Comput.* 205(8):1274–1293, 2007, same title *"Cluster computing and the power of edge recognition"*): `1` OpenCitations citer (`10.1016/j.cosrev.2008.02.001`, Faliszewski–Hemaspaandra 2008 *Comput. Sci. Rev.*).
   - `10.1016/j.cosrev.2008.02.001` itself has `1` OpenCitations citer (`10.23638/lmcs-16(1:9)2020` / `10.1109/lics.2017.8005150`, *Descriptive Complexity for Counting Complexity Classes*, orthogonal).
   - Also verified `10.1145/3695887.3695893` (Ben Lee Volk, *SIGACT News Complexity Theory Column*, 2024).
8. **Web Search (`search_web`):**
   - Queries covering `"Cluster Computing and the Power of Edge Recognition" "0-1-2" OR "Theorem 6.3" OR "UP" "coUP"`, `"CLU#P" OR "Cluster#P" "0-1-2" OR "circular" "Kosub" OR "Homan" OR "Hemaspaandra" 2007..2026`, `site:rit.edu OR site:uni-konstanz.de OR site:sciencedirect.com`, `"The consequences of eliminating NP solutions"`, and `"0-1-2-valued" "CLU#P"`.
   - Result: Journal version *Inform. Comput.* 205(8) (2007) retains the identical title and abstract as `arXiv:cs/0509060v1` (2005); no follow-up paper resolving the `0-1-2`-valued `CLU#P_free` vs. `CLU#P` problem was found.

## Near-Misses Found & Why They Do Not Settle the Target

- **Hemaspaandra–Homan–Kosub (`arXiv:cs/0509060v1` Theorems 6.1–6.3):** Proves $\mathrm{UP} = \mathrm{coUP} \implies \mathrm{CLU\#P}_{\mathrm{free}} = \mathrm{CLU\#P} = \mathrm{CLU\#P}_{\mathrm{circular}}$, $\mathrm{CLU\#P}_{\mathrm{free}} = \mathrm{CLU\#P}_{\mathrm{circular}} \implies \mathrm{UP} = \mathrm{coUP}$ (using unbounded-range `CLU#P_free` functions), and unconditionally settles `0-1-F` (`Theorem 6.3`), leaving `0-1-2-F` explicitly open.
- **Hemaspaandra–Homan–Kosub–Wagner (`cs/0502058` / *SICOMP* 2007) & Faliszewski–Hemaspaandra (`cs/0606009` / *Comput. Sci. Rev.* 2008):** Precursor paper defining `CL#P` / interval sizes (`cs/0502058`) and survey on ambiguity elimination (`cs/0606009`), neither settling `0-1-2`-valued `CLU#P_free` vs. `CLU#P`.

## What Was Not Covered

- The published Elsevier *Information and Computation* 205(8):1274–1293 (2007) PDF (`DOI:10.1016/j.ic.2007.02.001`) is behind an Elsevier paywall and no open institutional postprint was surfaced on `rit.edu` or `uni-konstanz.de`, so whether §6 of the 2007 journal version modified the `0-1-2`-valued open problem relative to `arXiv:cs/0509060v1` could not be directly verified from the journal PDF.
- `cs/0606009.pdf` literal-string extraction via `zlib` (`pdftotext`/`pypdf` unavailable) may split kerned tokens in PDF text streams; S2/Volk 2024 full text was not downloaded.
