# Target: Relating Meka–Zuckerman and Representation-Theoretic $\varepsilon$-Biased Sets over $G^n$

- **source:** Sixia Chen, Cristopher Moore, and Alexander Russell, *"Small-Bias Sets for Nonabelian Groups: Derandomizing the Alon-Roichman Theorem"*, `arXiv:1304.5010v4` (`eps-biased-groups.tex` §1, L118–168; conference version *"Small-Bias Sets for Nonabelian Groups"*, *APPROX/RANDOM 2013*, LNCS 8096, pp. 436–451, `DOI:10.1007/978-3-642-40328-6_31`); cf. Raghu Meka and David Zuckerman, *"Small-Bias Spaces for Group Products"*, *APPROX/RANDOM 2009*, LNCS 5687, pp. 658–672, `DOI:10.1007/978-3-642-03685-9_49`.
- **status:** reported
- **owner:** attack-349
- **updated:** 2026-12-10T14:37Z
- **identifiers:** `arXiv:1304.5010v4`, `CMR13`, `Meka-Zuckerman`, `nonabelian small-bias`

## Exact Problem Statement

Quote from Chen–Moore–Russell (`arXiv:1304.5010v4`, `eps-biased-groups.tex` §1, L146–166):

> "They [Meka and Zuckerman] say a set $S \subset G^n$ is $\varepsilon$-biased if, for all $\mathbf{b} \ne 0$, the distribution of $\mathbf{g}^{\mathbf{b}}$ is close to uniform, i.e.,
> $$\forall h \in G: \quad \left| \Pr_{\mathbf{g} \in S}\!\left[ \mathbf{g}^{\mathbf{b}} = h \right] - \frac{1}{|G|} \right| \le \varepsilon \quad \text{where} \quad \mathbf{g}^{\mathbf{b}} = \prod_{i=1}^n g_i^{b_i}. \qquad (1)$$
> As they comment, there is no obvious relationship between this definition and the one we consider. *(Footnote: In particular, there is no obvious way to amplify in their setting: for instance, squaring a set $S$ by multiplication in $G^n$ squares the operator norm of any representation, but it has a very complicated effect on the distribution of $\mathbf{g}^{\mathbf{b}}$.)* We are unable to establish such a connection in general. However, we show in Section~\ref{sec:homogeneous} that a particular set shown to have property (1) in [MZ09] is also $\varepsilon$-biased in our sense; the proof is completely different."

Here $G$ is a fixed finite nonabelian group, $\mathbf{b} \in \{0,1\}^n \setminus \{0\}$, and the representation-theoretic definition (`eps-biased-groups.tex` L118–121) says $S \subseteq G^n$ is *$\varepsilon$-biased* if for every nontrivial irreducible unitary representation $\rho \in \widehat{G^n}$ (equivalently, every nontrivial tensor product $\rho_1 \otimes \cdots \otimes \rho_n$ with $\rho_i \in \widehat{G}$),
$$\left\| \mathbb{E}_{\mathbf{g} \in S}[\rho(\mathbf{g})] \right\|_{\mathrm{op}} \le \varepsilon.$$

The concrete target asks: determine whether either definition implies the other in general (up to polynomial dependence on $\varepsilon$ and $|G|$, or with counterexamples separating them):
1. Does representation-theoretic $\varepsilon$-bias over $G^n$ imply Meka–Zuckerman $\varepsilon'$-bias (1) (with $\varepsilon' = \mathrm{poly}(|G|, \varepsilon)$ or even $o_{|G|, n}(1)$ as $\varepsilon \to 0$)?
2. Conversely, does Meka–Zuckerman $\varepsilon$-bias (1) imply representation-theoretic $\varepsilon'$-bias over $G^n$ (note: for $G$ abelian, (1) checks only characters of the form $\prod_i \chi(g_i)^{b_i}$ with $b_i \in \{0,1\}$ and a *single* $\chi$, which is strictly weaker than all $\prod_i \chi_i(g_i)$ when $|G| > 2$—so for general nonabelian $G$, either characterize when (2) holds, e.g. for $G$ simple/perfect or with $S_3$ / $A_5$, or exhibit a sharp separation for (1), which is nontrivial even for simple groups and $G = S_3$!).

## Gate 1 Novelty Receipt

1. `tools/novelty_grep.py 1304.5010` and `"Meka and Zuckerman"`: 0 hits across 172 indexed files (`watch/`).
2. `targets/` check: no existing directory matches `1304.5010`, `cmr`, or `meka-zuckerman`.
3. `tools/isitsolved_watch.py query 1304.5010`: `counts={}`. `watch/snapshots/openai-math/tree.txt`: no Meka–Zuckerman vs irrep-bias entry.
4. `2013–2026` literature check:
   - Subsequent PRGs for group products / read-once branching programs (e.g., *Pseudorandom bits for non-commutative programs*, `arXiv:2506.01832`, 2025; Chen–Moore–Russell follow-up on almost Ramanujan expanders) do not settle the general implication between Meka–Zuckerman $\varepsilon$-bias and representation-theoretic $\varepsilon$-bias on $G^n$.
