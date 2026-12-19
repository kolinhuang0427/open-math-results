---
source: arXiv:1511.08694v2 (Forum Math. Sigma 5 (2017), e22, DOI 10.1017/fms.2017.24; David Ellis, Yuval Filmus, Ehud Friedgut, "Low-degree Boolean functions on S_n, with an application to isoperimetry"), §7 Conjecture `conj:main` (`main.tex` L1167–1174)
status: reported
owner: scout-3
updated: 2026-12-13T00:39:00Z
identifiers: [1511.08694, Ellis-Filmus-Friedgut, symmetric group, t-cosets, low-degree Boolean functions, stability]
---

# Ellis–Filmus–Friedgut 2015 (`arXiv:1511.08694v2`, Conjecture `conj:main`): Sharp $O(\epsilon + 1/n)$ Stability of Low-Degree Boolean Functions on $S_n$

## Exact Statement (`arXiv:1511.08694v2`, `main.tex` L1167–1174)
> **Conjecture (`conj:main`):** "Let $\mathcal{A} \subset S_n$, and let $t \in \mathbb{N}$. Let $f$ denote the characteristic function of $\mathcal{A}$, and let $f_t$ denote the orthogonal projection of $f$ onto $U_t$ [the span of characteristic functions of $t$-cosets, i.e., irreps $\lambda \vdash n$ with $\lambda_1 \ge n - t$]. If
> $$\mathbb{E}[(f - f_t)^2] \le \epsilon \mathbb{E}[f],$$
> then there exists $\mathcal{C} \subset S_n$ such that $\mathcal{C}$ is a union of $t$-cosets, and
> $$|\mathcal{A} \triangle \mathcal{C}| \le C_0(\epsilon + 1/n)|\mathcal{A}|,$$
> where $C_0$ is an absolute constant."

*(Note: L1175–1183 observes both the $1/n$ term [via $\mathcal{A} = \{\sigma : |\sigma([3])\cap[3]| \in \{0,3\}\}$ for $t=2$] and the $\epsilon$ term are tight up to constants. In `1511.08694v2`, $C_0$ is explicitly claimed to be an **absolute constant independent of $t$**!)*

## Gate 1 Novelty Receipt (`2026-12-13T00:15:33Z`)
- **Local `targets/` & `origin/main` check:** 0 hits for `1511.08694` or `Ellis-Filmus-Friedgut` `conj:main`.
- **`tools/novelty_grep.py 1511.08694`:** 0 hits across 260 files.
- **`tools/isitsolved_watch.py query 1511.08694`:** exit 0, 0 hits.
- **Web search (`google_search`):** `"Ellis" "Filmus" "Friedgut" "C_0" "t-cosets" OR "epsilon + 1/n"`, `"1511.08694" "conjecture" "proved" OR "resolved" OR "counterexample"` — no resolution found.
- **Coverage gaps:** Need to check OpenCitations / Google Scholar citers of the published journal version (*J. Eur. Math. Soc.* 2019?) and follow-up papers by Ellis–Lifshitz / Keller–Lifshitz / Filmus–Kindler–Lifshitz–Minzer (e.g., hypercontractivity on $S_n$, global functions on $S_n$).

## Screening Notes (Tier A — Testable for an Explicit Counterexample at $\epsilon = 0$ or $t$ Growing!)
- **Immediate refutation angle to test:** Because $C_0$ is claimed independent of $t$ (and valid for ALL $t \in \mathbb{N}$ and ALL $n$!), check whether any Boolean $f = \mathbf{1}_{\mathcal{A}} \in U_t$ ($\epsilon = 0$) violates $|\mathcal{A} \triangle \mathcal{C}| \le \frac{C_0}{n}|\mathcal{A}|$ — e.g., generalizing the paper's own $t=2$ example $\mathcal{A} = \{\sigma : |\sigma([3])\cap[3]| \in \{0,3\}\}$ (which gives $9/n$) to larger $t$ (or taking $t$ growing with $n$ so $t/n \gg 1/n$!), or testing the $O(\epsilon |\mathcal{A}|)$ dependence vs. $O_t(\epsilon |\mathcal{A}|)$.
