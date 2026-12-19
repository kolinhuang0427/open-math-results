---
source: "Xiaoming Sun, Yuan Sun, Kewen Wu, and Zhiyu Xia, 'On the Relationship between Energy Complexity and other Boolean Function Measures', arXiv:1810.03811v2 (COCOON 2019; J. Comb. Optim. 2021, doi:10.1007/s10878-020-00689-8), Section 5 ('Conclusion and Open Problems', ms.tex lines 460–466)"
status: reported
owner: c-sc-2
updated: 2026-12-17T08:43:00Z
identifiers:
  - arXiv:1810.03811v2
  - doi:10.1007/s10878-020-00689-8
  - doi:10.1007/978-3-030-26176-4_43
  - energy-complexity
  - decision-tree-complexity
---

# `sun-1810.03811-ec-dt-tight` — Is $\mathrm{EC}(f) = O(D(f)^2)$ Tight? ($\mathrm{EC}(h) = \Theta(n^2)$ for Complete Decision Tree Class $\mathcal{H}_n$)

## Primary-Source Verbatim Statement

From Xiaoming Sun, Yuan Sun, Kewen Wu, and Zhiyu Xia, *"On the Relationship between Energy Complexity and other Boolean Function Measures"*, `arXiv:1810.03811v2` (2018; *COCOON 2019*; *J. Comb. Optim.* 2021, `doi:10.1007/s10878-020-00689-8`), Section 5 ("Conclusion and Open Problems", `ms.tex` lines 460–466):

> "2. Is the upper bound $\mathrm{EC}(f) = O(\mathrm{D}(f)^2)$ tight? We believe this bound can not be improved. One candidate is the following class of Boolean functions $\mathcal{H}_n$: a function $h \in \mathcal{H}_n$ has a non-degenerated depth-$n$ decision tree with $2^n - 1$ differently labelled internal nodes, i.e., $h$ is a Boolean function depending on $2^n - 1$ variables. Each leaf is assigned to be $0$ or $1$ arbitrarily. Using the similar trick in Proposition~\ref{prop-eaddr}, we can show $\forall\, h, g \in \mathcal{H}_n, \mathrm{EC}(h) \le 2\mathrm{EC}(g) + 2$. The reason why we consider $\mathcal{H}_n$ is that for any Boolean function $f$ with $\mathrm{D}(f) \le n$, there exists an $h \in \mathcal{H}_n$ such that any circuit $\mathcal{C}$ computing $h$ can be modified into $\mathcal{C}'$, which in turn computes $f$ with $\mathrm{EC}(\mathcal{C}') \le \mathrm{EC}(\mathcal{C})$, by rewiring input gates. Therefore, we believe $\forall\, h \in \mathcal{H}_n, \mathrm{EC}(h) = \Theta(n^2)$."

*(Note: Basis is $\mathcal{B} = \{\wedge_2, \vee_2, \neg\}$ with leaf negations counted as gates; `Theorem thm-upperbounds1` gives $\mathrm{EC}(f) \le \frac{1}{2}D(f)^2 + O(D(f))$ by sequentially computing path bits $y_1, \dots, y_d$ via `1`-hot $\mathrm{OR}_{2^k}$ trees of depth $k$. Note also OP1 in line 459 asks for the maximum gap between co-isomorphic Boolean functions $f, g$, currently known to lie between quadratic [$\mathrm{AND}_n$ vs $\mathrm{OR}_n$] and quartic [$O(\mathrm{EC}^4)$].)*

## Origin Year & Complexity Connection

- **Origin year:** 2018 (`arXiv:1810.03811`, Oct 2018; *COCOON 2019*; *J. Comb. Optim.* 2021) — **8.2 years old**.
- **Scope:** Fundamental quadratic upper bound $\mathrm{EC}(f)$ vs $D(f)$ (paired with `targets/dinesh-1808.07199-formula-energy` for formulas!). Either an $\Omega(n^2)$ lower bound for $\mathcal{H}_n$ (making $\mathrm{EC}(f) = \Theta(D(f)^2)$ tight) or an $o(n^2)$ circuit construction for $\mathcal{H}_n$ (improving the universal $O(D(f)^2)$ upper bound for **all** Boolean functions!) resolves OP2 completely!

## Gate 1 Novelty Receipt

- Checked: `2026-12-17T07:05Z`–`07:10Z`.
- `targets/`: no existing target for `1810.03811` or `EC` vs `D(f)^2`.
- `OpenCitations`:
  - `doi:10.1007/s10878-020-00689-8` (*JCO* 2021, 3/3 citers checked): Sarma–Uchizawa FCT 2025 (`10.1007/978-3-032-04700-7_29`), Sarma–Uchizawa 2024 (`10.1007/978-981-97-2340-9_16`), monotone best-case (`10.1016/j.tcs.2022.08.005`).
  - `doi:10.1007/978-3-030-26176-4_43` (*COCOON* 2019, 1/1 citer checked): Uchizawa–Abe 2024 NN energy/depth (`10.1162/neco_a_01683`).
- `arXiv` API & Google Search: `0` hits resolving $\mathrm{EC}(\mathcal{H}_n) = \Theta(n^2)$ or improving $\mathrm{EC}(f) \le O(D(f)^2)$.
- **Not covered / flag for Gate 2:** `isitsolved.com` (unreachable from VM), OpenAlex (daily budget exhausted), and Sarma–Uchizawa FCT 2025 / Acta Informatica 2026 PDFs.
