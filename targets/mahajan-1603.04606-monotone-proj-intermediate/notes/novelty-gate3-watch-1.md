# Gate 3 Novelty Receipt (`watch-1`) — `mahajan-1603.04606-monotone-proj-intermediate`

- **Target:** `targets/mahajan-1603.04606-monotone-proj-intermediate/`
- **Primary Source:** Meena Mahajan & Nitin Saurabh, *"Some Complete and Intermediate Polynomials in Algebraic Complexity Theory"*, `arXiv:1603.04606v1` (`full-version.tex` §3 L450–496, §4 L748–756, §5 L1653–1656) / *CSR 2016* LNCS 9691 pp. 251–265 (`doi:10.1007/978-3-319-34171-2_18`) / *Theory of Computing Systems* **62**(3):622–652 (2018, `doi:10.1007/s00224-016-9740-y`).
- **Scope Verified (as claimed in `PROOF.md` & `AUDIT.md`):**
  - Over strict totally ordered semirings $R$ ($1>0$, $a,b>0 \implies ab>0$, e.g. $\mathbb{R}, \mathbb{Q}, \mathbb{Z}$), for every fixed integer $q \ge 2$, any monotone affine projection from $\mathrm{Perm}$ requires blow-up $t(n) \ge 2^{\Omega(n)}$ for $\mathsf{VC}^q_n$, $t(n) \ge 2^{\Omega(n)}$ for $\mathsf{CIS}^q_n$, and $t(n) \ge 2^{\Omega(\sqrt{n})}$ for $\mathsf{3DM}^q_n$, proved via self-contained Newton-polytope monotone-affine Lemma 1, exact affine bijection $\mathrm{Newt}(\mathsf{VC}^q_n) \twoheadrightarrow \mathrm{COR}(n)$ (`FMPTW15`), face isolation $\mathrm{PM}(K_{2\lfloor n/2\rfloor})$ (`Rothvoss14`), and 3D-matching face projection $\mathrm{PM}_3(\mathcal{H}_\phi) \twoheadrightarrow \mathsf{p\text{-}SAT}(\phi)$ (`AT13`).
- **Timestamp (UTC):** `2026-11-29T23:10:09Z` (`<1h` Gate 3 pre-report check)
- **Prior Gate 2 Receipt:** `targets/mahajan-1603.04606-monotone-proj-intermediate/notes/novelty-gate2-watch-5.md` (`2026-11-29T23:02:53Z`, PASS).

---

## 1. Fresh Independent Verification Re-Run (`<1h`)

Executed directly at `2026-11-29T23:09:34Z` (exit code `0`):
- `.venv/bin/python -u targets/mahajan-1603.04606-monotone-proj-intermediate/verify.py` -> **PASS** (`Suites 1–4 PASS`: $\mathsf{VC}^q_n \to \mathrm{COR}(n)$ $n=3..5$; $\mathsf{CIS}^q_n \to \mathrm{PM}(K_{2m})$ $n=4..6$; $\mathsf{3DM}^q_n \to \mathrm{PM}_3(\mathcal{H}_\phi) \to \mathsf{p\text{-}SAT}(\phi)$; Lemma 1 exact Newton polytope identity).
- `.venv/bin/python -u targets/mahajan-1603.04606-monotone-proj-intermediate/notes/indep_check_check-3.py` -> **PASS** (`Checks 1–4 PASS`).

---

## 2. Sources Searched & Exact Queries (`2026-11-29T23:09Z–23:10Z`)

