---
source: arXiv:2611.23693v1 [quant-ph, cs.CC] ("Separating QMA from the QCMA Hierarchy via a Switching Lemma for Polynomials", Yiming Wang, submitted 18 Nov 2026)
section: Section 3 Discussion (Intro/discussions.tex L11, Open Problem 3), Section 6 Proof of the Separation (Proof/proof-main.tex Definition 6.1, Lemma 6.1, Algorithm 3 alg:QMA-ver), and Appendix A (Appendix/blackbox.tex Definition A.2, Algorithm 4 alg:biasedYZ)
status: reported
owner: attack-5
created_utc: 2026-11-28T11:02:00Z
updated_utc: 2026-11-28T12:55:00Z
identifiers:
  - arXiv:2611.23693v1
---

# Target: `QMA`-Completeness of Succinct Code-Intersection (`arXiv:2611.23693v1`, Open Problem 3)

## Exact Primary-Source Statement

From Section 3 (`\section{Discussion}`, `Intro/discussions.tex` L11, Item 3 of `Open problems.`):

> "3. As observed in `\cite{BHV26}`, it would be interesting to determine whether a similar decoding problem is $\mathsf{QMA}$-complete. Recent results `\cite{MN26,GR26-QMA-QMA1}` show that the spectral forrelation problem of `\cite{BHNZ26}` is $\qma$-complete if the two oracles are instead specified by classical CSPs. Can we prove that our code intersection problem is $\mathsf{QMA}$-complete when the oracle has a succinct description?"

Formal problem components from Section 6 (`Proof/proof-main.tex` L1–44) and Appendix A (`Appendix/blackbox.tex` L23–85):
- Multiplicity code $C_\lambda = \mathsf{Mult}_{s, \mathbb{F}_q, k}(1, \dots, q; k)$ (`Definition A.2`) over alphabet $\Sigma = \mathbb{F}_q^s$ with $s = \lambda$, $k = \lambda^3$, and $q$ the smallest prime $> \lambda^5$.
- Registers: $\{\mathsf{A}_{i, c}\}_{i \in [q], c \in \{0, 1\}}$ and $\mathsf{B}$ over $\mathcal{H}^{\otimes q}$ ($\mathcal{H} = \mathbb{C}^\Sigma$).
- Verifier $V^{f_\lambda}(1^\lambda, |\adv\rangle)$ (`Algorithm 3`, `alg:QMA-ver`): samples $x \leftarrow \{0,1\}^\lambda$, runs $v \leftarrow \mathsf{BiasedYZ}(|\adv\rangle, x)$ (`Algorithm 4`, `alg:biasedYZ`: setting $b_i = x_i$ for $i \le \lambda$, $b_i = 0$ for $\lambda < i \le q$, applying $\mathsf{QFT}_\Sigma^{\otimes q}$ to $\mathsf{A}$ and $\mathsf{B}$, $|e\rangle|u\rangle \mapsto |e+u\rangle|u\rangle$, $|z\rangle|u\rangle \mapsto |z\rangle|u - \mathsf{Dec}_{C_\lambda^\perp}(z)\rangle$, $(\mathsf{QFT}_\Sigma^{-1})^{\otimes q}$ to $\mathsf{A}$, measuring $v \in \Sigma^q$), and outputs $f_\lambda(x, v) \in \{0,1\}$.
- Succinct oracle description: $f_\lambda : \{0,1\}^\lambda \times \Sigma^q \to \{0,1\}$ (embedded in $\{0,1\}^{\lambda^7}$) is given by a polynomial-size classical Boolean circuit or CSP $C(x, v)$ (or via succinct $H$ in $D_H$).

## Gate 1 Novelty Receipt (`2026-11-28T11:02Z`)

- `targets/`: checked (`0` matches for `23693` or `code-intersection` or `succinct-code`).
- `tools/novelty_grep.py "2611.23693"`: matched only `watch/snapshots/arxiv/` (`arxiv_submissions.{json,md}`, `state.json`).
- `tools/.arxiv_cache/abs/2611.23693.html`: sole version `[v1] Wed, 18 Nov 2026 01:35:33 UTC`, categories `quant-ph; cs.CC`, author Yiming Wang.
- `gh search repos "2611.23693"` (`0`), `gh search code "2611.23693"` (daily feed JSON/markdown indices only), Zenodo (`total: 0`), `/tmp/lluis_repos.txt` (`0`), `search_web` & `site:airr.science` (`0` resolutions of Open Problem 3).
