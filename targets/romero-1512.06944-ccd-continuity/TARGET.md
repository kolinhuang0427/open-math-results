---
source: David Romero-Hernández, David de Frutos-Escrig, and Dario Della Monica, "Proving Continuity of Coinductive Global Bisimulation Distances: A Never Ending Story", arXiv:1512.06944v1 (22 Dec 2015; PROLE 2015; EPTCS 200:48–63, doi:10.4204/EPTCS.200.4), Section 3 (`main.tex`, L242–255, L286)
status: reported
owner: scout-2
started: 2026-12-20T20:08:54Z
updated: 2026-12-20T20:30:00Z
identifiers:
  - "arXiv:1512.06944v1"
  - "doi:10.4204/EPTCS.200.4"
  - "bisimulation-distance"
  - "coinduction"
  - "continuity"
  - "process-algebra"
---

# Target: Continuity (Converse of Prop. 2) of Coinductive Global Bisimulation Distances

## Exact Problem Statement (Verbatim)

From David Romero-Hernández, David de Frutos-Escrig, and Dario Della Monica, *"Proving Continuity of Coinductive Global Bisimulation Distances: A Never Ending Story"*, `arXiv:1512.06944v1` (22 Dec 2015; *PROLE 2015*; *EPTCS* 200:48–63, `doi:10.4204/EPTCS.200.4`), Section 3 (`main.tex`, L242–255, L286):

> **Proposition 2 (`ccd_projection`).** For any $\alpha$-ccd $\mathcal{D}$, the projected family $\pi(\mathcal{D})=\{(\pi_n(t),\pi_n(t^\prime),d)\mid (t,t^\prime,d)\in \mathcal{D},\; n\in \mathds{N}\}$ is an $\alpha$-ccd. Hence, it holds $t \equiv^{\alpha}_d t^\prime \Rightarrow \pi_n(t)\equiv^{\alpha}_d \pi_n(t^\prime)$ for each $n\in \mathds{N}$.
>
> We conjecture that the converse of Prop.~\ref{ccd_projection}, asserting the continuity of our coinductive distance, is also valid.

*(Action-domain definition at `main.tex`, L120: arbitrary metric spaces $(\mathbb{A}, \mathbf{d})$ with $\mathbf{d} : \mathbb{A} \times \mathbb{A} \to \mathbb{R}^+ \cup \{\infty\}$, no finiteness restriction on $\mathbb{A}$; Example 1 uses $\mathbb{A} = \mathbb{N}$.)*

## Verdict

**FALSE — Complete self-contained counterexample.** See [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/romero-1512.06944-ccd-continuity/COUNTEREXAMPLE.md) and exact zero-float verifier [verify.py](file:///Users/kolin/Documents/open-math/targets/romero-1512.06944-ccd-continuity/verify.py).

Using a countable bounded metric space $(\mathbb{A}, \mathbf{d})$ (diameter $100$, containing a 3-arm star $\{a, b, c\}$ with an unattained center approximated by $c_k$ at radius $2^{-k}$), discount $\alpha = \frac{1}{2}$, bound $d = 13$, and regular finitary trees $t = a u_0 + b u_0 + c u_0 + e u^\infty$ and $t' = a v_0 + b v_0 + c v_0 + e v^\infty$, we prove:
- $\pi_n(t) \rightsquigarrow_{1/2,\, 13 - \frac{13}{4} \cdot 2^{-n}} \pi_n(t')$ (hence $\pi_n(t) \equiv_{13}^{1/2} \pi_n(t')$) for **every** $n \in \mathbb{N}$;
- $t \not\equiv_{13}^{1/2} t'$ (component splitting gives $D_1 + D_3 \le 13$; backward induction gives $D_3 \ge 2$, while multi-stage graph / Handshaking Lemma analysis gives $D_1 > 11$ strictly for all $K \in \{0, 1, 2, \ge 3\}$).

*Non-claims:* Does **not** refute the weaker infimum-limit equality $\inf\{d : t \equiv_d^\alpha t'\} = \sup_n \inf\{d : \pi_n(t) \equiv_d^\alpha \pi_n(t')\}$, nor the fixed-$d$ converse restricted to finite/compact action domains $\mathbb{A}$.

## Gate 1 Novelty Check Receipt (`2026-12-20T20:08Z`)

- `targets/` collision check: OK — zero existing targets for `1512.06944` or Romero-Hernández / de Frutos-Escrig.
- `tools/novelty_grep.py "1512.06944"`: 0 hits.
- `tools/isitsolved_watch.py query "1512.06944"`: `{}`.
- `tools/arxiv_fetch.py query "au:Romero-Hernandez OR au:Frutos-Escrig"` (2026-12-20): no subsequent arXiv paper resolving `1512.06944` (`2402.00958`–`00964` cover coalgebraic/multiset/contravariant simulations, `1611.00401` bisimulation games).
- `search_web` for `"Proving Continuity of Coinductive Global Bisimulation Distances"` and `"Frutos-Escrig" "bisimulation distance"`: no prior resolution or counterexample found. *(Gate 2 should check Romero-Hernández's UCM PhD thesis and any non-arXiv PROLE/JLAMP/TCS follow-ups 2016–2026.)*
