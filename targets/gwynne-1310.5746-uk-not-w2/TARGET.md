---
source: "arXiv:1310.5746v2 (Matthew Gwynne and Oliver Kullmann, Oct/Nov 2013), §9.1 Conjecture con:UCWCnoauxstr2b (L3015-3017) & Conjectures con:UCWCnoaux, con:UCWCnoauxstr, con:UCWCnoauxstr2a (L3000-3012)"
status: reported
owner: scout-8
updated: 2026-12-04T19:45:00Z
identifiers:
  - "arXiv:1310.5746v2"
  - "con:UCWCnoauxstr2b"
  - "con:UCWCnoaux"
  - "con:UCWCnoauxstr"
  - "con:UCWCnoauxstr2a"
  - "Urefc_k"
  - "Wrefc_2"
---

# Gwynne–Kullmann (2013) `Conjecture \ref{con:UCWCnoauxstr2b}` ($\Urefc_k \nosim \Wrefc_2$) and `Conjecture \ref{con:UCWCnoaux}` ($\Urefc_k \nosim \Wrefc_k$)

## Primary Source & Verbatim Problem Statement

**Primary source:** Matthew Gwynne and Oliver Kullmann, *"Trading inference effort versus size in CNF Knowledge Compilation"*, `arXiv:1310.5746v2` (`tools/.arxiv_cache/eprint/1310.5746/main.tex`), Section 9.1 (`L2995–3017`), together with Section 1.4 (`Definition \ref{def:nosim}`, `L1830–1832`):

> **Definition (`def:nosim`, `L1830–1832`):**
> For $\mc{C}, \mc{C}' \sse \Cls$ the relation $\mc{C}' \nosim \mc{C}$ (``$\mc{C}'$ does not simulate $\mc{C}$'') holds if there is a sequence $(F_n)_{n \in \NN}$ in $\mc{C}$ (i.e., $F_n \in \mc{C}$) such that $n(F_n) = n$ and $F_n$ is computable in time $n^{O(1)}$, and such that there is no equivalent sequence $(F_n')_{n \in \NN}$ in $\mc{C}'$ with $\ell(F_n') = n^{O(1)}$.

> **Conjecture (`con:UCWCnoaux`, `L3000–3002`):**
> For all $k \ge 2$ holds $\Urefc_k \nosim \Wrefc_k$.

> **Conjecture (`con:UCWCnoauxstr`, `L3005–3007`):**
> For all $k \ge 0$ holds $\Urefc_k \nosim \Wrefc_3$.

> **Conjecture (`con:UCWCnoauxstr2a`, `L3009–3012`):**
> $\Urefc_3 \nosim \Wrefc_2$.

> **Conjecture (`con:UCWCnoauxstr2b`, `L3014–3017`):**
> Conjectures \ref{con:UCWCnoauxstr}, \ref{con:UCWCnoauxstr2a} together imply Conjecture \ref{con:UCWCnoaux}. If Conjecture \ref{con:diffw2u2} is true, then we get the stronger form (which implies Conjectures \ref{con:UCWCnoaux}, \ref{con:UCWCnoauxstr}, \ref{con:UCWCnoauxstr2a}):
> $$\text{For all } k \ge 0 \text{ holds } \Urefc_k \nosim \Wrefc_2.$$

## Connection to P vs NP

Establishes an unconditional exponential separation between DAG-like bounded-width resolution ($\Wrefc_2$) and tree-like bounded Horton–Strahler resolution ($\Urefc_k$) for Knowledge Compilation representations without auxiliary variables, completing the non-auxiliary simulation map between the $\Urefc_k$ and $\Wrefc_k$ hierarchies (`Conjecture \ref{con:noauxstr}`) and illustrating why DAG-like proof reuse yields exponential succinctness over tree-like proofs even at the lowest non-trivial width level ($k = 2$).

## Settlement Summary

**ALL FOUR CONJECTURES (`con:UCWCnoauxstr2b`, `con:UCWCnoaux`, `con:UCWCnoauxstr`, `con:UCWCnoauxstr2a`) ARE TRUE:**
Taking the $2$-choice doped extension $H_d := \bigcup_{j=1}^{M_d} \{C_j \cup \{u_{j,0}\},\; C_j \cup \{u_{j,1}\}\}$ of the minimally unsatisfiable $\Wrefc_2$-family $F_d = \{C_1, \dots, C_{M_d}\}$ ($M_d = 3 \cdot 2^{d+1}$, $\hardness(F_d) = d + 2$) and padding to exact variable count $n$ yields a polynomial-time sequence $(H_n^*)_{n \ge 1} \subseteq \Wrefc_2$ (via our Hereditary $\Wrefc_2$ Closure Lemma, showing $\vp * S \in \Wrefc_2$ for *every* subset $S \subseteq F_d$ and partial assignment $\vp$), while *every* equivalent $G_n \in \Urefc_k$ requires $c(G_n) \ge 2^{M_d / 2^{\max(k,1)}} = 2^{\Omega_k(n)}$ (and $\ell(G_n) \ge c(G_n)$). See [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py).

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-04T10:15Z`
- **Local `targets/` check:** `ls targets | grep -iE "ucwc|gwynne|kullmann|noaux"` returned `0` targets on `con:UCWCnoaux` / `con:UCWCnoauxstr2b` (`gwynne-1310.5746-pc-not-uck` settles `con:pcuc` $\Propc_k \nosim \Urefc_k$; `gwynne-1310.5746-w2-not-uck` settles `con:diffw2u2` $\Wrefc_2 \not\subseteq \Urefc_k$; neither constructs a satisfiable representation sequence separating $\Urefc_k \nosim \Wrefc_2$).
- **`tools/novelty_grep.py`:** `"UCWCnoauxstr2b"`, `"UCWCnoauxstr"`, `"UCWCnoaux"`, `"con:UCWC"` -> `0 lines across 0/2691 files`.
- **`tools/isitsolved_watch.py query`:** `"UCWCnoaux"`, `"UCWCnoauxstr2b"` -> `counts={}`; `"tree-hardness width-hardness"` -> `0` proof-complexity hits.
- **Citing & follow-up literature (2013–Dec 2026):** Checked `arXiv:1406.7398v2`, `arXiv:2001.00819v2` (Kučera–Savický 2020, *JAIR* 69 — separates `PC` vs `URC`, not $\Urefc_k \nosim \Wrefc_2$), `10.1007/978-3-319-09284-3_13` (Beyersdorff–Kullmann *SAT 2014* — 6 citers via OpenCitations/Crossref), `10.1007/s10817-013-9275-8` (13 citers), Hoda Abbasizanjani (`10.23889/suthesis.57815`, 2021 thesis on MU graph combinatorics), and web searches for `"Conjecture 9.2" "1310.5746"`, `"UCWCnoaux"`, `"Gwynne" "Kullmann" "U_k" "W_2"`. No prior resolution of `con:UCWCnoaux` / `con:UCWCnoauxstr2b` found.
