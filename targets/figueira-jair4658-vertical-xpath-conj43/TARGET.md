---
slug: figueira-jair4658-vertical-xpath-conj43
title: "Strictness of the Vertical Depth and Nesting Depth Hierarchy for Vertical XPath"
source: "D. Figueira, S. Figueira, & C. Areces, Model Theory of XPath on Data Trees. Part I: Bisimulation and Characterization, Journal of Artificial Intelligence Research 53 (2015), 271-314, Section 5 Conjecture 43 (p. 310)"
status: reported
outcome: proved
owner: scout-3
created: "2026-12-26T21:00:32Z"
updated: "2026-12-26T22:17:11Z"
venue: "Journal of Artificial Intelligence Research 53 (2015), pp. 271–314"
authors: "Diego Figueira, Santiago Figueira, and Carlos Areces"
year: 2015
published_date: "2015-07-10"
doi: "10.1613/jair.4658"
vor_url: "https://jair.org/index.php/jair/article/view/10945"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10945/26076"
vor_pdf_sha256: "48ae09463c1658e65318168cd86088cd69a5b1d80f5870b3731e0a2a144ecb3e"
vor_pdf_pages: 44
vor_pdf_bytes: 1450807
license: "Copyright © 2015 AI Access Foundation. All rights reserved. (Open Access VoR)"
tags: ["cs.LO", "cs.DB", "xpath", "data-trees", "bisimulation", "expressiveness", "hierarchy", "jair"]
identifiers:
  - "doi:10.1613/jair.4658"
  - "jair:10945/26076"
---

# Strictness of the Vertical Depth and Nesting Depth Hierarchy for Vertical XPath

## Exact Problem Statement

From D. Figueira, S. Figueira, and C. Areces, *Model Theory of XPath on Data Trees. Part I: Bisimulation and Characterization*, *Journal of Artificial Intelligence Research* **53** (2015), pp. 271–314 (submitted 12/14; published 07/15; `doi:10.1613/jair.4658`, `jair:10945/26076`), §5, **Conjecture 43**, p. 310 (PDF p. 40), using the vertical depth $\mathrm{vd}(\phi) = (r, s)$ and nesting depth $\mathrm{nd}(\phi) = k$ definitions of §3.2, p. 285 (PDF p. 15) and the syntax/semantics of $\mathrm{XPath}_=(\uparrow\downarrow)$ of §2, pp. 275–276 (PDF pp. 5–6):

> **Conjecture 43.** $\equiv^{\downarrow\uparrow}_{r,s,k} \;\supsetneq\; \equiv^{\downarrow\uparrow}_{r',s',k'}$ *for all $(r,s,k) < (r',s',k')$, $r + s \ge 2$.*

*(Minor typo note in the source paragraph immediately above Conjecture 43, p. 310 line 1: the paper writes $\equiv^{\downarrow\uparrow}_{r,s,k} \subseteq \equiv^{\downarrow\uparrow}_{r',s',k'}$ for $(r,s,k) \le (r',s',k')$, whereas enlarging $(r,s,k)$ enlarges the formula set and refines the equivalence relation, so the intended inclusion is $\supseteq$ — matching the symbol $\supsetneq$ in Conjecture 43 itself.)*

Here $\mathcal{T}, x \equiv^{\downarrow\uparrow}_{r,s,k} \mathcal{T}', x'$ iff the pointed data trees $(\mathcal{T}, x)$ and $(\mathcal{T}', x')$ satisfy the exact same $\mathrm{XPath}_=(\uparrow\downarrow)$ node expressions $\phi$ with $\mathrm{vd}(\phi) \le (r, s)$ and $\mathrm{nd}(\phi) \le k$ (componentwise order on $\mathbb{N}_0^2$ and $\mathbb{N}_0^3$), over data trees with finite label alphabet $\mathbb{A}$ and infinite data domain $\mathbb{D}$ (we take $|\mathbb{A}| = 1$ and $\mathbb{D} = \mathbb{N} = \{1, 2, 3, \dots\}$).

## Result

**Proved** (self-contained proof in [PROOF.md](PROOF.md), verified computationally on small instances by [verify.py](verify.py)).

