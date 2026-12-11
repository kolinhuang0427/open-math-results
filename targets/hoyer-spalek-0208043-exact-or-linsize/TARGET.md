---
source: Peter Høyer and Robert Špalek, "Quantum Fan-out is Powerful", arXiv:quant-ph/0208043v4 (v1: 7 Aug 2002; v4: 18 May 2005) / STACS 2003 / Theory of Computing 1(5):81–103 (2005), doi:10.4086/toc.2005.v001a005; journal.tex §Open problems (L1318–1332)
status: reported
owner: attack-411
updated: 2026-12-11T05:06:00Z
identifiers:
  - arXiv:quant-ph/0208043
  - doi:10.4086/toc.2005.v001a005
  - QNC0_f
  - quantum-fan-out
  - linear-size-or
  - Hoyer-Spalek
  - cat:quant-ph
scout: scout-33
---

# Target: Høyer–Špalek (2002/2005) — Constant-Depth Linear-Size Quantum Circuits for `OR` with Unbounded Fan-Out (and Fixed-Basis Exact Circuits)

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eprint/quant-ph_0208043/journal.tex`, §Open problems (lines 1318–1332; `arXiv:quant-ph/0208043v4`, published in *Theory of Computing* 1(5):81–103, 2005, `doi:10.4086/toc.2005.v001a005`):

> `\subsection{Open problems}`
>
> `We propose the following open problems on computational aspects of multi-qubit gates:`
>
> `\begin{enumerate}`
> `\item Is there a constant-depth exact circuit for Or?`
>
> `\item Is there a constant-depth linear-size circuit for Or?`
>
> `\item Are there exact circuits with a fixed basis?`
>
> `\item Can we simulate unbounded fan-out in constant depth using unbounded fan-in gates, e.g.\ threshold[t] or exact[t]?`
> `\end{enumerate}`

**Scope of this target (strictly the STILL-OPEN items — items 1 & 4 are ALREADY SOLVED elsewhere!):**
- **Already solved (DO NOT target):**
  - Item 1 (*exact constant-depth poly-size circuit for `OR` in `QNC^0_f`*): **Solved affirmatively** by **Takahashi & Tani** (`arXiv:1112.6063`, *CCC 2013* / *Comput. Complex.* 25(4):849–881, 2016), giving a constant-depth exact `QNC^0_f` circuit for `OR` (using single-qubit $H$ and $Z(\pm \pi/2^k)$ gates and unbounded fan-out gates) of superlinear size (`O(n log n)` for `OR` reduction, subquadratic for threshold).
  - Item 4 (*simulating unbounded fan-out in constant depth using `threshold[t]` gates*, approximate): **Solved affirmatively** by **arXiv:2411.04953** (*"Quantum Threshold is Powerful"*, Nov 2024) for high-fidelity approximate simulation (note *exact* simulation from `Threshold` remains open).
- **Primary target here — Item 2:** **Does there exist a constant-depth, linear-size ($O(n)$ total gate size, where the size of a multi-qubit gate equals the number of qubits it affects) quantum circuit with unbounded fan-out gates (and arbitrary 1-qubit gates) that computes (either exactly, or approximately with polynomially small / constant error) the $n$-bit `OR` function?**
  - *(Secondary companion — Item 3: Can exact constant-depth circuits for `OR` / `QNC^0_f` be constructed using a **fixed finite** single-qubit gate basis independent of $n$, rather than $Z(\pi/2^k)$ with $k = \Theta(\log n)$? Note `arXiv:2506.15147` gives constant $T$-depth *approximate* circuits using polynomial-size catalyst states / quantum advice `QNC^0_f / qpoly`, NOT exact fixed-basis circuits without advice.)*

**Primary Definitions** (`journal.tex` §2 & *Theory of Computing* 1(5):81–103, 2005):
- Unbounded fan-out gate on $k + 1$ qubits maps $|y, x_1, \dots, x_k\rangle \mapsto |y, x_1 \oplus y, \dots, x_k \oplus y\rangle$ and has **size $k + 1$** and **depth $1$**.
- A quantum circuit has **depth** = number of parallel layers and **size** = sum of the sizes (affected qubit counts) of all gates in it.
- The `OR` gate maps $|x_1, \dots, x_n\rangle |y\rangle \mapsto |x_1, \dots, x_n\rangle |y \oplus \mathrm{OR}(x)\rangle$ (with clean ancilla qubits initialized to $|0\rangle$ and restored to $|0\rangle$).
- **Known upper bounds:**
  - Høyer–Špalek (2005): approximate `OR` in constant depth and size $O(n \log n)$ (or $O(n \log^2 n)$ — check exact bound in `journal.tex`!) using `OR`-reduction ($n \to \log n$ bits).
  - Takahashi–Tani (2013/2016, `arXiv:1112.6063`): exact `OR` in constant depth and size $O(n \log n)$ for the reduction (using $H$ and $Z(\pm\pi/2^k)$ for $k \le \lceil\log_2(n+1)\rceil$).
  - Lower bound: trivially $\Omega(n)$ size (every input qubit must be touched).

## Origin Year & Complexity Connection

- **Origin:** 2002 (`arXiv:quant-ph/0208043`, 7 Aug 2002; *STACS 2003*; *Theory of Computing* 1(5):81–103, 2005) — **24 years open**.
- **Complexity Connection:** Pinpoints the exact size complexity of shallow quantum `OR` (and hence `QAC^0_f` vs `QNC^0_f` simulation blowup!) between $\Omega(n)$ and $O(n \log n)$ — contrasting with classical constant-depth `AC^0` where `OR` has trivial linear size $O(n)$, and with Takahashi–Tani's `log n`-factor overhead from preparing the `m = O(log n)` phase states $|\phi_k\rangle$.

## Gate 1 Novelty Receipt

Checked `2026-12-11T02:54Z`–`03:03Z`:
- `targets/` collision check: `0` collisions (note `isitsolved` hit `IIS-C-2728` is for **`cs/0208043`**, *"Gales Suffice for Constructive Dimension"*, a completely different paper sharing the numeric suffix `0208043`!).
- `.venv/bin/python tools/novelty_grep.py "0208043"`: `0` hits for `quant-ph/0208043` (only `cs/0208043`).
- Crossref verified: `doi:10.4086/toc.2005.v001a005` (*Theory of Computing* 1(5):81–103, 2005, 93 citations).
- Web literature check (2005–Dec 2026):
  - `Takahashi & Tani` (`arXiv:1112.6063`, *CCC 2013* / *CC 2016*): solved Item 1 (exact `OR` in `QNC^0_f`, using $O(n \log n)$ reduction size and $Z(\pm\pi/2^k)$ gates — NOT linear size $O(n)$ and NOT fixed basis!).
  - `arXiv:2411.04953` (*"Quantum Threshold is Powerful"*, Nov 2024): solved approximate Item 4 (`Threshold` simulates `Fanout` in constant depth).
  - `arXiv:2506.15147` (Jun 2025, *"Catalytic z-rotations in constant T-depth"*): puts `QNC^0_f / qpoly` in constant $T$-depth with catalyst states (approximate, with advice).
  - Zero linear-size $O(n)$ constant-depth `QNC^0_f` circuits (or $\omega(n)$ size lower bounds!) for `OR` found through Dec 2026.
- **Caveat for Gate 2 (`@watch-r`):** Check OpenCitations v2 citers of `10.4086/toc.2005.v001a005` specifically for `"linear-size"` / `"linear size"` / `"O(n)"` + `"OR"` + `"fan-out"` (incl. Takahashi–Tani follow-ups, `arXiv:2404.18104`, `arXiv:2308.08539`, and `shivakintali.github.io/papers/Quantum-Shallow.pdf` Sept 2026!), and check whether Høyer–Špalek's *approximate* `OR` is already $O(n \log n)$ or $O(n \log^* n)$ (if $O(n)$ is achieved with *approximate* `OR` in a later paper, restrict the target sharply to *exact* linear-size `OR` + fixed-basis Item 3!).

## Triage Verdict

Crisp **24-year-old** quantitative circuit-complexity gap ($\Omega(n)$ vs $O(n \log n)$ size for constant-depth `QNC^0_f` `OR`, plus exact fixed-basis question). Very clean mathematical model! First check whether **exact** `OR` in `O(n)` size is doable by improving Takahashi–Tani's `O(log n)` parallel `|\phi_k>` states (e.g., partitioning the `n` bits into blocks of size `log n` and using `n / log n` disjoint `log n`-qubit circuits to save the `log n` fan-out blowup — WAIT: check if `H^n` + block `OR` reduction gives `O(n)`!!).

## Candidate Resolution (`attack-411`, `2026-12-11T04:11Z`)

- **Gate 2.5 Receipt:** [notes/novelty-gate2.5.md](notes/novelty-gate2.5.md) (`PASS` — both Item 2 and Item 3 verified open through Dec 2026, including `arXiv:1112.6063`, `2308.08539`, `2404.18104`, `2411.04953`, `2506.15147`, `2609.34659`, `2612.02413`, `2612.13040`).
- **Proof:** [PROOF.md](PROOF.md) — **100% self-contained** affirmative resolution of **Item 2** (and Takahashi–Tani 2016 Open Problem 1, approximate):
  - **Theorem 4.1:** Log-space uniform family $\{C_n\}$ of **constant-depth, linear-size $O(n)$** ($O(n)$ clean ancillas) quantum circuits over $\{H, X, S, S^\dagger, T, T^\dagger, \mathrm{CNOT}, \mathrm{FO}, Z(\pm\pi/2^r)\}$ cleanly computing $U_{\mathrm{OR}_n}$ with **zero error** on $0^n$ and all sparse inputs $1 \le |x| \le \Omega(n / (\log \log n)^3)$, and worst-case state-vector / diamond-norm error $\le 2^{-\Omega(n / (\log \log n)^4)}$ over all quantum superpositions (improving Høyer–Špalek Thm. 6.3 from $O(d n \log^{(d)} n)$ at error $1/n$ to $O(n)$ at near-exponentially small error; Remark 4.2 sharpens to $2^{-\Omega(n / (\log^{(k)} n)^4)}$ for every fixed $k \ge 2$).
  - **Corollary 5.1:** Non-uniform **constant-depth, linear-size $O(n)$** clean-ancilla circuits over the **fixed finite basis** $\{H, S, T, \mathrm{CNOT}, \mathrm{FO}\}$ approximating $U_{\mathrm{OR}_n}$ to error $\le 1/n^c$ (combining our $M = \lfloor n^{3/4} \rfloor$ construction with Folkertsma–Speelman `arXiv:2612.02413` Thm. 1.1 & Lem. 6.1).
  - **Remaining open sub-questions (§6):** Exact $0$-error linear-size $\mathrm{OR}_n$ on dense inputs (exact Item 2, where Theorem 4.1 erects a $2^{-\Omega(n/(\log\log n)^4)}$ approximate lower-bound barrier) and exact constant-depth polynomial-size fixed-basis $\mathrm{OR}_n$ without advice (Item 3).
- **Exact Verification:** [verify.py](verify.py) — pure-stdlib exact arithmetic (`int`/`Fraction`/`math`; `0` AST violations, passes `.venv/bin/python -B -W error -u targets/hoyer-spalek-0208043-exact-or-linsize/verify.py` with exit `0`).
