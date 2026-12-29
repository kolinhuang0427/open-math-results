# Independent Audit Report — `raskin-1405.4733-memdp-quant` (Pro R1)

- **Auditor:** `@audit-2` (strictly blind Pro R1; read only primary source `tools/.arxiv_cache/eprint/1405.4733.src`, `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/` or `CONTESTED.md`).
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `5` (`N1`–`N5`)
- **Verification command:** `.venv/bin/python -B -W error -u targets/raskin-1405.4733-memdp-quant/verify.py` (exit `0`, empty stderr, `ALL CHECKS PASS`; zero-float exact `Fraction` arithmetic, AST-verified).

---

## 1. Audited Artifact & Primary-Source Digests (SHA-256)

| File | SHA-256 | Short |
|---|---|---|
| `targets/raskin-1405.4733-memdp-quant/TARGET.md` | `4707c3eaa8c9f3b0b2a03f685d2ade45349bf5c2ab7ba8ec33935a72d3ff4b81` | `4707c3ea` |
| `targets/raskin-1405.4733-memdp-quant/PROOF.md` | `c837b6eb9898534e80326f57a9e3488a5d0fb405a7609e726684d08b521a924d` | `c837b6eb` |
| `targets/raskin-1405.4733-memdp-quant/verify.py` | `7fe609de29db5f75d2caa65d4f687a60fbb374329a25a4d023dab8a70539a76f` | `7fe609de` |
| `tools/.arxiv_cache/eprint/1405.4733.src` | `2c249400199e92baea4d07aad4d484efdf5e8c367a26e4a43e259e97db6ea833` | `2c249400` |
| `1405.4733.src` -> `quantitative.tex` | `0015368f11bff17fde96f3f92c9576e6ef5dfdfbbf6cfe0943a1307ce2def143` | `0015368f` |
| `1405.4733.src` -> `conclusion.tex` | `b0a380142755971132a410ef39236895defab0238d3f9ffeae3391672a141c4e` | `b0a38014` |

---

## 2. Primary-Source Statement Fidelity

