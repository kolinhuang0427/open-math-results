---
slug: katz-domshlak-jair2498-s1-satisficing
status: reported
outcome: disproved
owner: scout-3
updated: 2026-12-26T18:58:20Z
source: "Michael Katz and Carmel Domshlak, New Islands of Tractability of Cost-Optimal Planning, Journal of Artificial Intelligence Research 32 (2008), 203-288, Section 1.2 (Figure 5(b) and p. 212)"
doi: "10.1613/jair.2498"
vor_url: "https://jair.org/index.php/jair/article/view/10548"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10548/25253"
vor_pdf_sha256: "dedecad95de9971ff7f11078e4d42300e05d5da138f91e6d750f39ed0e975004"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2008 AI Access Foundation; all rights reserved)"
identifiers: ["doi:10.1613/jair.2498", "jair:10548/25253"]
tags: ["planning", "causal-graphs", "complexity", "np-completeness", "k-dependence", "diamond-oa"]
---

# Target: Satisficing Plan Generation for $\mathbf{S}(1)$ and $\mathbf{S}_b^b(1)$ (Katz & Domshlak, *JAIR* 2008)

- **Source:** Michael Katz and Carmel Domshlak, *New Islands of Tractability of Cost-Optimal Planning*, *Journal of Artificial Intelligence Research* **32** (2008), 203–288 (submitted 11/07; published 05/08; age `18.6` years as of Dec 2026), Section 1.2 (Figure 5(b) and p. 212 / PDF p. 10).
- **PDF checked (publisher VoR):** `1,348,975` bytes, `86` pages, SHA-256 `dedecad95de9971ff7f11078e4d42300e05d5da138f91e6d750f39ed0e975004`, zero errata on publisher page.

## Verbatim Problem Statement

**Figure 5 caption** (Section 1.2, p. 212 / PDF p. 10):
> "Complexity of (a) cost-optimal and (b) satisficing plan generation for fragments of $\mathbf{UB}$. The “—” mark indicates that the complexity is implied by other results in the row. All other shaded and regular cells correspond to the results obtained in this work and in the past, respectively. Empty cells correspond to open questions. Note that the only difference in our understanding of cost-optimal and satisficing planning for the fragments in question is the complexity of planning for $\mathbf{S}(1)$."

In Figure 5(b), the cell for row $\mathbf{S}_b^b$ and column $k = 1$ is empty (whereas Figure 5(a) marks cost-optimal $\mathbf{S}_b^b(1)$ as `NPC`, and Figure 5(b) marks satisficing $\mathbf{S}_b^b(2)$ as `NPC`).

**Text** (Section 1.2, p. 212 / PDF p. 10):
> "An additional question that remains open is the complexity of satisficing plan generation for $\mathbf{S}(1)$."

## Result (`NO` — Satisficing Plan Generation for $\mathbf{S}_b^b(1)$ and $\mathbf{S}(1)$ Is $\mathrm{NP}$-Hard; Plan Existence Is $\mathrm{NP}$-Complete)

We prove in `PROOF.md` that plan existence is **$\mathrm{NP}$-complete**—and therefore satisficing plan generation is **$\mathrm{NP}$-hard** (no polynomial-time algorithm exists unless $\mathrm{P} = \mathrm{NP}$)—even for the most restricted class **$\mathbf{S}_b^b(1)$** (binary variables, unary value-changing $1$-dependent operators, directed-path singly connected DAG causal graph with $\max \mathrm{in\text{-}deg} \le 4$ and $\max \mathrm{out\text{-}deg} \le 2$), and hence also for $\mathbf{S}_b(1)$, $\mathbf{S}^b(1)$, and $\mathbf{S}(1)$. Thus the complexity of satisficing planning coincides with cost-optimal planning for $\mathbf{S}_b^b(k)$ and $\mathbf{S}(k)$ at every $k \ge 1$.

