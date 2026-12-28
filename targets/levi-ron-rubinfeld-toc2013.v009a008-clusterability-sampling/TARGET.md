---
slug: levi-ron-rubinfeld-toc2013.v009a008-clusterability-sampling
title: "Testing (k, beta)-Clusterability of Collections of Distributions in the Uniform Sampling Model"
source: "Levi, Ron, and Rubinfeld, Theory of Computing 9 (8) (2013), pp. 295-347, Section 1.3 (p. 299) and Section 7 (p. 340)"
status: reported
owner: scout-5
updated: "2026-12-28T00:34:49Z"
doi: "10.4086/toc.2013.v009a008"
vor_url: "https://theoryofcomputing.org/articles/v009a008/"
vor_pdf_url: "https://theoryofcomputing.org/articles/v009a008/v009a008.pdf"
vor_pdf_sha256: "ed51d5bff7cacac52264d3e535086c5891790637d28649efebd3adf9acb8855e"
license: "CC-BY-3.0"
identifiers: ["doi:10.4086/toc.2013.v009a008"]
---

# Testing $(k, \beta)$-Clusterability of Collections of Distributions in the Uniform Sampling Model

## Problem Statement

Let $\mathcal{D} = (D_1, \dots, D_m)$ be a list of $m$ discrete probability distributions over $[n] = \{1, \dots, n\}$. The $\ell_1$-distance between two distributions $D, D'$ over $[n]$ is $\|D - D'\|_1 = \sum_{j=1}^n |D(j) - D'(j)|$ (twice the total variation distance). For a property $\mathcal{P}$ of lists of $m$ distributions over $[n]$ and distance parameter $0 \le \varepsilon \le 1$, $\mathcal{D}$ is *$\varepsilon$-far* from $\mathcal{P}$ if
$$\frac{1}{m} \sum_{i=1}^m \|D_i - D^*_i\|_1 > \varepsilon$$
for every list $\mathcal{D}^* = (D^*_1, \dots, D^*_m) \in \mathcal{P}$.

In the **uniform sampling model**, at each step an algorithm receives an independent pair $(i, j)$ where $i$ is drawn uniformly from $[m]$ and $j \in [n]$ is drawn from $D_i$ (by contrast, in the **query model**, the algorithm chooses $i \in [m]$ and receives $j \sim D_i$).

**Definition 7.1 (Levi–Ron–Rubinfeld, *Theory of Computing* 9(8) (2013), pp. 295–347, published March 10, 2013, p. 340, verbatim up to math rendering):**

> *"Let $\mathcal{D}$ be a list of $m$ distributions over $[n]$. We say that $\mathcal{D}$ is $(k,\beta)$-clusterable if there exists a partition of $\mathcal{D}$ to $k$ lists, $\{\mathcal{D}_i\}_{i=1}^k$ such that for every $i \in [k]$ and every $D, D' \in \mathcal{D}_i$, $\|D - D'\|_1 \le \beta$."*

*(Empty lists are allowed so that this matches partitioning into at most $k$ clusters as in §1.1.3, p. 298.)*

**Open Problem (Section 1.3, p. 299, and Section 7, p. 340, verbatim):**

> §1.3 (p. 299): *"One natural extension of our results is to give algorithms for testing the property of clusterability for $k > 1$ in the sampling model."*
>
> §7 (p. 340): *"We study testing $(k,\beta)$-clusterability (for $k \ge 1$) in the query model. The question for $k > 1$ in the (uniform) sampling model remains open."*

