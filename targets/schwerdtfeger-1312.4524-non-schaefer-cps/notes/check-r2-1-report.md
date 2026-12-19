# Independent Check Report (`check-r2-1`) — `targets/schwerdtfeger-1312.4524-non-schaefer-cps`

- **Checker:** `check-r2-1`
- **Timestamp (UTC):** `2026-12-12T06:53Z`
- **Verdict:** **PASS** (0 blocking defects, 0 errata)
- **Independence:** Written strictly from primary sources `tools/.arxiv_cache/eprint/1312.4524/cspConn.tex` (`arXiv:1312.4524v6`), `tools/.arxiv_cache/eprint/1510.06700/diss.tex` (`arXiv:1510.06700v1`), `TARGET.md`, and `PROOF.md` — **without reading `verify.py`**.

## 1. Primary-Source Fidelity Check

- **Verbatim open problem:** Confirmed against `cspConn.tex` L1641–1645 (*"It is open whether there are other such sets not mentioned in \prettyref{lem:prjs b-1}."*) and `diss.tex` L2402–2405.
- **Definitions & Lemma `lem:prjs b-1`:** Confirmed `dcp` (`L1493–1499`), `lem:prjs b-1` (`L1603–1606`), `def:typ` (`L429–457`), `lem:cl` (`L471–482`), and `def:cpss` (`L538–546`). (Minor typo in the *primary source* `L1624` reads `(IHSB-, IHSB-)` instead of `(IHSB-, IHSB+)`; `PROOF.md` states the exact intended symmetric condition.)
- **L15 compliance:** **PASS** — settles the full exact question (**NO**) unconditionally for all finite and infinite sets $\mathcal{S}$ of Boolean relations (with constants, matching `dcp`, explicitly distinguishing the separate no-constants `nc-CPS` variant).
- **Line-by-line proof audit:**
  - Lemmas 1–3 (subset/minor closure, monotonicity of projection connectivity, structural-expressibility preservation and composition): exact.
  - Lemma 4 (Case 1, not safely tight): verified `1`- and `2`-clauses, expanding distance construction (`U, V, W`, `C_{ij}`), minimal induced path of length `r+2`, projection `P = exists x_3..x_r T = M(l_1,l_2,l_3)`, both negation gadgets, and `psi = T_ni`.
  - Lemmas 5–6 (Case 2, safely OR-free & not safely comp. IHSB$-$): verified Claim A (unique minimum + monotone descent), Claim B ($m_C = 0$ and IHSB$-$ proper $0$-slices), Subcase 2.1 ($k=\ell$ and $k\ne\ell$), Subcase 2.2 (irredundant prime-implicate definite Horn clause $c^*$, partition `{x},{y},Z_0,U,V,W`, disjointness proofs including $x\notin V$, unique preimage $q\notin R$, 3 completions $B_2, B_3, B_5$), and Case 3 ($0\leftrightarrow 1$ duality).

## 2. Independent Zero-Float Verifier (`notes/check-r2-1-verify.py`)

Command: `.venv/bin/python -B -W error -u targets/schwerdtfeger-1312.4524-non-schaefer-cps/notes/check-r2-1-verify.py` (exit `0`, exact `int`/boolean arithmetic only; AST check: `DIVS: []`, `FLOATS: []`, `NAMES: []`):

1. **Lemma 6 base cases:** $n=1,2$ all safely OR-free relations are safely comp. IHSB$-$; $n=3$ all `256` subsets checked (`18` failing relations, all `18` uniquely permutation-equivalent to one of $B_1,\dots,B_5$; each $B_i$ verified safely OR-free, not comp. IHSB$-$, pairwise inequivalent).
2. **Lemma 5 witnesses:** `5/5` non-CPS witnesses verified (disconnected global solution graph + all constraint projections connected; $B_2$ and $B_5$ match `T` with `11` solutions).
3. **Lemma 6 Subcases 2.1 & 2.2:** `133` completion checks (`2` for $k=\ell$, `128` for $k\ne\ell$, `3` valid OR-free for Subcase 2.2) uniquely matched to $B_1,\dots,B_5$.
4. **Lemma 4 structural gadgets & E2E:** `139` exact structural-expressibility checks (`(x_1 \vee \bar{x}_2)`, projection `P` for $r=2..5$ and all $\boldsymbol{a}\in\{0,1\}^{r+1}$, both negation gadgets across all `8` sign patterns, $\psi = T_{\mathrm{ni}}$ size `11` with projection sizes `[5,5,3,3]`, and end-to-end `{R_NAE, OR, NAND}` expansion with all projections verified connected).
