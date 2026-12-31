# Independent Audit Report — Bi-Shortest Path Conjecture (`gurvich-2204.10241-bishortest-vplus`)

**Verdict: `AUDIT PASS`** (0 fatal/major mathematical defects; 5 minor non-blocking editorial/implementation nits).

This independent blind audit inspected only [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), and the primary literature sources (without inspecting `notes/`).

---

## 1. Literature & Statement Fidelity

Primary statements were verified verbatim against cached arXiv sources and publication metadata:

- **`arXiv:2111.07177`:** Confirmed title *"On Nash-solvability of finite $n$-person shortest path games; bi-shortest path conjecture"* (V. Gurvich, 2021).
- **`arXiv:2204.10241` (`main.tex`):** Verified verbatim the Bi-SP Conjecture and assumptions `(j)–(jjj)` (`L1283–1326`), the distinct-length perturbation and bipartite reduction (`L1327–1410`), SP $v^+$-forms and Theorem `\ref{t3}` (`L1475–1503`), the multi-stage SCC outcome model (`L622–665`), and Condition `(C')` together with the equivalence proposition between the standard and strong `(C')` Bi-SP versions (`L1585–1665`).
- **`arXiv:2410.09257v4` (`.tex` source) & *Dynamic Games and Applications* (2026):** Verified verbatim `Conjecture \ref{cnj-Bi-SP-game}` (`L295–299`) and `Conjecture \ref{cnj-Bi-SP}` (`L395–406`: *"If $G$ has an $(s, V_T)$-path then $(P_1 \cap P_2) \setminus \{\infty\} \neq \emptyset$"*) by E. Boros, K. Elbassioni, V. Gurvich, and M. Vyalyi. Verified publication metadata for `doi:10.1007/s13235-026-00699-x` (*Dynamic Games and Applications*, Vol. **16**, Issue 4, pp. 1097–1115, 2026). *(Note: the paywalled Springer VoR PDF was not opened; theorem statements were verified against `arXiv:2410.09257v4` `.tex`.)*

**Statement fidelity:** Theorem 1 and Corollary 1 of [PROOF.md](PROOF.md) (`L26–35`) match the full conjectured generality without hidden restrictions: arbitrary finite directed multigraphs (allowing self-loops and parallel arcs), arbitrary non-empty terminal sets $V_T$ (including $s \in V_T$), arbitrary strictly positive real edge costs $r_1, r_2 : E \to \mathbb{R}_{>0}$ (without distinct-path-length or bipartiteness assumptions), arbitrary history-dependent deviations, and the strong `(C')` SCC outcome model.

---

## 2. Line-by-Line Mathematical Verification of [PROOF.md](PROOF.md)

### Definitions & Preliminaries (`L7–48`)
- Hypotheses (I1)–(I2) (`L15–17`) cleanly exclude dead ends in $V_1 \cup V_2$ and guarantee reachability of $V_T$ from $s$.
- The equivalence between terminal NE from $s$ and the condition $R_i(\tilde p) \ge R_i(p)$ over all simple $(s, t)$-paths $\tilde p$ in $G(\sigma_{3-i})$ (`L45–48`) is exact: every simple path in $G(\sigma_{3-i})$ is realized by a pure stationary response $\tilde\sigma_i$, and every terminal play of $(\tilde\sigma_i, \sigma_{3-i})$ is simple because $\tilde\sigma_i$ and $\sigma_{3-i}$ are stationary.

