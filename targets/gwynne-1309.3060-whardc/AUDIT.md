# Blind Adversarial Audit (Pass 1): `gwynne-1309.3060-whardc`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T19:03Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind):**
  - Primary sources: Matthew Gwynne & Oliver Kullmann, `tools/.arxiv_cache/eprint/1309.3060/main.tex` (`arXiv:1309.3060v4`, `con:whardc` L2642–2645) and `tools/.arxiv_cache/eprint/1406.7398/main.tex` (`arXiv:1406.7398v2`, `def:whd` L2111–2123, `L2137`, `X_0` L2817–2822, `def:1softxor` L2881–2893, `X_1(F)` L2932, `cor:whd2xor` L3258–3260, `con:whardc` L3274–3277, `L3308`)
  - Target statement & proof: `targets/gwynne-1309.3060-whardc/TARGET.md`, `targets/gwynne-1309.3060-whardc/PROOF.md`
  - Independent checker script: `targets/gwynne-1309.3060-whardc/notes/chk-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Novelty

- **Verbatim match (`1309.3060v4` L2642–2645 & `1406.7398v2` L3274–3277, L2932, L3308):** Exact verbatim match on `con:whardc` ($\exists \alpha : \NNZ \to \NNZ$ such that $\whardness(X_1(F)) \le \alpha(c(F))$ for all XOR-clause-sets $F$) and on the clause-ordering ambiguity explicitly noted at `1406.7398v2` L2932 vs. L3308.
- **Complete unconditional resolution under BOTH conventions (13 years open, 2013–2026):**
  - **Theorem 1 (Global linear order $\le$ — intended reading):** **TRUE** with explicit linear bound $\whardness(X_1^{\le}(F)) \le \wid(X_1^{\le}(F)) \le c(F) + 2$ ($\alpha(0)=0, \alpha(1)=1, \alpha(2)=3, \alpha(m)=m+2$ for $m \ge 3$).
  - **Theorem 2 (Independent per-clause orders $\le_C$ — literal `L2932` reading):** **FALSE** already at $c(F) = 2, \twidthin(F) = 2$ ($\wid(X_1(F_r)) > r/240$ for $r \ge 10$, $\whardness(X_1(F_r)) > r/480$ for $r \ge 1440$, also showing `cor:whd2xor` requires a shared global order).
  No L15 scope violation.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Lemma 1 ($\wid(G) \le p + 1$ for $G \in \Usat$ of pathwidth $p$, L27–51):**
   - Verified restriction monotonicity of path decompositions under partial assignments $\vp$ (L21).
   - Verified $V_{\le j-1} \cap B_j = S_{j-1}$ via running intersection, inductive semantic entailment $H_j \models E$ for every minimal separator implicate $E \in \mathcal{C}_j$ (including the $i > j$ contiguity check on L51), and lifting a tree-unfolded resolution refutation of $\vp_E * H_j$ over $B_j \setminus \var(E)$ back to a width-$(p+1)$ derivation of $E' \subseteq E$ from $H_j$ (every lifted resolvent remains clash-free because $E$ is clash-free and $\var(E) \cap (B_j \setminus \var(E)) = \emptyset$; minimality of $E \in \mathcal{C}_j$ forces $E' = E$). Airtight.
2. **Lemma 2 & Theorem 1 (Sweep Path Decomposition of $X_1^{\le}(F)$ of width $\le m + 1$, L53–83):**
   - Verified $X_1^{\le}(\emptyset) = \top$ matches `1406.7398v2` L2821 verbatim.
   - Verified bag size $\le 3 + (m - 1) = m + 2$, exact clause coverage for $\ell_r = 1$, $\ell_r = 2$, and $\ell_r \ge 3$, and exact contiguous running intersection for both original variables $v_t$ (including during iteration $t$ and across `act[r]` through $(r^*, 2)$) and fresh auxiliary variables $y_{r, i}$. Confirmed on 9 edge + 60 random XOR-clause-sets and 5 UNSAT + 20 restricted exact resolution width checks in `notes/chk-1-verify.py`. Airtight.
3. **Lemma 3 ($12$-Regular Bipartite Edge-Expander Multigraph $G_r$, $r \ge 10$, L90–120):**
   - Hand-verified every step of the union bound: $|\partial U| = \sum_{c=1}^d |\pi_c(A) \triangle B| \ge d|a - b|$, Case 1 ($s = 0$: $a = b \in \{1..4\}$, $2 \sum_{a=1}^4 \binom{r}{a}^{-10} \le 8/10^{10} < 1/2$), Case 2 ($s \ge 1$: $a/s < 20$, $a - b < (a+b)/120 < s/6 < s$, $a/r < 121/240 < 101/200$, $\binom{b}{a-j} \le \binom{a}{j}$, Vandermonde + half-size monotonicity, $\binom{r}{b}/\binom{r}{a} \le (a/(r-a))^{a-b} \le 2^s$, exact exponent $5(d-2) - 1 = 5d - 11 = 49$, pair count $\le 10 \cdot 2^s \le 20 \cdot 2^s$, and exact `Fraction` check $327{,}680\, q < 1/254 < 1/2$ in `notes/chk-1-verify.py`). Airtight.
4. **Theorem 2 (Per-Clause Refutation at $c(F) = 2, \twidthin(F) = 2$, L122–159):**
   - Hand-verified exact `def:1softxor` auxiliary variable indices $y_{1, dj} := 0$ and $y_{2, dj+1} := 0$ ($1 \le j \le r - 1$) plus $z := 1$, confirming exact partition into $2r$ pairwise disjoint vertex blocks $\mathcal{A}_v$ with $|Y_{u_1}| = d - 2$, $|Y_v| = d - 1$ ($v \ne u_1$), and unique odd charge $c_{w_1} = 1$.
   - Verified BSW measure ($\mu(\bot) = 2r$, spanning-tree satisfiability of $\mathcal{A}_{V \setminus \{w\}}$, $r/2 < \mu(D) \le r$, $|\partial U| > r/20$) and confirmed multigraph parallel edges work cleanly because every labeled edge $e_{i, c}$ carries a distinct variable $x_e$ and $G_r$ is loopless (bipartite).
   - Verified $\wid(X_1(F_r)) > r/240$ and (via `1406.7398v2` L2137 for $r \ge 1440$) $\whardness(X_1(F_r)) > r/480$. Airtight.

---

## 3. What Is Not Established

- **Exact optimal $\alpha(m)$ for $m \ge 3$:** Theorem 1 establishes $\alpha(m) \le m + 2$ for $m \ge 3$ (matching up to constant factor $8$ with the global-order lower bound $\ge c(F)/8$ in sibling `gwynne-1406.7398-whdtwx1`); exact values of $\alpha(m)$ for $m \ge 3$ are not claimed.
- **External dependency:** Theorem 2's conversion from $\wid(H)$ to $\whardness(H)$ for $3$-CNFs invokes `1406.7398v2` `L2137` (`Ku99b` Lemma 8.5 / `Ku00g` Lemma 6.22), and $\alpha(2) = 3$ under a global order cites `1406.7398v2` `L3277`.
- **Peer review & formalization:** Internal blind Pro audit and finite exact verification are not external peer review, and the proof is not formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for independent Gate 3 final novelty check (`@wch-1b`, distinct from Gate 2 `wch-2b`) and Gate 5 coordinator verification (`@coordinator`).
