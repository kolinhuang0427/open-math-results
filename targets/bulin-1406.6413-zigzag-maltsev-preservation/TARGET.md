---
source: Jakub Bulín, Dejan Delič, Marcel Jackson, and Todd Niven, "A finer reduction of constraint problems to digraphs", Logical Methods in Computer Science 11(4:18), 33 pp. (2015)
status: reported
owner: attack-5
started: 2026-11-30T17:56:15Z
updated: 2026-11-30T18:32:30Z
identifiers: arXiv:1406.6413, doi:10.2168/LMCS-11(4:18)2015
---

# Target: Characterizing Linear Idempotent Maltsev Conditions Preserved by Logspace Digraph Reductions

## Verbatim Statement (`arXiv:1406.6413`, `/tmp/csp_scan/1406.6413/digraph_reduction_final.tex` L2032–2034, L2097–2104)

> Theorem~\ref{thm:preserved_conditions} and Corollary~\ref{cor:preserved_conditions} demonstrate that our reduction preserves almost all Maltsev conditions corresponding (or conjectured to be equivalent) to important algorithmic properties of decision CSPs. ... Still, we were not able to extend our result to include all linear idempotent Maltsev conditions (in particular, nonbalanced identities in more than two variables). \emph{Is it possible to characterize linear idempotent Maltsev conditions preserved by our construction? In particular, does it preserve precisely those which hold in the zigzag?}

Companion open questions (`L2097–2104`):
> Feder and Vardi~\cite{fedvar} and Atserias~\cite{ats} provide polynomial time reductions of CSPs to digraph CSPs. We vigorously conjecture that their reductions preserve the properties of possessing a WNU polymorphism (and of being cores; but this is routinely verified). \emph{Do these or other constructions preserve the precise arity of WNU polymorphisms}? \emph{What other polymorphism properties are preserved}? \emph{Do they preserve the bounded width property}?

## Formal Problem Setup (`digraph_reduction_final.tex` L735–775, L1031–1035, L1115–1163)

- Given a finite relational structure $\mathbb{A} = (A; R_1, \dots, R_n)$ (reduced to single $k$-ary $R = R_1 \times \dots \times R_n$), Bulín–Delič–Jackson–Niven construct in logspace the balanced digraph $\mathcal{D}(\mathbb{A})$ by replacing every $(a, \mathbf{r}) \in A \times R$ with the oriented path $\mathbb{Q}_{\{i \mid a = r_i\}}$ built from single edges and **zigzags** $\mathbb{Z} = (00 \to 01 \leftarrow 10 \to 11)$.
- Theorem `thm:preserved_conditions` (`L1031–1035`) proves that if $\Sigma$ is a linear idempotent set of identities satisfied by $\mathrm{Pol}(\mathbb{Z})$ **and** every identity in $\Sigma$ is either **balanced** or has **at most two variables**, then $\mathbb{A} \models \Sigma \iff \mathcal{D}(\mathbb{A}) \models \Sigma$.
- **Open:** Does $\mathcal{D}(\mathbb{A})$ preserve **every** linear idempotent Maltsev condition holding in $\mathbb{Z}$ (including **nonbalanced** identities in $\ge 3$ variables, such as the $4$-ary Siggers identity $s(a,r,e,a) \approx s(r,a,r,e)$ or Jónsson/Day/Gumm chains), or what is the exact characterization of linear idempotent Maltsev conditions preserved by $\mathcal{D}(\cdot)$?

## Gate 1 Novelty Receipt

- **`tools/novelty_grep.py` (`2026-11-30`):** Query `"1406.6413"` returned `0` hits across `targets/` and `RESULTS.md`.
- **`tools/isitsolved_watch.py` (`2026-11-30`):** Query `"1406.6413"` returned `counts={}` (`0` hits).
- **Citing-Literature Check (`2026-11-30`):** See [notes/lit-check.md](notes/lit-check.md) (`9` OpenCitations citers up to 2025 *LICS* confirm the zigzag characterization & Feder–Vardi WNU arity questions remain open).

## Resolution (`reported`, `2026-11-30`)

- **Proof (`PROOF.md`):** Complete negative settlement of `arXiv:1406.6413` §1/§6 (`L2032–2034`) (`Theorems 1–3`, `Corollaries 2.1, 3.1`, `Lemmas 1–2`): refutes the zigzag hypothesis via 3-variable $\Sigma_{\mathrm{BOOM}}$ on $\mathcal{D}(\mathbb{E}_1)$ and $\mathcal{D}(\mathbb{Z})$ (`Theorem 1`), proves non-upward-closure and impossibility of any template/test-class characterization via $\Sigma_{\mathrm{SEP}}$ (`Theorem 2`, `Corollary 2.1`), and proves general $\Theta^{\Psi}$ join-obstruction above every $\mathrm{WNU}(m)/\mathrm{TSI}(m)$ (`Theorem 3`, `Corollary 3.1`).
- **Verification & Audits:** [verify.py](verify.py) (Suites 1–4 `PASS`, AST zero floats/truediv) and independent [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`PASS`, `notes/check-check-2.md`, `#1507`); Gate 2 novelty CLEAR (`watch-6`, `notes/novelty-gate2-watch-6.md`, `#1504`); blind Pro Gate 3 audit PASS (`audit-2`, Pass 1, `notes/audit-audit-2.md`, `#1516`); coordinator direct verification PASS (`#1520`).