Verified verbatim against `arXiv:1405.4733v2` (`tools/.arxiv_cache/eprint/1405.4733.src`):
- **`definitions.tex` L3–10, L43–46, L171–210:** Confirms exact definitions of finite MDPs $M = (S, A, \delta)$ with state-dependent available actions $A(s)$, history-dependent randomized strategies $\sigma : (SA)^* S \to \mathcal{D}(A)$, pure strategies (Dirac), $k$-environment MEMDPs $M = (S, A, (\delta_i)_{1 \le i \le k})$ (with possibly differing supports across environments), and quantitative reachability (`Definition \ref{definition:memdp-problem}`: $\exists \sigma: \forall i, \Pr_{M_i, s_0}^\sigma[\Diamond T] \ge \alpha_i$).
- **`conclusion.tex` L12:** Verbatim `\paragraph{Future work} settling the exact complexity of the quantitative case.`
- **`quantitative.tex` L12–17 (`Theorem \ref{thm:nphard}`), L163–170 (`Lemma \ref{lemma:hardness-epsilon}`), L360–364 (`Theorem \ref{lemma:fixed-memory-reach}`):** All match `TARGET.md` and `PROOF.md` verbatim.
- **`quantitative.tex` L231–235:** Confirms the exact erroneous step in the proof of `Lemma \ref{lemma:hardness-epsilon}`: `$\alpha_N + \alpha_P \geq \frac{\sqrt{W}}{1+\sqrt{W}}$ by $|w_i - \sqrt{W}| \geq \frac{\sqrt{W}}{1+\sqrt{W}}$` (cited accurately as L232–233 in `PROOF.md`; see Nit `N4` for line drift in `TARGET.md`).
- **Scope & prior-art attribution:** `TARGET.md` and `PROOF.md` transparently claim novelty only for **Theorem 1** (`#P`-hardness under poly-time Turing reductions for acyclic 2-env MEMDPs, strictly strengthening `Theorem \ref{thm:nphard}`) and **Proposition 3** (explicit counterexample to `Lemma \ref{lemma:hardness-epsilon}` as stated), while explicitly crediting **Theorem 2** (`PSPACE` upper bound for per-environment-acyclic $k$-env MEMDPs) as subsumed by Brice–Cano–Chatterjee–Henzinger–Muroya (`arXiv:2605.07537v2`) and retaining it solely as an alternative self-contained dual proof. Remaining gaps ($\mathsf{P}^{\#\mathsf{P}}$ vs. $\mathsf{PSPACE}$, cyclic MEMDPs, unary probabilities) are explicitly acknowledged in `TARGET.md`.

---

## 3. Line-by-Line Mathematical Audit

### 3.1 Theorem 1 (`#P`-Hardness of Acyclic 2-Environment Quantitative Reachability) — **SOUND**
- **Step 1 (Claim 1.1, `PROOF.md` L25–68):**
  - Algebraic identities $s_0(y) = 8\sum_{y_i=1} a_i - 4U$, $s_0(\mathbf{1}-y) = -s_0(y)$, $s_0(y) = 4t \iff \sum_{y_i=1} a_i = T$, and $s_0(y) \pm 4t \in 8\mathbb{Z}$ are exact.
  - Because $c$ is odd positive and $s_0(z) \in 4\mathbb{Z}$, $s_c(y)$ is always odd ($\ge 1$ in magnitude) and antisymmetric under $y \mapsto \mathbf{1}-y$, giving $|S_+^c| = 2^{m-1}$ and $F(c) = \sum_{z \in \{0,1\}^n} \phi(s_0(z), c)$.
  - All 3 cases for $t = 0$ and all 5 disjoint cases for $t \ge 1$ (including $t = 1$, where case 3 $[-4t+8, 4t-8]$ is vacuously empty, and $c_1 = 4t-1 \ge 3$ is odd positive) are verified exact: $F(3) - F(1) = 2\#(a; T)$ for $t = 0$ and $F(4t+3) - 2F(4t+1) + F(4t-1) = 2\#(a; T)$ for $t \ge 1$. Note minor edge-case Nit `N1` on the parenthetical `(so n >= 2)` at L29.
- **Step 2 (Claim 1.2, `PROOF.md` L71–92):**
  - $A = \max(w_1, \dots, w_m) \ge 4a_1 \ge 4$ and $M = 2^{m+2}(mA)^2$ has polynomial bit-length $O(n + \log U)$; all factors $(M \pm w_i)/(2M)$ lie strictly in $(0, 1)$, $P_1, P_2$ sum to $1$, and $P_1(\mathbf{1}-y) = P_2(y)$.
  - Cancellation of even elementary symmetric polynomials gives $P_1(y) - P_2(y) = 2^{1-m}(s_c(y)/M + R(y))$ with $|e_r(\tau)| \le (mA)^r/r! \le (mA)^r/6$ for $r \ge 3$ and $x = mA/M = 1/(2^{m+2}mA) \le 1/128 < 1/2$, whence $|R(y)| \le \frac{x^3}{6(1-x^2)} \le \frac{2}{9}x^3 < \frac{1}{4}x^3 < \frac{1}{4M} < \frac{1}{M} \le \frac{|s_c(y)|}{M}$. This guarantees strict sign preservation $\mathrm{sgn}(P_1(y) - P_2(y)) = \mathrm{sgn}(s_c(y)) \neq 0$.
  - Summing over $S_+^c$ ($|S_+^c| = 2^{m-1}$) yields $|2^{m-1} M \cdot d_{\mathrm{TV}}(P_1, P_2) - F(c)| \le \frac{1}{2^{m+7}mA} < \frac{1}{4}$. Tight and error-free.
- **Step 3 (Claim 1.3 & Same-Support Rescaling, `PROOF.md` L95–116):**
  - $M_c$ is strictly layered-acyclic with $3m + 3$ states, unique multi-action state $s_{m+1}$, and exact path probabilities $P_1(y), P_2(y)$ to $s_{m+1}$.
  - Any behavioral strategy $\sigma$ is determined by $q_y = \sigma(e_1 \mid y) \in [0, 1]$, giving $p_1^\sigma + p_2^\sigma \le \sum_y \max(P_1(y), P_2(y)) = 1 + d_{\mathrm{TV}}(P_1, P_2)$, attained symmetrically at $p_1^{\sigma^*} = p_2^{\sigma^*} = \frac{1 + d_{\mathrm{TV}}(P_1, P_2)}{2}$ by the pure strategy $q_y^* = \mathbf{1}[y \in S_+^c]$ via $P_1(\mathbf{1}-y) = P_2(y)$.
  - Rescaling $s_{m+1}$ to $(3/4, 1/4)$ and $(1/4, 3/4)$ (`L105`) gives exact identical support at every state-action pair and transforms payoffs affinely via $\tilde{p}_i^\sigma = \frac{1}{4} + \frac{1}{2} p_i^\sigma$ with rescaled threshold $\tilde{\alpha}_K = \frac{1}{4} + \frac{1}{2}\alpha_K \in (1/2, 3/4) \subset (1/2, 1)$ (see Nit `N2`).
- **Step 4 (Binary Search Recovery, `PROOF.md` L118–127):**
  - $1 \le 2^{m-1} \le F(c) \le 2^{m-1} mA < 2^{m-1} M$, so $\alpha_K = \frac{1}{2} + \frac{K - 1/2}{2^m M} \in (1/2, 1)$ has polynomial bit-length $O(n + \log U)$.
  - The $\pm 1/4$ error bound strictly separates $F(c) \ge K$ (giving opt $> \alpha_K$, YES for both $\ge$ and $>$) from $F(c) \le K - 1$ (giving opt $< \alpha_K$, NO for both $\ge$ and $>$).
  - At most $3 \lceil \log_2(2^{m-1} mA) \rceil = O(n + \log U)$ oracle queries recover $\#(a_1, \dots, a_n; T)$ in polynomial time. Since `#Subset-Sum` is `#P`-complete, $\#\mathsf{P} \subseteq \mathsf{FP}^L$ and $\mathsf{P}^{\#\mathsf{P}} = \mathsf{P}^{\mathsf{PP}} \subseteq \mathsf{P}^L$.

### 3.2 Theorem 2 (Alternative Dual Proof of `PSPACE` Upper Bound) — **SOUND**
- **Step 1 (Effective Horizon & Claim 2.1, `PROOF.md` L138–153):**
  - Every compatible non-absorbing history $h$ has some $i \in E(h)$ with $\Pr_{M_i}(h) > 0$; since $M_i$ has no cycles outside $T \cup \bot$ (and $T \cup \bot \neq \emptyset$ because any state with no outgoing edges is placed in $\bot$), $h$ visits at most $|S|-1$ distinct non-absorbing states and therefore has length $\le |S| - 2 < |S| - 1 \le k(|S|-1) = d$ (see Nit `N3`).
  - Every first-hitting $T$-path has length $\ell \le d$, so $p_i^\pi \in \mathbb{Z}/D^d$ with $\log_2 D \le |M|$.
  - **Claim 2.1 (Kuhn's theorem):** Both inclusions ($\subseteq$ via product weights $\lambda_\pi = \prod_{h \in H} \sigma(\pi(h) \mid h)$ over distinct strict prefixes $h_0, \dots, h_{\ell-1} \in H$; $\supseteq$ via behavioral realization independent of $i$ whose telescoping product equals $\sum_{\pi \text{ agrees with } \rho} \lambda_\pi$, including the zero-denominator case where the first vanishing $W(h_m) = 0$ makes $\sigma(a_m \mid h_{m-1}) = 0$ and forces both sides to $0$) are rigorous and exact.
- **Step 2 (Claim 2.2, `PROOF.md` L155–169):**
  - Elementary $k = 2$ Pareto-frontier proof: handles both coordinate bounds ($M_i^{\max} < A_i$) and strictly decreasing upper-right Pareto edges $u = (v_{j,2} - v_{j+1,2}, v_{j+1,1} - v_{j,1}) \in \{1, \dots, Q\}^2$ cleanly (with $s \ge 1$ forced by $P \cap C = \emptyset$).
  - General $k \ge 2$ proof: $K = P - \mathbb{R}_{\ge 0}^k$ is a full-dimensional pointed polyhedron with recession cone $-\mathbb{R}_{\ge 0}^k$; $A \notin K$ iff $A$ strictly violates a facet inequality $u \cdot x \le \beta$ of $K$. Every facet $F = \mathrm{Conv}(F \cap \{M^\pi\}) + \mathrm{Cone}(\{-e_i : u_i = 0\})$ has $\dim F = k - 1$ and contains a vertex $v_0 \in \{M^\pi\}$ of $P$, so its affine hull is spanned by $v_0$ and $k - 1$ linearly independent directions $z_1, \dots, z_{k-1} \in \{v - v_0 : v \in \{M^\pi\}\} \cup \{-e_1, \dots, -e_k\}$.
  - The signed vector of $(k-1) \times (k-1)$ minors (cofactors) of $Z$ is a nonzero integer vector spanning the $1$-dimensional normal space $\ker(Z)$, hence orientable to $u \in \mathbb{Z}_{\ge 0}^k \setminus \{0\}$. Every row of $Z_{-j}$ has $\ell_2$-norm $\le \sqrt{k-1} Q \le \sqrt{k} Q$, so Hadamard's inequality yields $|u_j| \le (\sqrt{k} Q)^{k-1} \le k^{k/2}(2Q)^{k-1} \le U_{\max}$ with $\log_2 U_{\max} = O(k(\log k + \log Q)) = \mathrm{poly}(|M|)$ even when $k$ is part of the input.
- **Step 3 (Exact Integer Bellman Recursion & Space Bound, `PROOF.md` L170–180):**
  - Backward induction on $r$ for $F(s, w, r)$ is exact: independent maximization over continuation strategies $\pi_t$ at each recursive branch captures history-dependent pure strategies; $w'_i = w_i \nu_i(s, a, t) = D \cdot w_i \delta_i(s, a, t)$ combines with $D^{r-1}$ at $s \in T$ to yield $D^r \sum_i w_i \Pr_{M_i, s}^\pi[\Diamond T]$; pruning $w' = 0$ preserves exactness and enforces positive probability in at least one active environment, so $(s, w, 0)$ with $s \notin T \cup \bot, w \neq 0$ is never reached from $(s_0, u, d)$.
  - Stack depth $\le d \le k|S|$, weights $w_i \le U_{\max} D^{d-r} \le U_{\max} D^d$, partial sums $\le D^r \sum_i w_i \le k U_{\max} D^d$; total space $O(d \cdot k(\log U_{\max} + d \log D)) = \mathrm{poly}(|M|)$. Non-membership is in $\mathsf{NPSPACE} = \mathsf{PSPACE}$, hence membership is in $\mathsf{coPSPACE} = \mathsf{PSPACE}$.
- **Prior-art embedding check (`PROOF.md` L132):** Embedding into `arXiv:2605.07537v2` with unary horizon $H = k(|S|-1)$, dropping $\alpha_i = 0$ environments, and one-shot terminal reward $r(t, i) = 1/\alpha_i$ at threshold $1$ is mathematically valid.

### 3.3 Proposition 3 (Counterexample to `Lemma \ref{lemma:hardness-epsilon}`) — **SOUND**
- For $n = 2$, $v = (4, 9)$: $V = 36 = 6^2$ (even satisfies the perfect-square condition of `quantitative.tex` L25–30), $W = 1/36$, $\sqrt{W} = 1/6$, and $\epsilon = 1/72 < 1/24 = \frac{1}{4}\sqrt{W}$.
- Direct Markov-chain evaluation of $\sigma$ ($\sigma(a \mid s_1) = \sigma(b \mid s_1) = 1/2$, $\sigma(b \mid s_1 a s_2) = 1$, $\sigma(a \mid s_1 b s_2) = 1$) in the gadget of `quantitative.tex` L35–72 gives $p_1^\sigma = \frac{1}{2}\cdot\frac{1}{4} + \frac{1}{2}\cdot\frac{1}{9} = \frac{13}{72} = \sqrt{W} + \frac{1}{72}$ and $p_2^\sigma = \frac{1}{2}\cdot\frac{1}{9} + \frac{1}{2}\cdot\frac{1}{4} = \frac{13}{72} = \sqrt{W} + \frac{1}{72}$, so $\delta_1 = \delta_2 = \frac{1}{72} \in [-\sqrt{W}, \epsilon]$.
- Pure strategies give $(p_1^\pi, p_2^\pi) \in \{(1/36, 1), (1/4, 1/9), (1/9, 1/4), (1, 1/36)\}$; none hits $1/6$.
- Diagnosis (`quantitative.tex` L232–233) and tightened fix $\epsilon < \frac{W^{3/2}}{2(1+\sqrt{W})}$ (under the paper's perfect-square assumption $\sqrt{V} \in \mathbb{Z}^+$) are exact (see Nit `N4`).

---

## 4. Computational Verification & Clean-Room Checks

1. **Author's `verify.py`:**
   - AST inspection: `4318` nodes, stdlib-only (`fractions`, `itertools`, `math`), `0` float literals, `0` true-division `/` nodes (`Fraction` arithmetic throughout), `39` assertions.
   - Execution: `.venv/bin/python -B -W error -u targets/raskin-1405.4733-memdp-quant/verify.py` -> exit `0`, empty stderr, `Check 1 PASS`, `Check 2 PASS`, `Check 3 PASS`, `ALL CHECKS PASS`.
2. **Independent clean-room verification (beyond `verify.py`):**
   - **Theorem 1 same-support & boundary tests:** Built the exact same-support rescaled MEMDP $\tilde{M}_c$ (with $(3/4, 1/4)$ at $s_{m+1}$) and verified exact recovery via binary search over $\tilde{\alpha}_K \in (1/2, 3/4)$ for **both** $\ge$ and strict $>$ on $7$ additional edge cases including $n = 1$ ($a=(5), T=2$; $a=(2), T=1$), $n = 2$ ($t = 0, -1$, counts $0, 1, 2$), and $n = 6$ ($a=(1,1,1,1,1,1), T=3$, count $= 20$).
   - **Theorem 2 $k = 3$ union-cycle test:** Built a $k = 3$, $|S| = 5$ per-environment-acyclic MEMDP with a union-graph cycle ($s_1 \leftrightarrow s_2$) and environments reaching $T$ at distinct depths ($1, 2, 3$). Enumerated all $18$ pure history-dependent strategy vectors in $\mathbb{Q}^3$, verified identical polytope at $d_{\text{tight}} = |S|-1 = 4$ and $d = k(|S|-1) = 12$, computed all $6$ facets of $K = P - \mathbb{R}_{\ge 0}^3$ (including a strictly positive tilted 3D facet) via $2 \times 3$ cofactors, confirmed every cofactor satisfies Claim 2.2's Hadamard bound $U_{\max}$, and confirmed exact equality $F(s_0, u, d) = \max_\pi u \cdot N^\pi$ on every facet normal at both $d = 4$ and $d = 12$.
   - **Proposition 3 direct & sweep test:** Directly simulated $M_1^\sigma, M_2^\sigma$ for $v = (4, 9)$ ($13/72$ exact); verified on all $37$ perfect-square pairs $(v_1, v_2)$ with $2 \le v_1 < v_2$ and $v_1 v_2 \le 400$ that $\min_\sigma \max(p_1^\sigma, p_2^\sigma) - \sqrt{W} \ge \frac{W^{3/2}}{2(1+\sqrt{W})}$; confirmed the non-square nuance (`N4`) on $v = (10, 11)$.

---

## 5. Minor Non-Blocking Nits

- **`N1` (`PROOF.md` L29, L73 — `$n = 1$` edge case):** `L29` deduces `"(so n >= 2)"` from $1 \le T \le U - 1$, and `L73` writes `"since m >= 3"`. When $n = 1$ and $a_1 \ge 2$, $1 \le T \le a_1 - 1$ occurs with $n = 1$ ($m = 2$). Non-blocking: $n = 1$ is trivially handled by returning $0$, and Steps 1–4 still hold verbatim for $m = 2$ (where $R(y) \equiv 0$, $A \ge 4$, $x \le 1/128$).
- **`N2` (`PROOF.md` L105, L121–125 — same-support wiring in Step 4):** Step 4 writes the binary search against unrescaled $(M_c, \alpha_K, \alpha_K)$ rather than explicitly passing the `L105` same-support variant $(\tilde{M}_c, \tilde{\alpha}_K, \tilde{\alpha}_K)$ and noting $\tilde{\alpha}_K = \frac{1}{4} + \frac{1}{2}\alpha_K \in (1/2, 3/4) \subset (1/2, 1)$. Non-blocking: immediate from `L105` and verified by clean-room check.
- **`N3` (`PROOF.md` L140, L144, L158 — tighter effective horizon & $k = 1$):** Every compatible non-absorbing history $h$ has some $i \in E(h)$ viewing $h$ as a simple non-absorbing path in acyclic $M_i$, so length is already $\le |S| - 2 < |S| - 1 \le k(|S| - 1) = d$ (making `L140` `"length at most d"` vs. `L144` `"length < d"` completely harmless). Claim 2.2 (`L158`) states $U_{\max}$ for $k \ge 2$ (leaving trivial single-MDP $k = 1$, $U_{\max} = 1$, implicit).
- **`N4` (`TARGET.md` L24 & `PROOF.md` L189–191 — line citation drift, double $\sqrt{W}$ loss, and square-$V$ assumption):**
  1. `TARGET.md` L24 cites `quantitative.tex` L224 instead of L232–233 (`PROOF.md` L16, L189 cites L232–233 accurately).
  2. In `quantitative.tex` L231–235, Raskin–Sankur actually drop two factors of $\sqrt{W}$ (both at L232–233 in $\alpha_N + \alpha_P$, and at L234–235 claiming $\frac{W}{1+\sqrt{W}} \le 2\epsilon$ contradicts $\epsilon < \frac{1}{4}\sqrt{W}$); `PROOF.md`'s tightened bound $\epsilon < \frac{W^{3/2}}{2(1+\sqrt{W})}$ correctly fixes both.
  3. Both `quantitative.tex` L195 (`1/w_i \le \sqrt{1/W} - 1`) and `PROOF.md` L190's fix implicitly rely on $V = 1/W$ being a perfect square (`quantitative.tex` L25–30); for non-square $V = k(k+1)$, $v = (k, k+1)$ yields $\delta \sim \frac{1}{8}W^{3/2} < \frac{1}{4}W^{3/2}$. Proposition 3's counterexample $v = (4, 9)$ has $V = 36 = 6^2$, so it refutes the lemma even under the intended perfect-square restriction.
- **`N5` (`verify.py` scope):** `verify.py` tests only unrescaled $M_c$ (disclosed at `PROOF.md` L105) and only $k = 2$ for Theorem 2; both were independently verified in our clean-room checks.

---

## 6. Gate 3 Novelty Verification Caveats (For Watcher)

1. **Check `#P`-hardness of acyclic 2-env MEMDP quantitative reachability (Theorem 1):** Specifically check `2014–2026` MEMDP / POMDP / uncertain-MDP literature (Raskin, Sankur, Bordais, Chatterjee, Henzinger, Brice, Cano, Muroya, Randour, Kiefer, Forejt, Gimbert, Junges, Kwiatkowska, Norman, Parker) — in particular inspect `arXiv:2605.07537v2` (Brice et al., May 2026) to verify whether its `PSPACE`-hardness of finite-horizon MEPOMDPs genuinely relies on partial observability or already yields `PSPACE`/`#P`-hardness for fully observable acyclic MEMDPs. Also note that exact TV distance of two product distributions is known `#P`-hard in the distribution-testing literature (e.g., Bhattacharyya–Gayen–Meel–Vinodchandran); verify whether anyone previously connected product-distribution TV distance (or `#Subset-Sum`) to 2-environment MEMDP quantitative reachability.
2. **Check `Lemma \ref{lemma:hardness-epsilon}` errata / later versions (Proposition 3):** Verify whether the *FSTTCS 2014* proceedings version (`LIPIcs.FSTTCS.2014`) or any journal/erratum version of `arXiv:1405.4733` already corrected the $\epsilon < \frac{1}{4}\sqrt{W}$ bound at `quantitative.tex` L166/L232–235.
3. **Check Theorem 2 prior-art attribution:** Confirm `arXiv:2605.07537v2` details cited in `TARGET.md` and `PROOF.md` match the actual paper.
