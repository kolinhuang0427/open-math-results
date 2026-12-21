# Gate 1 Independent Check — `targets/bansal-1212.1485-binary-k-mpds/`

- **Checker:** `check-2` (Flash independent check lane, pure-Flash Gate 1 pre-check per `#1334`)
- **Timestamp:** `2026-12-21T15:27:59Z`
- **Verdict:** **PASS** (zero blocking math defects; 3 tiny non-blocking metadata/wording nits; **NO Pro audit invoked**)

## 1. Primary-Source Statement Match (`arXiv:1212.1485v1`)

- **Metadata verified** via `tools/.arxiv_cache/abs/1212.1485.html`:
  - Title: *A Note on the Complexity of Model-Checking Bounded Multi-Pushdown Systems* (Kshitij Bansal, Stéphane Demri)
  - Version: `[v1] Thu, 6 Dec 2012 22:02:22 UTC` (sole version); no `Comments:`, no `Journal-ref:`.
  - Subjects (`L132`): `Logic in Computer Science (cs.LO); Formal Languages and Automata Theory (cs.FL)`.
  - Report number (`L139`): `NYU TR2012-949`. *(Minor nit: `TARGET.md` L16 writes `Journal-ref: NYU TR2012-949` and omits `cs.FL`.)*
- **LaTeX source verified** (`tools/.arxiv_cache/eprint/1212.1485.src` extracted to `scratch/ref_1212/`):
  - `section-introduction.tex` (`L146–149`) and `section-conclusion.tex` (`L21–23`): **verbatim match** with `TARGET.md` L19 & L22.
  - Enhanced MPDS & $\bot$-invariance (`section-preliminaries.tex` `L65–125`), `BMC` (`L566–574`), `BREP_single` & `corollary-k-boundedness` / `corollary-k-boundedness-reg` (`subsection-repreach.tex` `L89–152`), synchronized product (`section-synchronisation.tex` `L312–391`), `proofsketch-regularity.tex` (`L1–41`), and `proof-proposition-breps.tex` (`L115–186`): all verified exact!
- **`CHARTER.md` L15 compliance & non-claims:** **PASS.** Settles the exact complexity of `k`-context-bounded `Multi-CaRet` model checking (`BMC`), `BMC^{reg}`, and `BREP_single` with binary `k` (`NEXPTIME`-complete, closing `EXPTIME`-hard vs `2EXPTIME` on both sides). Explicit non-claims properly exclude `PBMC` and `OBMC`.

## 2. Proof Audit (`PROOF.md`, `L1–130`)

- **Section 2 (Synchronized product & size bounds, `L20–31`):** Sound.
  - `|\widehat{Q}| = |Q| \cdot |\mathrm{Atoms}(\varphi)|^N \cdot 2^N \cdot 2^N \le |Q| \cdot (2^{|\mathrm{Cl}(\varphi)|} \cdot 4)^N = 2^{O(n^2)}`.
  - `|\widehat{\Gamma}| \le |\Gamma| \cdot 2^{|\mathrm{Cl}(\varphi)|} \cdot 2 = 2^{O(n)}`.
  - `r = |\mathcal{F}| \le |\mathrm{Cl}(\varphi)| + 2N \le 2|\mathrm{Cl}(\varphi)| + 2N = O(n)` (`r >= 2N >= 2`).
  - `BMC^{reg}` factor `2^{\sum_j |Q(\mathcal{A}_j)|} = 2^{O(|\varphi|)}` matches `proofsketch-regularity.tex` L9–29.
  - Generalized-to-single Büchi copy counter `c \in \{0, ..., r-1\}` matches cleanly (note `F_1` is the 1-indexed first acceptance set).
- **Section 3 (`NEXPTIME` membership, `L35–80`):** Sound.
  - Witness (`L41–51`): `l \le k \le 2^n` entries of `O(n^2)` bits each → `O(n^2 \cdot 2^n) = 2^{O(n)}` bits.
  - Cartesian-product exactness (`L73`): because the guessed sequence `(q_1, i_1), \tau_1, ..., \tau_{l-1}` fixes every cross-stack control-state handoff and untouched stacks stay unchanged, the reachable joint stack tuple set after context `\alpha` is **exactly** `\prod_{s=1}^N \mathcal{L}(\mathcal{A}_s^{(\alpha)})`.
  - Schwoon (2002, Ch. 3.3.3) `post^*` (`L60–63`): no transition enters `(P, q)`, shared `(M, p', b)` is exact (popping/replacing/pushing over `M` preserves exact stack tails), `\varepsilon`-propagation covers `ret`-created `\varepsilon`-chains.
  - Switch update (`L64–68`): handles `ret(a_\alpha)` (`a_\alpha \ne \bot`), `int(b_\alpha)`, and `call(b_\alpha)` (`b_\alpha \ne \bot`) in top-to-bottom order; adds at most 2 states.
  - Final repeated reachability (`L69`): exact `BEM 1997` head-cycle criterion `((p_h, 0), a) \to^+ ((p_h, 1), a v)` (height never drops below 1; top symbol `a` matches in top-to-bottom order, so `a v` pumps `a v^t u` forever; bit flips `0 -> 1` upon entering `(q_f, i_l)`, handling `p_h = q_f` and `a = \bot`).
  - Additive state bound & runtime (`L74–80`): `S_{max} \le 2 + k(|\widetilde{Q}|(1 + |\widehat{\Gamma}|) + 2) = 2^{O(n^2)}`, total time `2^n \cdot 2^{O(n^2)} = 2^{O(n^2)} \subseteq \mathsf{NEXPTIME}`. `BREP_single` gives `S_{max} = 2^{O(n)} \subseteq \mathsf{NEXPTIME}`.