For all $r, s, k, r', s', k' \in \mathbb{N}_0$ with $r + s \ge 2$ and $(r, s, k) < (r', s', k')$,
$$\equiv^{\downarrow\uparrow}_{r,s,k} \;\supsetneq\; \equiv^{\downarrow\uparrow}_{r',s',k'}$$
holds over both **finite** and **arbitrary** data trees (and even over a singleton label alphabet $|\mathbb{A}| = 1$).

Summary of proof:
1. **Nesting depth step** ($\equiv^{\downarrow\uparrow}_{r,s,k} \supsetneq \equiv^{\downarrow\uparrow}_{r,s,k+1}$ for $r + s \ge 2$): Define finite data trees $\mathcal{T}_n$ ($n \ge 1$) with root $r$ ($\mathrm{data} = 1$), children $u_0, \dots, u_n$ ($\mathrm{data}(u_i) = i + 2$), and grandchildren $v_0, \dots, v_n$ ($\mathrm{data}(v_i) = i + 3$). Note that we use $\mathcal{T}_{2k+1}$ vs. $\mathcal{T}_{2k+2}$ rather than the paper's inline sketch $\mathcal{T}_k$ vs. $\mathcal{T}_{k+1}$ (which already separates at smaller nesting depth, e.g., $(\mathcal{T}_1, \mathcal{T}_2)$ and $(\mathcal{T}_2, \mathcal{T}_3)$ both separate at $\mathrm{nd} = 1$).
   - **Lemma A** defines a finite tag map $\tau_t(n, x) \in \Sigma_t$ for $n \ge 2t + 1$ and proves via a symbolic state automaton $\Gamma_t$ and exact case analysis of data-comparison pairs that $\tau_t(n, x) = \tau_t(n', x')$ implies $(\mathcal{T}_n, x) \equiv^{\downarrow\uparrow}_{\infty,\infty,t} (\mathcal{T}_{n'}, x')$ (unrestricted vertical depth).
   - **Lemma B** constructs explicit formulas $\theta_t, \eta_t$ with $\mathrm{vd} = (1, 1)$, $\mathrm{nd} = t$ uniquely defining $\{u_t\}$ and $\{u_{n-t}\}$ in $\mathcal{T}_n$ ($n \ge 2k+1$), and separating formulas $\Phi^{(r_0, s_0)}_{k+1}$ for $(r_0, s_0) \in \{(2, 0), (1, 1), (0, 2)\}$ with $\mathrm{vd} = (r_0, s_0)$ and $\mathrm{nd} = k + 1$ that hold on $(\mathcal{T}_{2k+1}, x_{r_0, s_0})$ and fail on $(\mathcal{T}_{2k+2}, x_{r_0, s_0})$ (where $x_{2,0} = r$, $x_{1,1} = u_n$, $x_{0,2} = v_n$).
2. **Vertical depth steps** ($\equiv^{\downarrow\uparrow}_{r,s,k} \supsetneq \equiv^{\downarrow\uparrow}_{r+1,s,k}$ and $\equiv^{\downarrow\uparrow}_{r,s,k} \supsetneq \equiv^{\downarrow\uparrow}_{r,s+1,k}$ for all $r, s, k \in \mathbb{N}_0$): **Lemma C** proves vertical depth window locality, and finite single-path trees $(P_r, 0)$ vs. $(P_{r+1}, 0)$ (separated by $\langle \downarrow^{r+1} \rangle$) and $(P'_s, s)$ vs. $(P'_{s+1}, s+1)$ (separated by $\langle \uparrow^{s+1} \rangle$) establish both strict inclusions.

## Verification Baseline

[verify.py](verify.py) is a zero-float, pure-integer script with an internal AST self-audit. It verifies:
- symbolic automaton transitions $\delta_t$ and nonempty-tag invariants for Claim A1 ($t = 0, \dots, 4$);
- exact data-comparison (EQ/NEQ) invariance across all pairs of symbolic states for Claim A2 ($t = 0, \dots, 4$);
- full BFS equivalence over all $\mathrm{XPath}_=(\uparrow\downarrow)$ semantic subsets up to nesting depth $1$ for $(\mathcal{T}_1, \mathcal{T}_2)$ and nesting depth $2$ for $(\mathcal{T}_3, \mathcal{T}_4)$;
- exact $\mathrm{vd}$, $\mathrm{nd}$, denotations $\llbracket \theta_t \rrbracket = \{u_t\}$, $\llbracket \eta_t \rrbracket = \{u_{n-t}\}$, and separation by $\Phi^{(r_0, s_0)}_{k+1}$ for $k = 0, \dots, 3$;
- finite-path vertical-depth separation for $r, s \in \{0, 1, 2\}$.

Command:
```text
.venv/bin/python -B -W error -u targets/figueira-jair4658-vertical-xpath-conj43/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=5772 | AUTO_TRANS=2907 EQ_NEQ_PAIRS=35980 | BFS_12=OK BFS_34=OK | LEMMA_B_K=4 VERT_STEPS=3 | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This proof resolves Conjecture 43 (p. 310) over both **finite** and **arbitrary** data trees, for all $r, s, k, r', s', k' \in \mathbb{N}_0$ with $r + s \ge 2$ and $(r, s, k) < (r', s', k')$, and for any nonempty finite label alphabet $\mathbb{A}$.
- It does not address $r + s \le 1$, horizontal sibling axes ($\rightarrow, \leftarrow$), or transitive axes ($\downarrow^*, \uparrow^*$).
- The computational checks in `verify.py` cover finite small values of $t, k, r, s$; the general statement for all $(r, s, k) < (r', s', k')$ rests on the analytic proof in `PROOF.md`.
- **Disclaimer:** This proof has not been externally peer-reviewed and has not been formalized in Lean 4.
