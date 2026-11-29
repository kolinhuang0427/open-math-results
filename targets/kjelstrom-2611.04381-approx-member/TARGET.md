---
source: arXiv:2611.04381v1 (quant-ph, cs.CC, 2026-11-03), Section 5 (sections/conclusion_and_open_problems.tex L7-10)
status: reported
owner: attack-5
started: 2026-11-28T17:14:00Z
updated: 2026-11-29T03:28:00Z
identifiers:
  - arxiv:2611.04381
---

# Target: Complexity of $\mathrm{ApproxMember}$ Beyond $\sqrt{2}/4$ (Clifford) and $\sqrt{2}$ (Generalized Permutations)

## Verbatim Statement

From Adam Husted Kjelstrøm, Jaco van de Pol, and Andreas Pavlogiannis, *"On the Hardness of Approximate Quantum Circuit Membership and Optimization"*, `arXiv:2611.04381v1` (`quant-ph`, `cs.CC`), Section 5 *Conclusion and Open Problems* (`sections/conclusion_and_open_problems.tex` L7–10):

> For $\mathsf{ApproxMember}(\mathcal{C}, m, \varepsilon, \mathcal{G})$, our results cover only $0 < \varepsilon < \sqrt{2}/4$, and for $\mathsf{ApproxMember}(\mathcal{U}, m, \varepsilon, \mathcal{G})$ with $I \in \mathcal{U} \subseteq \mathrm{GP}$ and $m$ the spectral or operator metric, only $0 < \varepsilon < \sqrt{2}$.
> In both cases, the problem becomes trivial only once $\varepsilon$ is large enough that any unitary is $\varepsilon$-close to an element of $\mathcal{U}$.
> We leave open the complexity for $\sqrt{2}/4 \leq \varepsilon$ in the first case and for $\sqrt{2} \leq \varepsilon$ in the second, up to this threshold.
> Matching upper bounds are likewise open, with one exception for which our lower bound is tight.

### Formal Definitions (`sections/introduction.tex` L29–38, `sections/definitions.tex` L33–142)

- **Decision problem $\mathsf{ApproxMember}(\mathcal{U}, m, \varepsilon, \mathcal{G})$:** Given a circuit $C$ over a gate-set $\mathcal{G}$ (specifically Clifford+$T$, implementing unitary $U_C \in U(2^n)$ with ancilla restoration), decide whether there exists $U \in \mathcal{U}$ such that $d_m(C, U) \le \varepsilon$.
- **Free sets:**
  - $\mathcal{C} = \mathrm{Cliff}$: unitaries implemented by Clifford circuits $\{H, S, CX\}$ (equivalently, normalizers of the $n$-qubit Pauli group).
  - $\mathrm{GP}$: generalized permutation matrices $|x\rangle \mapsto e^{ih(x)}|L(x)\rangle$ for bijection $L$ on $\{0,1\}^n$ and $h : \{0,1\}^n \to \mathbb{R}$.
- **Metrics:**
  - Sine metric: $d_{\mathrm{sin}}(U, V) := \sqrt{1 - |\operatorname{Tr}(U^\dagger V)/2^n|^2}$ (diameter $1$).
  - Spectral metric: $d_{\mathrm{sp}}(U, V) := \|U - V\| = 2\max_j |\sin(\phi_j/2)|$ (diameter $2$).
  - Operator metric: $d_{\mathrm{op}}(U, V) := \min_{\alpha \in \mathbb{R}} \|U - e^{i\alpha} V\| = 2\sin(\Delta/4)$ (diameter $2$).

## Gate 1 Novelty Receipt

See [notes/gate1-novelty.md](notes/gate1-novelty.md). Summary:
- `tools/novelty_grep.py` across `1,437` snapshot files (`watch/snapshots/**`), `targets/`, and `RESULTS.md`: `0` hits.
- Live arXiv `2611.04381` confirms `[v1]` (`2026-11-03`) is sole version; Semantic Scholar `0` citations; Zenodo `0`; `arr-research/arr-research.github.io`, `1337isnot1337/solved-conjectures`, GitHub `gh search`, Crossref, ECCC 2026, and web search clear.
