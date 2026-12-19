# chh-1511.04893-zcfgr-transfer-presburger

- source: Dmitry Chistikov, Christoph Haase, and Simon Halfon, *"Context-Free Commutative Grammars with Integer Counters and Resets"* (`arXiv:1511.04893v2` [cs.FL], June 24, 2016; published in *Theoretical Computer Science* **735**:147–161, July 2018, `doi:10.1016/j.tcs.2016.06.017`, Section 5 *"Conclusion"*, pp. 28–29 of author PDF `chh-18.pdf`, `conclusion.tex` ll. 28–31)
- status: reported
- owner: scout4b
- updated: 2026-12-12T06:14:00Z
- identifiers: arXiv:1511.04893; doi:10.1016/j.tcs.2016.06.017; Chistikov; Haase; Halfon; Z-CFCG_R; ZCFGr; context-free commutative grammars; integer counters; resets; transfer operations; Presburger arithmetic; semilinear; communication-free Petri nets

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/1511.04893/conclusion.tex` (ll. 28–31; identical in the published journal author PDF `chh-18.pdf`, Section 5 *"Conclusion"*, p. 29, with macro `\ZCFGr` = `$\mathbb{Z}$-CFCG$_{\text{R}}$`):

> *"As for future work, it would be interesting to investigate whether $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ can be extended with transfer operations while retaining definability of their reachability sets in Presburger arithmetic."*

*(Context from `intro.tex` ll. 64–68 and `prelim_new.tex` Definition 2: a $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ is $\mathcal{G} = (N, C, P, S)$ with configurations $(s, \vec{u}) \in N^\odot \times \mathbb{Z}^C$ and reachability set $\mathit{reach}(\mathcal{G}, \vec{u}) = \{\vec{v} \in \mathbb{Z}^C : (S, \vec{u}) \to^*_{\mathcal{G}} (t, \vec{v}) \text{ for some } t \in N^\odot\}$. We settle the question under the standard Petri-net/VASS transfer operation $\mathrm{xfer}(i \to j)$: $c_j \leftarrow c_j + c_i;\; c_i \leftarrow 0$ for distinct $i, j \in C$, and also note the trivial refutation under the non-destructive copy reading $c_j \leftarrow c_j + c_i$.)*

## Resolution Summary

**Answer: `NO` — extending $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ (or even reset-free $\mathbb{Z}\text{-}\mathrm{CFCG}$, or even non-negative communication-free Petri nets / BPP nets) with elementary single-counter transfer operations destroys Presburger-definability (equivalently, semilinearity) of reachability sets.**

Define the 4-nonterminal, 5-counter, 5-rule grammar $\mathcal{G} = (N, C, P, S)$ with $N = \{S, A, B, T\}$, $C = \{x_p, x_q, b, n, y\}$, starting from $(S, \vec{0})$:
- $r_0$: consume $S$, produce $A + T$, identity map, $x_p \mathrel{+}= 1$.
- $r_1$: consume $A$, produce $B + B$, $\mathrm{xfer}(x_q \to b)$ ($b \mathrel{+}= x_q;\; x_q \leftarrow 0$), additive update $\vec{0}$.
- $r_2$: consume $B$, produce $A$, $\mathrm{xfer}(x_p \to b)$ ($b \mathrel{+}= x_p;\; x_p \leftarrow 0$), $y \mathrel{+}= 1$.
- $r_{pq}$: consume $T$, produce $T$, $\mathrm{xfer}(x_p \to x_q)$ ($x_q \mathrel{+}= x_p;\; x_p \leftarrow 0$), $n \mathrel{+}= 1$.
- $r_{qp}$: consume $T$, produce $T$, $\mathrm{xfer}(x_q \to x_p)$ ($x_p \mathrel{+}= x_q;\; x_q \leftarrow 0$), additive update $\vec{0}$.

**Theorem 1:** Letting $\mathcal{S} := \{(n, y) \in \mathbb{N}^2 : (0, 1, 0, n, y) \in \mathit{reach}(\mathcal{G}, \vec{0})\}$, we have:
1. Every $\vec{v} \in \mathit{reach}(\mathcal{G}, \vec{0})$ lies in $\mathbb{N}^5$ (counters never go negative).
2. Every $(n, y) \in \mathcal{S}$ satisfies $n \ge 1$ and $0 \le y \le 2^{n+1} - 2$.
3. Conversely, for **every** $n \ge 1$, $(n, 2^{n+1} - 2) \in \mathcal{S}$ (attained in $3 \cdot 2^n + 2n - 3$ rule steps).
4. Consequently, $\mathcal{S}$ is not semilinear, so $\mathit{reach}(\mathcal{G}, \vec{0})$ is **not** definable in Presburger arithmetic.

**Corollaries (all immediate):**
- Holds for $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ extended with single-counter transfers (since $R_p = \emptyset$), and even with **4 counters** $\{x_p, x_q, n, y\}$ using resets $R_{r_1} = \{x_q\}, R_{r_2} = \{x_p\}$ and only the single transfer pair $x_p \leftrightarrow x_q$.
- Holds for **reset-free** $\mathbb{Z}\text{-}\mathrm{CFCG}$ with single-counter transfers (zero resets, zero negative updates, all updates in $\{0, 1\}$).
- Holds for **non-negative communication-free Petri nets** (`BPP` nets) with single-counter transfers (every reachable counter vector lies in $\mathbb{N}^5$).
- Holds for **empty-marking reachability** $\{\vec{v} \in \mathbb{Z}^C : (S, \vec{0}) \to^* (\varepsilon, \vec{v})\}$ by adding the three erasing rules $A \to \varepsilon, B \to \varepsilon, T \to \varepsilon$ (identity map, $\vec{0}$).
- Holds trivially under the non-destructive **copy** interpretation $c_j \leftarrow c_j + c_i$ (1 nonterminal, 2 counters, 1 rule $S \to S$ with $y \leftarrow y + y, n \leftarrow n + 1$ from $(0, 1)$, or 2 rules from $\vec{0}$, yielding $\{(n, 2^n) : n \ge 0\}$).

### Scope note (explicit disclaimers)

- **Resolved:** The open future-work question from `arXiv:1511.04893v2` / *TCS* **735**:147–161 (2018) Section 5 (11 yrs open since v1 Nov 2015), answered in the negative under both standard non-duplicating Petri-net transfers and non-destructive copies, with or without resets, over $\mathbb{Z}$ or $\mathbb{N}$, and for both arbitrary final non-terminal $t \in N^\odot$ and empty final non-terminal $t = \varepsilon$.
- **Not claimed:** Decidability or complexity of reachability, coverability, or inclusion for $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$ with transfers; the case of restricted (e.g., acyclic / unidirectional) transfer graphs without a 2-cycle $x_p \leftrightarrow x_q$; or a characterization of $\mathit{reach}(\mathcal{G}, \vec{0})$ outside the slice $\mathcal{S}$.
