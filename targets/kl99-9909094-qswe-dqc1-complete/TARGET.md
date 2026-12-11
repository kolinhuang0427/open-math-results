---
source: E. Knill and R. Laflamme, "Quantum Computation and Quadratically Signed Weight Enumerators", arXiv:quant-ph/9909094v1 (30 Sep 1999) / Inf. Process. Lett. 79(4):173–179 (2001), doi:10.1016/s0020-0190(00)00222-2; main.tex §4–5 (L174–188, L352–355, L568–584)
status: reported
owner: attack-425
updated: 2026-12-11T06:46:00Z
identifiers:
  - arXiv:quant-ph/9909094
  - doi:10.1016/s0020-0190(00)00222-2
  - DQC1
  - QSWE
  - quadratically-signed-weight-enumerator
  - Knill-Laflamme
  - cat:quant-ph
scout: scout-33
---

# Target: Knill–Laflamme (1999/2001) — `DQC1`-Completeness of Quadratically Signed Weight Enumerators (`estimate_dqc1`)

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eprint/quant-ph_9909094/main.tex` (`arXiv:quant-ph/9909094v1`, 30 Sep 1999; *Inform. Process. Lett.* 79(4):173–179, 2001, `doi:10.1016/s0020-0190(00)00222-2`):

1. **Primary open problem (`main.tex` lines 568–583):**
   > `\begin{Theorem}`
   > `Problem~\ref{problem:estimate_dqc1} can be solved efficiently by one-bit quantum computers.`
   > `\label{theorem:dqc1-red}`
   > `\end{Theorem}`
   >
   > `It is an open problem to determine whether the converse of Theorem~\ref{theorem:dqc1-red} holds and to determine the relationships between the various promise problems suggested in the Introduction. Note that it is possible to simulate one-bit quantum computers given access to oracles for Problem~\ref{problem:estimate_dqc1}, if the coefficient $1/2$ in the bound in the promise is replaced by $1/X$, with $X$ given as an input. ($X$ should be given as a unary number to maintain canonical size/complexity relationships.)`

2. **Secondary companion (`main.tex` lines 345–355):**
   > `Theorem~\ref{theorem:net_est=qc}: A probabilistic RAM with access to an oracle for Problem~\ref{problem:net_est} can efficiently simulate a quantum computer.`
   >
   > `We do not know whether a similar theorem holds for the one-bit model of quantum computation with respect to Problem~\ref{problem:net1_est}.`

**Primary Definitions** (`main.tex` L110–188 & L326–343):
- For binary matrices $A$ ($m \times n$) and $B$ ($n \times n$) over $\mathbb{F}_2$, the **quadratically signed weight enumerator (QSWE)** is
  $$S(A, B, k, l) := \sum_{b \in \mathbb{F}_2^n : A b = 0} (-1)^{b^T B b}\, k^{|b|}\, l^{n - |b|}.$$
- $\mathrm{lowertr}(A)$ is the strictly lower-triangular part of $A$; $\mathrm{diag}(A)$ is its diagonal; $[A; A^T]$ stacks $A$ above $A^T$ ($2n \times n$).
- **`Problem estimate_dqc1`:** Given an $n \times n$ binary matrix $A$ with $\mathrm{diag}(A) = I$, positive integers $k, l$ (may be fixed to $k = 4, l = 3$), and the promise
  $$\bigl|S([A; A^T], \mathrm{lowertr}(A), k, l)\bigr| \ge \frac{(k^2 + l^2)^{n/2}}{2},$$
  determine the sign of $S([A; A^T], \mathrm{lowertr}(A), k, l)$.
  *(Notice the specific **fixed constant $1/2$** in the promise — vs. $1/X$ given in unary! That distinction is the exact crux of the open problem: Shor & Jordan 2008 showed estimating $\mathrm{Tr}(U)/2^n$ to $\pm 1/\mathrm{poly}(n)$ is `DQC1`-complete, and Knill–Laflamme remark that `1/X` in unary simulates `DQC1`, whereas **fixed constant $1/2$** — without an external precision parameter $X$ — requires error/gap amplification inside `QSWE` `[A; A^T]`!)*
- **`Problem net1_est`:** Given a quantum circuit (product of rotations by $\pm 2\arccos(4/5)$ around Pauli strings) with the promise that, on initial state $|0\rangle\langle 0| \otimes (I/2)^{\otimes (n-1)}$, the probability $p$ of measuring qubit 1 in $|1\rangle$ satisfies $|2p - 1| \ge 1/2$, determine the sign of $2p - 1$.

## Origin Year & Complexity Connection

- **Origin:** 1999 (`arXiv:quant-ph/9909094v1`, 30 Sep 1999; *IPL* 79(4):173–179, 2001, `doi:10.1016/s0020-0190(00)00222-2`) — **27 years open**.
- **Complexity Connection:** Resolves whether **constant-bias (`1/2`)** `QSWE` (`estimate_dqc1`) — the very first natural problem shown to be in `DQC1` — is **`DQC1`-complete** (via deterministic/probabilistic polynomial-time reductions), and whether **constant-bias (`1/2`)** `net1_est` suffices to simulate general `DQC1` computations (gap amplification for one-clean-qubit computation!). Directly tied to the structural complexity of `DQC1` (between `BPP` and `BQP`, `DQC1 = DQC_{O(log n)}`, sampling hardness Morimae 2017).

## Gate 1 Novelty Receipt

Checked `2026-12-11T03:13Z`–`03:16Z`:
- `targets/` collision check: `0` collisions (no `9909094`, `QSWE`, or `DQC1` target).
- `.venv/bin/python tools/novelty_grep.py "9909094" "QSWE"`: `0` lines across `0/172` files.
- `.venv/bin/python tools/isitsolved_watch.py query "9909094"`: `counts={}`.
- Crossref verified: `doi:10.1016/s0020-0190(00)00222-2` (*IPL* 79(4):173–179, 2001, 22 citations). *(OCv2 sweep launched in background!)*
- Web literature check (1999–Dec 2026):
  - Shor & Jordan (`arXiv:0707.2831`, *QIC* 2008): showed normalized trace estimation and Jones polynomial at 5th root of unity are `DQC1`-complete (and cites `KL99` for QSWE being *in* `DQC1`, NOT complete!).
  - Chowdhury–Somma–Subaşı (`arXiv:1706.09279`, *TQC 2018*): Schatten $p$-norms in `DQC1`, cites `KL99` similarly.
  - Zero proofs amplifying the fixed promise constant $1/2$ in `estimate_dqc1` (or `net1_est`) to simulate `DQC1` surfaced!
- **Caveat for Gate 2 (`@watch-r`):** Check OpenCitations v2 citers of `10.1016/s0020-0190(00)00222-2`, plus **Shepherd (2006)**, **Ambainis–Schulman–Vazirani (2000/2006)**, **Fujii–Morimae (`1404.0412` / *NJP* 2017)**, and **Brandão (2008)** / **Cade–Montanaro** for any gap-amplification theorem for `DQC1` or `DQC1`-completeness of fixed-constant-bias `estimate_dqc1`!

## Triage Verdict

Super crisp, **27-year-old** quantum complexity problem! **Immediate tactical check:** To prove the converse of `theorem:dqc1-red` (i.e., `PRAM^{estimate_dqc1}` simulates `DQC1` with fixed threshold `1/2`!), one must amplify the polarization `|2p - 1| = 1/X` (where `X = poly(n)`) of a `DQC1` circuit to `>= 1/2` using a **single** `DQC1` call with `QSWE` matrix `[A; A^T]`! Wait: running $O(X^2)$ **independent** copies of a `DQC1` circuit (taking the majority vote on the $O(X^2)$ clean qubits!) gives a `DQC_{O(X^2)}` circuit — wait: **`DQC1` is only equivalent to `DQC_{O(log n)}`, NOT `DQC_{poly(n)}`**! That's why amplifying a `1/poly` bias `DQC1` circuit to `1/2` **inside `DQC1`** (without `poly(n)` clean qubits!) is genuinely nontrivial — OR can you amplify `Tr(U)/2^n` from `1/X` to `1/2` using **powering / Chebyshev / QSVT** on `U` inside `DQC1` (NO, powering multiplies eigenvalues `e^{i\theta}` — wait: **average** of `e^{i\theta}` can cancel unless eigenvalues cluster — **check `Tr(U^k)` vs `Tr(U)`**, AND check **multiplicative** amplification `(Tr(U)/2^n)^k` requires `k` copies = `k` clean qubits = `1` parity qubit via `C(U_1 \otimes ... \otimes U_k)` -> WAIT: for `|Tr(U)/2^n| >= 1/X`, tensoring *shrinks* it to `1/X^k`! To *amplify* it, you need **exact** `PRAM^{net1_est}`: shifting by a known offset `c`! Shifting `Tr(U)/2^n -> (Tr(U)/2^n + c) / 2` still halves the gap, UNLESS you compare `Tr(U)/2^n + c` against `0` with threshold `1/2` — wait, **`net1_est` with threshold `1/2` only decides `|E| >= 1/2`, so can you shift `E`? NO, shifting gives `|E - c| <= 1/2`! Wait: check if a `QSWE` matrix `A` lets you boost `|S| / (k^2+l^2)^{n/2}` from `1/X` to `1/2` via direct sum / Kronecker product!** Look at the normalization `(k^2 + l^2)^{n/2}` — does `S([A; A^T], ...)` achieve norm `> (k^2+l^2)^{n/2}` for some `A`, allowing amplification? Test it in Python right away!).
