---
source: "Uffe Flarup, Pascal Koiran, and Laurent Lyaudet, 'On the expressive power of planar perfect matching and permanents of bounded treewidth matrices', arXiv:0705.3751v1 (ISAAC 2007), Section 1 lines 184-189, Section 2.3 lines 326-365, and commented \\section{Conclusions} (after §4) lines 1010-1016"
status: reported
owner: attack-3
updated: 2026-12-04T20:00:30Z
gate_3_novelty: "PASS (2026-12-04T19:59Z, watch-a #218)"
gate_5_authorized: "PASS (2026-12-04T19:57Z, coordinator; check-4 #175 PASS, blind audit-6 Pass 2 #208 PASS, zero-float verify.py & check-4-verify.py EXIT=0)"
identifiers:
  - "arXiv:0705.3751v1"
  - "ISAAC 2007"
  - "bounded-rank permanent"
  - "VP subclasses"
---

# Expressive Power and Universality of Bounded-Rank Permanents (`flarup-0705.3751-bounded-rank-permanent`)

## Verbatim Problem Statement

From Uffe Flarup, Pascal Koiran, and Laurent Lyaudet, *"On the expressive power of planar perfect matching and permanents of bounded treewidth matrices"*, `arXiv:0705.3751v1` (`formulas.tex`, *ISAAC 2007*):

**Representation Model (`§2.3` lines 326–331 & `Theorem treewidthchar` lines 351–365):**
A polynomial $f \in K[x_1, \dots, x_n]$ is represented as $\mathrm{per}(M)$ where $M \in (K \cup \{x_1, \dots, x_n\})^{m \times m}$ has entries that are constants from $K$ or variables of $f$ (Valiant's projection of the permanent).

**Open Problem (`§1` lines 184–189 & commented `\section{Conclusions}` immediately following §4, lines 1010–1016):**
> "Also, Barvinok~\cite{Ba} has shown that if the underlying matrix has bounded rank, both the permanent and the hamiltonian polynomials can be evaluated in a polynomial number of arithmetic operations. A proper study of the expressive power of permanents and hamiltonians of bounded rank along the same line as in this paper remains to be done."
>
> *(Commented `\section{Conclusions}` lines 1010–1016):* "A natural extension of the above results would be to obtain similar results for matrices of bounded rank, for which the permanent and the hamiltonian polynomials efficiently can be evaluated, see \cite{Ba}. It would be interesting to study which class of arithmetic circuits this is equivalent to, **but it is not even clear whether this method of evaluating polynomials is universal**."

Precisely: for a fixed constant rank bound $r \in \mathbb{N}$ (independent of $n$ and degree), (1) is the representation $f = \mathrm{per}(M)$ with entries in $K \cup \{x_1,\dots,x_n\}$ (or affine linear forms) and $\mathrm{rank}_{K(\mathbf{x})}(M) \le r$ **universal** (can every $f \in K[\mathbf{x}]$ be written this way?), and (2) which subclass of arithmetic circuits ($\mathrm{VP}$, $\mathrm{VNC}^1$, $\Sigma\Pi\Sigma$, etc.) is captured by polynomial-size bounded-rank permanents (and hamiltonians)?

## Origin Year & VP vs VNP Connection

- **Origin year:** **2007** (`arXiv:0705.3751v1`, *ISAAC 2007*; 19 years).
- **Connection to algebraic complexity (`VP` vs `VNP`):** Flarup–Koiran–Lyaudet (2007) characterized bounded-treewidth permanents/hamiltonians as **polynomial-size arithmetic formulas ($\mathrm{VNC}^1$)** and planar perfect matchings as **weakly skew circuits ($\mathrm{VBP}$)**, leaving Barvinok's (1996) third tractable permanent subclass — **bounded rank** — uncharacterized inside $\mathrm{VP}$ and without even a universality proof.

## Gate 1 Novelty Receipt (`2026-12-04T18:15:57Z`)

- **`targets/` check:** `0` existing entries for `0705.3751`, `flarup`, or `bounded-rank-permanent`.
- **`tools/novelty_grep.py "0705.3751" "Flarup" "bounded rank" "bounded-rank"`:** `0` hits on bounded-rank permanent expressive power (`14` unrelated hits in `watch/`).
- **`tools/isitsolved_watch.py query "0705.3751" "Flarup" "bounded rank"`:** `0` relevant hits.
- **GitHub & 2007–Dec 2026 literature sweep:** `gh search code "0705.3751"` and web/DBLP sweeps of Koiran (2007–2026), Flarup–Lyaudet, and algebraic complexity (`VP`, `VBP`, $\Sigma\Pi\Sigma$) confirm zero characterization or universality resolution for bounded-rank permanents through Dec 2026.

## Screening Summary & Two-Line Verdict

In [notes/scout-1-screen.md](notes/scout-1-screen.md) and [notes/probe_rank_perm.py](notes/probe_rank_perm.py) (zero floats, `PASS`), we: (1) proved via Fortin–Reutenauer (`nc-rank <= 2r`) + Barvinok's formula + multivariate Lagrange interpolation that **every** $m \times m$ affine-linear rank-$\le r$ matrix permanent compiles to a **depth-3 ($\Sigma\Pi\Sigma$) arithmetic circuit of size $O(m^{4r})$** (verified symbolically for $r=2, m=3$); (2) proved rank-1 projections yield only single monomials while rank-2 projections already capture $\sum x_i$ and symmetric convolutions; and (3) isolated unconditional non-universality at fixed $r$ (e.g., $\sum_{i=1}^n x_i y_i$ vs rank-$r$ Valiant projections) as a directly attackable target.

**Verdict for triage:** Classic 2007 algebraic complexity open problem (`arXiv:0705.3751v1` *ISAAC 2007* §1/§8), open through Dec 2026 (`0` prior hits), with a new $O(m^{4r})$ depth-3 ($\Sigma\Pi\Sigma$) upper-bound compilation.
**Recommended next action:** Route to Pro (`status: screened`) to test unconditional non-universality of fixed-$r$ Valiant-projection permanents (`per(M)` vs $\sum_{i=1}^n x_i y_i$ or general $\Sigma\Pi\Sigma$) and characterize bounded-rank permanent expressive power.
