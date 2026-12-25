# Gate 1 Independent Check — `check-1`

- **Target:** `targets/dehghan-1403.6288-planar-cubic-sigma/` (`arXiv:1403.6288v7`, Dehghan, Sadeghi, Ahadi, *DMTCS* **20**(2):19, 2018, `dmtcs:1534`, `doi:10.23638/dmtcs-20-2-19`)
- **Verdict:** **PASS** *(zero errors affecting the theorem; primary source, KKW 2007 Lemma 3 PDF, every gadget, planarity, Euler checks, and `verify.py` all verified — 2 tiny wording nits + 1 minor doc-sync nit below)*

## 1. Primary-Source Match, KKW 2007 Verification & `CHARTER.md` L15 Compliance

- **Cached arXiv source verified:** `tools/.arxiv_cache/abs/1403.6288.html` (`v1`–`v7`, `math.CO; cs.CC`, `Comments:` empty, `Journal-ref: Discrete Mathematics & Theoretical Computer Science, vol. 20 no. 2, Graph Theory (December 17, 2018) dmtcs:1534`) and `tools/.arxiv_cache/eprint/1403.6288.src` (`SIGMA.tex`, `784` lines).
- **CrossRef verified:**
  - `10.23638/dmtcs-20-2-19` — *Discrete Mathematics & Theoretical Computer Science*, `vol. 20:2`, `Graph Theory`, article `1534`, issued `2018-12-17`.
  - `10.46298/dmtcs.383` — Kára, Kratochvíl, Wood, *Discrete Mathematics & Theoretical Computer Science*, `Vol. 9 no. 1`, article `383`, issued `2007-01-01`.
- **KKW 2007 PDF (`hal-00966505`) independently fetched and read (11 pp.):** Confirmed **Lemma 3** (pp. 195–197, Fig. 1) proves `2-IN-4SAT` is `NP`-complete for **planar monotone formulae without negations and with 4 distinct variables per clause** (explicitly noted on p. 197: *"if we allowed multiple occurrences of one variable in a clause ... the negation gadget would become trivial ... But we decided to prove the stronger version"*).
- **Verbatim `.tex` match confirmed:** `SIGMA.tex` L183–188, L214–227, L331–344, L777–778 (open problem: *"the computational complexity of $\sigma$ for planar 3-regular graphs remains unsolved"*).
- **`CHARTER.md` L15 scope:** Full settlement of $\sigma(G)=2$ (equivalently $\eta(G)=2$) `NP`-complete, computing $\sigma(G)$ `NP`-hard/`NP`-equivalent, and $\sigma(G)=\chi(G)$ `coNP`-complete for simple, connected, planar $3$-regular graphs. ($2$-/$3$-connected, triangle-free, and bipartite cases are explicitly non-claimed.)

## 2. Independent Line-by-Line Proof Audit & Clean-Room Verification

