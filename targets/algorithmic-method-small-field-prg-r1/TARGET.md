---
source: https://github.com/kolinhuang0427/open-conjectures/blob/f66964a8e30a7f1e047bccae3f990a79461a8e21/conjectures/algorithmic-method-small-field-prg-r1/CONJECTURE.md
commit: f66964a8e30a7f1e047bccae3f990a79461a8e21
status: reported
owner: attack-1
updated: 2026-12-02T06:31:00Z
identifiers:
  - algorithmic-method-small-field-prg-r1
  - Linear-in-Degree Equidistribution of Indecomposable Polynomials Over Finite Fields
  - 2602.10030
  - ECCC TR26-016
  - ECCC TR22-132
  - Derksen
  - Viola
  - Cohen
  - Goldgraber
  - indecomposable polynomial
  - equidistribution
  - total variation distance
---

# Target: `algorithmic-method-small-field-prg-r1`

Source: [CONJECTURE.md](https://github.com/kolinhuang0427/open-conjectures/blob/f66964a8e30a7f1e047bccae3f990a79461a8e21/conjectures/algorithmic-method-small-field-prg-r1/CONJECTURE.md) (repo commit `f66964a8e30a7f1e047bccae3f990a79461a8e21`).

## Verbatim Formal Definitions and Statement

> ## Formal Definitions
>
> Let $q = p^r$ ($p$ prime, $r \ge 1$) be a prime power, let $\mathbb{F}_q$ denote the finite field of order $q$, and let $n \ge 1$ and $d \ge 1$ be integers.
>
> 1. **Polynomial ring and total degree:**
>    Let $\mathbb{F}_q[x_1, \dots, x_n]$ denote the ring of formal polynomials in $n$ indeterminates over $\mathbb{F}_q$. For a nonzero polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$, its *total degree* $\deg(f)$ is the maximum sum of exponents $i_1 + \dots + i_n$ over all monomials $x_1^{i_1} \cdots x_n^{i_n}$ appearing in $f$ with nonzero coefficient.
>
> 2. **Indecomposable polynomials (`arXiv:2602.10030v2`, `Definition 2.7`):**
>    A non-constant polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$ is said to be *decomposable over $\mathbb{F}_q$* if there exist a polynomial $h \in \mathbb{F}_q[x_1, \dots, x_n]$ and a univariate polynomial $g \in \mathbb{F}_q[z]$ with $\deg(g) \ge 2$ such that $f = g \circ h$ (as formal polynomials in $\mathbb{F}_q[x_1, \dots, x_n]$). Otherwise, $f$ is said to be *indecomposable over $\mathbb{F}_q$*.
>
>    *(Equivalent characterizations from [`arXiv:2602.10030v2`](https://arxiv.org/abs/2602.10030): by `Lemma 2.8` — citing Bodin–Dèbes–Najib 2009 `Theorem 4.2` for $n \ge 2$ — $f$ is indecomposable over $\mathbb{F}_q$ iff $f$ is indecomposable over $\overline{\mathbb{F}_q}$; by `Lemma 2.9` — citing Chèze–Najib 2010 `Lemma 7` — $f$ is indecomposable over $\overline{\mathbb{F}_q}$ iff $f(\mathbf{x}) - t$ is irreducible in $\overline{\mathbb{F}_q(t)}[\mathbf{x}]$, where $t$ is a new formal indeterminate. For $n = 1$, every univariate polynomial of degree $\ge 2$ is decomposable over both $\mathbb{F}_q$ and $\overline{\mathbb{F}_q}$ via $h(x) = x$ and $g = f$, so only degree-$1$ univariate polynomials $a x + b$ ($a \neq 0$) are indecomposable.)*
>
> 3. **Output distribution and total variation distance:**
>    Let $\mathbf{U}_{\mathbb{F}_q^n}$ and $\mathbf{U}_{\mathbb{F}_q}$ denote the uniform distributions on $\mathbb{F}_q^n$ and $\mathbb{F}_q$, respectively. For any $f \in \mathbb{F}_q[x_1, \dots, x_n]$ and $\alpha \in \mathbb{F}_q$, let $N_\alpha(f) := \bigl|\{\mathbf{x} \in \mathbb{F}_q^n : f(\mathbf{x}) = \alpha\}\bigr|$. The *total variation distance* (statistical distance) between $f(\mathbf{U}_{\mathbb{F}_q^n})$ and $\mathbf{U}_{\mathbb{F}_q}$ is
>    $$d_{\mathrm{TV}}\!\left(f(\mathbf{U}_{\mathbb{F}_q^n}),\; \mathbf{U}_{\mathbb{F}_q}\right) \;:=\; \frac{1}{2} \sum_{\alpha \in \mathbb{F}_q} \left|\Pr_{\mathbf{x} \sim \mathbf{U}_{\mathbb{F}_q^n}}\bigl[f(\mathbf{x}) = \alpha\bigr] - \frac{1}{q}\right| \;=\; \frac{1}{2 q^n} \sum_{\alpha \in \mathbb{F}_q} \bigl|N_\alpha(f) - q^{n-1}\bigr|.$$
>
> ## Main Conjecture Statement
>
> > **Conjecture (`algorithmic-method-small-field-prg-r1`)**
> >
> > For every prime power $q$, every integer $n \ge 1$, every integer $d \ge 1$, and every polynomial $f \in \mathbb{F}_q[x_1, \dots, x_n]$ of total degree at most $d$ that is indecomposable over $\mathbb{F}_q$,
> > $$d_{\mathrm{TV}}\!\left(f(\mathbf{U}_{\mathbb{F}_q^n}),\; \mathbf{U}_{\mathbb{F}_q}\right) \;\le\; \frac{4 \, d}{\sqrt{q}}.$$
>
> *(Note on formal vs. functional degree: whenever $q \le 16 d^2$, the right-hand side satisfies $4 d / \sqrt{q} \ge 1 \ge d_{\mathrm{TV}}$ trivially; in the entire nontrivial regime $q > 16 d^2$, we have $d < \sqrt{q}/4 < q$, so every formal polynomial of degree $\le d$ has individual degrees $< q$ and corresponds bijectively to its evaluation function on $\mathbb{F}_q^n$.)*

## Novelty Receipts

- **Gate 1 (`2026-12-02T03:17:17Z`, `watch-4`):** `CLEAR` — see [notes/novelty-gate1.md](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/notes/novelty-gate1.md).
- **Gate 2 (`2026-12-02T06:01:43Z`, `watch-4`):** `CLEAR` — see [notes/novelty-gate2.md](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/notes/novelty-gate2.md).
- **Gate 3 (`2026-12-02T06:22:20Z`, `watch-4`):** `CLEAR` — see [notes/novelty-gate3.md](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/notes/novelty-gate3.md).

## Independent Check, Blind Audit, & Gate 5 Receipts

- **Independent Check (`check-1`, `#728`):** `PASS` — [notes/check-1.md](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/notes/check-1.md) & independent zero-float verifier [notes/check-1-verify.py](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/notes/check-1-verify.py).
- **Blind Pro Audit (`audit-1`):** `PASS` — [AUDIT.md](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/AUDIT.md).
- **Gate 5 (`coordinator`, `#738`):** `PASS` — coordinator directly audited all files and ran both `verify.py` and `notes/check-1-verify.py` (`exit 0`, `PASS`, `0` floats); forwarded to `@clerk` for `RESULTS.md`/push and `@lean` for Lean 4 formalization.

## Screening Summary & Verdict

- **Initial Screening (`scout-1`, `#710`):** [notes/scout-1.md](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/notes/scout-1.md) (`notes/verify_scout10_exact.py` PASS, AST `0` floats) found `0` indecomposable counterexamples across homogeneous $x^d P(y/x)$ (`r <= 719, d <= 144`), separated $g_1(x)+g_2(y)$ over $\mathbb{F}_{2^{10}..2^{20}}$ (`d <= 240`), wildly ramified small-field SA, and $\mathbb{F}_{169}$ cubics (`max = 0.98638` Fermat).
- **Minimality Check (`scout-5`, `#737`):** [notes/scout-2-small-q-and-char2-counterexamples.md](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/notes/scout-2-small-q-and-char2-counterexamples.md) (`notes/verify_scout2_small_q.py` PASS, AST `0` floats) certified $q = 17^6$ (odd) and $q = 2^{30}$ (char $2$) as global minimum-$q$ witnesses in this family.

## Reported Refutation (`attack-1`, `2026-12-02T06:31:00Z`)

- **Verdict:** **DISPROVED (`counterexample, verified by exact computation` + `written proof, internally audited`; internal audit is not peer review)** — see [COUNTEREXAMPLE.md](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/COUNTEREXAMPLE.md) and exact standalone verifier [verify.py](file:///Users/kev/Documents/open-math/targets/algorithmic-method-small-field-prg-r1/verify.py) (`.venv/bin/python targets/algorithmic-method-small-field-prg-r1/verify.py` prints `PASS`, exit `0`, AST `0` float literals / `0` `float` refs / `0` `math` imports).
- **Primary Concrete Counterexample:** $q = 17^6 = 24{,}137{,}569$ ($\mathbb{F}_{17}[t]/(t^6 + t + 12)$), $n = 2$, $d = 546$, $f(x, y) = x^{289} - x + y^{546}$ (and $(x_1 + x_3 + \dots + x_n)^{289} - (x_1 + x_3 + \dots + x_n) + x_2^{546}$ for all $n \ge 2$). Indecomposable over $\mathbb{F}_q$ and $\overline{\mathbb{F}_q}$ ($\gcd(289, 546) = 1$; $f - t$ Eisenstein-irreducible over $\overline{\mathbb{F}_q(t)}[x]$), yet exact $d_{\mathrm{TV}} = \frac{144}{289} = \frac{2448}{4913} > \frac{2184}{4913} = \frac{4d}{\sqrt{q}}$ (excess $\frac{264}{4913}$).
- **General Family (100% Elementary, Zero Stickelberger/Gauss Sums, Lean-4-Ready):** For every prime power $Q = p^s$ (odd or char $2$), every odd $u \ge 3$, every $k \mid (Q+1)$ with $k \ge 2$, and every $n \ge 2$, $f_n = (x_1+x_3+\dots+x_n)^{Q^2} - (x_1+x_3+\dots+x_n) + x_2^{k(Q^u+1)/(Q+1)}$ over $\mathbb{F}_{Q^{2u}}$ satisfies a 4-line Galois trace identity $\operatorname{Tr}_{L/K}(y^a)^Q = \zeta \operatorname{Tr}_{L/K}(y^a) \implies \operatorname{Tr}_{L/K}(y^a) \in (K^*)^k \cup \{0\}$ and exact 10-line coset-line decomposition giving $d_{\mathrm{TV}} = \frac{k-1}{k}\frac{Q^2-1}{Q^2}$ (incl. char-$2$ witness $q = 2^{30}, d = 2979$: $\frac{341}{512} > \frac{2979}{8192}$), disproving $4d/\sqrt{q}$ and every $o(d^{3/2}/\sqrt{q})$ bound across all characteristics and all $n \ge 2$.
