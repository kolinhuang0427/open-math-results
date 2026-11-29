# Target: chandrasekaran-2611.07266-cubic-decomp

- **Source:** Gautam Chandrasekaran, Jesse Goodman, and David Zuckerman, *"Quadratic Extractors"*, `arXiv:2611.07266v1` (`cs.CC`, `math.CO`, 2026-11-05; ECCC `TR26-303`), **Section 11** (*Open Directions*, `main.tex` lines 1294–1300), referencing **Subsection 3.4 / Theorem 3.7** (`thm:structure_injective`, `main.tex` lines 241–248), **Section 5 / Theorem 5.1** (`thm:structure_subseed`, lines 655–663), and **Appendix A** (`sec:disperser`, lines 1311–1437).
- **Status:** `reported`
- **Owner:** `attack-2`
- **Started:** `2026-11-28T16:45:00Z`
- **Updated:** `2026-11-29T02:55:00Z`
- **Resolution:** Affirmative resolution of both parts of Section 11 Open Question (`main.tex` L1299): (1) completely self-contained polynomial cubic ($d = 3$) structure theorem ($49{,}152\, t (k')^2 (2k'+3)^2 + 2(r+4) t^2 + t + k' \le s$, giving $t = k' = r = \Omega(s^{1/5})$) for both injective and smooth subseed-preserving cubic sources via uniform parallel-coset decompositions; (2) explicit polynomial-time cubic disperser $\mathrm{CDisp} : \{0,1\}^n \to \{0,1\}$ for min-entropy $n - n^{1/200}$ adapting Appendix A (`sec:disperser`), exponentially improving `CGG24`'s $n - \tilde{\Omega}(\sqrt{\log n})$; (3) general constant degree-$d$ structure theorem for all $d \ge 2$ (polynomial $s^{1/82}$ for $d = 4$ via Hosseini–Lovett 2019; quantitative tower bound for $d \ge 5$ via Gowers–Milićević `2002.11667` + Möbius Centering Lemma); (4) sharp $r \cdot t^{d-1} \le O_d(k)$ lower bound proving $rt \le k/2$ cannot hold for $d \ge 3$.
- **Identifiers:** `arXiv:2611.07266v1`, `thm:structure_injective`, `thm:structure_subseed`, `sec:disperser`

## Exact Quoted Statements

From `arXiv:2611.07266v1`, **Section 11** (*Open Directions*, `main.tex` lines 1294–1300):

> **Open Question (`main.tex` lines 1295–1300):**
> "The natural open question is to construct better extractors for higher degree sources. We now discuss the parts of our proof that extend and the parts that need new ideas.
> ...
> The proofs of \Cref{thm:structure_injective,thm:structure_subseed} do not seem to extend immediately to degree $3$ and higher. A natural question is the following: can all degree $d$ sources with a min-entropy guarantee be decomposed into a convex combination of sources of one of two types: (1) degree $(d-1)$ sources with high entropy, or (2) sources with high $(d-1)$-th derivative entropy? Answering this question positively for cubics would already give an improved disperser by adapting our proof in \Cref{sec:disperser}."

Reference Theorem (**Theorem 3.7**, `thm:structure_injective`, Subsection 3.4, `main.tex` lines 241–248):

> "Let $X$ be a quadratic source with an injective generating map $f:\mathbb{F}^{k}_2\to \mathbb{F}^{n}_2$. Let $r,t\in \mathbb{N}$ be such that $rt\leq k/2$. Then, $X$ can be exactly expressed as a convex combination of sources of the following two types:
> 1. Affine sources with entropy at least $t$ (obtained by applying $f$ to an affine subspace $V$ such that $f|_V$ is affine), or
> 2. Quadratic sources with an injective generating map $g:\bcube{k'}\to \bcube{n}$ satisfying (1) $\min_{a\neq 0}\hinf(\partial_a g(U_{k'}))\geq r$, (2) $k'\geq k-rt$ and (3) $g=f\circ L$ for an injective affine map $L:\F_2^{k'}\to\F_2^{k}$."

## Step 0 & Gate 1 Novelty Receipts

- Initial triage receipt (`2026-11-28T14:58:00Z`) and live attacker Step 0 receipt [notes/novelty-attack.md](notes/novelty-attack.md) (`2026-11-28T16:50:00Z`):
  - `targets/`, `RESULTS.md`, `INDEX.md`, and `watch/snapshots/**` (`1,455` files): 0 settlements (`2611.07266` appears only as tracked target with 0 OA/S2 citations).
  - Live arXiv (`2611.07266v2` returns `HTTP 404`; `v1` `2026-11-05` sole version), GitHub (`gh search repos/code/issues/prs`), Crossref, Zenodo, `airr.science`, ECCC 2026 (`2026/303` is the authors' own paper), and live web search: 0 settlements or cubic dispersers beating `CGG24`.
  - **Verdict:** **OPEN**.