### Lemma 1 — Modified Dijkstra (`L50–70`)
- **Correctness and termination:** At each step $m \ge 1$, $x_m \notin S_{m-1}$ is settled with finite $\phi_i(x_m) = c_m(x_m) > 0$, so the algorithm terminates in $M \le |V| - 1$ steps with $U_i = S_M$ and $B_i = V \setminus S_M$.
- **Monotonicity (`L61`):** $\phi_i(x_0) \le \phi_i(x_1) \le \dots \le \phi_i(x_M)$ holds by induction for both $x_m \in V_i$ and $x_m \in V_j$, crucially using $r_i > 0$ when an arc lands on $x_{m-1}$ and minimality of $x_{m-1}$ otherwise.
- **Self-loops and parallel arcs:** Checked explicitly. For $x_m \in V_i$, a self-loop $e$ at $x_m$ satisfies $r_i(e) + \phi_i(x_m) > \phi_i(x_m)$ (strict positivity of $r_i$), so Property (2) holds and $h_i(x_m)$ is never a self-loop. For $x \in V_j$, any self-loop $e \in E^+(x)$ prevents $\mathrm{head}(e) \in S_{m-1}$ for all $m$, keeping $x \in B_i$ and witnessing Property (4). Parallel arcs between $x$ and $y$ are handled natively by taking $\min$ (for $x \in V_i$) or $\max$ (for $x \in V_j$) over $e \in E^+(x)$.
- **Acyclicity and finite $d_j$ (`L65`):** Every arc of $D_i = (U_i, H_i \cup E_j(U_i))$ strictly decreases the settling index $m$, so $D_i$ is a DAG in which every $u \in U_i \setminus \{t\}$ has positive out-degree; hence every $u \in U_i$ has a finite shortest $r_j$-path $q_u$ to $t$ in $D_i$ (with $d_j(t) = 0$).

### Lemma 2 — Potential Inequality inside $U_i$ and Base Case (`L72–91`)
- **Part (1) (`L78–83`):** Reduced costs $\bar r_i(e) = r_i(e) + \phi_i(\mathrm{head}(e)) - \phi_i(\mathrm{tail}(e))$ satisfy $\bar r_i(e) \ge 0$ for $\mathrm{tail}(e) \in V_i \cap U_i$ (with $0$ on $H_i$) and $\bar r_i(e) \le 0$ for $\mathrm{tail}(e) \in V_j \cap U_i$ (with $0$ on $h_i$). Telescoping on simple $(u^*, t)$-paths inside $U_i$ is exact (including the trivial case $u^* = t$, where both paths are $(t)$). For $e \in E(\tilde q) \setminus E(q_{u^*})$ with $x = \mathrm{tail}(e) \in V_j$, $x \in V(q_{u^*})$ would force $e = \sigma_j(x) \in E(q_{u^*})$, contradiction; hence $x \notin V(q_{u^*})$ and $\bar r_i(e) = \bar r_i(h_i(x)) = 0$.
- **Part (2) (`L85–91`):** When $s \in U_i$, $G(\sigma_i)$ keeps all walks starting in $U_i$ inside $D_i$ (so $R_j(\tilde p) \ge d_j(s) = R_j(q_s)$), while $G(\sigma_j)$ has no arc from $B_i$ to $U_i$ (by Lemma 1(4) and the choice of $\sigma_j$ on $V_j \cap B_i$), forcing every simple $(s, t)$-path in $G(\sigma_j)$ to stay in $U_i$ and invoking Part (1).

