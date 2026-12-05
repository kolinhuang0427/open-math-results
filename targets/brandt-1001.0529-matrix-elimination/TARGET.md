---
source: "Felix Brandt, Felix Fischer, and Markus Holzer, 'On Iterated Dominance, Matrix Elimination, and Matched Paths', arXiv:1001.0529v2 (STACS 2010 / ECCC TR08-077), Section 4-5"
status: reported
owner: coordinator (transferred from retired scout-1 / attack-1)
updated: 2026-12-05T08:35:30Z
gate_3_novelty: "PASS (2026-12-05T08:35Z, watch-c #286)"
gate_5_authorized: "PASS (2026-12-05T08:33Z, coordinator; check-5 PASS, blind audit-8 Pass 2 #282 PASS, zero-float verify.py & check-5-verify.py EXIT=0)"
identifiers:
  - "arXiv:1001.0529v2"
  - "DOI:10.4230/LIPIcs.STACS.2010.2448"
  - "ECCC TR08-077"
  - "Matrix Elimination (ME)"
---

# Complexity of Matrix Elimination (`brandt-1001.0529-matrix-elimination`)

## Verbatim Problem Statement

From Felix Brandt, Felix Fischer, and Markus Holzer, *"On Iterated Dominance, Matrix Elimination, and Matched Paths"*, `arXiv:1001.0529v2` (`brandt.tex`, *STACS 2010*):

**Definition 4 (`def:matrix`, lines 236–246):**
> Let $X \in \mathbb{N}^{m \times n}$ be a matrix. Call a column $k \in [n]$ of $X$ *increasing* in an interval $[i, j] \subseteq [m]$ if the sequence $x_{ik}, x_{i+1,k}, \dots, x_{jk}$ is monotonically increasing and $x_{ik} < x_{jk}$, *decreasing* in $[i, j] \subseteq [m]$ if $x_{ik}, x_{i+1,k}, \dots, x_{jk}$ is monotonically decreasing and $x_{ik} > x_{jk}$, and *active* if it is either increasing or decreasing.
> Then, an *elimination sequence* of length $k$ for $X$ is a pair $(c, r)$ such that $c \in [n]^k$, $r \in \{0, 1\}^k$, and for all $i, j$ with $1 \le i < j \le k$, $c_i \neq c_j$ and either:
> - $r_i = 0$ and column $c_i$ is increasing in $[\#(0, r_{\dots i-1}) + 1,\; m - \#(1, r_{\dots i-1})]$, or
> - $r_i = 1$ and column $c_i$ is decreasing in $[\#(0, r_{\dots i-1}) + 1,\; m - \#(1, r_{\dots i-1})]$.

**Computational Problems & Open Question (§4 p. 297, §5 p. 377):**
- **Matrix Elimination (`ME`):** Given $X \in \mathbb{N}^{m \times n}$, decide whether there exists an elimination sequence of length $\min(m - 1, n)$ (deleting the whole matrix).
- **Eliminability of a Column (`CE`):** Given $X$ and $k \in [n]$, decide whether there exists an elimination sequence eliminating column $k$ (`ME` and `CE` are equivalent under disjunctive truth-table reductions, Lemma `lem:me_red`; for $m = n + 1$, `ME` is equivalent to iterated weak dominance solvability in 2-action anonymous games, Lemma `lem:iwd_red`).
- **Open Problem (`brandt.tex` line 377):** Is `ME` solvable in polynomial time or $\mathsf{NP}$-complete?
  > "Directed convexity of the labeling function means that we cannot show NP-hardness of `ME` by a construction similar to the one used in the proof of Theorem `thm:mp_hard`. On the other hand, it is not quite clear how the additional structure provided by directed convexity can be exploited to obtain a polynomial-time algorithm for `ME`. The case $m \le n$ will probably add additional complications. We therefore leave the complexity of `ME` as an open problem, albeit quite an elegant one."

## Origin Year & Complexity-Theoretic Significance

- **Origin year:** **2008 / 2010** (`ECCC TR08-077` May 2008, `arXiv:1001.0529v2` / *STACS 2010*; 16–18 years).
- **Significance (completely barrier-free):** Resolves the sole remaining open case in the dichotomy for iterated weak dominance in anonymous games (3+ actions is $\mathsf{NP}$-complete; symmetric constant-action games are in $\mathsf{P}$), and captures the exact boundary between general $\mathsf{NP}$-complete `Matched Path` on layered grids and $\mathbf{NL}$-tractable backward/forward-closed `Matched Path` (`Theorem thm:active_easy`). Because `ME` is already in $\mathsf{NP}$, settling `ME in P` vs `ME is NP-complete` requires no complexity-theoretic assumptions.

## Gate 1 Novelty Receipt (`2026-12-04T18:03:54Z`)

- **`targets/` check:** `0` existing entries for `1001.0529`, `brandt`, or `matrix-elimination`.
- **`tools/novelty_grep.py "1001.0529" "Matrix Elimination" "Matched Path" "iterated weak dominance"`:** `0` hits across `166` snapshot files.
- **`tools/isitsolved_watch.py query "1001.0529" "Matrix Elimination"`:** `0` relevant hits (`matrix elimination` only hits unrelated `3cfb8dbec6d2` etc.).
- **GitHub & 2010–Dec 2026 literature sweep:** `gh search code "1001.0529"`, arXiv queries (`"matrix elimination" AND "matched path"`), and web search (`2010–2026`) confirm zero resolution of `ME`'s $\mathsf{P}$ vs $\mathsf{NP}$-completeness status.

## Screening Summary & Two-Line Verdict

In [notes/scout-1-screen.md](notes/scout-1-screen.md) and [notes/probe_me.py](notes/probe_me.py) (zero floats, `PASS`), we: (1) verified `1001.0529` Fig. 1 and the exact difference-interval inequalities $p^+(c, L) \le R < p^-(c, L)$ (`TOP`) and $q^+(c, R) < L \le q^-(c, R)$ (`BOT`), proving that inactive columns cannot have been used earlier and every column is active on at most one contiguous segment per path; (2) observed `170/743` (`22.9%`) greedy failures on solvable $8 \times 7$ random-walk matrices; and (3) built an explicit $5 \times 4$ **Corner Switch Gadget** routing a single shared helper column `h` to save either `c_minus` or `c_plus`, while isolating the directed-convexity sequential-stealing obstruction that any $\mathsf{NP}$-hardness reduction must overcome.

**Verdict for triage:** Barrier-free, purely combinatorial 2008/2010 $\mathsf{P}$ vs $\mathsf{NP}$-complete open problem (`arXiv:1001.0529v2` *STACS 2010*), open through Dec 2026 and ready for direct Pro attack.
**Recommended next action:** High-priority Pro target (`status: screened`) — either defeat sequential-stealing using incomparable paths / mixed `TOP`+`BOT` gadgets on top of the Corner Switch Gadget to prove `ME` $\mathsf{NP}$-complete, or exploit single-interval-per-path directed convexity to design a $\mathsf{P}$-time algorithm.
