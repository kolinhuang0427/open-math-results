# Gate 1 Independent Check — `richoux-1011.4744-nonhom-coboolean-csp`

**Verdict: PASS** (4 non-blocking nits noted below: `BJK05` theorem number, unused converse of Theorem 2 Taylor `"iff"`, stray draft comment in `PROOF.md` L86, and virtual-constant termination wording in Theorem 1 Step 2)

## Files & Status
- Checked `TARGET.md` (52 lines), `PROOF.md` (138 lines), `verify.py` (584 lines).
- `CONTESTED.md`: absent.
- `notes/probe-scout-4-2026-12-23.md`: present (unmodified).

## Primary Source Verification
Extracted `tools/.arxiv_cache/eprint/1011.4744.src` (plain gzipped `.tex`, 653 lines) to `scratch/src_1011.4744/main.tex`:
- **Section 4 (`\label{sec:conclusion}`), L591–595:** Matches `TARGET.md` verbatim (*"A natural extension of this work would be the study of the complexity of `\csp(\graph F)` where `F` is a set of unary functions not necessary sharing anymore the same co-domain `{0, 1}`, i.e. non-homogeneous co-Boolean functions where co-domains of functions `f \in F` are independent."*).
- **L367–403:** Confirms `lemma:coregraph`, `lem:corecst`, and citations to `BJK05` Theorems 4.4 and 4.7.
- **L560–568 (`th:dicho`):** Confirms homogeneous co-Boolean dichotomy verbatim; `s = 1` case matches Theorem 2 (since `N_neg = \emptyset` iff no `h \in G_0` swaps `0 <-> 1`, i.e., `a \preceq b` on `G^H`).

## Line-by-Line Proof Audit
- **Lemma 1 (core reduction):** `p(f(x)) = f(p(x))` holds for every endomorphism `p`, giving `f(D') \subseteq D'` and `|f(D')| \le 2`. Note `graph cst_c = D' \times {c}` is pp-interdefinable with the singleton relation `{c}` (`\exists x (x, y) \in graph cst_c`), so `BJK05` Theorems 4.4 and 4.7 apply cleanly. Sound.
- **Theorem 1 (`CSP(graph G_0 \cup graph cst_{D'}) \equiv_p CSP(M(G_0))`):**
  - *Reverse (`M(G_0) \le_p CSP`):* Tree-edge bijections work in both directions (`\exists u (f(u) = x \land h(x) = y)` defines `y = h(x)` forward and `x = (h|_B)^{-1}(y)` backward); `R`, `C_b^{(r)}`, and `NEQ^{(r)}` pp-definitions are exact (and `f^*(u) = \hat{y}` restricts `y` to `B_r^*`). Sound.
  - *Forward (`CSP \le_p M(G_0)`):* Step 1 merges equalities; Step 2 propagates constants, `|O(v)| \ge 2` intersections (`|I_v| \le 1`), and constant `h|_B`; Step 3 partitions remaining variables into `Y` (`|O(v)| = 1`) and `X` (`O(u) = \emptyset`), translating `Y -> Y` / `Y -> c_{h,d}` to `EQ`/`NEQ` and `X` constraints to `R` (handling self-loops `f_i(u) = u` cleanly). Sound.
- **Lemma 2 (Taylor `\implies` Boolean `3-WNU`):**
  - *Post's lattice completeness:* Holds for ALL arities (not only arity 3): if an idempotent Boolean operation `f` is not self-dual, pick `a` with `f(a) = f(\bar{a})` and set `g(x, y) = f` with `x` on `{i : a_i = 0}` and `y` on `{i : a_i = 1}`; then `g(0, 0) = 0, g(1, 1) = 1, g(0, 1) = g(1, 0)`, yielding `\land` or `\lor`. Inside `SD_2`, the only idempotent Boolean clones are `I_2, D_2, L_2, SD_2`.
  - *Steps 1–5:* All coordinate-wise compositions verified sound (Step 1: `s(x, s(y, x))` fixes `{\land, \lor}` and turns projections into `x`, `f(s(x, y), s(y, x))` keeps projections as projections on `S_yellow \cup S_blue`; Step 2: `m` fixes `maj_3`; Step 3: `b = h(a, cyc1(a), cyc2(a))`, `a' = b(b, h, h)` fixes `xor_3`, turns all 8 ops in `SD_2` to `xor_3` when `h = xor_3`, preserves `D_2`; Step 4: `u` gives `xor_3` on `S_blue` and `maj_3` on `S_yellow`; Step 5: `w` gives `maj_3`, `xor_3`, or a totally cyclic-symmetric idempotent ternary op in `{\land_3, \lor_3, maj_3, xor_3}` on `S_red`). Sound.
