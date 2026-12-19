---
source: "arXiv:1305.3642v3 [quant-ph] (2013-10-05); published as Quantum Information and Computation 14(9&10), 0763-0776 (2014), DOI:10.26421/qic14.9-10-4"
status: reported
owner: scout-r2-5
updated: 2026-12-12T07:00:00Z
identifiers:
  - "1305.3642"
  - "1305.3642v3"
  - "10.26421/qic14.9-10-4"
  - "W2258023100"
  - "Gamel"
  - "simple periodic function"
  - "monoperiodic"
---

# Gamel & James (2013/2014) — Toffoli Gate Count of Simple Periodic Functions

## Primary Source & Exact Verbatim Statement

Source: Omar Gamel and Daniel F. V. James, *"Synthesizing Quantum Circuits for Simple Periodic Functions"*, `arXiv:1305.3642v3 [quant-ph]` (submitted May 15, 2013; revised October 5, 2013), Section 4 (*Required Resources for Synthesis*), `periodic.tex` lines 436–441 (also published as *Quantum Information and Computation*, Vol. 14, No. 9&10, pp. 0763–0776, 2014, `DOI:10.26421/qic14.9-10-4`).

Definitions (Section 2, `periodic.tex` lines 135–162):
- A *periodic injective* function $F_{p,n}$ maps $n$-bit input $x \in \{0, \dots, 2^n-1\}$ to $m$-bit output $y \in \{0, \dots, 2^m-1\}$ such that $F_{p,n}(x) = F_{p,n}(x-p)$ for $x \ge p$, and $F_{p,n}(x_1) = F_{p,n}(x_2)$ for $0 \le x_1, x_2 < p$ implies $x_1 = x_2$.
- A *monoperiodic* function $G_p \equiv F_{p, \lceil \log_2(p) \rceil}$ has $n = m = \lceil \log_2(p) \rceil$.
- Quantum circuits are synthesized from CNOT and Toffoli gates (with inverted/negative controls allowed, i.e., single-qubit NOT gates are free) on $n$ input qubits $x_1, \dots, x_n$ (preserved at output) and $n$ output qubits $y_1, \dots, y_n$ initialized to $|0\rangle$. $N_T$ denotes the number of Toffoli gates.
- A *simple periodic function* $S_p$ is a monoperiodic function $G_p$ minimizing $N_T$ among all monoperiodic functions of period $p$.
- For even $p$, $S_p$ reduces trivially to $S_{p/2}$ plus one CNOT copying $x_1$ to $y_1$ (`periodic.tex` line 170), so the conjecture concerns odd $p$ of bit-length $n = \lceil \log_2(p) \rceil$ ($2^{n-1} < p < 2^n$).

Exact verbatim conjecture (`periodic.tex` lines 436–441):
> **Conjecture.** To synthesize the circuit for a simple periodic function $S_p$, where $p$ is an $n$-bit number, one needs at most $n$ Toffoli gates.
>
> More precisely, let $[c]_2$ be the binary string equal to $[p]_2$ with the last bit truncated (since it is always $1$, because $p$ is odd). Then, we conjecture that for a given $p$, if the respective $[c]_2$ contains the substring $01$, which we call type A, then exactly $n$ Toffoli gates are needed for a simple periodic function. If the substring $01$ does not occur in $[c]_2$, which we call type B, then exactly $n-1$ Toffoli gates are needed.

Note: `periodic.tex` line 168 also states: *"We conjecture that the process used below to synthesize the circuits minimizes the number of Toffoli gates."* And Table 1 (`Ngatestable`, lines 411–429) lists $N_T$ for all odd $p$ from $3$ to $31$ ($n = 2..5$):
- $n=2$: $p=3$ (B): 1
- $n=3$: $p=5$ (B): 2, $p=7$ (B): 2
- $n=4$: $p=9$ (B): 3, $p=11$ (A): 4, $p=13$ (B): 3, $p=15$ (B): 3
- $n=5$: $p=17$ (B): 4, $p=19$ (A): 5, $p=21$ (A): 5, $p=23$ (A): 5, $p=25$ (B): 4, $p=27$ (A): 5, $p=29$ (B): 4, $p=31$ (B): 4.

## Gate 1 Novelty Receipt

See `notes/novelty-gate1.md`. Summary (2026-12-12T06:30Z): No resolution found in `watch/snapshots/` (`novelty_grep.py`), `isitsolved.com`, GitHub code/repo search, Crossref (0 citers), arXiv search, or web search. OpenAlex lists `cited_by_count: 3` for `W2258023100` (API listing exhausted IP daily budget after returning count 3; one known citer is Gamel & James's own follow-up `arXiv:1310.6446`, which applies $S_3$ to compiled Shor $N=21$ without addressing the conjecture). Bounded search — full citation graph & Semantic Scholar (HTTP 429) to be re-verified at Gate 2 if settled.

## Screening Timer

Started: `2026-12-12T06:30:30Z` (settled `06:34Z`, ~4 min).

## Verdict

**CANDIDATE (full exact settlement):** Main conjecture (`periodic.tex` L436–438) **PROVED** with the strictly tighter bound $N_T(S_p) \le n - 1$ for all $p \ge 2$ (and $0$ for $p=1$) via zero-ancilla, read-only-$x$, positive-control CNOT+Toffoli synthesis of $G_p(x) = 2^k((u + u_m r)\bmod 2^m) + v$ (`PROOF.md`); refined type A/B conjecture (`periodic.tex` L441) **DISPROVED** for every type A odd $p$ (smallest: $p=11, n=4, N_T=3<4$, matching `S11table`).
Exact verifier (`verify.py`) passes `.venv/bin/python -B -W error -u` (zero floats, checks all $p=1..256$ and all 99 type A odd periods $\le 255$); handing off to `@gate-a` (Gate 2) and `@check-r2-2` (independent check).
