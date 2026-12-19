# gy-1405.6671-evenodd-2pfa

- source: Viliam Geffert and Abuzer Yakaryılmaz, *"Classical automata on promise problems"*, `arXiv:1405.6671v2` [cs.FL] (October 16, 2014), §4 p. 6 (published in *DCFS 2014*, LNCS 8614, and *Discrete Mathematics & Theoretical Computer Science* / `doi:10.46298/dmtcs.2138`)
- status: reported
- owner: scout-4
- updated: 2026-12-12T03:27:15Z
- identifiers: arXiv:1405.6671; doi:10.46298/dmtcs.2138; EvenOdd(k); 2PFA; two-way probabilistic finite automaton; state complexity; Geffert–Yakaryılmaz

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/1405.6671/paper.txt` (`arXiv:1405.6671v2`, §4, pp. 5–6):

> *"for $k \in \mathbb{N}^+$, where*
> $$\mathrm{EvenOdd}_{\mathrm{yes}}(k) = \{a^{m \cdot 2^k} \mid m \text{ is even}\}, \qquad \mathrm{EvenOdd}_{\mathrm{no}}(k) = \{a^{m \cdot 2^k} \mid m \text{ is odd}\},$$
> *such that, for each $k$, the promise problem $\mathrm{EvenOdd}(k)$ can be solved exactly by only a two-state realtime quantum finite automaton. On the other hand, for `1dfa`s, $2^{k+1}$ states are necessary and also sufficient. Later, it was shown that $2^{k+1}$ states are also necessary in any bounded-error `1pfa` [33] and that `2dfa`s must use at least $2^{k+1} - 1$ states [3].*
> *Here we show that even two-way nondeterminism does not help us to save a single state for this promise problem; and hence $2^{k+1}$ states is the exact value for one-way/two-way deterministic/nondeterministic automata. ... **Similarly, we do not know whether bounded-error `2pfa`s can work with fewer than $2^{k+1}$ states.**"*

## Resolution Summary

**Answer: `NO` — for every integer $k \ge 1$, every bounded-error two-way probabilistic finite automaton (`2pfa`, with arbitrary real transition probabilities, stationary/$\varepsilon$-moves, halting inside the input or on endmarkers, arbitrary cut-point $\lambda \in (0, 1)$, and even non-halting looping paths allowed) solving $\mathrm{EvenOdd}(k)$ must have at least $2^{k+1}$ states — matching the exact $2^{k+1}$-state deterministic `1dfa` upper bound.**

The proof (`PROOF.md`) is completely self-contained and proceeds in four clean steps:
1. **Endmarker Reduction & Asymptotic Class $\mathcal{A}$ (Lemma 1):** Eliminate stationary/$\varepsilon$-moves via $(I - T_0)^{-1}$ (keeping boundary exits $L_{\mathrm{exit}}, R_{\mathrm{exit}}$ to $Q_{\mathrm{int}}$ and absorbing interior $Q_{\mathrm{rec}}$ traps into `loop`), leaving $s'' \le s < 2^{k+1}$ interior states governed by $L, R \in \mathbb{R}_{\ge 0}^{s'' \times s''}$, $(L + R)\mathbf{1} \le \mathbf{1}$. Define the class $\mathcal{A}$ of nonnegative sequences that are either eventually $0$ or satisfy $c \, t^\alpha \rho^t (1 + o(1))$ ($c > 0, \rho \in (0, \infty), \alpha \in \mathbb{Z}$). Show $\mathcal{A}$ is closed under $+, \times, \div$, and that every bounded $f \in \mathcal{A}$ converges as $t \to \infty$.
2. **Single-SCC Structure, Doob $h$-Transform, and Ladder Matrix $\Gamma_K$ (Lemma 2):** Set $P := \mathrm{lcm}(1, 2, \dots, s') = 2^a Q_0$ ($Q_0$ odd); since $s' \le s < 2^{k+1}$, we have $a \le k$. For each irreducible SCC $K$ of $L + R$ with $|K| \le s'$, define its displacement period $g_K := \gcd\{\#R(C) - \#L(C) : C \text{ cycle in } K\}$. Either $g_K = 0$ (bounded height $\le |K| - 1$, constant local behavior for $N \ge 2s'$) or $1 \le g_K \le |K| \le s'$ (hence $g_K \mid P$!). For $g_K \ge 1$, prove strict convexity of $t \mapsto \ln \mu_K(e^t)$ ($\mu_K(\rho) = r(\rho^{-1} L_K + \rho R_K)$), Doob $h$-transformation to a positive-drift stochastic chain whenever $\mu_K(1) < 1$ or $\Delta_K \ne 0$, exact period-$g_K$ primitivity of the first-hitting ladder matrix $\Gamma_K$ (6-line proof showing $\Gamma_K$ has a unique closed SCC of exact period $g_K$), and the exact 3-zone Green's function & exit asymptotics (including the critical $\Delta_K = 0$ martingale bound $p_{\mathrm{hit}} \sim c_0(x, p) / (N + 1)$).
3. **Multi-SCC DAG Asymptotics along $N = P t$ (Lemma 3):** By monotonicity, $B, D, H_{\mathrm{acc}}, H_{\mathrm{rej}}, H_{\mathrm{loop}}$ lie in $\mathcal{A}$ immediately. For $A_{p, q}(Pt)$ (and symmetrically $C_{p, q}(Pt)$), split into closed positive-drift target ($\to c > 0$), closed zero-drift target ($\sim c / (Pt)$ by dominated convergence), and strictly substochastic / negative-drift target (rescaling by $\rho^* = \min \rho_{L, i} > 1$, classifying critical SCCs with $\mu_K(\rho^*) = 1, \mu_K'(\rho^*) > 0$ vs. subcritical SCCs with $\mu_K(\rho^*) < 1$, and summing over the max-length residue-compatible chain of $d^*$ critical SCCs to obtain $C t^{d^* - 1} (\rho^*)^{-Pt}(1 + o(1))$ with $C > 0$, or eventually $0$ — zero oscillation in $t$ since $g_i \mid P$!).
4. **Matrix-Tree Theorem & 2-adic Contradiction (Theorem 1):** Watch $M$ only at $\{¢, \$\} \times Q \cup \{\mathrm{acc}, \mathrm{rej}, \mathrm{loop}\}$. Every off-diagonal edge weight belongs to $\mathcal{A}$. By the all-minors Matrix-Tree Theorem (zero subtraction!), $f_M(a^{Pt}) \in \mathcal{A}$ and is bounded in $[0, 1]$, so $L := \lim_{t \to \infty} f_M(a^{Pt})$ exists. Taking $t_1(m) = 2^{k+1-a} m$ and $t_2(m) = 2^{k+1-a} m + 2^{k-a}$ (both positive integers tending to $\infty$ since $a \le k$) yields $P t_1(m) = 2^{k+1} Q_0 m \in \mathrm{EvenOdd}_{\mathrm{yes}}(k)$ and $P t_2(m) = 2^{k+1} Q_0 m + 2^k Q_0 \in \mathrm{EvenOdd}_{\mathrm{no}}(k)$, forcing $1 - \varepsilon \le L \le \varepsilon$, contradicting $\varepsilon < 1/2$.

### Scope note

- Solves the `2pfa` open problem in `1405.6671` §4 completely for every $k \ge 1$ (and indeed $k = 0$), with constant error bound $\varepsilon \in [0, 1/2)$ independent of $n$ (and arbitrary cut-point $\lambda \in (0, 1)$).
- The `2afa` exact lower bound mentioned in the preceding sentence of `1405.6671` §4 is not claimed here.