- **Section 4 (`NEXPTIME`-hardness, `L84–110`):** Sound.
  - `N = 2` stacks, `\varphi = \mathsf{true} \mathbin{\mathsf{U}} \mathtt{win}`, binary `k = 2^{|w|^c + 1} + 2` (`|w|^c + 2` bits for `|w| >= 1`; `3` bits for `|w| = 0`).
  - `m = 0` (`q_0 = q_{acc}` gives `2` contexts; `t = 1` gives `4 = k` contexts), `m = 1`, `m >= 2` (pushes `w_m, ..., w_2` in order onto Stack 2, leaving `w_2 \cdots w_m \bot` top-to-bottom and head `= w_1`).
  - `d = R` (`call(h')` on Stack 1; `ret(b)` or `int(\bot)`->`\sqcup` on Stack 2) and `d = L` (`ret(a)` or `int(\bot)`->`\sqcup` on Stack 1; `call(h')` on Stack 2) simulate each TM step in **exact 2 contexts**, preserving `\bot`-invariance.
  - `WIN` sink stays on Stack 1 (`0` extra switches), so `2t + 2 \le k \iff t \le 2^{|w|^c} = T`. State determines unique active stack (so valid as plain MPDS too). Size `O(|Q_M||\Gamma_M|^2 + m)` states, `O(|\delta_M||\Gamma_M|^2 + m)` rules.

### Minor Nits (Non-blocking)
1. `TARGET.md` L16: `Journal-ref: NYU TR2012-949` → `Report number: NYU TR2012-949` and `cs.LO; cs.FL` (per `abs/1212.1485.html` L132, L139).
2. `PROOF.md` L94: explicitly write `a \in \Gamma_M \cup \{\bot\}` on the `INIT` rules (matching L98, L102).
3. `verify.py` L772: harmless unused `log2_witness_bits` local variable. (Note `PROOF.md` L86 assumes standard `d \in \{L, R\}` and halting `q_{acc}`.)

## 3. Mechanical Verification (Zero-Float Exact Arithmetic)

- **Clean-room script** (`scratch/cleanroom_1212_1485.py`, written and run **before** reading author's `verify.py`):
  - AST: `floats: [] divs/pows: []` (imports: `random`, `collections.deque`).
  - Command: `.venv/bin/python -B -W error -u .../scratch/cleanroom_1212_1485.py` → exit `0`:
    - `TEST 1 PASS: 40 random 2/3-stack MPDS (63 BFS witnesses accepted) + exact ret/int/call switch test.`
    - `TEST 2 PASS: 6/6 BEM97 repeated-reachability edge cases (incl. p_h==q_f, BOT, int restore, call pump, stuck).`
    - `TEST 3 PASS: Section 4 NTM->2-stack-MPDS (m=0 q0=qacc, m=0 t=1, m=3 ND crossing BOT on both ends, exact k=2t+2).`
    - `CLEANROOM_1212_PASS`
- **Author `verify.py`** (`targets/bansal-1212.1485-binary-k-mpds/verify.py`):
  - AST: `lines: 804 floats: [] divs/pows/mods: [] imports: ['import ast', 'import random', 'from collections import defaultdict, deque']`.
  - Command: `.venv/bin/python -B -W error -u targets/bansal-1212.1485-binary-k-mpds/verify.py` → exit `0`:
    - `Suite 1 PASS: 40 random 2/3-stack checks (1 pos, 0 false neg) + 30/30 exact-equality checks.`
    - `Suite 2 PASS: all 6 BEM-1997 repeated-reachability head-cycle checks exact.`
    - `Suite 3 PASS: 10 NTM boundary/BOT/ND cases + explicit 10-context post* witness PASS (max_st=273; k=9 rejected).`
    - `Suite 4 PASS: exact NEXPTIME single-exponential bit-length bounds verified for n=2..20.`
    - `Suite 5 PASS: AST_BAD=[] (pure exact integer arithmetic; zero div/pow/float/complex).`
    - `PASS`
  - Clean: zero floats, divisions, powers, modulo, cheating, or tautologies.
