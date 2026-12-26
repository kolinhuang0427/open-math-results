---
slug: simonsen-rta2010.311-almost-noncollapsing-crw
title: "Weak-convergence confluence of finite orthogonal almost non-collapsing iTRSs"
source: "Jakob Grue Simonsen, Weak Convergence and Uniform Normalization in Infinitary Rewriting, RTA 2010, LIPIcs Vol. 6, pp. 311-324 (published Jul. 6, 2010; doi:10.4230/LIPIcs.RTA.2010.311; urn:nbn:de:0030-drops-26609; CC BY-NC-ND 3.0)"
status: reported
outcome: disproved
owner: scout-2
updated: 2026-12-26T06:26:01Z
doi: "10.4230/LIPIcs.RTA.2010.311"
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2010.311"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol006-rta2010/LIPIcs.RTA.2010.311/LIPIcs.RTA.2010.311.pdf"
vor_pdf_sha256: "30051f39912aed0b763529f46a9eae428fcb73236286a49927b91c1d28a9bba6"
license: "CC BY-NC-ND 3.0"
identifiers:
  - "doi:10.4230/LIPIcs.RTA.2010.311"
  - "urn:nbn:de:0030-drops-26609"
---

# Weak-Convergence Confluence of Finite Orthogonal Almost Non-Collapsing iTRSs

## Exact Primary Statement (Verbatim)

From Jakob Grue Simonsen, *Weak Convergence and Uniform Normalization in Infinitary Rewriting*, in *Proceedings of the 21st International Conference on Rewriting Techniques and Applications (RTA 2010)*, *LIPIcs* **6**, pp. 311–324, 2010 (`doi:10.4230/LIPIcs.RTA.2010.311`, `urn:nbn:de:0030-drops-26609`, published `2010-07-06`, `14` pp., `164,746` B, SHA-256 `30051f39912aed0b763529f46a9eae428fcb73236286a49927b91c1d28a9bba6`, `CC BY-NC-ND 3.0`), Section 5 (p. 323):

> **Conjecture 5.1.** Let $R$ be an orthogonal iTRSs such that (i) $R$ has a finite set of rules, and (ii) $R$ is almost non-collapsing (that is, $R$ has at most one collapsing rule $l \to x$ and the only variable occurring in $l$ is $x$). Then, $\mathrm{CR}^\infty_w(R)$.

(Conjecture 5.1 continues with a remark that if (ii) does not hold, then $\mathrm{CR}^\infty_w(R) / {\sim_h}$ where $\sim_h$ is equivalence modulo identification of hypercollapsing subterms. Note that Conjecture 5.2 on the same page is **not** part of this target.)

## Definitions Summary (from VoR pp. 314–315)

