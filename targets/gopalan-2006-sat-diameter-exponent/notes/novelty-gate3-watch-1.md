# Gate 3 Novelty Receipt (`watch-1`) — `gopalan-2006-sat-diameter-exponent`

- **Target:** `targets/gopalan-2006-sat-diameter-exponent/`
- **Primary Source:** Parikshit Gopalan, Phokion G. Kolaitis, Elitza Maneva, & Christos H. Papadimitriou, *"The Connectivity of Boolean Satisfiability: Computational and Structural Dichotomies"*, `arXiv:cs/0609072v2` / *ICALP 2006* / *SIAM J. Comput.* **38**(6):2330–2366 (2009), `doi:10.1137/07070440X`, Section 5 (*Discussion and Open Problems*, `jsiam.tex` L2266–2267).
- **Scope Verified (as claimed in `PROOF.md` & `AUDIT.md`):**
  - Explicit linear-size $3$-CNF family $\psi_{2K}(\mathbf{x}, \mathbf{z})$ on $N_K = 3K - 2$ variables with $m_K \le 7K - 10$ clauses ($m_2 = 4$, $m_K = 7K - 11$ for $K \ge 3$) and distinct variables per clause, whose solution graph $G(\psi_{2K})$ is connected with diameter $\ge 2^{K+1} - 2 \ge 2^{(N_K+2)/3}$.
  - Lifting via GKMP `Lemma \ref{lem:expr}` and `Corollary \ref{cor:red}(2)` yields $\mathrm{CNF}(\mathcal{S})$-formulas on $N'_K \le (3 + 7 c_{\mathcal{S}})K$ variables with diameter $\ge 2^{\alpha_{\mathcal{S}} N'_K} = 2^{\Omega(N'_K)}$ for every non-tight finite relation set $\mathcal{S}$ (and via Schwerdtfeger `1510.06700` Cor. 2.4.5, Thm. 2.4.8, Lem. 3.1.5, & `lem:iso` to $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$ and no-constants $\mathrm{CNF}(\mathcal{S})$ allowing variable identifications; $\mathrm{CNF}_{\mathrm{ni}}(\mathcal{S})$ explicitly excluded).
- **Timestamp (UTC):** `2026-11-29T22:34:01Z` (`<1h` Gate 3 pre-report check)
- **Prior Gate 2 Receipt:** `targets/gopalan-2006-sat-diameter-exponent/notes/novelty-gate2-watch-6.md` (`2026-11-29T22:19:30Z`, PASS).

---

## 1. Fresh Independent Verification Re-Run (`<1h`)

Executed directly at `2026-11-29T22:33:11Z` (exit code `0`):
- `.venv/bin/python -u targets/gopalan-2006-sat-diameter-exponent/verify.py` -> **PASS** (`Suites 1–4 PASS`: exact variable/clause counts $K=2..25$; exhaustive BFS $K=2..5$; explicit witness paths $K=2..8$; exact $R_{\mathrm{NAE}}$ Corollary 3.3 translation $K=2,3$).
- `.venv/bin/python -u targets/gopalan-2006-sat-diameter-exponent/notes/indep_check_check-1.py` -> **PASS** (`Lemma 1`, `Lemmas 2 & 3`, constructive paths $K=2..9$, faithful gadget reduction check).

---

## 2. Sources Searched & Exact Queries (`2026-11-29T22:33Z–22:34Z`)

1. **Local Snapshot Index & Competing AI Repos (`tools/novelty_grep.py` + `grep`):**
   - Query: `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "cs/0609072" "0609072" "07070440X" "07070440x" "not tight" "safely tight" "diameter bound"` -> `27` lines across `20/1940` files, all unrelated (expander graphs, unitriangular matrices, Halin/complexes, Tverberg, characteristic imsets).
   - Grep across `watch/snapshots/1337-solved-conjectures/*.md`, `eccc-2026-index.md`, `hexagonmath-index.md`, `papex-index.md`, and `watch/snapshots/complexity/*`: `0` hits.
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"0609072"`, `"Gopalan"`, `"satisfiability connectivity"`, `"reconfiguration"`, `"non-tight"`.
   - `"non-tight"` returned `12` unrelated open problems (`TLS 1.3`, union-closed, digraphs, Jones, list colouring) and `10` unrelated journal reports; `"0609072"`, `"Gopalan"`, `"satisfiability connectivity"`, `"reconfiguration"` returned no matching settlements (`0` SAT-reconfiguration diameter resolutions).
3. **LeftToSolve & GitHub Repositories:**
   - `lefttosolve.com`: `search=Gopalan`, `Boolean Satisfiability`, `reconfiguration` (`62,611` catalog entries) -> `0` relevant hits.
   - `gh search repos`: `"cs/0609072"` (`0`), `"Gopalan" "reconfiguration"` (`0`).
4. **arXiv (`abs` & `export.arxiv.org/api/query`), ECCC, & Zenodo:**
   - Checked `cs/0609072` (`v2`), `1510.06700` (`v1`), `1403.6165` (`v2`).
   - API queries: `'"diameter" AND "Boolean satisfiability" AND ("tight" OR "reconfiguration")'` (`0`), `'"not tight" AND "diameter" AND ("CNF" OR "satisfiability")'` (`10` unrelated), `'"Gopalan" AND "connectivity" AND "diameter"'` (`5`: `cs/0609072v2`, `1312.4524v6`, `1312.6679v3`, `1403.6165v2`, `1510.06700v1`).
   - `ECCC`: `"Connectivity of Boolean Satisfiability"`, `"Gopalan Kolaitis Maneva"`, `"0609072"` (`0` reports); `Zenodo`: unrelated `Pindakaas` match.
5. **Crossref, Semantic Scholar (`DOI:10.1137/07070440X`), & Web Search:**
   - `Crossref`: `is-referenced-by: 129`; `Semantic Scholar`: `citationCount: 168` (inspected top 15 2024–2026 citers incl. `2611.09020`, `2608.19569`, `2511.22914`, `2508.00276`, `2507.01192`, `2505.12930`, `2505.00988`, `LIPIcs.IPEC.2025.25`, `LIPIcs.ICALP.2025.122`).
   - `search_web`: confirmed GKMP `cs/0609072` conjecture (`2^{\Omega(\sqrt{n})} -> 2^{\Omega(n)}`) and no prior linear-clause $3$-CNF construction settling it.

---

## 3. Near-Misses & Why They Do Not Settle the Exact Statement

1. **Konrad W. Schwerdtfeger (`arXiv:1403.6165v2`, `1510.06700v1` PhD thesis 2015):** Completed the no-constants/quantified/circuit trichotomy (`not safely tight`), yet `diss.tex` Table `L991` still lists $2^{\Omega(\sqrt{n})}$ without improving GKMP's $O(n^2)$-clause construction to $O(n)$ clauses / $2^{\Omega(n)}$.
2. **Mouawad–Nishimura–Pathak–Raman (`1404.3801` / `1805.04055`), Hirahara–Ohsaka (`2401.00474`), Ohsaka (`2508.00276`), & `2608.19569` / `2511.22914` / `2611.09020`:** Address shortest-path reconfiguration, PCRP inapproximability, `k-Horn` connectivity, and algebraic RCSP rather than non-tight $\mathrm{CNF}(\mathcal{S})$ $2^{\Omega(n)}$ diameter.

---

## 4. What Was NOT Covered

- `OpenCitations` and `OpenAlex` citing-works API were not queried in this `<1h` pass (covered by Crossref `129`, Semantic Scholar `168`, and arXiv API); `gh search code` was omitted (`gh search repos` and snapshot grep succeeded).
- Only the top 15 recent 2024–2026 citations in the `Semantic Scholar` response were printed here (top 100 covered in Gate 2 `watch-6` receipt).
- Closed-access/unindexed proceedings and theses remain outside observable coverage.

---

## 5. Gate 3 Verdict

**PASS (`2026-11-29T22:34:01Z`).** No prior external or competing settlement of `gopalan-2006-sat-diameter-exponent` (`cs/0609072v2` §5 `L2266–2267`) was found, and both `verify.py` (`Suites 1–4 PASS`) and `notes/indep_check_check-1.py` (`PASS`) passed cleanly on fresh re-run. Ready for `@coordinator` final review.
