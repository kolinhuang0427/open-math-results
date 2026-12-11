---
source: Harry Buhrman and Wim van Dam, "Quantum Bounded Query Complexity", arXiv:quant-ph/9903035v1 (10 Mar 1999) / CCC 1999, pp. 149–156, doi:10.1109/ccc.1999.766273; main.tex §3 (L467–474, L542–552) and §Conclusions and Open Problems (L802–822)
status: reported
owner: attack-413
updated: 2026-12-11T06:47:00Z
identifiers:
  - arXiv:quant-ph/9903035
  - doi:10.1109/ccc.1999.766273
  - EQP^NP
  - quantum-bounded-query
  - Buhrman-van-Dam
  - cat:quant-ph
scout: scout-33
---

# Target: Buhrman–van Dam (1999) — Exact Quantum Bounded-Query Complexity to an `NP` Oracle (`P^{NP[2]} ⊆? EQP^{NP[1]}` and Tightness of `2^{k+1}-2` Non-Adaptive Queries)

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eprint/quant-ph_9903035/main.tex` (`arXiv:quant-ph/9903035v1`, 10 Mar 1999; *14th IEEE CCC*, 1999, pp. 149–156, `doi:10.1109/ccc.1999.766273`):

1. **Adaptive 2-query vs. 1-quantum-query (`main.tex` lines 467–473):**
   > `\begin{corollary}\label{cor:2in1}`
   > `$\C{P}_{||}^{\C{NP}[2]} \subseteq \C{EQP}^{\C{NP}[1]}$ (see \cite{vanDam98}).`
   > `\end{corollary}`
   > `We do not know whether this is tight. It would be interesting to either improve this result to $\C{P}^{\C{NP}[2]} \subseteq \C{EQP}^{\C{NP}[1]}$ or to show as a consequence of this that the polynomial time hierarchy collapses.`

2. **Tightness of $2^{k+1}-2$ non-adaptive `NP` queries in $k$ exact quantum queries (`main.tex` lines 481–484 & 542–552):**
   > `\begin{theorem}\label{thm:quantum-bin-search}`
   > `$\C{P}_{||}^{\C{NP}[2^{k+1}-2]} \subseteq \C{EQP}^{\C{NP}[k]}$ for any $k\geq 0$.`
   > `\end{theorem}`
   > `We do not know if it is possible to do better than this. In essence the above technique seems to boil down to searching in an ordered list.`

3. **Adaptive vs. non-adaptive exact quantum `NP`-query tradeoffs (`main.tex` lines 802–815):**
   > `Many question however remain. Is it possible to get trade-off results between the adaptive class $\C{EQP}^{\C{NP}[k]}$ and the non-adaptive $\C{EQP}^{\C{NP}[2^k-1]}_{||}$ for quantum machines? Are the results we present here optimal?`

*(Note: we deliberately exclude L819's separate question "Is it true that for any set $A$ we have $\mathrm{P}^A \subseteq \mathrm{EQP}^{A[1]}$?" because for arbitrary unstructured $A$, $\mathrm{AND}_2(A(x0), A(x1))$ has exact quantum query complexity $2$, yielding a trivial oracle separation — the substantive structural-complexity questions are (1)–(3) for an **`NP` oracle**! Also check `P^{NP} ⊆ EQP^{NP[1]}` on L817–818: does assuming `P^{NP} ⊆ EQP^{NP[1]}` collapse `PH`?)*

**Primary Definitions:**
- $\mathrm{P}^{\mathrm{NP}[k]}$ (resp. $\mathrm{P}_{||}^{\mathrm{NP}[k]}$): deterministic poly-time Turing machines making at most $k$ adaptive (resp. non-adaptive/parallel) queries to an $\mathrm{NP}$ oracle (`SAT`).
- $\mathrm{EQP}^{\mathrm{NP}[k]}$ (resp. $\mathrm{EQP}_{||}^{\mathrm{NP}[k]}$): exact (zero-error) quantum poly-time Turing machines making at most $k$ adaptive (resp. non-adaptive) superposition queries to `SAT` (phase oracle $O_{\mathrm{SAT}}|y, b\rangle = |y, b \oplus \mathrm{SAT}(y)\rangle$).
- **Key known facts (Buhrman–van Dam 1999):**
  - $\mathrm{P}_{||}^{\mathrm{NP}[2k]} \subseteq \mathrm{EQP}_{||}^{\mathrm{NP}[k]}$ (via Deutsch's trick + Cook–Levin parity trick reducing any Boolean combination of $2k$ `SAT` queries to the parity of $2k$ `SAT` formulas).
  - $\mathrm{P}_{||}^{\mathrm{NP}[2^{k+1}-2]} \subseteq \mathrm{EQP}^{\mathrm{NP}[k]}$ (reducing parity of $2^{k+1}-2$ `SAT` formulas to threshold formulas $\chi_1, \dots, \chi_{2^{k+1}-2}$ and binary-searching with 1-query parity tests!).
  - Notice that at $k = 1$: $\mathrm{P}_{||}^{\mathrm{NP}[2]} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$, while $\mathrm{P}^{\mathrm{NP}[2]}$ asks **2 adaptive** `SAT` queries (equivalently $\mathrm{P}_{||}^{\mathrm{NP}[3]}$ classically!).
  - **Check Farhi–Goldstone–Gutmann–Sipser (1999):** `main.tex` L549–552 notes that FGSS99's exact quantum algorithm for insertion into an ordered list suggests a possible factor-of-2 reduction (i.e. $2^{2k}$ vs $2^{k+1}-2$?) — **check if FGSS99 / Høyer–Neerbek–Shi 2002 / Childs–Landahl–Parrilo 2007 gives $\mathrm{P}_{||}^{\mathrm{NP}[3]} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$ or $\mathrm{P}_{||}^{\mathrm{NP}[c^k]} \subseteq \mathrm{EQP}^{\mathrm{NP}[k]}$ with $c > 2$, or a polynomial-hierarchy collapse!!**

## Origin Year & Complexity Connection

- **Origin:** 1999 (`arXiv:quant-ph/9903035v1`, 10 Mar 1999; *CCC 1999*, pp. 149–156, `doi:10.1109/ccc.1999.766273`) — **27 years open**.
- **Complexity Connection:** Quantum analogue of the foundational **Kadin (1988) / Chang–Kadin / Beigel (1991)** bounded-query-to-$\mathrm{NP}$ theory (`P^{NP[k]}` vs `P_{||}^{NP[2^k-1]}` and Boolean hierarchy collapse $\implies \mathrm{PH}$ collapses!). Combines **exact quantum query complexity** (polynomial method, ordered search) with **structural complexity** (easy-hard arguments, mind-change / census techniques). Note: $\mathrm{P}_{||}^{\mathrm{NP}[3]} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$ would **strictly beat** Corollary `cor:2in1` and settle the `k = 1` adaptive vs. non-adaptive threshold!

## Gate 1 Novelty Receipt

Checked `2026-12-11T03:13Z`–`03:16Z`:
- `targets/` collision check: `0` collisions (no `9903035`, `EQP^NP`, or `Buhrman-van-Dam` target).
- `.venv/bin/python tools/novelty_grep.py "9903035"`: `0` lines across `0/172` files.
- `.venv/bin/python tools/isitsolved_watch.py query "9903035"`: `counts={}`.
- Crossref verified: `doi:10.1109/ccc.1999.766273` (*CCC 1999*, pp. 149–156). *(OCv2 forward sweep launched in background!)*
- Web literature check (1999–Dec 2026): zero papers settling `P^{NP[2]} ⊆ EQP^{NP[1]}` (or collapsing `PH` from it) or improving `2^{k+1}-2` to `2^{k+1}-1` / `c^k` surfaced.
- **Caveat for Gate 2 (`@watch-r`):** Check OpenCitations v2 citers of `10.1109/ccc.1999.766273`, plus **Beals–Buhrman–Cleve–Mosca–de Wolf (JACM 2001)**, **Høyer–Neerbek–Shi (`quant-ph/0102078`)**, **Childs–Landahl–Parrilo (`quant-ph/0608161`)**, **Fortnow–Rogers (1999)**, and **van Dam (1998)** / **Buhrman–Fortnow (1999)** / **Aaronson–Kuperberg / Kretschmer** for any result proving `P^{NP[2]} ⊆ EQP^{NP[1]}` (or `PH` collapse from it) OR proving `P_{||}^{NP[2^{k+1}-1]} ⊆ EQP^{NP[k]}` via exact ordered search (WAIT: remember **Childs–Landahl–Parrilo 2007** improved exact quantum ordered search from $0.526 \log_2 N$ to $0.433 \log_2 N$, wait — does `3`-item exact quantum ordered search work in `1` query? For `N = 3` monotone bits `000, 100, 110, 111`, computing parity takes **1** exact quantum query? **CHECK `k = 1` (`N = 3` monotone bits) and `N = 4` (`1000, 1100, 1110, 1111, 0000`) RIGHT AWAY** — OH MY GOD, if exact quantum query complexity of `PARITY` on a monotone 3-bit string is `1` query, then `P^{NP[2]} = P_{||}^{NP[3]} ⊆ EQP^{NP[1]}` might fall in 10 lines!! Check it FIRST!!).

## Triage Verdict

**HIGHEST-EXCITEMENT 27-year-old target!** Immediately test in Python (via exact SDP / polynomial method / unitary parameterization!) whether there is a **1-query exact quantum algorithm** computing $x_1 \oplus x_2 \oplus x_3$ on monotone inputs $(x_1, x_2, x_3) \in \{000, 100, 110, 111\}$ (i.e. $f(000)=0, f(100)=1, f(110)=0, f(111)=1$)! Wait: with $1$ phase query, $\langle\psi(x)|\psi(y)\rangle = \sum_i |a_i|^2 (-1)^{x_i \oplus y_i}$; for `000` and `110` (both `0`) vs `100` and `111` (both `1`), we need orthogonality $\langle\psi(a)|\psi(b)\rangle = 0$ for all $(a, b) \in \{000, 110\} \times \{100, 111\}$! That's a 4-variable linear system — check it in 5 seconds, and check `N = 4, 5, 6, 7` and `k = 2`! Either a breakthrough `P_{||}^{NP[3]} ⊆ EQP^{NP[1]}` (or `PH` collapse!), OR a tight `1`-query proof / `PH` collapse!