The reduction starts from $\mathrm{3\text{-}SAT}$ in two steps:
1. Rewrite $\mathcal{F}$ into an equivalent monotone pair $(\mathcal{P}, \mathcal{N})$ over $W = \{v_r^+, v_r^- \mid r \in [N]\}$ by adding $P_r = \{v_r^+, v_r^-\}$ and $N_r = \{v_r^+, v_r^-\}$, ensuring every $w \in W$ has $p_w \ge 1$ positive occurrences and a unique negative occurrence $q_w = 1$ ($m_+ = N + M \ge 2$, $m_- = N \ge 1$, $|P_j| \in \{1, 2, 3\}$, $|N_k| = 2$).
2. Build $\Pi_{\mathcal{F}} \in \mathbf{S}_b^b(1)$ with irreversible $0 \to 1$ clock chain $Z = (z_1, \dots, z_{m_+}, z'_1, \dots, z'_{m_-})$, variable chains $H_w = (x_w, y_{w,1}, \dots, y_{w,p_w})$, positive clause gadgets $(c_j, d_j)$ forcing $t(x_w) < t(y_{w,b}) < p < s < q \le t(z_j) \le t(z_{m_+})$, and negative clause gadgets $(c'_k, d'_k)$ forcing $t(z_{m_+}) < t(z'_k) < p < s < q \le t(x_w)$, with $I \equiv 0$ and total goal $G[c_j] = G[c'_k] = 0$, $G[v] = 1$ elsewhere. Defining $\alpha(w) = \mathrm{T} \iff t(x_w) < t(z_{m_+})$ yields an exact equivalence; yes-instances admit a plan of length $2N + \sum_{w \in W} p_w + 4(m_+ + m_-)$, and general $\mathbf{S}(1)$ $\mathrm{NP}$-membership cites Lemma 1 of Brafman and Domshlak (*JAIR* **18**, 2003; cited in Katz & Domshlak 2008, p. 213).

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/katz-domshlak-jair2498-s1-satisficing/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=5049
SBB1_REDUCTION_OK formulas=7 assign_checks=44 max_in=4 max_out=2 exact_bfs=5
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This target resolves the empty cell $\mathbf{S}_b^b(1)$ in Figure 5(b) and the open question on satisficing plan generation for $\mathbf{S}(1)$ on p. 212 of Katz and Domshlak (*JAIR* **32**, 2008): plan existence is $\mathrm{NP}$-complete and satisficing plan generation is $\mathrm{NP}$-hard (assuming $\mathrm{P} \neq \mathrm{NP}$) for $\mathbf{S}_b^b(1)$ (with $\mathrm{in\text{-}deg} \le 4, \mathrm{out\text{-}deg} \le 2$), and hence for $\mathbf{S}_b(1)$, $\mathbf{S}^b(1)$, and $\mathbf{S}(1)$.
- It does **not** optimize the constant degree bounds $(4, 2)$, does **not** address non-binary domains or non-unary operators, and does **not** address the other open question on p. 212 ($\mathbf{P}(k)$ for $k = O(1)$, where $\mathbf{P}(2)$ and $\mathbf{P}(3)$ were later addressed in Giménez & Jonsson 2009/2012).
- General $\mathbf{S}(1)$ $\mathrm{NP}$-membership cites Lemma 1 of Brafman and Domshlak (*JAIR* **18**, 2003, pp. 315–349; cited on Katz & Domshlak p. 213); the explicit image family $\Pi_{\mathcal{F}}$ has linear plan length $2N + \sum_{w \in W} p_w + 4(m_+ + m_-)$.
- `verify.py` uses pure integer arithmetic to check Claim 1, all syntactic properties of $\Pi_{\mathcal{F}}$ (binary, unary value-changing, $1$-dependent, exact degree bounds, DAG, exact all-pairs directed-path count $\le 1$), forward plan simulation, and exact state-space BFS solvability equivalence on small instances; the universal $\mathrm{NP}$-completeness theorem is established by `PROOF.md`.
- Nothing in this file or `PROOF.md` has been externally peer-reviewed or formalized in Lean 4.
