# agky-1405.7849-partialmod-pobdd

- source: Farid Ablayev, Aida Gainutdinova, Kamil Khadiev, and Abuzer Yakaryılmaz, *"Very narrow quantum OBDDs and width hierarchies for classical OBDDs"*, `arXiv:1405.7849v1` [cs.CC] (May 30, 2014), §3 Remark 1 (p. 5); published in *DCFS 2014*, LNCS 8614, pp. 53–64, and *Lobachevskii Journal of Mathematics* **37**(6):670–682 (2016)
- status: reported
- owner: scout-4
- updated: 2026-12-12T02:56:45Z
- identifiers: arXiv:1405.7849; PartialMOD; non-stable probabilistic OBDD; bounded-error POBDD; quantum vs classical OBDD; Ablayev–Gainutdinova–Khadiev–Yakaryılmaz

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/1405.7849/paper.txt` (`arXiv:1405.7849v1`, §2–§3, pp. 4–5):

> *"We say that a function $f$ is computed by $P_n$ with bounded error if there exists an $\varepsilon \in (0, 1/2]$ such that $P_n$ accepts all inputs from $f^{-1}(1)$ with a probability at least $1/2 + \varepsilon$ and $P_n$ accepts all inputs from $f^{-1}(0)$ with a probability at most $1/2 - \varepsilon$."*
>
> *"we define a partial function:*
> $$\mathrm{PartialMOD}_n^k(\nu) = \begin{cases} 1, & \text{if } \#_1(\nu) \equiv 0 \pmod{2^{k+1}}, \\ 0, & \text{if } \#_1(\nu) \equiv 2^k \pmod{2^{k+1}}, \\ *, & \text{otherwise}, \end{cases}$$
> *where the function is not defined for the inputs mapping to '$*$'."*
>
> *"Theorem 1. For any $k \ge 0$, $\mathrm{PartialMOD}_n^k$ can be solved by a stable quantum ID-OBDD with width 2 exactly.*
> *We show that the width of deterministic, or bounded-error stable probabilistic OBDDs that solve $\mathrm{PartialMOD}_n^k$ cannot be less than $2^{k+1}$.*
> *Remark 1. ... Deterministic stable ID-OBDD with width $2^{k+1}$ for $\mathrm{PartialMOD}_n^k$ can be easy constructed. **We left open the case for bounded-error non-stable probabilistic OBDDs.**"*

## Resolution Summary

**Answer: Any family of bounded-error non-stable probabilistic OBDDs (even with arbitrary variable orderings $\pi_n$, arbitrary initial state distributions, arbitrary cut-point $\lambda \in (0, 1)$, and even succeeding on only infinitely many input lengths $n$) computing $\mathrm{PartialMOD}_n^k$ must have width at least $2^{k+1}$ — matching the deterministic stable ID-OBDD upper bound of $2^{k+1}$ identically.**

The proof (`PROOF.md`) is 100% self-contained and elementary (zero external citations):
1. **Lemma 1 (Ramsey extraction + compactness):** Fix $k \ge 0$, $w \in \{1, \dots, 2^{k+1} - 1\}$, $\lambda \in (0, 1)$, and $\varepsilon > 0$. By symmetry of $\mathrm{PartialMOD}_n^k$, relabel each $P_n$ into natural order $(1, \dots, n)$ and pad layers to uniform width $w$. Define prefix state vectors $v_a = M_a^0 \cdots M_1^0 v_0 \in \Delta_w$, suffix acceptance vectors $f_a^T = f_n^T M_n^0 \cdots M_{a+1}^0 \in [0, 1]^w$, and pairwise single-`1` transition matrices $O_{a, b} = M_b^1 M_{b-1}^0 \cdots M_{a+1}^0 \in \mathcal{S}_w$ ($0 \le a < b \le n$). Quantizing to mesh $1/K$ ($K = \lceil 2w/\eta \rceil$, $\eta = \varepsilon/(2(L+1))$), pigeonhole on $\{0, \dots, n\}$ followed by 2-color Ramsey on pairs yields $0 \le i_0 < i_1 < \dots < i_L \le n$ with all $v_{i_r}, f_{i_r}, O_{i_a, i_b}$ within $\eta$ of $(v_{i_0}, f_{i_0}, O_{i_0, i_1})$. Testing inputs $\nu^{(m)}$ with `1`s at $\{i_1, \dots, i_m\}$ and `0`s elsewhere gives $|f_{i_m}^T O_{i_{m-1}, i_m} \cdots O_{i_0, i_1} v_{i_0} - f_{i_0}^T O_{i_0, i_1}^m v_{i_0}| \le \varepsilon/2$. Letting $L \to \infty$ and extracting a convergent subsequence by compactness of $\Delta_w \times [0, 1]^w \times \mathcal{S}_w$ yields a single $(v^*, f^*, M) \in \Delta_w \times [0, 1]^w \times \mathcal{S}_w$ satisfying $(f^*)^T M^m v^* \ge \lambda + \varepsilon/2$ for all $m \equiv 0 \pmod{2^{k+1}}$ and $\le \lambda - \varepsilon/2$ for all $m \equiv 2^k \pmod{2^{k+1}}$.
2. **Lemma 2 (Self-contained periodic convergence of finite column-stochastic matrices):** Decomposing $[w]$ into transient states $T$ and closed SCCs $C$ with periods $p_C \le |C| \le w$, and setting $P = \mathrm{lcm}_C p_C$, we prove from first principles (via cyclic-class primitivity, $\ell_1$-contraction, transient draining, and monotone mass arrival) that $M^{Pt} v^*$ converges in $\ell_1$ to a fixed limit $u_0 \in \Delta_w$ as $t \to \infty$.
3. **Theorem 1 (2-adic period contradiction):** Writing $P = 2^a Q$ with $Q$ odd, every $p_C \le w < 2^{k+1}$ gives $v_2(p_C) \le k$, hence $a \le k$. Then $m_1(t) = 2^{k+1} Q t \equiv 0 \pmod{2^{k+1}}$ and $m_2(t) = 2^{k+1} Q t + 2^k Q \equiv 2^k \pmod{2^{k+1}}$ are both positive multiples of $P$ tending to $\infty$, forcing $\lambda + \varepsilon/2 \le (f^*)^T u_0 \le \lambda - \varepsilon/2$, contradicting $\varepsilon > 0$.

### Scope note

- Matches the paper's exact definition of bounded-error POBDD: constant error margin $\varepsilon \in (0, 1/2]$ (and fixed cut-point $\lambda \in (0, 1)$, generalizing $\lambda = 1/2$) independent of $n$, and fixed constant width $w < 2^{k+1}$.
- Non-constant vanishing margin $\varepsilon(n) \to 0$ (unbounded-error / weak-error POBDDs) and growing width $w = w(n)$ are outside the model and not addressed.
- Also works with `1`-bit `PartialMOD_n^k` where inputs are padded with arbitrary fixed bits, and does not assume stability, ID variable order, deterministic start state, or binary output vector $f_n \in \{0, 1\}^w$.
