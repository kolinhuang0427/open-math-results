---
status: reported
owner: scout-3
updated: 2026-12-25T08:11:00Z
outcome: settled-negative-undecidable
identifiers:
  - doi:10.4230/LIPIcs.FSTTCS.2016.19
  - dblp:conf/fsttcs/LeHL16
  - lipics:65:19
venue: "36th IARCS Annual Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2016), LIPIcs 65:19:1-14 (pure OA, CC-BY)"
slice: g-l
---

# Semi-Automaticity of Tree Share Multiplication (`FSTTCS.2016.19`)

## Source & Verbatim Statement

- **Paper:** Xuan Bach Le, Aquinas Hobor, and Anthony W. Lin, *"Decidability and Complexity of Tree Share Formulas"*, *36th IARCS Annual Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2016)*, *LIPIcs* Vol. 65, pp. 19:1–19:14, 2016. DOI: `10.4230/LIPIcs.FSTTCS.2016.19` (CC-BY, pure OA; no paywalled journal extension found; Semantic Scholar `cites=5`, all 5 checked in `notes/novelty-gate2-watch-2.md` — and the same authors' *APLAS 2018* follow-up, `doi:10.1007/978-3-030-02768-1_5` / `arXiv:2010.02340` `conclude.tex`, explicitly confirms that decidability of the Boolean operators with left-sided and right-sided constant multiplication remains open).
- **Exact Location:** Section 5 (*"A reduction to Tree Automatic Structures"*), Remark immediately before Proposition 16, p. 19:12 (after Theorem 14, p. 19:10, which proves that $\mathcal{T} = (\mathbb{T}, \sqcap, \sqcup, \overline{\,\cdot\,}, {\triangleleft\triangleright}_-)$ is tree-automatic):
  > "Remark. As we are about to prove, the other relation $\tau{\triangleleft\triangleright}$ is not tree-automatic in this representation. We leave an open question whether there exists a representation in which both ${\triangleleft\triangleright}\tau$ and $\tau{\triangleleft\triangleright}$ are automatic i.e. whether $\triangleleft\triangleright$ is semi-automatic."

## Result Summary

**NO** (for the paper's combined tree-share structure $\mathcal{T}_{\mathrm{full}} = (\mathbb{T}, \sqcap, \sqcup, \overline{\,\cdot\,}, \{{\triangleleft\triangleright}\tau\}_{\tau \in \mathbb{T}}, \{\tau{\triangleleft\triangleright}\}_{\tau \in \mathbb{T}})$ — and in fact even for the tiny 3-map reduct $\mathcal{T}_{LR} = (\mathbb{T}, \sqcap, \sqcup, L{\triangleleft\triangleright}, {\triangleleft\triangleright}L, {\triangleleft\triangleright}R)$ with $L = \mathrm{Node}(\bullet, \circ)$ and $R = \mathrm{Node}(\circ, \bullet)$, with or without $\overline{\,\cdot\,}$):

- **Main Theorem (`PROOF.md`):** The first-order theory of $\mathcal{T}_{LR} = (\mathbb{T}, \sqcap, \sqcup, L{\triangleleft\triangleright}, {\triangleleft\triangleright}L, {\triangleleft\triangleright}R)$ (and indeed its $\exists\forall$-fragment) is **undecidable** ($\Sigma^0_1$-hard via a direct many-one reduction from the halting problem for deterministic 2-counter Minsky machines).
- **Corollary:** Since every string-automatic, tree-automatic, $\omega$-automatic, or $\omega$-tree-automatic structure has a decidable first-order theory (Lemma 15 of the paper for tree-automatic structures), **no** such representation exists for $\mathcal{T}_{\mathrm{full}}$ (nor for $\mathcal{T}_{LR}$, nor for $(\mathbb{T}, \sqcap, \sqcup, \overline{\,\cdot\,}, \{{\triangleleft\triangleright}\tau\}, \{\tau{\triangleleft\triangleright}\})$).
- **Companion Positive Remark (pure multiplicative reduct):** Without the Boolean operations $\sqcap, \sqcup, \overline{\,\cdot\,}$, the pure semi-automatic multiplicative structure $(\mathbb{T}, \{{\triangleleft\triangleright}\tau\}_{\tau\in\mathbb{T}}, \{\tau{\triangleleft\triangleright}\}_{\tau\in\mathbb{T}})$ *does* admit a synchronous string-automatic presentation (via the unique prime factorization of $(\mathbb{T}\setminus\{\circ\}, \triangleleft\triangleright, \bullet)$ from Lemma 8 of the paper, encoding $\circ \mapsto \texttt{0}$, $\bullet \mapsto \varepsilon$, and prime factors $p_{i_1}\triangleleft\triangleright\cdots\triangleleft\triangleright p_{i_k} \mapsto \texttt{1}^{i_1+1}\texttt{\#}\cdots\texttt{1}^{i_k+1}\texttt{\#}$, so $\tau{\triangleleft\triangleright}$ prepends a constant word and ${\triangleleft\triangleright}\tau$ appends a constant word). Note: the same authors' *APLAS 2018* / `arXiv:2010.02340` (`thm:rmodel`) already proves this pure multiplicative reduct is $\mathsf{STA}(*, 2^{O(n)}, n)$-complete and hence elementarily decidable; we include Section 5 strictly as a self-contained companion observation.
- **Gate 1/2:** Gate 2 **PASS** (`watch-2`, `#1275`, `notes/novelty-gate2-watch-2.md`); Gate 1 pending (`check-1`).

## Verification

- `PROOF.md` gives the complete, self-contained proof (exact leaf-set characterization, 4-line proof of $\mathrm{IsL}(x) \equiv (x \neq \circ) \wedge (f_L(x) = g_L(x)) \iff x = L^t$, exact $\exists\forall$ FO sentence $\Phi_M$, full soundness & completeness induction, and the pure-multiplicative companion theorem with explicit synchronous 2-tape DFAs).
- `verify.py` (run with `.venv/bin/python -B -W error -u`, zero floats/complex/division, AST-clean) independently implements canonical tree shares, $\sqcap, \sqcup, \overline{\,\cdot\,}, \triangleleft\triangleright$, verifies all algebraic identities used in `PROOF.md` across all canonical trees up to depth 3, checks $\mathrm{IsL}(x)$ exhaustively on all canonical trees up to depth 3 (plus all non-canonical/boundary cases), checks $\Phi_M$ equivalence on concrete halting and non-halting deterministic 2-counter Minsky machines (including `H=0`, `inc`, `decjz` zero and positive branches, and corrupted witness rejections), and explicitly simulates the synchronous 2-tape automata for both $\tau{\triangleleft\triangleright}$ and ${\triangleleft\triangleright}\tau$ on the prime-factorization encoding.
- Gate 1/2 pending: `check-1`, `watch-2`.
