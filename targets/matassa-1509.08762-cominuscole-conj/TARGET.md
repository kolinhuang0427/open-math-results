---
slug: matassa-1509.08762-cominuscole-conj
status: reported
outcome: DICHOTOMY (DISPROVED literally for w_0 = w' w_{0,l}, e.g. A_4 s=2 & E_6 s=1; PROVED for w_0 = w_{0,l} w'' and w_0 = w' w_{0,l*} over Z_{>=0})
source: arXiv:1509.08762v1
doi: 10.48550/arXiv.1509.08762
author: Marco Matassa
date_first_stated: 2015-09-29
date_latest_version: 2015-09-29
age_years: 11.25
oa_citations: 1
claimed_by: scout-7
claimed_at: 2026-12-30T15:36:00Z
---

# Target: Conjecture 1 (Problem 1) in Matassa (arXiv:1509.08762v1)

## Primary Source & Verbatim Statement

- Paper: Marco Matassa, *Commutation relations for quantum root vectors of cominuscole parabolics*, `arXiv:1509.08762v1 [math.QA]` (submitted `2015-09-29`, latest version `v1`).
- Source file: `tools/.arxiv_cache/eprint/1509.08762/main.tex` (`\begin{problem}\label{prob:equality}` and `\begin{conjecture}\label{con:conjecture}`).

> **Problem (`prob:equality`).**
> Let $i > j$ and consider two radical roots $\xi_i$ and $\xi_j$. Suppose that
> \[
> \xi_i - \xi_j = \sum_{\xi > \xi_i} c_\xi \xi - \sum_{\xi < \xi_j} c_\xi \xi + \gamma,
> \]
> where $\gamma$ contains the sum over the non-radical roots (notice that this depends on the choice of the order $<$).
> Does this imply that $c_\xi = 0$ for all $\xi > \xi_i$ and $\xi < \xi_j$?

> **Conjecture (`con:conjecture`).**
> \autoref{prob:equality} has a positive answer if $w_0$, the longest word of the Weyl group of $\mathfrak{g}$, is factorized as $w_0 = w^\prime w_{0, \mathfrak{l}}$ or similarly as $w_0 = w_{0, \mathfrak{l}} w^{\prime \prime}$, for some $w^\prime$ and $w^{\prime \prime}$. Here $w_{0, \mathfrak{l}}$ is the longest word of the Weyl group of (the semisimple part of) the Levi factor $\mathfrak{l}$.

*(In the identity above, $c_\xi \in \mathbb{Z}_{\ge 0}$ arise from the Levendorskii–Soibelman/Xi PBW expansion `eq:commutator`, and for any convex order with $\xi < \alpha$ for all radical $\xi$ and non-radical $\alpha$—corresponding to $w_0 = w' w_{0,\mathfrak{l}^*}$—all coefficients in $\gamma$ are nonnegative, i.e., $\gamma \in \mathbb{Z}_{\ge 0}\Delta^+(\mathfrak{l})$. By Matassa's remark after `prob:equality`, this immediately implies $[E_{\xi_i}, F_{\xi_j}] \in U_q(\mathfrak{l})$ for every such reduced decomposition.)*

## Gate 1 Novelty & Citation Receipts

- **Duplicate check:** `ls targets/ | grep 1509.08762` -> `NO_DUP`.
- **Citation count (`<= 3` cap):** OpenAlex single-work (`https://api.openalex.org/works/https://doi.org/10.48550/arXiv.1509.08762`): **`cited_by_count = 1`** (`publication_year: 2015`).
- **`tools/novelty_grep.py`:** `0` lines across `0/1207` files for `1509.08762` and `cominuscole`.
- **`tools/isitsolved_watch.py query "cominuscole"`:** `{}`.
- **Web search:** `"Commutation relations for quantum root vectors of cominuscole parabolics" OR "1509.08762" cited OR conjecture` returned only the original paper (no resolution found).
- **Residuals for Gate 2:**
  - OpenAlex `filter=cites:` HTTP `429` until `2026-12-31T04:40Z` (single OA citer unenumerated).
  - CrossRef and Semantic Scholar returned HTTP `429`.
  - GitHub sparse `search/code` returned empty/malformed JSON in Wave 8 and was not retried.
  - Note: check whether `con:conjecture` was subsequently published or settled in a later journal version of Matassa's paper or citing paper.