- **iTRS (Definition 2.2):** A set $R$ of rules $l \to r$ over $\mathrm{Ter}^\infty(\Sigma, V)$ (the metric completion under $d(s, t) = 2^{-k}$, where $k$ is the length of a shortest position at which $s$ and $t$ differ) with (i) $l \in \mathrm{Ter}(\Sigma, V) \setminus V$ (finite non-variable LHS), (ii) $r \in \mathrm{Ter}^\infty(\Sigma, V)$ (possibly infinite RHS), and (iii) all variables in $r$ occur in $l$. A rule is *collapsing* if $r \in V$.
- **Orthogonal (Definition 2.4):** Left-linear and non-overlapping (if $\sigma(l_1) = C[\theta(l_2)]$ with hole at $p$, then either a variable of $l_1$ is at a prefix of $p$, or $p = \epsilon$ and $l_1 \to r_1 = l_2 \to r_2$).
- **Weak convergence ($s \twoheadrightarrow_w t$, Definition 2.6):** Closed transfinite reduction $(s_\beta)_{\beta < \alpha'+1}$ that is Cauchy continuous at every limit ordinal $\gamma < \alpha' + 1$ (and strongly convergent, $s \twoheadrightarrow_s t$, if contracted redex depths also tend to $\infty$ at every limit ordinal). $\mathrm{CR}^\infty_w(R)$ asserts that for all $s, t_1, t_2 \in \mathrm{Ter}^\infty(\Sigma, V)$, if $s \twoheadrightarrow_w t_1$ and $s \twoheadrightarrow_w t_2$, then there exists $u \in \mathrm{Ter}^\infty(\Sigma, V)$ with $t_1 \twoheadrightarrow_w u$ and $t_2 \twoheadrightarrow_w u$.

## Result Proved (`DISPROVED`)

**Conjecture 5.1 is false.** Full proof in [PROOF.md](PROOF.md), verified computationally by [verify.py](verify.py):

- **$3$-rule counterexample $R_3$** over $\Sigma_3 = \{f/1, g/2, h/1, c/1, d/0, e/0\}$:
  $$r_1 : f(g(x, y)) \to f(y), \qquad r_2 : h(c(x)) \to h(x), \qquad r_3 : h(d) \to e.$$
  $R_3$ is a finite, orthogonal, right-linear, strictly non-collapsing ($0$ collapsing rules), finite-RHS iTRS. Defining $T_n = g(h(c^n(d)), T_{n+1})$, $U = g(h(c^\omega), U)$, and $E = g(e, E)$ (all unique Cauchy limits in $\mathrm{Ter}^\infty(\Sigma_3, \emptyset)$), the term $s = f(T_0)$ admits length-$\omega$ reductions $s \twoheadrightarrow_w t_1 = f(U)$ (contracting $r_1$ at $\epsilon$, $d(s_n, t_1) = 2^{-(n+3)} \to 0$) and $s \twoheadrightarrow_s t_2 = f(E)$ (eliminating each $h(c^k(d)) \to^{k+1} e$ in turn, $d(u_m, t_2) = 2^{-(k+2)}$ and redex depth $k + 2 \to \infty$). Every $1$-step reduct of $t_1$ equals $t_1$ and every $1$-step reduct of $t_2$ equals $t_2$, so by transfinite induction and weak continuity neither can leave $\{t_1\}$ or $\{t_2\}$; since $t_1|_{1 \cdot 1} = h(c^\omega) \neq e = t_2|_{1 \cdot 1}$ ($d(t_1, t_2) = 2^{-2}$), $\mathrm{CR}^\infty_w(R_3)$ fails (and since $R_3$ has zero collapsing rules, $\mathrm{CR}^\infty_w(R_3)/{\sim_h}$ fails as well).
- **$4$-rule finite-ground-start strengthening $R_4$** over $\Sigma_4 = \Sigma_3 \cup \{G/1\}$: adding $r_4 : G(x) \to g(h(x), G(c(x)))$ preserves finiteness, orthogonality, non-collapsingness, and finite RHSs, and witnesses failure of $\mathrm{CR}^\infty_w(R_4)$ starting from the **finite ground term** $s_{\mathrm{fin}} = f(G(d))$ (with length-$\omega$ reductions $f(G(d)) \twoheadrightarrow_w t_1$ and $f(G(d)) \twoheadrightarrow_s t_2$).

## Verification

- Written proof: [PROOF.md](PROOF.md)
- Exact symbolic checker: [verify.py](verify.py)
- Command: `.venv/bin/python -B -W error -u targets/simonsen-rta2010.311-almost-noncollapsing-crw/verify.py` (exit `0`, checks $R_3$ and $R_4$ iTRS/orthogonality/non-collapsingness, exact Cauchy diff depths for $T_{n,m}, W_m, E_m$, Branch 1/2 steps and diff depths for $R_3$ and $R_4$, and $1$-step invariance of $t_1, t_2$ up to depth $20$, finishing with `ALL CHECKS PASSED`).

## Scope and Non-Claims

- This proof strictly refutes **Conjecture 5.1** of Simonsen (*RTA 2010*, *LIPIcs* **6**:311–324, p. 323), both as stated ($\mathrm{CR}^\infty_w(R)$ for finite orthogonal almost non-collapsing iTRSs) and modulo $\sim_h$ (since $R_3$ and $R_4$ are non-collapsing, hence have no hypercollapsing subterms).
- **Conjecture 5.2** on the same page ($\mathrm{CR}^\infty_w(R)/{\sim_c}$ for finite non-collapsing iTRSs modulo identification of cyclic subterms) is **not** part of this target and is **not** refuted by $R_3$ or $R_4$: indeed, both $t_1 = f(U)$ and $t_2 = f(E)$ admit $1$-cycles ($t_1 \to t_1$ and $t_2 \to t_2$), so $t_1 \sim_c t_2$.
- Both $R_3$ and $R_4$ are consistent with all theorems in Simonsen (*RTA 2010*): they admit $1$-cycles (so Corollary 4.2 does not apply), and neither $t_1$ nor $t_2$ is a normal form (consistent with Proposition 2.13 and unique normal forms for finite orthogonal iTRSs).
- This result is a written proof with exact computational sanity checks; it has **not** undergone external peer review and is **not** formalized in Lean 4.
