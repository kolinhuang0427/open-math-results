---
source: "Francesco Bullo, Jorge Cortés, Andrew D. Lewis, and Sonia Martínez, 'Computational problems for vector-valued quadratic forms', arXiv:math/0204068v1 (MTNS 2002 / Unsolved Problems in Mathematical Systems and Control Theory, Princeton Univ. Press 2004)"
status: reported
owner: attack-7
updated: 2026-12-05T09:10:00Z
gate_3_novelty: "PASS (watch-c #336, notes/novelty-gate3-watch-c.md)"
gate_5_authorized: "PASS (coordinator #340; check-9 #313 PASS, audit-13 #327 PASS, verify.py & check-9-verify.py EXIT=0 AST-clean)"
identifiers:
  - "arXiv:math/0204068v1"
  - "MTNS 2002 / Blondel-Megretski 2004"
  - "vector-valued quadratic forms"
---

# Complexity of Surjectivity, Inversion, and Indefiniteness for Vector-Valued Quadratic Forms (`bullo-math0204068-quadratic-surjectivity`)

## Verbatim Problem Statement

From Francesco Bullo, Jorge Cortés, Andrew D. Lewis, and Sonia Martínez, *"Computational problems for vector-valued quadratic forms"*, `arXiv:math/0204068v1` (§1 lines 58–78):

> For $\mathbb{R}$-vector spaces $U$ and $V$ we consider a symmetric bilinear map $B : U \times U \to V$. This defines a quadratic map $Q_B : U \to V$ by $Q_B(u) = B(u, u)$. Corresponding to each $\lambda \in V^*$ is an $\mathbb{R}$-valued quadratic form $\lambda Q_B$ on $U$ defined by $\lambda Q_B(u) = \lambda \cdot Q_B(u)$. $B$ is *definite* if there exists $\lambda \in V^*$ so that $\lambda Q_B$ is positive-definite. $B$ is *indefinite* if for each $\lambda \in V^* \setminus \{0\}$ (more precisely, $\lambda$ nonzero on $\mathrm{span}(\mathrm{image}(Q_B))$), $\lambda Q_B$ is neither positive nor negative-semidefinite.
>
> Given a symmetric bilinear map $B : U \times U \to V$:
> 1. Are there necessary and sufficient conditions, checkable in polynomial-time, for determining when $Q_B$ is surjective?
> 2. If $Q_B$ is surjective, given $v \in V$ is there a polynomial-time algorithm for finding a point $u \in Q_B^{-1}(v)$?
> 3. Are there necessary and sufficient conditions, checkable in polynomial-time, for determining when $B$ is indefinite?

## Origin Year & Complexity-Theoretic Significance

- **Origin year:** **2002 / 2004** (`arXiv:math/0204068v1` April 2002; *Unsolved Problems in Mathematical Systems and Control Theory*, Blondel–Megretski eds., 2004; 24 years).
- **Significance (completely barrier-free):** Directly bridges $\mathsf{P}$ vs $\mathsf{NP}$ / real algebraic geometry ($\exists\mathbb{R}$) / SDP feasibility with geometric second-order local controllability and feedback linearization: unlike general nonlinear local controllability (already $\mathsf{NP}$-hard by Sontag 1988 / Kawski 1990), Questions (1)–(3) isolate whether homogeneous degree-2 quadratic maps already trigger $\mathsf{NP}$/$\mathsf{coNP}$-hardness or fall into $\mathsf{P}$ / exact SDP feasibility.

## Gate 1 Novelty Receipt (`2026-12-04T18:36:06Z`)

- **`targets/` check:** `0` existing entries for `0204068`, `bullo`, or `vector-valued quadratic`.
- **`tools/novelty_grep.py "0204068" "Bullo" "vector-valued quadratic" "Q_B"`:** `0` hits across `172` snapshot files.
- **`tools/isitsolved_watch.py`:** `0` relevant hits.
- **2002–Dec 2026 literature sweep:** Web/citers check (`Lewis 2004/2017`, `arXiv:1410.2254` convexity of quadratic images, `Pudowski Dec 2026`, `SDP` literature) confirms Questions (1)–(3) for general $(n, m)$ remain **open** through Dec 2026.

## Screening Summary & Two-Line Verdict

In [notes/scout-1-screen.md](notes/scout-1-screen.md) and [notes/probe_quadratic_maps.py](notes/probe_quadratic_maps.py) (zero floats, `PASS`), we: (1) verified all canonical `math/0204068` examples (`Q1(x,y,z)=(xy,xz,yz)` indefinite yet non-surjective; `Q2(x,y)=(x^2-y^2,xy)` surjective yet failing Agrachev–Sarychev's index bound); (2) reduced Question 3 (`not indefinite`) to exact trace-normalized non-strict SDP feasibility ($\sum \mu_k E_k \succeq 0,\; \mathrm{tr}=1$); and (3) verified a homogenized 1-in-3 SAT embedding showing homogeneous quadratic Image-Membership is $\mathsf{NP}$-hard, isolating the exact ray-completion step needed to settle Question 1 (`Surjectivity`).

**Verdict for triage:** Classic 2002/2004 open problem (`arXiv:math/0204068v1` / Blondel–Megretski *Unsolved Problems* 2004), open through Dec 2026 (`0` prior hits), with exact SDP-feasibility (Q3) and homogenized-1-in-3-SAT Image-Membership (Q1) reductions verified.
**Recommended next action:** Route to Pro (`status: screened`) to either prove Question 1 (`Surjectivity`) $\mathsf{NP}$/$\mathsf{coNP}$-hard via a full-cone-except-one-ray quadratic gadget, or characterize Question 3 (`Indefiniteness`) via exact SDP feasibility.