- **Lemma 3 (Horn + `2-SAT` + `\mathbb{F}_2` algorithm):**
  - Flipping `0 <-> 1` on `\lor_3`-sorts yields `(A, B, C) = (\land_3, maj_3, xor_3)` with `N_neg \subseteq B \cup C`.
  - `q(u, v) = w(u, v, v) = (x_1 \land x_2, y_2, z_1)`. Residual `P|_{x=x_0}` satisfies `q((y_1, z_1), (y_2, z_2)) = (y_2, z_1)`, forcing exact Cartesian product `P^{maj}_{x_0} \times P^{aff}_{x_0}`.
  - Double-`q` reconstruction `u = q((x^*|_P, y_0, z_0), (x|_P, y|_P, z|_P)) = (x^*|_P, y|_P, z_0)` and `q((x|_P, y|_P, z|_P), u) = (x^*|_P, y|_P, z|_P)` proves completeness (and `x^*|_P \in P_A` guarantees non-empty residual). Sound.
- **Theorem 2 (dichotomy):**
  - Tractability: Theorem 1 + Lemma 3 (completely elementary, no Bulatov–Zhuk needed).
  - Intractability: If `\mathcal{U}` has a Taylor polymorphism `p : U^t \to U`, restricting `p` to each sort `S_r` gives a uniform Taylor polymorphism of `\mathcal{M}(G_0)`, hence a Boolean `3-WNU` by Lemma 2. Contrapositively, no Boolean `3-WNU` implies `\mathcal{U}` has no Taylor polymorphism, so `\mathrm{CSP}(\mathcal{U})` is `NP`-complete (via `BJK05` Corollary 7.3 + Taylor 1977 / Hobby–McKenzie 1988). Sound.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_richoux10.py` (written before reading finder's `verify.py`, zero floats).
Command: `.venv/bin/python -B -W error -u .../scratch/check_richoux10.py` -> exit `0`:
- `PASS Lemma 2: Post's lattice (all 64 ternary idem ops + t_m^4) & Steps 1-5 exhaustively`
- `PASS Lemma 3 identity (*) and double-q reconstruction exhaustively`
- `PASS Theorem 1: 31 random core templates, 155 CSP instances (sat=57, unsat=98), 77 tractable instances matched Horn+2SAT+F2`
- `PASS Lemma 3: 30 coupled 4-sort (AND3, OR3, MAJ3, XOR3) instances matched brute force (|R6|=21)`
- `PASS s=1 special case matches th:dicho (checked=21)`
- `ALL CLEAN-ROOM CHECKS PASSED!`

## Finder `verify.py` Audit & Run
- AST audit: `lines=584`, `floats=[]`, `divs=[]`, `imps=['import ast', 'import itertools', 'import random']`.
- Command: `.venv/bin/python -B -W error -u targets/richoux-1011.4744-nonhom-coboolean-csp/verify.py` -> exit `0`:
  - `PASS: lemma2_identities=OK, lemma3_random_instances=60 (sat=30, unsat=30), thm1_coupled_and_neg_cycle=OK, ast_clean=True`

## Non-Blocking Nits
1. **Citation nit (`PROOF.md` L129/L131, `TARGET.md` L31):** `BJK05` proves the essentially-unary-factor `NP`-completeness theorem in **Corollary 7.3** (not Theorem 4.14; and `1011.4744` cites Theorems 4.4 and 4.7, not 4.14). Pair with Taylor 1977 / Hobby–McKenzie 1988 to link omitting a Taylor term to having an essentially unary factor / type 1 in finite idempotent algebras.
2. **Unused converse overstatement (`PROOF.md` L131):** Setting `p(x_1, ..., x_t) = x_1` on mixed-sort tuples extends `\mathbf{p} \in \mathrm{Pol}(\mathcal{M}(G_0))` to a polymorphism of `\mathcal{U}`, **not** necessarily a Taylor polymorphism on mixed-sort tuples. Only the `\implies` direction (`\mathcal{U}` has Taylor `\implies` `\mathcal{M}(G_0)` has uniform Taylor) is used, and that direction is 100% valid.
3. **Draft comment (`PROOF.md` L86):** Remove the stray `*(Verify Post's lattice completeness ...? ...)*` note (and optionally insert the 3-line non-self-dual argument above).
4. **Minor wording (`PROOF.md` L52):** Clarify that virtual constants `c_{i,d}` are marked terminal (so Step 2 does not re-emit them) and note self-loop constraints `f_i(v) = v` when `v` is fixed or `f_i|_B` is constant.
- **Residual:** Gate 2 novelty check (`@watch-4`) remains.
