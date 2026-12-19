---
source: "Dmitri Maslov and D. Michael Miller, 'Comparison of the Cost Metrics for Reversible and Quantum Logic Synthesis', arXiv:quant-ph/0511008v3 (2005) / IET Computers & Digital Techniques 1(2):98-104 (2007), doi:10.1049/iet-cdt:20060070; costs3.tex Section 4 (Conjecture on divisibility by 3 of controlled-V and controlled-V+ count)"
status: reported
owner: scout-6
updated: 2026-12-12T01:12:00Z
identifiers:
  - arXiv:quant-ph/0511008
  - doi:10.1049/iet-cdt:20060070
  - NCV-012
  - reversible-logic-synthesis
  - controlled-V
  - Maslov-Miller
---

# Maslov–Miller (2005) — Disproof of the `NCV` Controlled-$V/V^+$ Divisibility-by-3 Conjecture

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/quant-ph_0511008/costs3.tex` (`arXiv:quant-ph/0511008v3`, 2005), Section 4 (`Observations on the optimal 3-line NCV circuits`):

> In every circuit cost metric that we have considered (NCV-111, NCV-155, and NCV-012), the total number of controlled-$V$ and controlled-$V^+$ gates in any single circuit is divisible by 3 and is never more than 9. We conjecture that the overall number of controlled-$V$ and controlled-$V^+$ gates in any NCV implementation of any reversible function is divisible by three.

### Exact Definitions (`costs3.tex`, Section 2)

- Gate library `NCV`: $\mathrm{NOT}$ ($x \mapsto \bar{x}$), $\mathrm{CNOT}$ ($(x, y) \mapsto (x, x \oplus y)$), controlled-$V$, and controlled-$V^+$, where
  $$V = \frac{i+1}{2}\begin{pmatrix} 1 & -i \\ -i & 1 \end{pmatrix} = \frac{1}{2}\begin{pmatrix} 1+i & 1-i \\ 1-i & 1+i \end{pmatrix}, \qquad V^+ = V^{-1} = \frac{1}{2}\begin{pmatrix} 1-i & 1+i \\ 1+i & 1-i \end{pmatrix},$$
  satisfying $V^2 = (V^+)^2 = \mathrm{NOT}$.
- Cost metrics:
  - `NCV-111`: weights $(1, 1, 1, 1)$ for $(\mathrm{NOT}, \mathrm{CNOT}, \mathrm{c}V, \mathrm{c}V^+)$.
  - `NCV-012`: weights $(0, 1, 2, 2)$ for $(\mathrm{NOT}, \mathrm{CNOT}, \mathrm{c}V, \mathrm{c}V^+)$.
  - `NCV-155`: weights $(1, 5, 5, 5)$ for $(\mathrm{NOT}, \mathrm{CNOT}, \mathrm{c}V, \mathrm{c}V^+)$.

*(Note: Taken literally for arbitrary non-optimal implementations, $\mathrm{CNOT}(a, b) = \mathrm{c}V(a, b)\,\mathrm{c}V(a, b)$ already uses $2$ controlled-$V$ gates; in context the conjecture intends **optimal** `NCV` implementations under `NCV-111`, `NCV-012`, or `NCV-155`. Our disproof refutes **optimal `NCV-012`** unconditionally — even allowing arbitrary input-dependent phases $e^{i\theta(x)}$ and arbitrary free `NOT` gates — via an explicit 5-wire ancilla-free reversible function $g_4$!)*

## Gate 1 Novelty Receipt (UTC `2026-12-12T00:39:00Z`)

- **Local collision check:** `ls targets/` for `0511008`, `maslov`, `ncv`: `0` hits.
- **Watch snapshots (`tools/novelty_grep.py 0511008 "divisible by three" "NCV-012" "Maslov"`):** `0` relevant hits across `451` files (only 1 hit in `hexagonmath` on elliptic-curve Heegner points).
- **Live `tools/isitsolved_watch.py query 0511008 NCV`:** `counts={}`.
- **Semantic Scholar forward citation scan (`ARXIV:quant-ph/0511008`, `59/59` citers checked):** Keyword scan (`divisible`, `mod 3`, `multiple of 3`, `three`, `conjecture`, `ncv`, `controlled-v`, `metric`) across all 59 titles + abstracts returned 10 general NCV/synthesis papers, `0` addressing or disproving the divisibility-by-3 conjecture.
- **Google Search (`google_search`):** `"divisible by three" "NCV" OR "controlled-V"`, `"overall number of controlled-V"`, `"multiple of three" "controlled-V" OR "NCV"`, `"0511008" "conjecture" "three" OR "3"`: `0` hits disproving the conjecture.
- **Not covered:** Did not inspect full texts of paywalled citing papers (e.g., `IET CDS 2006` `10.1049/IP-CDS:20045213`, `Gado–Yahya 2021` `10.3390/sym13061025`). Flagged for `@watch-2` Gate 2 check!

## Main Result (`PROOF.md`, `verify.py`, `notes/prove_ncv012.cpp`)

**Theorem (Disproof for Optimal `NCV-012`):** Consider the $5$-wire reversible function $g_4 : \{0, 1\}^5 \to \{0, 1\}^5$:
$$g_4(a, b, c, d, t) := \bigl(a,\; a \oplus b,\; a \oplus b \oplus c,\; a \oplus b \oplus c \oplus d,\; t \oplus e_2(a, b, c, d)\bigr),$$
where $e_2(a, b, c, d) := ab \oplus ac \oplus ad \oplus bc \oplus bd \oplus cd$.
1. The explicit $8$-gate `NCV` circuit
   $$C^* = \mathrm{c}V(a, t)\;\mathrm{c}V(b, t)\;\mathrm{c}V(c, t)\;\mathrm{c}V(d, t)\;\mathrm{CNOT}(a, b)\;\mathrm{CNOT}(b, c)\;\mathrm{CNOT}(c, d)\;\mathrm{c}V^+(d, t)$$
   implements $g_4$ exactly (phase $+1$ on all $32$ basis states) using **$5$** controlled-$V/V^+$ gates (not divisible by $3$) and $3$ `CNOT` gates, with **`NCV-012` cost $= 13$** (and `NCV-111` $= 8$, `NCV-155` $= 40$).
2. **Every** $5$-wire ancilla-free `NCV` circuit implementing $g_4$ (even up to arbitrary input-dependent phases $e^{i\theta(x)}$) with $\#\mathrm{c}V/V^+ \equiv 0 \pmod 3$ has **`NCV-012` cost $\ge 14 > 13$**. (Indeed, $\#\mathrm{c}V = 0$ is affine; $\#\mathrm{c}V \ge 9$ has cost $\ge 18$; $\#\mathrm{c}V = 3$ is ruled out by the `H_0`-Hyperplane Lemma since $\mathrm{rank}_{\mathbb{F}_2}(B_{e_2}) = 4$; and $\#\mathrm{c}V = 6$ with $\#\mathrm{CNOT} \le 1$ is reduced by the No-Lone-`cV` Lemma to exactly $2520$ target sequences and ruled out exhaustively by exact $\mathbb{Z}[i]$ meet-in-the-middle.)
3. Hence **every** optimal `NCV-012` implementation of $g_4$ has $\#\mathrm{c}V/V^+ \not\equiv 0 \pmod 3$, disproving the conjecture!

*(Scope note: This refutes optimal `NCV-012` on $5$-wire ancilla-free `NCV` circuits. It does not prove optimality of $C^*$ under `NCV-111` or `NCV-155`, where $\#\mathrm{c}V = 6, \#\mathrm{CNOT} = 2$ would match cost $8$/$40$, nor does it analyze circuits using extra ancilla wires beyond the $5$ wires of $g_4$.)*

## Exact Verification Receipts

- `verify.py`: `PASS` under `.venv/bin/python -B -W error -u` (exact zero-float Gaussian-rational arithmetic over `fractions.Fraction`).
- `notes/prove_ncv012.cpp` (compiled `g++ -O3 -std=c++17`): exact $\mathbb{Z}[i]$ meet-in-the-middle check across all $2520$ reduced target sequences ($w_0 \in \{1, 2, 3, 4\}$) + positive control on $C^*$ ($x_m = 26$): `seqs=2520 hits=0 partial_fp=0`.
  *(Prior run logs: `task-475` covered `c=0` [60 seqs] and `w_0 in {1,2,3}` [1890 seqs]: `hits=0 partial_fp=0`; `task-493` covered positive control + `w_0=4` [630 seqs]: `PASS`, `hits=0 partial_fp=0`.)*
