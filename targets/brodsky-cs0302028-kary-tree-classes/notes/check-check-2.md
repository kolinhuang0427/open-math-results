# Independent Check Report (`check-2`): `brodsky-cs0302028-kary-tree-classes`

**Verdict:** `PASS` (Re-verification after fixes in `#1300`)

## 1. Statement Faithfulness (Primary Source vs. `TARGET.md` & `PROOF.md`)
- **Primary source inspected:** `tools/.arxiv_cache/eprint/cs_0302028/body.tex` (`arXiv:cs/0302028v1`, Section 2 `L80–126`, Section 7 `L998–1016`).
- `TARGET.md` (lines 12–22, 30) matches Section 7 (`body.tex` L1004–1010) and Section 2 (`A_0`, $A_i = \{\alpha(v_1,\dots,v_k) \mid v_j \in A_{i-1}\}$, 8 standard initial bases, support $\bigcup_{i \ge 1} A_i$) verbatim. `PROOF.md` §7 (lines 359–362) explicitly documents the open boundaries (including finite-$\mu$ realizability for $\mu \ge 3$ and non-uniform distributions).
- **Fixes verified in `PROOF.md` (`#1293`, `#1300`):**
  - `L158`, `L179`, `L263`, `L360`: finite-$\mu$ upper bound updated to $2^{2^{2^\mu - 2}}$ ($\le 2^{2^{2^\mu}}$).
  - `L263`: Regime-C Type-III $T_0$ fixed to $Z(A_1) = Z_{\mathrm{const}}(S_0)$ (and $\{f \in \mathcal{E}_n : f(0^n) = f(1^n) = 0\}$ on $\{x\}$ for even $\alpha$); `grep -n 'Z(S_0)'` across `PROOF.md` and `TARGET.md` confirms zero stale occurrences.
  - `L332`: binary implication truth table clarified as `0b1101` under LSB-first index $a + 2b$.
  - `L340–341` (Theorem 5(4)–(5)): `{x, \bar{x}, 1}` moved from item 5 ($\mathcal{F}_n$) into item 4 ($F_4^\infty(\{x, \bar{x}\})$, sizes $3, 9, 63$ for $n = 1, 2, 3$), leaving `{x, 0, 1}` and `{x, \bar{x}, 0, 1}` in item 5 ($\mathcal{F}_n$).

## 2. Independent Exact Verification (`notes/indep_check_check-2.py`)
- **Command:** `.venv/bin/python -u targets/brodsky-cs0302028-kary-tree-classes/notes/indep_check_check-2.py`
- **AST check:** `INDEP AST: floats: [] divs: [] float_calls: []` (strictly exact integer/bitmask/set arithmetic, deterministic, no randomness).
- **Result:** Exit code `0`, printed `PASS: all independent exact checks for brodsky-cs0302028-kary-tree-classes passed`:
  - `test_k1_k2_and_implication: PASS` — exhaustive `k=1` (4 connectives) and `k=2` (16 connectives) across all 8 standard bases for $n=1,2,3$ confirm Theorem 1 and exact Theorem 5 class counts (`[4,5,5,5,7,6,6,3]` at $n=1$, `[11,11,11,9,7,9,9,7]` at $n=2$, `[11,11,11,9,9,10,10,7]` at $n=3$); binary implication $\bar{a} \lor b$ verified across all 8 bases at $n=1,2,3$ (matching `{x}` $1,3,13$; `{x,0}`/`{x,1}` $2,6,38$; `{x,\bar{x}}`/`{x,\bar{x},0}`/`{x,\bar{x},1}` $3,9,63$; `{x,0,1}`/`{x,\bar{x},0,1}` $4,16,256$) plus $n=4$ formulas ($123$ vs $471$, and $942$).
  - `test_exhaustive_k3: PASS` — exhaustive $256 \times 8 = 2{,}048$ $k=3$ pairs at $n=2,3$ confirm Theorem 1, Theorem 2 exact Type III/IV formulas (and `P_mu(alpha)` iff `A_1` equivalence), Theorem 3 exact counts ($7$ on `{x,\bar{x},0,1}`, $10$ on `{x,0,1}`, $14$ on `{x,\bar{x}}` at $n=3$, and `[33, 22, 22, 10, 14, 12, 12, 7]`), and period-$2$ witnesses on `{x,\bar{x},0}`/`{x,\bar{x},1}`.
  - `test_lemmas_2_4_and_higher_k: PASS` — Lemma 2.1(1) explicit Type-II realizations of all 6 self-dual subclones; Lemma 4.2 generators and $k=4,5$ Type I/III witnesses; Lemma 4.1 Helly collapse $F_8^2 > \dots > F_8^n = F_8^\infty$ for $n=2..5$ (and $[81,63,63]$ at $n=3$).
  - `test_theorem4_graph_hom_universality: PASS` — exact complete-tree orbits and $\downarrow A_1$ comparisons on $K_2, P_3, C_4, K_3$ ($n=3,4$), $C_5$ vs $C_7$ on `{x}`, cone graphs $C_5+K_1$ vs $C_7+K_1$ on `{x,\bar{x},1}`, and $KG(10,4)$ triangle-free $5$-cycle witness.

## 3. Author `verify.py` Verification
- **Command:** `.venv/bin/python -u targets/brodsky-cs0302028-kary-tree-classes/verify.py`
- **Inspected `Suite 1` lines 222–275:** now explicitly asserts exact binary implication sets across all 8 standard bases (`n=1..3`, and `{x}`, `{x,0}`, `{x,1}` at `n=4`) for both `13` (`0b1101`) and `11` (`0b1011`).
- **AST check:** `VERIFY AST: floats: [] divs: [] float_calls: []`, imports `ast`, `itertools`, `math.comb`, `pathlib.Path` (deterministic, no randomness).
- **Result:** Exit code `0`, printed `PASS` across Suites 1–6.