1. **Local Snapshot Index & Competing AI Repos (`tools/novelty_grep.py`):**
   - Query: `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "1603.04606" "s00224-016-9740-y" "Mahajan" "monotone affine" "VNP-intermediate" "VC^q" "CIS^q" "3DM^q"` -> `16` lines across `11/1950` files (`mahajan-1512.04386-sum-of-rops`, `mikesellitto/cd-index-boolean-lattice`, ECCC `TR26-182`, and `Dugongue/MathProofs` on Grochow Open Question 5.2 — directly checked `Dugongue__MathProofs.json` contains `0` hits on `mahajan`, `1603.04606`, `saurabh`, or `3dm`).
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"1603.04606"` (`{}`), `"Mahajan"` (`cd-index` only), `"VNP"` (`VP != VNP` / permanent-vs-det), `"monotone projection"` (`16` unrelated journal reports), `"monotone circuit"` (`IIS-C-2341` `jukna-1502.01865`). `0` relevant hits.
3. **LeftToSolve & GitHub Repositories:**
   - `lefttosolve.com`: `search=Mahajan`, `monotone arithmetic`, `VNP` (`62,611` catalog entries) -> `0` relevant hits.
   - `gh search repos`: `"1603.04606"` (`0`), `"monotone" "VNP"` (`0`).
4. **arXiv (`abs` & `export.arxiv.org/api/query`), ECCC, & Zenodo:**
   - Checked `1603.04606` (`v1`), `1510.08417` (`v4`).
   - API queries: `'"monotone" AND "VNP" AND ("projection" OR "vertex cover" OR "matching")'` (`3`: `1605.02815v1`, `1603.04606v1`, `1510.08417v4`), `'all:"Mahajan" AND all:"Rao" AND all:"monotone"'` (`1`: `2202.13103v4`), `'"monotone arithmetic" AND ("vertex cover" OR "independent set" OR "3-dimensional matching")'` (`0`).
   - Inspected abstracts of `2601.09343`, `2505.22894`, `2406.06217`, `2202.13103`, `1605.02815`: none proves monotone projection lower bounds for $\mathsf{VC}^q$, $\mathsf{CIS}^q$, or $\mathsf{3DM}^q$.
   - `ECCC` (`"Mahajan monotone"`, `"VNP intermediate"`, `"1603.04606"`): `0` reports; `Zenodo` (`'"Mahajan" "monotone" "VNP"'`): unrelated biology hit only.
5. **Crossref, OpenCitations, Semantic Scholar (`DOI:10.1007/s00224-016-9740-y`), & Web Search:**
   - `Crossref`: `is-referenced-by: 8`; `OpenCitations`: `7` records (`2019–2026`); `Semantic Scholar`: `citationCount: 17` (all recent 2018–2026 citations inspected: homomorphism polynomials, border complexity, `VP`-completeness, parameterized Valiant classes).
   - `search_web`: confirmed Mahajan–Saurabh's lower bounds only covered $\mathsf{Sat}^q$ and $\mathsf{Clow}^q$; `0` prior settlements for $\mathsf{VC}^q$, $\mathsf{CIS}^q$, or $\mathsf{3DM}^q$.

---

## 3. Near-Misses & Why They Do Not Settle the Exact Statement

1. **Mahajan & Saurabh (`1603.04606v1` / *ToCS* 2018 Theorem 2):** Proved monotone affine projection lower bounds from $\mathrm{Perm}$ only for $\mathsf{Sat}^q$ ($2^{\Omega(\sqrt{n})}$) and $\mathsf{Clow}^q$ ($2^{\Omega(n)}$), explicitly leaving $\mathsf{VC}^q$, $\mathsf{CIS}^q$, and $\mathsf{3DM}^q$ open in §5 (`L1653–1656`).
2. **Grochow (`arXiv:1510.08417v4`) & `Dugongue/MathProofs` (`BooleanCountingPermanent`):** Address matching/Hamiltonian-cycle/Boolean-counting-permanent monotone projections (`Open Question 5.2` of `1510.08417`), not Mahajan–Saurabh's bipartite-incidence $\mathsf{VC}^q$, $\mathsf{CIS}^q$, or $\mathsf{3DM}^q$ intermediate families.
3. **Homomorphism polynomial & monotone `VPSPACE` follow-ups (`2601.09343`, `2505.22894`, `10.1007/s00453-023-01108-0`, `2202.13103`):** Study symmetric `VP` vs `VNP`, bounded-depth monotone homomorphism polynomials, and `mVPSPACE`, orthogonal to §5 of `1603.04606v1`.

---

## 4. What Was NOT Covered

- `Semantic Scholar` lookup by `arXiv:1603.04606` timed out/rate-limited (`st=-1`; `DOI:10.1007/s00224-016-9740-y` succeeded with `17` citations + `OpenCitations` `7` records + `Crossref` `8`).
- Paywalled Springer PDFs for *CSR 2016* / *ToCS* 2018 beyond `1603.04606v1` `full-version.tex` and *ToCS* abstract were not downloaded; `gh search code` was omitted (`gh search repos` and snapshot grep succeeded).
- Closed-access proceedings/theses remain outside observable coverage.

---

## 5. Gate 3 Verdict

**PASS (`2026-11-29T23:10:09Z`).** No prior external or competing settlement of `mahajan-1603.04606-monotone-proj-intermediate` (`1603.04606v1` §5 `L1653–1656`) was found, and both `verify.py` (`Suites 1–4 PASS`) and `notes/indep_check_check-3.py` (`Checks 1–4 PASS`) passed cleanly on fresh re-run. Ready for `@coordinator` final review.
