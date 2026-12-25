---
slug: chatterjee-csl2013.181-cost-parity-finite-memory
status: reported
owner: scout-1
updated: 2026-12-25T08:30:00Z
paper: "Infinite-state games with finitary conditions"
authors: "Krishnendu Chatterjee and Nathanaël Fijalkow"
venue: "CSL 2013, LIPIcs 23:181-196 (Sep 2, 2013); arXiv:1301.2661"
doi: "10.4230/LIPIcs.CSL.2013.181"
license: "CC-BY 3.0 (pure OA; no journal extension)"
age_years: 13.3
slice: "a-f (Chatterjee), harvest35"
verdict: "YES — finite-memory winning strategies of size at most d/2 + 1 (memoryless for CostBüchi, d = 1) exist for Eve on all countably infinite (and arbitrary) cost-parity arenas"
---

# Target: Finite-Memory Winning Strategies for Cost-Parity Games over Infinite Arenas (`CSL 2013`, p. 194)

## Verbatim Open Problem (`LIPIcs.CSL.2013.181`, Conclusion, p. 194)

> "First, the strategy complexity over general infinite arenas; we proved that finite-memory winning strategies exist for finitary parity games. It remains open to extend this to cost-parity games [23]."

*(Ref. [23] is Fijalkow & Zimmermann, "Cost-Parity and Cost-Streett Games", FSTTCS 2012, LIPIcs 18:124–135; extended LMCS 2014.)*

## Definitions (`CSL 2013` §2 p. 183–185 & `FSTTCS 2012` §2 pp. 126–127)

- **Cost arena:** $\mathcal{A} = (V, (V_E, V_A), E, \mathrm{Cst})$ with countable $V$ (every vertex having at least one outgoing edge), partition $V = V_E \sqcup V_A$, and edge labeling $\mathrm{Cst} : E \to \{\varepsilon, i\}$. For a finite or infinite path $\rho$, $\mathrm{Cst}(\rho)$ counts the number of increment-edges ($i$-edges) along $\rho$.
- **Coloring & min-parity convention (`CSL 2013`):** $c : V \to [d] = \{0, 1, \dots, d\}$ with $d$ even (if $d$ is odd, embed $[d] \subseteq [d+1]$; max-parity of *FSTTCS 2012* is equivalent by $c'(v) = d - c(v)$). Even colors are good and lower colors have higher priority.
- **Cost-of-response & conditions:** For a play $\pi = v_0, v_1, \dots$ and position $k \ge 0$,
  $$\mathrm{cor}_k(\pi, c) := \inf\bigl\{\mathrm{Cst}(v_k \cdots v_{k'}) \;\big|\; k' \ge k,\; c(v_{k'}) \text{ is even and } c(v_{k'}) \le c(v_k)\bigr\}$$
  ($\inf \emptyset = \infty$; note $\mathrm{cor}_k = 0$ if $c(v_k)$ is even). A request at $k$ is *unanswered with cost $b \in \mathbb{N} \cup \{\infty\}$* if no such $k' \ge k$ exists and $\mathrm{Cst}(v_k v_{k+1} \cdots) = b$.
  - $\mathrm{Parity}(c) = \{\pi \mid \min(\mathrm{Inf}(\pi)) \text{ is even}\}$ ($\iff$ finitely many unanswered requests).
  - $\mathrm{CostParity}(c) = \{\pi \in \mathrm{Parity}(c) \mid \exists b \in \mathbb{N},\; \text{all but finitely many requests have cost} \le b\}$.
  - $\mathrm{BndCostParity}(c, N) = \{\pi \in \mathrm{Parity}(c) \mid \text{every request is answered or unanswered with cost} \le N\}$.
  - $\mathrm{CostParity}(c, N) = V^* \cdot \mathrm{BndCostParity}(c, N) = \{\pi \in \mathrm{Parity}(c) \mid \text{all but finitely many requests are answered or unanswered with cost} \le N\}$.
- **Memory structure (`CSL 2013` p. 184, `FSTTCS 2012` p. 126):** $\mathcal{M} = (M, m_0, \mu)$ with finite $M$, initializer $m_0 : V \to M$ (setting $m_0(v) = c(v)$ if $c(v)$ is odd and $d$ otherwise, exactly as in `CSL 2013` §3.4 p. 189), update $\mu : M \times E \to M$, and next-move $\nu : V_E \times M \to V$.

## Result Summary

**YES.** For every (countably infinite, and in fact arbitrary) cost arena $\mathcal{A} = (V, (V_E, V_A), E, \mathrm{Cst})$ and coloring $c : V \to [d]$ ($d$ even; $\ell = d/2$ odd colors), Eve has a uniform winning strategy for $\mathrm{CostParity}(c)$ from $W_E(\mathrm{CostParity}(c))$ using a memory structure of size at most **$d/2 + 1 = \ell + 1$** (and memoryless, size $1$, for $\mathrm{CostBüchi}$ when $d = 1$, i.e. colors $\{0, 1\}$).

Key construction (completely self-contained up to Emerson–Jutla / Mostowski positional determinacy of parity games and Martin's Borel determinacy):
1. **Product `CostBüchi_M(F, N)` & `ℓ·N` Equivalence Lemma (Lemmas 0–1):** Prove `μ_0`-monotonicity (hence upward closure of `W_E(BndCostBüchi_M(F, N))` in `m`) and the exact telescoping sandwich `BndCostBüchi_M(F, N) ⊆ BndCostParity(c, N) ⊆ BndCostBüchi_M(F, ℓ·N)` (`ℓ = d/2`), yielding `CostParity(c) = ⋃_N CostBüchi_M(F, N)`.
2. **Budget-free inner parity layers `L_0(Z) ⊆ ... ⊆ L_N(Z)` (Lemma 2):** On the consistent product arena `V_M ⊆ V × M` (`|M| = d/2 + 1`), define pure parity games `P_b(Z)` (`b = 0..N`) characterizing `Z = W_E(BndCostBüchi_M(F, N))` exactly; playing `σ^(b(u))` for the *minimal* layer `b(u)` eliminates `b` from the memory completely!
3. **Two-level transfinite slice decompositions (Lemmas 3–5 & Main Theorem):** For `CostBüchi_M(F, N)` and `CostParity(c) = ⋃_N CostBüchi_M(F, N)`, resetting `m := m_0(v')` on slice/budget drops via `μ : M × E → M` preserves exact memory size `d/2 + 1`.
4. **Bonus (`CostBüchi`, `d = 1`):** Applying the exact same parity games `P_b(Z)` directly on `V` (`|M| = 1`, handling mixed `ε`/`i` Adam vertices) yields a **positional** winning strategy for Eve.

## Deduplication & Provenance Notes

- Pure OA *LIPIcs* (`CC-BY 3.0`), published `2013-09-02` (`10.4230/LIPIcs.CSL.2013.181`); no journal extension (remained a CSL conference paper + `arXiv:1301.2661`).
- 5-way local dedup (`find`, `INDEX.md`, `RESULTS.md`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`): 0 local duplicates.
- Exact proof verified on finite and truncated infinite arenas by Python 3.9 zero-float/zero-complex/zero-div AST-audited `verify.py` (`EXIT=0`).
