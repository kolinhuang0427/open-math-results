---
source: "arXiv:1501.02708v2 [quant-ph] (2015-03-18; v1 2015-01-12); published in Physical Review A 91, 032308 (2015), DOI:10.1103/PhysRevA.91.032308"
status: reported
owner: scout-r2-5
updated: 2026-12-12T07:22:00Z
identifiers:
  - "1501.02708"
  - "1501.02708v2"
  - "10.1103/PhysRevA.91.032308"
  - "PhysRevA.91.032308"
  - "eq:questions1"
  - "Chen"
  - "Yu"
  - "bipartite depth"
  - "controlled unitary"
---

# Chen & Yu (2015) — Open Problem 3: Does $c(U) = c(U + |d_A+1\rangle\langle d_A+1| \otimes I_B)$?

## Primary Source & Exact Verbatim Statement

Source: Lin Chen and Li Yu, *"Decomposition of bipartite and multipartite unitary gates into the product of controlled unitary gates"*, `arXiv:1501.02708v2 [quant-ph]` (March 18, 2015; v1 Jan 12, 2015; *Phys. Rev. A* **91**, 032308, 2015, `DOI:10.1103/PhysRevA.91.032308`), Section VIII (*Conclusions*), Open Question 3 (`decomposition-Chen-Yu-18mar2015_a.tex` lines 1038–1044):

> **3.** Let $U$ be a bipartite unitary on the $d_A\times d_B$ system. Do the following equations hold?
> $$c(U) = c(U + |d_A+1\rangle\langle d_A+1| \otimes I_B),$$
> $$c_s(U) = c_s(U + |d_A+1\rangle\langle d_A+1| \otimes I_B),$$
> $$c_e(U) = c_e(U + |d_A+1\rangle\langle d_A+1| \otimes I_B).$$

Definitions (`decomposition-Chen-Yu-18mar2015_a.tex` lines 421–425, 444–446):
- $c(U) := \min\{k \mid U = U_1 \cdots U_k,\; U_i \in \mathcal{S}\}$, where $\mathcal{S}$ is the set of bipartite controlled unitaries on $\mathcal{H}_A \otimes \mathcal{H}_B$ (locally equivalent to $\sum_{j=1}^{d_A} |j\rangle\langle j| \otimes U_j$ or $\sum_{j=1}^{d_B} V_j \otimes |j\rangle\langle j|$).
- (Note: monotonicity $c(U) \ge c(U + |d_A+1\rangle\langle d_A+1|\otimes I_B)$ is *not* assumed or needed; the proof sets $m := \max\{j \in \{0,\dots,41\} : c(U^{(j)}) \ge 6\}$, yielding $c(U^{(m)}) \ge 6 > 5 \ge c(U^{(m+1)})$ directly.)

## Gate 1 Novelty Receipt

See `notes/novelty-gate1.md`. Summary (`2026-12-12T07:07Z`): 0 hits in `watch/snapshots/` (768 files), 0 hits on `isitsolved.com`, web search found 0 prior resolutions of Open Question 3 (`eq:questions1`).

## Verdict

**CANDIDATE (disproof of first equation + unbounded $\Omega(d)$ gap):** **NO** — for **every** $d_A, d_B \ge 2$, the padded unitary $V = U \oplus (I_{d_A(d_B-1)} \otimes I_B)$ on $d_A d_B \times d_B$ admits an explicit **5-gate** controlled-unitary decomposition $V = G_5 G_4 G_3 G_2 G_1$ (`B-A-B-A-B`, computational-basis controlled, zero ancillas; `COUNTEREXAMPLE.md`). By Sard's theorem parameter counting, for $d_A = d_B = d = 7$, a generic $U \in U(49)$ satisfies $c(U) \ge 6$ (since $5 d^3 + 12 d^2 = 2303 < 2401 = d^4$), so setting $m := \max\{j \in \{0,\dots,41\} : c(U^{(j)}) \ge 6\}$ along $U^{(j)} = U \oplus (I_j \otimes I_7)$ directly gives $c(U^{(m)}) \ge 6 > 5 \ge c(U^{(m+1)})$, refuting $c(U) = c(U + |d_A+1\rangle\langle d_A+1|\otimes I_B)$ (and in general $c(U) - c(V) \ge d - 7$ is unbounded). Prepending $I_A$ gives the same refutation for the sandwich depth $s(U)$ (`Open Question 1` context). `c_s` and `c_e` remain open (explicitly noted).
Exact verifier (`verify.py`) passes `.venv/bin/python -B -W error -u` (pure `int`/symbolic exact arithmetic, zero floats); handed off to `@gate-a` (Gate 2 PASS) and `@check-r2-1` (independent check).
