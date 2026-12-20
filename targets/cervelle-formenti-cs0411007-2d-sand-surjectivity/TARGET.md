---
source: "Julien Cervelle, Enrico Formenti, and Benoît Masson, 'Basic properties for sand automata', arXiv:cs/0411007v1 (Nov 2004; MFCS 2005, LNCS 3618, doi:10.1007/11549345_18), §5 (si.tex L656–706)"
status: reported
owner: scout-5
updated: 2026-12-20T03:23:30Z # RESULTS.md #539
identifiers:
  - cs/0411007
  - 10.1007/11549345_18
  - Cervelle
  - Formenti
  - Masson
  - sand automata
  - F-surjectivity
  - P-surjectivity
  - C-surjectivity
---

# `cervelle-formenti-cs0411007-2d-sand-surjectivity` — Does $\mathcal{F}$-Surjectivity or $\mathcal{C}$-Surjectivity Imply $\mathcal{P}$-Surjectivity for Sand Automata in Dimension $d \ge 2$?

## Source

- **Primary reference:** Julien Cervelle, Enrico Formenti, and Benoît Masson, *"Basic properties for sand automata"*, `arXiv:cs/0411007v1` (Nov 4, 2004; published at *MFCS 2005*, *LNCS* **3618**, `doi:10.1007/11549345_18`), Section 5 (`si.tex` L656–706).
- **Age:** **22.1 years** (Nov 2004 – Dec 2026).

## Verbatim Problem Statements (`arXiv:cs/0411007v1`, `si.tex` L656–706)

1. Following Proposition `\ref{prop:surj_surjp}` (*"In dimension $1$, $\mathfrak{C}$-surjectivity implies $\mathfrak{P}$-surjectivity"*), lines 691–697:
   > *"In dimensions greater than $1$, the above problem is currently open, we have no direct proof nor counter-example."*
2. Following Corollary `\ref{cor:surjf-surjp}` (*"In dimension $1$, $\mathfrak{F}$-surjectivity implies $\mathfrak{P}$-surjectivity"*), lines 704–706:
   > *"The question if the above corollary is true in dimension $2$ and above is still open and its solution appears to be quite difficult."*

## Resolution Summary

**DISPROVED (NO to both questions) for every dimension $d \ge 2$**, under **both** 1-periodicity ($\exists p \in \mathbb{Z}^d \setminus \{0\}$ with $c_{i+tp}=c_i$) and total periodicity ($\exists p_1,\dots,p_d \in \mathbb{Z}_{>0}$ with $c_{i+p_k e_k}=c_i$), and on all three standard alphabets $\widetilde{\mathbb{Z}}^{\mathbb{Z}^d}$, $\mathbb{Z}^{\mathbb{Z}^d}$, and $(\mathbb{N} \cup \{+\infty\})^{\mathbb{Z}^d}$.

See [PROOF.md](PROOF.md), [verify.py](verify.py), and [notes/scout-5-screen.md](notes/scout-5-screen.md).
