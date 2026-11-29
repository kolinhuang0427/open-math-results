---
source: "ECCC TR07-094 (October 2007) / arXiv:0802.2868v1 (STACS 2008), Remark 5.6 (TR07-094 p. 28) / Remark 4.3 (0802.2868 p. 10)"
status: reported
owner: scout-3
created_utc: 2026-11-29
updated: 2026-11-29T20:11:00Z
identifiers:
  - "ECCC:TR07-094"
  - "arXiv:0802.2868"
  - "arXiv:0802.2868v1"
  - "10.1016/j.tcs.2016.07.017"
---

# Glaßer–Schmitz–Selivanov (2007/2008/2016): Modulus Bound $d$ for Membership in $\Sigma_1^\tau(n)$

## Exact Primary-Source Statement

From Christian Glaßer, Heinz Schmitz, and Victor L. Selivanov, *"Efficient Algorithms for Membership in Boolean Hierarchies of Regular Languages"*, `ECCC TR07-094` (October 2007), Section 5, **Remark 5.6**, p. 28 (and `arXiv:0802.2868v1` / *STACS 2008*, **Remark 4.3**, p. 10; *Theoretical Computer Science*, 2016):

> "Remark 5.6 Unfortunately, we do not obtain NL-decidability for the classes $\Sigma_1^\tau(n)$. The reason is that the $d$ in Theorem 4.6 is extremely big, i.e., we only know the upper bound $d \le (m^m)!$ where $m$ is the size of the automaton. We leave the question for an improved bound open. Note that if $d$ can be bounded polynomially in the size of the automaton, then $\Sigma_1^\tau(n)$ is decidable in NL."

Where Theorem 4.6 (`TR07-094`, p. 13; Theorem 3.4 in `arXiv:0802.2868v1`, p. 9) states:

> "Theorem 4.6 In notation of Lemma 4.5, $L(M) \in \Sigma_1^\tau(n)$ implies $L(M) \in \Sigma_1^{\tau_d}(n)$."
> *(with $c = |M|^{|M|}$ and $d = c!$ in Lemma 4.5).*

## Gate 1 Novelty Receipt

Checked 2026-11-29:
- Local `targets/`: `0` matches (`TR07-094`, `0802.2868`, `Selivanov`, `Schmitz`, `Sigma_1^\tau`; existing `cohen-1971-dot-depth-decidability` is Cohen–Brzozowski 1971 dot-depth level-$k \ge 4$ decidability and `glasser-cs0011019-sparse-weak-reductions` is sparse NP reductions).
- `tools/novelty_grep.py "0802.2868" "Sigma_1^\tau"` and `"TR07-094" "Selivanov" "Boolean Hierarchies of Regular"`: `0` hits across `0/1906` snapshot files.
- `tools/isitsolved_watch.py query "TR07-094" "0802.2868" "Boolean Hierarchies of Regular" "Selivanov"`: exit code `0` (`0` hits).
- Forward citations via Crossref + OpenCitations (`2026-11-29`):
  - Journal version `10.1016/j.tcs.2016.07.017` (*Theoretical Computer Science*, Sept 2016): `3` OpenCitations citers (`10.1016/j.topol.2019.106975` 2020; `10.1007/978-3-030-23247-4_18` 2019; `10.1007/978-3-030-30229-0_10` 2020 — all on well-quasi-orders / duality).
  - Web searches (`2026-11-29`) confirmed Remark 5.6 / Remark 4.3 remained open through both STACS 2008 and TCS 2016.

## Resolution Summary

We resolve both halves of the open modulus-bound question in Remark 5.6 (`arXiv:0802.2868v1` Remark 4.3) for every Boolean-hierarchy level $n \ge 1$:
1. **No polynomial bound exists (superpolynomial Landau lower bound):** For every $n \ge 1$ and every $r \ge 1$, an explicit binary-alphabet DFA $M_r$ with $m_r = r + 2 + \sum_{i=1}^r p_i = \Theta(r^2 \ln r)$ states satisfies $L(M_r) \in \Sigma_1^{\tau_{D_r}}(1) \subseteq \Sigma_1^\tau(n)$ (witnessed by a quantifier-free sentence $\Phi_r$) while $L(M_r) \in \Sigma_1^{\tau_d}(n) \iff D_r \mid d$, where $D_r = \prod_{i=1}^r p_i = \exp\big((1+o(1))\sqrt{m_r \ln m_r}\big)$. Thus the threshold $d(m, n)$ is superpolynomial in $m$ for every $n \ge 1$, ruling out a polynomial bound in Remark 5.6.
2. **Doubly-exponential upper-bound improvement over $(m^m)!$:** Replacing $c = m^m$ and $d = (m^m)!$ by the least common multiple of the periods of nontrivial strongly connected components in the $K$-fold product DFA $M^K$ with $K = \min(2^{n+1}-1, m)$, together with Frobenius/Schur loop-length matching and rightmost-descendant pumping, proves Theorem 4.6 holds with
   $$d(M, n) = \operatorname{lcm}\{P(C) : C \text{ nontrivial SCC of } M^K\} \le g(m^K) = \exp\big((1+o(1))\sqrt{m^K \ln(m^K)}\big)$$
   (where $g$ is Landau's function; e.g., $K \le 3$ for $n=1$, reducing $(m^m)! \approx 2^{m^m \log m}$ to $\exp(O(m^{3/2}\sqrt{\ln m}))$).
