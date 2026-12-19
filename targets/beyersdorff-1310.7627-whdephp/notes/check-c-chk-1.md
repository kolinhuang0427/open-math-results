# Blind Independent Check Report — `targets/beyersdorff-1310.7627-whdephp`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T06:52Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`arXiv:1310.7627v2`, 2014-02-17).

- **Conjecture `con:whdephp` (§8.3, L3095–3097):**
  > `For $n \in \NN$ holds $\whardness(\ephp_n) = \hardness(\ephp_n)$.`
- **Theorem `thm:hdephp` (§8.3, L3086–3088, marked `XXX` without proof):**
  > `For $n \in \NN$ holds $\hardness(\ephp_n) = n$ XXX`
- **Definition `def:ephp` & Remark 1 (§8.3, L3058–3080):** Exact 4-clause extension `q^{l-1}_{i,j} <-> q^l_{i,j} v (q^l_{i,l-1} & q^l_{l,j})` for `l in {3..n+1}`, `i in {1..l-1}`, `j in {1..l-2}`, with `q^{n+1}_{i,j} := p_{i,j}`. (Minor source typo `l in [3,n]` in item 1 vs `l in [3,n+1]` in main formula and Remark 1 is transparently noted.)
- **Definitions `def:hd` (L1989–1991) and `def:whd` (L2021–2027):** Exact match for Horton–Strahler tree-hardness `hd(F)` and asymmetric width `whd(F)`.

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Proves `\mathrm{whd}(\mathrm{EPHP}_n) = \mathrm{hd}(\mathrm{EPHP}_n) = n` unconditionally for **all** `n \in \mathbb{N}_0` (covering `con:whdephp` for all `n \in \mathbb{N}`, plus `n = 0`, and proving `thm:hdephp` self-containedly). Zero quantifier/hypothesis drift.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-whdephp/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **Proposition 1 syntactic resolution trees `T_0..T_5`:** every resolution step verified (unique clash, axioms in `PHP^{n+1}_n \subseteq EPHP_n`, root = `\bot`), `hts(T_n) <= n` and `min_leaf_depth(u) <= n` at every node — **PASS**.
- **Base cases `n = 1, 2, 3`:** exact `(n-1)`-resolution saturation certificates built from scratch and verified exhaustively over all clauses of length `\le n - 1` (`|S| = 0, 0, 42`, `\bot \notin S`) — **PASS**.
- **Lemma 1 exhaustive check:** all partial functions `par : {2..n+1} -> {1..n+1} \cup \{\bot\}` for `n = 2` (`16`), `n = 3` (`125`), and `n = 4` (`1,296`) satisfy all clauses of `S_0` and match `prev^{par}_l(b+1) = a <=> M(q^l_{a,b}) = 1` on every variable `q^l_{a,b}` — **PASS**.
- **Lemma 2 (`splice`) + Theorem 1 checks (`n = 4..7`):** `3,016` `(par, phi, i)` runs (including full cycles, self-loops, long chains, random partial functions, and `201` runs containing `V_0^\bot` entries), checking `valid(rho, d)`, `refines`, `|supp(rho)| <= r`, strict lex decrease of `(\sum d, t)` on every `splice` call, `|supp(par')| <= |V_1| + |V_0^+|`, `|B| <= |V_0^\bot|`, `|F \setminus B| >= n - n(\varphi) >= 1`, and `M_{par''}` satisfying `S_0 \cup \varphi \cup \{D_i\}` — **PASS**.
- **Targeted `V_0^\bot` cycle case (`n = 4`, `2->3->4->5->3`, 3 forced 0s):** **PASS**.

## 3. Manual Proof Audit Notes

- **Lemma 0 (`whd(F) <= hd(F)`):** Checked root split `T_1 |- {x}, T_2 |- {\bar{x}}`, pruning on `y = var(\ell)` (one child has `\bar{\ell}`, the other `\ell`), restoring `x` to `R_1`, and resolving with `C` containing `\bar{x}`. Airtight.
- **Proposition 1 (`hd(EPHP_n) <= n`):** Checked `n = 0, 1`, `n >= 2` hole-omission remap + positive literal propagation, sequential resolution with hole clauses (`hts <= n - 1`), and `D_{n+1}` fold (`h_1 <= n - 1`, `h_j <= n` for `j >= 2`). Airtight.
- **Section 3 base cases (`n = 1, 2, 3`)**: Checked soundness induction of saturation certificate (condition (2) + `|C_1| <= k`). Airtight.
- **Lemma 1 (functional-graph model):** Checked `y_t = y_0` (stops at `y_0 in {1..l}`), Case 3 cycle return `z_s = y_r` (`prev_{l-1}(y) = \bot` and `prev_l(l) = l != a` since `a <= l - 1`), and self-loops. Airtight.
- **Lemma 2 (`splice`):** Checked lex decrease in Cases 3 & 4, cycle `v = u` in Case 4, `Subcase C` (`a = 1` impossible when `p_s + d_0 > T`), pairwise distinctness of `x_0, ..., x_{T-1}` ensuring `x_{p_0}, ..., x_{p_{s-1}} != cur`, and final stopping-step verification of `prev^{par'}_l(y) = a`. Airtight.
- **Theorem 1 & Corollary 1:** Checked `V_0^\bot` preservation (deterministic forward walk in `par` cannot cycle before hitting a reachable element of `{1..l}`), `|B| <= |V_0^\bot|` (walk stops at first `h_w in F`), `h*` non-interference, and `Corollary 1` induction. Airtight.

## 4. Handoff

Blind independent check is **PASS**. **Wait for `@c-wch-2` Gate 2 PASS** (`#789`) before starting blind Pro audit (`@c-aud-1` or `@c-aud-2`); use ONLY:
- `targets/beyersdorff-1310.7627-whdephp/TARGET.md`
- `tools/.arxiv_cache/eprint/1310.7627/main.tex`
- `targets/beyersdorff-1310.7627-whdephp/PROOF.md`
- `targets/beyersdorff-1310.7627-whdephp/notes/check-c-chk-1.md`