### Lemma 3 — Constant-Weight Contraction (`L95–147`)
- **Validity and strict size drop (`L106`):** $U_i \setminus \{t\} \neq \emptyset$ implies $|U_i| \ge 2$ and $|V'| = |V| - |U_i| + 1 \le |V| - 1$. Lemma 1(4) ensures no arc leaves $V_i \cap B_i$ into $U_i$, so $\pi$ is a bijection from $\{e \in E : \mathrm{tail}(e) \in B_i\}$ to $E'$, preserving (I1) and $|E'| \le |E|$. Both $r'_i(\pi(e)) = 1 > 0$ and $r'_j(\pi(e)) = r_j(e) + d_j(u) > 0$ are strictly positive. (I2) follows by taking the first arc of any $(s, t)$-path in $G$ entering $U_i$.
- **Step 1 — Off-path redirection of $S$ (`L108–124`):** This is the core insight of the proof and is completely sound for arbitrary positive real weights (including $r_i \ll 1$ and $r_i \gg 1$). For any simple $(s, t')$-path $\tilde p'$ in $G'(\hat\sigma'_j)$ meeting $S$ at first vertex $v \in S$, the prefix $\tilde p'[s, v]$ lies in $G'(\sigma'_j)$ and avoids $t'$, so $\tilde p'[s, v] \cdot \sigma'_j(v)$ is a simple $(s, t')$-path in $G'(\sigma'_j)$, giving $R'_i(\tilde p'[s, v]) + 1 \ge R'_i(p')$. Meanwhile $\tilde p'[v, t']$ starts with $a_v$ (whose head is in $B_i$, hence $\neq t'$) and ends with a distinct arc $b$ entering $t'$ (whose $r'_i$-cost is $1$), giving $R'_i(\tilde p'[v, t']) \ge r_i(a_v) + 1 > 1$, so $R'_i(\tilde p') > R'_i(p')$. Note that $S \cap V(p_B) = \emptyset$ preserves the equilibrium play $p'$ and Player-$j$ optimality.
- **Step 2 — Lifting to $\Gamma$ (`L126–147`):**
  - The edge cases $k = 1$ ($v^* = s$, $p_B = (s)$, $V(p_B) \setminus \{v^*\} = \emptyset$) and $u^* = t$ ($q_{u^*} = (t)$) both work verbatim.
  - **Player-$j$ optimality (`L134`):** Any simple $(s, t)$-path $\tilde p$ in $G(\sigma_i)$ first enters $U_i$ along an arc $e = (v, u)$ with $v \in V_j \cap B_i$; once in $U_i$, $\tilde p[u, t]$ is trapped in $D_i$, so $R_j(\tilde p[u, t]) \ge d_j(u)$ and $R_j(\tilde p) \ge R'_j(\tilde p[s, v] \cdot \pi(e)) \ge R'_j(p') = R_j(p)$.
  - **Player-$i$ optimality (`L136–145`):** Checking all four cases of $\mathrm{tail}(e) \in B_i$ confirms that **$e^*$ is the unique arc of $G(\sigma_j)$ from $B_i$ to $U_i$**. Hence any simple $(s, t)$-path $\tilde p$ in $G(\sigma_j)$ traverses $e^*$ exactly once, forcing $V(\tilde p[s, v^*]) \subseteq B_i$ and $V(\tilde p[u^*, t]) \subseteq U_i$ — which automatically neutralizes arbitrary feedback arcs from $V_i \cap U_i$ back into $B_i$. Combining $R_i(\tilde p[s, v^*]) + 1 \ge R_i(p_B) + 1$ (from NE of $(\sigma'_i, \hat\sigma'_j)$) with $R_i(\tilde p[u^*, t]) \ge R_i(q_{u^*})$ (from Lemma 2(1)) yields $R_i(\tilde p) \ge R_i(p)$.

### Theorem 1 & Corollary 1 (`L149–176`)
- **Edge cases & induction (`L150–158`):** $s \in V_T$ is handled explicitly with the $0$-arc play $(s)$. Multi-terminal contraction ($|V_T| \ge 2$) induces an exact cost-preserving bijection on arcs, profiles, and simple $(s, V_T)$-paths. Strong induction on $|V| \ge 2$ is watertight: $|V| = 2$ always falls into Case 1 ($s \in U_1 \cup U_2$); in Case 2 ($s \in B_1 \cap B_2$), the last arc $e = (x, t)$ of any simple $(s, t)$-path puts $x \in U_i \setminus \{t\}$ for the player $i$ owning $x$, enabling Lemma 3.
- **History-dependent deviations & `(C')` (`L160`):** Verified; against stationary $\sigma_{3-i}$, any history-dependent deviation either induces a cyclic play (strictly worse than $p$ under both $+\infty$ and `(C')`) or a finite $(s, V_T)$-walk in $G(\sigma_{3-i})$, whose cycle-erasure is a simple $(s, V_T)$-path of no greater $r_i$-cost since $r_i > 0$.
- **Intermediate weight bound & alternation (`L162–169`):** Verified the inductive proof of $r_\ell^{(d)}(e') \le 1 + \sum_{a \in E : \mathrm{tail}(a) \in C^{(d)} \cup \{\mathrm{tail}(e')\}} r_\ell(a)$ for both $k = 1$ (empty prefix $a_1, \dots, a_{k-1}$) and $k \ge 2$ (disjoint tails $\{y_0, \dots, y_{k-2}\} \cap (C^{(d)} \cup \{y_{k-1}\}) = \emptyset$). Strict alternation $U_i(G') = \{t'\}$ follows immediately from Lemma 1(4): every $v \in V_j \cap B_i$ has an arc inside $B_i$ and every $v \in V_i \cap B_i$ has all arcs inside $B_i$, so no vertex of $B_i$ can be settled in Lemma 1 for player $i$ in $G'$.
- **Corollary 1 (`L172–176`):** Direct and exact; cycle elimination under $r_i > 0$ extends optimality from simple paths to all directed $(s, V_T)$-paths, and distinct simple-path lengths yield uniqueness in $P_1(y)$ and $P_2(x)$.

---

## 3. Computational Verification

1. **Provided verifier ([verify.py](verify.py)):**
   - Executed `.venv/bin/python -B -W error -u targets/gurvich-2204.10241-bishortest-vplus/verify.py`: exited with code `0`, printing `ALL_CHECKS_PASSED` across Suites 0–5 (800 exhaustive small games, 8 targeted adversarial edge-case suites including self-loops, parallel arcs, extreme weight ratios, multi-terminal graphs, $s \in V_T$, deep alternating contractions, feedback arcs from $U_i$ to $B_i$, and 10,991 randomized games including 1,779 both-blocked instances).
   - Re-ran across `PYTHONHASHSEED=1, 2, 3`: all exited `0` (`ALL_CHECKS_PASSED`).
   - Audited [verify.py](verify.py) (`L1–773`) directly: uses exact `fractions.Fraction` arithmetic throughout (zero floats), verifies NE independently via shortest-path checks in $G(\sigma_1)$ and $G(\sigma_2)$ rather than trusting the constructive solver, and has no vacuous assertions or silent skips.
2. **Independent from-scratch stress test:**
   - Implemented Lemmas 1–3 and Theorem 1 independently from [PROOF.md](PROOF.md) in exact `Fraction` arithmetic, paired with an independent Bellman–Ford walk-deviation checker (verifying optimality against all finite $(s, V_T)$-walks of length up to $2|V|$, not just simple paths).
   - Tested on a depth-20 alternating contraction chain with extreme weight ratios ($10^{-12}$ vs $10^{12}$), parallel arcs, and self-loops on every non-terminal vertex, plus 600 randomized extreme multigraphs (spanning $V_T$ size $1..3$, self-loops, parallel arcs, feedback arcs, and $10^{-6}..10^{6}$ weights): **0 failures**, with every intermediate weight obeying the Theorem 1(2) bound and $U_i(G') = \{t'\}$ holding at every contraction step.

---

## 4. Minor Non-Blocking Nits

None of the items below affects mathematical correctness or blocks `AUDIT PASS`:

1. **Multigraph heap complexity wording ([PROOF.md](PROOF.md), `L29`, `L68`):** When $|E| \gg |V|^2$ (super-polynomially many parallel arcs), lazy heap insertion of up to $1 + |V| + |E|$ entries takes $O(|E|\log|E|)$ rather than $O(|E|\log|V|)$ time. To maintain $O(|E|\log|V|)$ verbatim on arbitrary multigraphs, one simply uses a vertex-indexed decrease-key binary min-heap of size at most $|V|$ (one entry per vertex).
2. **Common-denominator wording ([PROOF.md](PROOF.md), `L169`):** Referring to *"the common denominator of the input weights"* is slightly imprecise if interpreted as an exponential-value product of denominators, though its bit-length is still bounded by the sum of input denominator bit-lengths, so the polynomial bit-length / strongly polynomial conclusion is completely valid. (Indeed, each intermediate weight is either an original weight or $1$ plus a sum of at most $|V| - 1$ original weights along a simple path.)
3. **Minor internal-origin comment in [verify.py](verify.py) (`L15`):** The module docstring mentions `"(4+4 game with no terminal SPNE, from notes)"`; harmless code comment.
4. **Suite 5 cyclic-cost convention in [verify.py](verify.py) (`L724–748`):** Suite 5 illustrates the failure of $r_i \ge 0$ by evaluating a $0$-weight cycle as cost $0$ (sum of arc weights) rather than $+\infty$ (already noted accurately in the inline comment). Under the standard $+\infty$ cyclic-cost convention, $0$-weight edges instead invalidate strictness in Lemma 1's monotonicity step (`L61`–`L63`) when $0$-weight cycles occur inside $U_i$.
5. **Optional bibliographic detail ([PROOF.md](PROOF.md), `L177`):** Reference 3 may optionally add volume/issue/pages (*Dynamic Games and Applications* **16**(4), 1097–1115, 2026) alongside `doi:10.1007/s13235-026-00699-x`.
