# fw-0011052-unary-pfst-emptiness

- source: Rūsiņš Freivalds and Andreas Winter, *"Quantum Finite State Transducers"*, `arXiv:quant-ph/0011052` (November 13, 2000), §3 Conjecture 7 (p. 7); published in *SOFSEM 2001*, LNCS, pp. 233–242 (`doi:10.1007/3-540-45627-9_20`)
- status: reported
- owner: scout-4
- updated: 2026-12-12T03:27:15Z
- identifiers: arXiv:quant-ph/0011052; doi:10.1007/3-540-45627-9_20; Conjecture 7; unary pfst; probabilistic finite state transducer; emptiness problem; Freivalds–Winter

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/quant-ph_0011052/paper.txt` (`quant-ph/0011052`, §3, p. 7):

> *"Conjecture 7 The emptiness problem for probabilistic and quantum fst computing a relation with probability 0.99 is decidable.*
> ***The emptiness problem for probabilistic and quantum fst computing a relation with a single–letter input alphabet, with probability $1/2 + \varepsilon$ is decidable.***"

And from §1 Definition 2 (p. 3):

> *"For $\alpha > 1/2$ we say that $T$ computes the relation $R$ with probability $\alpha$ if for all $v$, whenever $(v, w) \in R$, then $T(w|v) \ge \alpha$, and whenever $(v, w) \notin R$, then $T(w|v) \le 1 - \alpha$."*

## Resolution Summary

**Answer for the probabilistic single-letter case (Conjecture 7, sentence 2, `pfst`): `YES` — decidable!**

In fact, we prove a strictly stronger effective theorem (`PROOF.md`, 100% self-contained, zero external theorems): for **every** single-letter `pfst` $T$ with rational transition probabilities (arbitrary finite state set $Q$, initial/end markers `‡, $`, arbitrary output strings $f_\ddagger, f_a, f_\$ : Q \to \Sigma_2^*$, including empty outputs and early halting on `a`) and **every** pair of rationals $\alpha \in (0, 1]$ and $\delta \in (0, \alpha)$ with $\alpha > \delta / 2$, the gap emptiness problem — distinguishing *"there exist $n \in \mathbb{N}, y \in \Sigma_2^*$ with $T(y | a^n) \ge \alpha$"* from *"for all $n \in \mathbb{N}, y \in \Sigma_2^*$, $T(y | a^n) \le \alpha - \delta$"* — is **effectively decidable**. Setting $\alpha = 1/2 + \varepsilon$ and $\delta = 2\varepsilon$ (for any rational $\varepsilon \in (0, 1/2)$) resolves the single-letter `pfst` emptiness problem of Conjecture 7 verbatim.

Proof ingredients (all fully effective using exact rational arithmetic):
1. **Effective transient cutoff $T_0$ (Lemma 1):** Compute $\theta = \max_{q \in Q_{\mathrm{tr}}} \sum_{p \in Q_{\mathrm{tr}}} (M^r)_{q, p} \in [0, 1) \cap \mathbb{Q}$ and pick $T_0$ with $\theta^{\lfloor T_0 / r \rfloor} < \delta / 8$, bounding all early-accepts at steps $t > T_0$ and all closed-SCC entries at steps $t_0 > T_0$ simultaneously by $\delta / 8$.
2. **Closed-SCC dichotomy: monoperiodic vs. spreading (Lemma 2):** Every closed SCC $C$ of $M = V_a|_{Q_{\mathrm{non}}}$ is effectively classified as either (i) **degenerate** ($f_a \equiv \varepsilon$ on $C$), (ii) **monoperiodic** (potential $\Phi : C \to \mathbb{Z}$ and phase $\psi : C \to \mathbb{Z}_{|z|}$ aligning every edge output with a unique primitive root $z \in \Sigma_2^+$, so every $(u, v, m)$ produces a single deterministic word and $\rho_C p_C \equiv 0 \pmod{|z|}$), or (iii) **spreading** (containing two equal-length closed walks at $u_0$ with distinct outputs $A \ne B$). Prove effectively via block independence + Stirling/exponential bounds that for every spreading SCC $C$, $\max_y \Pr[\text{enter } C \text{ at } \le T_0, \text{ end in } C, \text{ output } y] \to 0$ with explicit threshold $N_1(C, \delta)$ giving $< \delta / (8s)$.
3. **Effective periodic convergence & Fine–Wilf collision stabilization (Lemma 3):** Using explicit minorization $\gamma > 0$ on primitive blocks of $M_C^P$ ($P = \mathrm{lcm}_C p_C$) and explicit threshold $N^* \ge \max(T_0, N_1)$, show that for each residue $r \in \{0, \dots, P - 1\}$, all colliding pairs of `(entry path of len <= T_0, exit state v in monoperiodic/degenerate C)` (plus early accepts at $t \le T_0$) form a **finite, $t$-independent** partition into equivalence classes $\mathcal{E}_j(r)$ whose exact rational limiting probabilities $p_j(r)$ approximate $T(y | a^{Pt+r})$ to within $\delta / 2$ for all $Pt + r \ge N^*$, while all non-$\mathcal{E}_j(r)$ strings have probability $< \delta / 2$.
4. **Decision algorithm (Theorem 1):** Check all $n < N^*$ exactly; for each $r \in \{0, \dots, P - 1\}$, test whether any $p_j(r) \ge \alpha - \delta / 2$.

### Scope note (strict partial resolution of Conjecture 7)

- **Proved:** Sentence 2 of Conjecture 7 for **`pfst`** (single-letter input alphabet, rational transitions, any rational $\alpha = 1/2 + \varepsilon$ with $\varepsilon \in (0, 1/2)$; in fact any rational $(\alpha, \delta)$ with $0 < \delta/2 < \alpha \le 1$).
- **Not claimed:** Sentence 2 for **`qfst`** (quantum single-letter transducers) and Sentence 1 ($\alpha = 0.99$, general input alphabet for `pfst`/`qfst`) remain open.