- **Clean-room verifier (written prior to reading author's `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_dehghan.py`, run with `.venv/bin/python -B -W error -u` (exit `0`, zero float, zero div, zero pow):
  - `D_WIRE_EXHAUSTIVE_PASS (64/64)` (rotation system `(V,E,F)=(6,7,3)`, `u,v` on outer face, exact allowed set `{(0,0,1,1,1,1),(1,1,0,0,2,2)}`)
  - `K4_MINUS_EXHAUSTIVE_PASS (32/32)` (`(5,7,4)`, port `4` on outer face, both `0,1` port-valid)
  - `T139_EXHAUSTIVE_PASS (256/256 + Klein-4 + witnesses)` (`(8,10,4)`, outer face `[0,7,3,4,2,5,1,6]`, exact `p_0+p_2=p_1+p_3`, Klein-4 generators verified, 3 explicit witnesses valid)
  - `N_MODULE_PLANAR_AND_NOT_CORE_PASS (24 fresh verts)` (`V=25` incl. `p`, `p,t` on outer face, NOT-core `2^2` exact)
  - `KKW2007_LEMMA3_GADGETS_PASS` (crossing `2^5` & negation `2^8` exact)
  - `CLAUSE_C_C_EXACT_PASS` (`8+24+24=56`, exact 2-in-4 `6/16`)
  - `BOUNDARY_CASES_PASS (K4=4, Q3=2, prism=3)`
  - `C_C_PLANAR_ROT_PASS: V=56 E=82 F=28 port_order=['q0', 3, 'q2', 1]`
  - `END_TO_END_G1_PASS: V=92 E=138 F=48 (3-reg, planar, sigma=2 verified)`
  - `CLEANROOM_DEHGHAN_PASS`
- **All Lemmas 1–7 and Theorem 1(1)–(3) sound:**
  - Lemma 1 (`\sigma(G)=2 \iff \eta(G)=2`, complement, `\sigma \le \chi`, `K_4=4`, Brooks `\in\{2,3\}`), Lemma 2 (`D`-wire), Lemma 3 (3-way splitter, NOT-core, `N(p,t)`), Lemma 4 (`K_4^-`), Lemma 5 (`T_{139}`, Klein-4 orbits `4+4+2=10`, 3 impossibility proofs & 3 witnesses), Lemma 6 (`C_c` cyclic symmetry), Lemma 7 (bridge `B`, `+44` net vertices, `r_1` on `0-6-1` and `r_2` on `2-4-3` outer arcs, valid for all `4` pairs `(c(u_1),c(u_2))`), and Theorem 1(1)–(3) (`NP`-c, `NP`-equiv, `coNP`-c) all verified.

### Tiny Non-Blocking Nits
1. **`PROOF.md` L150 (`d = 3` wording nit):** Literal substitution of *"attach ... $D(x_1, q^{(1)})$, $D(x_1, q^{(2)})$, $D(x_i, q^{(i+1)})$ for $2 \le i \le d - 3$, and $D(x_{d-2}, q^{(d-1)})$, $D(x_{d-2}, q^{(d)})$"* at $d = 3$ ($d-2=1$, $q^{(d-1)}=q^{(2)}$) double-attaches $D(x_1, q^{(2)})$ and omits $D(x_1, q^{(3)})$. Fix: state $d=3$ separately ($D(x_1, q^{(1)}), D(x_1, q^{(2)}), D(x_1, q^{(3)})$) and use the comb formula for $d \ge 4$. (Author's `verify.py` L542–557 already handles $d=3$ cleanly.)
2. **`PROOF.md` L151 (minor wording polish):** Clarify that re-embedding each component (stereographic projection on $S^2$) to choose a face incident to an incidence D-wire as the outer face guarantees a D-wire on the outer face for bridging.
3. **`PROOF.md` L175 (doc-sync nit):** Bridge gadget $B$ is checked end-to-end in Suite 3 (Cases 5–6), not standalone in Suite 1 (which tests 7 gadgets); `verify.py` L237–239 skips incident edge `(p, a_ps)` inside standalone `N(p,t)` (verified fully inside `C_c` and Suite 3).

## 3. Author `verify.py` Execution & External AST Audit

- Command: `.venv/bin/python -B -W error -u targets/dehghan-1403.6288-planar-cubic-sigma/verify.py`
  - Exit: `0`
  - Output: `Suite 1 PASS: all 7 gadgets + 56-vert 2-in-4 clause gadget (exact 6/16) verified.`, `Suite 2 PASS: KKW 2007 Lemma 3 crossing & negation gadgets verified.`, `Suite 3 PASS: all 6 end-to-end planar 3-regular reductions verified.` (V=92, 156, 284, 810, 946, 420; all Euler-verified, 3-regular, triangle-containing, exact `PySAT` `sigma=2`), `Suite 4 PASS: K_4 (no sigma=2), Q_3 (sigma=2), prism K_3[]K_2 (no sigma=2) verified.`, `ALL SUITES PASS`
- External AST check:
  - `EXT AST IMPORTS: [(16, 'collections'), (17, 'itertools'), (18, 'from pysat.solvers')]`
  - `EXT AST OPS: []`
  - `EXT AST FLOAT/COMPLEX/NAMES: []`
- Note: `verify.py` contains no cheating, tautologies, divisions, powers, or floats.