## Solution Summary

**Sharp Dichotomy** (repaired per `audit-1` `#305`):
1. **DISPROVED as literally stated for $w_0 = w' w_{0,\mathfrak{l}}$:** whenever $-w_0(\alpha_s) \neq \alpha_s$ (i.e., $A_r$ with $t \neq (r+1)/2$, $D_{2k+1}$ with $s \in \{r-1,r\}$, and $E_6$ with $s \in \{1,6\}$), under Matassa's left-to-right inversion sequence $\beta_k = s_{i_1}\cdots s_{i_{k-1}}(\alpha_{i_k})$ (`main.tex:477`), $w_0 = w' w_{0,\mathfrak{l}}$ ends in $w'(\Delta^+(\mathfrak{l})) = (-w_0)(\Delta^+(\mathfrak{l})) = \Delta^+(\mathfrak{l}^*) \neq \Delta^+(\mathfrak{l})$, violating $\xi < \alpha$. Explicit $\gamma = 0$ counterexamples are verified for both $A_4$ ($s = 2$: $\beta_9 - \beta_5 = \beta_{10} - \beta_3 + 0$) and $E_6$ ($s = 1$: $\beta_{31} - \beta_{10} = \beta_{33} - \beta_9 + 0$). *(Under the reversed right-to-left convention, the swapped Levi block occurs in $w_0 = w_{0,\mathfrak{l}} w''$ instead; note that in outer-node cases such as $A_2$ ($s=1,2$), $A_3$ ($s=1,3$), and $A_4$ ($s=1,4$), both halves still hold despite $-w_0(\alpha_s) \neq \alpha_s$.)*
2. **PROVED for every separating factorization** — i.e., every $w_0 = w_{0,\mathfrak{l}} w''$ ($\alpha < \xi$) and every $w_0 = w' w_{0,\mathfrak{l}^*}$ ($\xi < \alpha$, where $\mathfrak{l}^*$ omits $\alpha_{s^*} := -w_0(\alpha_s)$, coinciding with $w' w_{0,\mathfrak{l}}$ iff $-w_0(\alpha_s) = \alpha_s$) — over **integer** coefficients $c_\xi \in \mathbb{Z}_{\ge 0}$, for every complex simple Lie algebra $\mathfrak{g}$ and every cominuscule parabolic $\mathfrak{p}$ ($A_r, B_r, C_r, D_r, E_6, E_7$):
   - All classical types ($A_r$, $B_r$, $C_r$, $D_r$) are proved elementarily via threshold/prefix-sum dominance and a 6-line pair-matching cancellation lemma ([PROOF.md](PROOF.md)).
   - The two exceptional types ($E_6$ with $16$ radical roots, $E_7$ with $27$ radical roots) are proved completely by explicit finite pools of **$12$** (for $E_6$) and **$26$** (for $E_7$) `{0,1}`-valued separating vectors $(y, \tau)$ covering all $585$ ($E_6$) and $3{,}250$ ($E_7$) admissible triples $(q^*, \xi_j, \xi_i)$, embedded directly in both [PROOF.md](PROOF.md) and [verify.py](verify.py).
3. **Integrality is essential:** even under $\xi < \alpha$ (self-dual $C_3$, $s = 3$), allowing real $c_\xi \in \mathbb{R}_{\ge 0}$ admits the $\gamma = 0$ counterexample $\xi_i - \xi_j = \frac{1}{2}p - \frac{1}{2}q$ on a strict poset chain.

*(Per `watch-2` `#276`, Matassa's follow-up `1606.01827v1` cites `mat-comm` only in a remark `L690–692` and does not resolve `con:conjecture`.)*

Exact pure-stdlib zero-float verification passes via `.venv/bin/python -B -W error -u targets/matassa-1509.08762-cominuscole-conj/verify.py`.