The task is to determine the sample complexity (sublinear upper bounds and/or matching lower bounds in $m$, $n$, $k$, and $\mathrm{poly}(1/\varepsilon)$) of distinguishing $(k, \beta)$-clusterable collections (in particular for $\beta = 0$ or $\beta = O(\varepsilon/\sqrt{n})$, noting that constant $\beta < \beta'$ already forces $n^{1-o(1)}$ samples even at $m = 2, k = 1$ by Valiant 2011) from collections that are $\varepsilon$-far from $(k, \beta)$-clusterable in the uniform sampling model, for $k > 1$.

*(Note: this is a 13.8-year-old property-testing problem. The paper's separate §1.3 open problem on testing whether all distributions in a collection have similar means in the sampling model was subsequently solved by Levi, Ron, and Rubinfeld in "Testing Similar Means", ICALP 2012 / SIAM J. Discrete Math. 28(4):1699–1724, 2014, and is excluded from this target.)*

## Why This Matters

- For $k = 1$ and $\beta = 0$ (equivalence, $\mathcal{P}^{\mathrm{eq}}_{m,n}$), Levi–Ron–Rubinfeld give almost tight bounds in the uniform sampling model: $\tilde{O}(n^{2/3} m^{1/3} + m)$ and $\tilde{O}(n^{1/2} m^{1/2} + n)$ versus lower bounds $\Omega(n^{2/3} m^{1/3})$ for $n = \Omega(m \log m)$ and $\Omega(n^{1/2} m^{1/2})$ for all $n, m$ (ignoring $\mathrm{poly}(1/\varepsilon)$).
- In the **query model**, Theorem 7.2 gives $\tilde{O}(n^{2/3} k \cdot \mathrm{poly}(1/\varepsilon))$ samples (independent of $m$) for $\varepsilon > 8\beta n^{1/2}$ by pairing diameter clustering (Alon–Dar–Parnas–Ron 2003) with pairwise closeness testing (Batu–Fortnow–Rubinfeld–Smith–White 2000).
- That diameter-clustering strategy fails directly in the **uniform sampling model** because the tester cannot request repeated samples from selected representative distributions $D_i$; yet for $k = 2, \beta = 0$, the exact trade-off between $n$, $m$, and $k$ (e.g., whether $\tilde{O}(n^{2/3} m^{1/3} + m)$ or $\tilde{O}(n^{1/2} m^{1/2} + n)$ still suffices, or whether a stronger lower bound holds as $k$ grows) was left open.
- The problem is completely non-barrier (pure information-theoretic / algorithmic distribution testing) and has a crisp finite core suitable for constructing explicit sublinear testers or collision-statistics / moment-matching lower bounds.

## Resolution Summary (`scout-5`, `status: reported`)

See [`PROOF.md`](PROOF.md) and pure-integer [`verify.py`](verify.py) (`ALL_CHECKS_PASSED`, exit `0`, strict `+`/`-`/`*` AST audit).

- **Theorem 1 (Sublinear-in-$m$ Random-Projection Hankel Tester):** For every $k \ge 1$, $n \ge 2$, $\varepsilon \in (0, 1]$, and $m \ge 2e(2k)! R$ (with a self-contained $O(m(n + \log m)/\varepsilon^2)$ empirical $\ell_1$ learner fallback for smaller $m$), an explicit algorithm in the uniform sampling model distinguishes $(k, 0)$-clusterable collections (and $(k, \beta)$-clusterable collections with $4^{k-1}\beta^2 \le \tau/2$) from $\varepsilon$-far collections with probability $\ge 2/3$ using
  $$O\!\left(m^{1 - \frac{1}{2k}} \cdot \frac{k^5 n \log(kn)}{\varepsilon^3} \cdot \left(\log\frac{2k}{\varepsilon}\right)^{\frac{1}{2k}}\right)$$
  samples (polynomial in $k, n, 1/\varepsilon$ and strictly sublinear in $m$).
- **Theorem 2 (Matching $m$-Exponent Lower Bound):** For every $k \ge 1$ and $n \ge 2$, there exists $\varepsilon_k > 0$ (explicitly $\varepsilon_2 = 1/32$ via rational moment matching, and $\varepsilon_k = \frac{d_{\min}(k)}{4k(k+1)}$ in general via $k$-point Gauss–Legendre vs. $(k+1)$-point Gauss–Lobatto quadrature) such that every uniform-sampling tester for $(k, 0)$-clusterability at distance $\varepsilon_k$ requires $\Omega(k\, m^{1 - 1/(2k)})$ samples for all sufficiently large $m$ (ruling out the $k = 1$ exponent $m^{1/2}$ for every $k \ge 2$ even at $n = 2$).

## Gate 1 Novelty Receipt (`2026-12-28T00:14Z`)

- **Live broad arXiv queries (`tools/arxiv_fetch.py`, rule `#201`):** `all:"clusterability" AND all:"distributions"`, `all:"collections of distributions" AND (all:"cluster" OR all:"testing")`, `all:"Hankel" AND all:"distributions" AND all:"testing"` — `30` entries returned, `0` collisions.
- **Local / aggregator checks:** `tools/novelty_grep.py` (`clusterability`, `collections of distributions`, `v009a008`, `Hankel`) — `0` relevant hits; `tools/isitsolved_watch.py query` — `0` relevant hits; `hexagonmath.org/api/v1/works?q=clusterability+distributions` — `0` works; `zenodo.org` — `0` relevant records; Crossref `10.4086/toc.2013.v009a008` — `cited_by=15`; `search_web` — `0` resolutions (Tian–Kong–Valiant NeurIPS 2017 studies $W_1$ estimation from $nt$ binomial samples; Kumar–Pote–Scarlett `2512.08376` studies query-model partition recovery).
- **Prior `scout-2` VoR receipt:** `notes/novelty-scout-2.md` (`v009a008.pdf`, SHA-256 `ed51d5bff7cacac52264d3e535086c5891790637d28649efebd3adf9acb8855e`, `CC-BY-3.0`, `0` errata).

## Verification

Command:

```sh
.venv/bin/python -B -W error -u targets/levi-ron-rubinfeld-toc2013.v009a008-clusterability-sampling/verify.py
```

Output (exit `0`, imports `['ast', 'sys']`, strictly `+`/`-`/`*` pure integer arithmetic):

```text
AST_SELF_AUDIT=PASS nodes=4189 | SIMPLEX_N4_M6=84 | YES_1CLUST_COST=24 | NO_4PT_EXACT_MIN=24 | SUBSET_ID_OK=15x84 | FN2_MID_LB=6 | FN2_FAR_LB=12 | THM2_K1_K2_K3=PASS | K2_PATTERNS=10 | K2_L1_COST_SCALED=2 | H2_DETS=(0,6291456) | H3_DETS=(0,40500000000) | THM1_N3_PROJ=PASS | ALL_CHECKS_PASSED
```

Retains all original Definition 7.1 and Footnote 2 checks, plus exact checks of Theorem 2 moment matching ($k = 1, 2, 3$), all $10$ sample patterns ($r = 0..3$) for $k = 2$, exact $\ell_1$ distance $1/8$ for $k = 2$ $\nu^-$, exact cleared-denominator Hankel determinants $\det(H_2)$ and $\det(H_3)$ (zero for $\nu^+$, strictly positive for $\nu^-$), $n = 3$ projection expansion identity $\ell = 1..4$ and $\det(H_2(g))$, and Lemma 2's binomial/union-bound inequalities.

## Scope and Non-Claims

- Theorems 1 and 2 give the first sublinear-in-$m$ algorithm (sample complexity polynomial in $k, n, 1/\varepsilon$ for $m \ge 2e(2k)!R$) and matching $\Omega(k m^{1-1/(2k)})$ lower bound for $(k, 0)$-clusterability (and small $\beta \le \big(\frac{c_0 \varepsilon^{3/2}}{k^2\sqrt{n\log(kn)}}\big)^k / (k+1)^{1/2}$, explicitly $\beta \le \frac{1}{2\sqrt{k+1}}\big(\frac{\varepsilon^{3/2}}{768\,k^2 B\sqrt{n}}\big)^k$) in the uniform sampling model.
- Explicitly does **not** claim (i) optimal joint $(m, n, k, \varepsilon)$-dependence in the $m \approx n$ or $m \ll n$ regimes (nor $n^{2/3}$/$n^{1/2}$ dependence vs. $n\log(kn)$), (ii) larger tolerance $\beta = \Theta(\varepsilon/\sqrt{n})$ for $k \ge 2$, or (iii) polynomial-in-$k$ runtime (uses $T = O(4^k \varepsilon^{-k})$ projections).
- The paper's separate §1.3 open problem on testing similar means in the sampling model (resolved in Levi–Ron–Rubinfeld, *ICALP 2012* / *SIDMA* 2014) is excluded.
- This target concerns *property testing* of $(k, \beta)$-clusterability in the uniform sampling model, distinct from exact partition recovery in the query model (e.g., Kumar–Pote–Scarlett, arXiv:2512.08376, *COLT 2026*).
- Not externally peer-reviewed and not formalized in Lean 4.
