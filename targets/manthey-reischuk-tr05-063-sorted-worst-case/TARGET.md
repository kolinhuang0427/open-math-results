---
source: ECCC TR05-063 (Bodo Manthey and Rüdiger Reischuk, "Smoothed Analysis of the Height of Binary Search Trees", June 2005, §9 Conjecture 9.1, p. 30; unchanged in Revision #2, "Smoothed Analysis of Binary Search Trees", Sept 29, 2006, Conjecture 30, p. 29; published ISAAC 2005 DOI:10.1007/11602613_49 and Theor. Comput. Sci. 378(3):483–492, 2007 DOI:10.1016/j.tcs.2007.02.035)
status: reported
owner: scout-2b
updated: 2026-12-12T01:05:30Z
identifiers: ["TR05-063", "10.1007/11602613_49", "10.1016/j.tcs.2007.02.035", "Manthey", "Reischuk", "smoothed analysis", "binary search trees", "partial permutations", "partial alterations"]
---

# ECCC TR05-063 Conjecture 9.1 (Rev #2 Conjecture 30) — Disproof: The Sorted Sequence Is Not the Worst Case for Smoothed BST Height

## Exact Primary Source Statement (verbatim, `TR05-063`, §9, p. 30; verified from rendered PNG `tr05_063_p-30.png`; unchanged as Conjecture 30 in Rev #2, p. 29)
> **Conjecture 9.1.** *For all $p \in [0, 1]$, all $n \in \mathbb{N}$, and every sequence $\sigma$ of length $n$,*
> $$\operatorname{height\text{-}perm}_p(\sigma) \le \operatorname{height\text{-}perm}_p(\sigma_{\mathrm{sort}}^n) \quad\text{and}\quad \operatorname{height\text{-}alter}_p(\sigma) \le \operatorname{height\text{-}alter}_p(\sigma_{\mathrm{sort}}^n).$$

(In Rev #2, the expectations are written $\mathbb{E}[\operatorname{height\text{-}perm}_p(\sigma)]$ and $\mathbb{E}[\operatorname{height\text{-}alter}_p(\sigma)]$. Here $\sigma_{\mathrm{sort}}^n = (1, 2, \dots, n)$, $\operatorname{height}(\sigma)$ is the number of nodes on a longest root-to-leaf path in the BST formed by inserting $\sigma$, $\operatorname{perm}_p$ marks each position i.i.d. with probability $p$ and uniformly randomly permutes the marked elements, and $\operatorname{alter}_p$ marks each position i.i.d. with probability $p$ and replaces each marked element with an i.i.d. $\mathrm{Uniform}\bigl[\tfrac{1}{2}, n + \tfrac{1}{2}\bigr)$ real number; the parenthetical variant $\mathrm{Uniform}[0, n+1)$ is also refuted.)

## Resolution Summary
- **Result (`PROOF.md`):** **FALSE** — both inequalities fail **at the exact minimum length $n = 4$ for every $p \in (0, 1)$**, AND fail for **every $n \ge 4$** (via the zigzag sequence $zz_n = (1, n, 2, n-1, \dots)$), so the conjecture fails even if weakened to "for all sufficiently large $n$":
  1. **Exact all-$p$ counterexample at $n = 4$:** Taking $\sigma^* = (1, 4, 2, 3)$ and $\sigma_{\mathrm{sort}}^4 = (1, 2, 3, 4)$:
     - **Partial permutations:** $\operatorname{height\text{-}perm}_p(\sigma^*) - \operatorname{height\text{-}perm}_p(\sigma_{\mathrm{sort}}^4) = \frac{1}{2}p^2(1-p)^2 + \frac{1}{3}p^3(1-p) = \frac{p^2(1-p)(3-p)}{6} > 0$ for all $p \in (0, 1)$.
     - **Partial alterations ($\bigl[\tfrac{1}{2}, n+\tfrac{1}{2}\bigr)$):** $\operatorname{height\text{-}alter}_p(\sigma^*) - \operatorname{height\text{-}alter}_p(\sigma_{\mathrm{sort}}^4) = \frac{1}{4}p(1-p)^3 + \frac{3}{8}p^2(1-p)^2 + \frac{1}{8}p^3(1-p) = \frac{p(1-p)(2-p)}{8} > 0$ for all $p \in (0, 1)$.
     - **Parenthetical alteration variant ($[0, n+1)$):** $\frac{4}{25}p^2(1-p)^2 + \frac{2}{25}p^3(1-p) = \frac{2p^2(1-p)(2-p)}{25} > 0$ for all $p \in (0, 1)$.
  2. **Infinite family for all $n \ge 4$:** For the zigzag permutation $zz_n = (1, n, 2, n-1, \dots)$ (defined recursively by $zz_1 = (1)$, $zz_n = (1, n+1 - zz_{n-1})$), $\operatorname{height}(zz_n) = n$ and:
     - **Partial permutations ($k=2$ swap sum):** $\sum_{1\le i<j\le n}\bigl(\operatorname{height}(\operatorname{swap}(zz_n,i,j)) - \operatorname{height}(\operatorname{swap}(\sigma_{\mathrm{sort}}^n,i,j))\bigr) = n - 3 > 0$ for all $n \ge 4$, so $\operatorname{height\text{-}perm}_p(zz_n) > \operatorname{height\text{-}perm}_p(\sigma_{\mathrm{sort}}^n)$ for all $p \in (0, \varepsilon_n)$.
     - **Partial alterations ($k=1$ single-element replacement on $\bigl[\tfrac{1}{2}, n+\tfrac{1}{2}\bigr)$):** $\sum_{i=1}^n \bigl(\mathbb{E}[\operatorname{height}\mid\mu=\{i\}, zz_n] - \mathbb{E}[\operatorname{height}\mid\mu=\{i\}, \sigma_{\mathrm{sort}}^n]\bigr) = \frac{n-2}{2n} > 0$ for all $n \ge 4$, so $\operatorname{height\text{-}alter}_p(zz_n) > \operatorname{height\text{-}alter}_p(\sigma_{\mathrm{sort}}^n)$ for all $p \in (0, \varepsilon'_n)$.
- **Caveat:** This disproves Conjecture 9.1 (Rev #2 Conjecture 30) completely for every $n \ge 4$. It does **not** refute the asymptotic conjectures Conjecture 9.2 ($\gamma \approx 1.8$) or Conjecture 9.3, nor does it establish whether $\operatorname{height\text{-}perm}_p(\sigma_{\mathrm{sort}}^n)$ is asymptotically optimal up to $(1+o(1))$ as $n \to \infty$ for fixed $p \in (0,1)$.
- **Verifier (`verify.py`):** **PASS** under `.venv/bin/python -B -W error -u` (100% zero-float `int`/`Fraction`; verifies exact $n=1,2,3$ minimality, exact $n=4$ polynomials for $\operatorname{perm}_p$ and both $\operatorname{alter}_p$ models, exact closed-form $g_{\mathrm{id}}(m,d)$ and $g_{zz}(m,d)$ formulas for all $n=3..18$, exact $k=2$ swap sum $= n-3$ for all $n=4..25$, and exact $k=1$ per-position $\operatorname{alter}_p$ difference $= \frac{1}{2n}$ for $i=3..n$ and total $\frac{n-2}{2n}$ for $n=4..16$).

## Gate 1 Novelty Check (2026-12-12T00:44–00:48Z UTC)
- `tools/novelty_grep.py`: 0 hits across 451 watch snapshots.
- `tools/isitsolved_watch.py`: 0 hits for `Manthey`, `TR05-063`, or smoothed BST height.
- `TR05-063` Revision #2 (Sept 29, 2006): still states this exact statement verbatim as Conjecture 30 (p. 29).
- OpenAlex forward citers: `10.1016/j.tcs.2007.02.035` (`W2157661221`, 36/36 checked — 0 disproofs), `10.1007/11602613_49` (`W1504119404`, 6/6 checked — 0 disproofs), `10.1007/978-3-540-85238-4_38` (`W264197046`, 6/6 checked — 0 disproofs).
- Google Search: 0 hits for disproving Conjecture 9.1 / Conjecture 30.
