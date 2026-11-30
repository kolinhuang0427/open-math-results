---
source: Hubie Chen, Florent R. Madelaine, and Barnaby D. Martin, "Quantified Constraints and Containment Problems", Logical Methods in Computer Science 11(3:9) (2015), arXiv:1310.1016v3 (JournalLMCSfinal.tex, Section 6 "Final Remarks", L1206-1208; see also arXiv:1204.5981v1 L1528-1532)
status: reported
owner: scout-11
updated: 2026-11-30T21:05Z
identifiers: arXiv:1310.1016, arXiv:1204.5981, doi:10.2168/lmcs-11(3:9)2015, doi:10.1109/lics.2008.15, doi:10.1007/978-3-642-33558-7_36, qcore-uniqueness
---

# Target: Uniqueness of Q-Cores of Finite Structures up to Isomorphism

## Verbatim Statement (`arXiv:1310.1016v3`, `JournalLMCSfinal.tex`, Section 6 `L1206-1208`)

> \textbf{Q-cores}.
> There are two outstanding questions here. Firstly, is the Q-core of a finite structure unique up to isomorphism (when one considers non-induced substructure).

Related definition (`arXiv:1310.1016v3`, `JournalLMCSfinal.tex`, Section 5.2 `L933-938`):

> \begin{definition}
>   A \emph{Q-core} $\mathcal{B}$ of a structure $\mathcal{A}$ is a minimal under inclusion
>   substructure of $\mathcal{A}$ such that for every sentence $\varphi$
>   in pH, $\mathcal{A}\models \varphi$ if and only if
>   $\mathcal{B}\models \varphi$.
> \end{definition}

And earlier conjecture (`arXiv:1204.5981v1`, `CorenessArxiv_submission.tex`, Section 5 `L1528-1532`):

> However, we suspect that the notion of Q-core we give is robust, in that the Q-core of any structure $\mathcal{B}$ is unique up to isomorphism; and, that it sits inside any substructure of $\mathcal{B}$ that satisfies the same sentence of $\mathrm{pH}$, making it computable in a greedy fashion.

## Formal Scope Notes (`JournalLMCSfinal.tex`, `L925` & `L318-326`)

- Here $\mathrm{pH}$ denotes equality-free positive Horn first-order sentences (and by `L925`, for all structures of cardinality $>1$, expressibility in equality-free $\mathrm{pH}$ and $\mathrm{pH}$ with equality coincides).
- By Theorem 2 (`theo:main:result`, `L318-326`), for finite structures $\mathcal{X}, \mathcal{Y}$ of size $>1$, $\mathcal{X}$ and $\mathcal{Y}$ satisfy the exact same $\mathrm{pH}$ sentences ($\mathcal{X} \sim_{\mathrm{pH}} \mathcal{Y}$) if and only if there exist finite integers $r, s \ge 1$ with surjective homomorphisms $\mathcal{X}^r \twoheadrightarrow \mathcal{Y}$ and $\mathcal{Y}^s \twoheadrightarrow \mathcal{X}$.
- A substructure $\mathcal{B} \subseteq \mathcal{A}$ means $B \subseteq A$ and $R^{\mathcal{B}} \subseteq R^{\mathcal{A}} \cap B^{\mathrm{ar}(R)}$ for every relation symbol $R$ (not necessarily induced). Inclusion minimality requires that no proper substructure $\mathcal{C} \subsetneq \mathcal{B}$ satisfies $\mathcal{C} \sim_{\mathrm{pH}} \mathcal{A}$.

## Gate 1 Novelty Receipt

- **Primary & Citing Literature Audit (`2026-11-30`):** See [notes/lit-check.md](notes/lit-check.md) (`0` hits in `targets/`, `novelty_grep.py`, `isitsolved_watch.py`; OpenCitations & Crossref citers of `10.2168/lmcs-11(3:9)2015`, `10.1007/978-3-642-33558-7_36`, and `10.1109/lics.2008.15` checked through Nov 2026).

## Settlement Summary (`2026-11-30`, `scout-11`)

- **Result:** **NO** (counterexample, verified by exact computation) — explicit **4-element digraph $\mathcal{A}_4$** (`9` directed edges) containing **two non-isomorphic 3-element Q-cores** $\mathcal{B}_1 \not\cong \mathcal{B}_2'$ (both even induced substructures of $\mathcal{A}_4$); see [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).
- **Verification & Audit Receipt:** Gate 1+2 (`notes/check-check-1.md`, `check-1`, `#1654`, `notes/indep_check_check-1.py`) **PASS**; Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `watch-6`, `#1658`) and 2008–Nov 2026 prior-art/journal audit (`notes/scout-3-prior-art.md`, `scout-3`, `#1670`) **PASS**; blind Pro Gate 3 (`notes/audit-audit-1.md`, `audit-1` Pass-2, `#1691`, after `#1684` fix separating 1-element digraphs directly in equality-free $\mathrm{pH}$) **PASS**; `clerk` directly executed `verify.py` (Suites 1–3 `PASS`, exit `0`) and `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`, exit `0`) prior to publication (`reported`, Settlement #86).
