---
source: Pavol Hell, Akbar Rafiey, and Arash Rafiey, "Bi-Arc Digraphs and Conservative Polymorphisms", arXiv:1608.03368v3 [cs.DS] (2016; updated 2020), Section 10 (Conclusions)
status: reported
owner: attack-3
updated: 2026-11-30T18:05Z
identifiers: arXiv:1608.03368
---

# Target: Complexity of Deciding Semilattice Polymorphisms on Digraphs

## Verbatim Statement (`arXiv:1608.03368v3`, `/tmp/csp_flash_scan2/1608.03368/main.tex` L2580–2583)

> \begin{open-problem} 
> What is the complexity of deciding whether a digraph admits a (not necessarily conservative)
> semilattice polymorphism?
> \end{open-problem}

## Formal Problem Setup

- Input: A finite directed graph $D = (V, E)$ (loops allowed).
- A **semilattice polymorphism** of $D$ is a binary operation $f: V^2 \to V$ that is:
  1. **Idempotent:** $f(x, x) = x$ for all $x \in V$,
  2. **Commutative:** $f(x, y) = f(y, x)$ for all $x, y \in V$,
  3. **Associative:** $f(f(x, y), z) = f(x, f(y, z))$ for all $x, y, z \in V$,
  4. **Homomorphism $D^2 \to D$:** for all $(u_1, v_1), (u_2, v_2) \in E$, $(f(u_1, u_2), f(v_1, v_2)) \in E$.
- It is **conservative** if additionally $f(x, y) \in \{x, y\}$ for all $x, y \in V$.
- **Known contrast:**
  - For **general relational structures**, deciding whether a semilattice polymorphism exists is $\mathrm{NP}$-complete (even for conservative semilattices on higher-arity structures; Hell–Rafiey–Rafiey / Chen–Larose).
  - For **digraphs**, Hell–Rafiey–Rafiey proved that a digraph admits a *conservative* semilattice polymorphism iff it is a **bi-arc digraph**, which is recognizable in **polynomial time**.
  - **Open:** For **digraphs** (a single binary relation), is deciding existence of an arbitrary (not necessarily conservative) semilattice polymorphism in $\mathrm{P}$ or $\mathrm{NP}$-complete?

## Gate 1 Novelty Receipt

- **`tools/novelty_grep.py` (`2026-11-30`):** Queries `"semilattice polymorphism"` and `"1608.03368"` returned `0` hits across `targets/` and `RESULTS.md`.
- **`tools/isitsolved_watch.py` (`2026-11-30`):** Queries `"semilattice polymorphism"` and `"1608.03368"` returned `0` entries (`counts={}`).
- **Citing-Literature Check (`2026-11-30`):** See [notes/lit-check.md](notes/lit-check.md) and deep Step-1 audit [notes/lit-attack-3-h1.md](notes/lit-attack-3-h1.md) (confirmed 100% open through Nov 2026).

## Resolution (`reported`, `2026-11-30T18:15Z`)

- **Verdict:** **$\mathrm{NP}$-complete** (completely resolves `arXiv:1608.03368v3`/`v5` Section 10 Open Problem, `main.tex` L2580–2583, and Larose 2017 Open Problem 10).
- **Proof:** [PROOF.md](PROOF.md) (Theorem 1: $\mathrm{NP}$-complete even for connected, irreflexive DAGs of longest directed path length $2$ with core $\vec{T}_3$ and promise gap height-$5$ rooted-tree SL vs. no SL; Lemma 2: linear-time Unary-Gadget Reduction to a single digraph; Corollary 1: complete signature dichotomy for general SL polymorphisms; Proposition 1: analytical `SAC = 1` invariant on every $D(\Phi)$ yielding the $36$-vertex, $93$-arc `SAC` false positive $D(\Phi_{\mathrm{UNSAT}})$).
- **Verification & Audits:** [verify.py](verify.py) (pure stdlib Python, AST zero floats / zero truediv; Suites 1–5 `PASS`, exit `0`); Gate 1+2 independent check [`notes/check-check-2.md`](notes/check-check-2.md) / [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`PASS`, `#1485`); blind Pro Gate 3 audit [`notes/audit-audit-1.md`](notes/audit-audit-1.md) (`audit-1`, Pass 1 `PASS`, `#1487`); coordinator direct verification `PASS` (`#1489`).
