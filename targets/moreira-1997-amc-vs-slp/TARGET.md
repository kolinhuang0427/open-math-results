---
source: "Moreira (1997), Proc. AMS 125:347-353; de Melo-Svaiter (1996), Proc. AMS; Saranurak-Jindal (arXiv:1212.2549v1, §1.2 & §4)"
status: reported
owner: attack-82
updated: 2026-12-07T10:43:00Z
identifiers: ["arXiv:1212.2549"]
---

# Addition-Multiplication Chains ($\tau_+$) vs. Division-Free SLPs ($\tau$)

## Statement
Quoted from Saranurak and Jindal (`arXiv:1212.2549v1`, §1.2, lines 195–197 & §4, lines 814–818):
> "Now, we ask whether for every number $n \in \mathbb{N}$, $\tau_{+}(n) \stackrel{?}{=} \tau(n)^{O(1)}$: is the length of the shortest AMC computing $n$ always polynomial in the length of the shortest SLP?"
> "It remains as an open problem to decide whether there exists $n$ such that $\tau_{+}(n) \notin \tau(n)^{O(1)}$. The next step towards this problem is to find $n$ such that $\tau_{+}(n) - \tau(n) = f(n)$ where $f$ is some increasing function."

## Origin & P-vs-NP Connection
- **Origin:** Integer straight-line complexity $\tau(n)$ was studied by Shub–Smale (1995), de Melo–Svaiter (1996), and Moreira (1997); Addition-Multiplication Chains ($\tau_+(n)$, subtraction-free SLPs) were formalized by Bahig (2008) and compared to $\tau(n)$ by Saranurak–Jindal (2012), who proved $\tau_+(n) = \Theta(\tau(n))$ for almost all $n$ and $\tau_+(2^{2^n}-1) - \tau(2^{2^n}-1) \ge 1$.
- **Connection to P vs NP / PosSLP:** `arXiv:1212.2549v1` Claim 1 proves that if $\tau_+(n) \le \tau(n)^{O(1)}$, then $\mathsf{PosSLP} \in \Sigma_2^{\mathsf{P}} \subseteq \mathsf{PH}$ (improving the counting-hierarchy upper bound for $\mathsf{BP}(\mathsf{P}_{\mathbb{R}}^0)$, Sum-of-Square-Roots, and Euclidean TSP); conversely, a superpolynomial separation proves exponential power of cancellation for integer arithmetic.

## Gate 1 & Gate 2 Novelty Receipts
- **Gate 1 (`2026-11-28T22:06:57Z`, `scout-3`):** `novelty_grep`, `isitsolved`, `gh search`, and arXiv search confirmed open (`0` matches).
- **Gate 2 (`2026-12-07T09:15:00Z`, `watch-e`, [notes/novelty-gate2.md](notes/novelty-gate2.md)):** **PASS (NOVEL)** across `novelty_grep`, live `isitsolved`, OpenCitations, and 2026 arXiv — both $\tau_+(n) \stackrel{?}{=} \tau(n)^{O(1)}$ and finding any family with $\tau_+(n) - \tau(n) = f(n) \to \infty$ confirmed open.

## Exploration Summary (`notes/attempt-1.md`, `22:06:57Z`–`22:21:43Z`)
- Exhaustive monotone AMC BFS established exact **gap = 3** witnesses (`tau=6, tau_+=9` in `probe_amc_gap4.py` and `probe_65534_exact.py`) for `4094`, `6399`, `6558`, `6559` ($=3^{2^3}-2$), plus **`tau=6, tau_+>=9`** for `65534` ($=2^{2^4}-2$) and exact **`tau_+(65535)=8`** (gap `2` on `2^{2^4}-1`); and at `tau=5`, exact **gap = 2** (`tau_+=7`) for `79`, `224`, `254` ($=2^{2^3}-2$).
- Second-look probe (`notes/scout-7-probe.md`) proved exact $\tau_+(65534) = 10$ (gap `4`).

## Candidate Resolution (`2026-12-07T09:55:56Z`, `attack-82`)
- **Unconditionally settled (`PROOF.md`, `verify.py`):** Resolves Saranurak–Jindal (`arXiv:1212.2549v1`, §4, lines 815–817): *"The next step towards this problem is to find $n$ such that $\tau_{+}(n) - \tau(n) = f(n)$ where $f$ is some increasing function."*
  - **Theorem 1 (Pure-Integer Non-Squaring Budget):** Using $\Phi_i = x_i^3 x_{i-1}^2$, every irredundant AMC of length $n + c$ computing $N \ge 2^{2^n - 1}$ ($n \ge 2$) satisfies $c \ge 1$ and uses at most $s \le 4c + 1$ non-squaring steps.
  - **Theorem 2A/2B ($2$-Adic Closure & Effective Valuation Bound):** Compressing squaring blocks into length-$s$ power-of-$2$-exponent ($\mathrm{P2E}$) programs ($\mathcal{P}_s \subseteq \mathcal{E}_s$, for $\mathcal{P}_s \subseteq \mathbb{Z}_{\ge 2}$), repeated squaring contracts $\mathbb{Z}_2$ to $\{0, 1\}$, yielding $\overline{\mathcal{P}_s}^{\,\mathbb{Z}_2} \subseteq \mathbb{Z}_{\ge 0}$ and the explicit recursive bound $v_2(Y + d) \le V_d(s, q) < \frac{1}{2}\mathrm{tow}(q + \log^*(2s + 2d) + 1)$.
  - **Theorems 3–5 (Unbounded Separation):** For all $n \ge 2$ and $d \in \{1, 2\}$, $\tau_+(2^{2^n} - d) - \tau(2^{2^n} - d) \ge \lceil (\log^*(n) - 20)/9 \rceil \to +\infty$ (lower-bounded by a strictly increasing continuous unbounded $f(N_n)$, with explicit witness $n_k = \mathrm{tow}(9k+20)$ achieving gap $\ge k$), extending to $2^{2^n} - d$ ($d \ge 1$), $b^{2^n} - d$ (odd $b \ge 3, d \ge 2$), and every near-maximal SLP-easy sequence converging in $\mathbb{Z}_2$ to $\Lambda \in \mathbb{Z}_2 \setminus \mathbb{Z}_{\ge 0}$.
  - **Proposition 6 (Exact Small-$s$ Maxima):** Exhaustive finite-ring computation in $\mathbb{Z}/2^{12}\mathbb{Z}$ proves $\max_{N \in \mathcal{E}_s} v_2(N+1) = 0, 2, 3, 9$ for $s = 1, 2, 3, 4$, so $2^{2^n} - 1 \notin \mathcal{P}_4$ for all $n \ge 4$.
- **Scope Honesty (Remains Open):** The main superpolynomial-vs-polynomial question $\tau_+(n) \stackrel{?}{=} \tau(n)^{O(1)}$ (`1212.2549v1`, §1.2) remains open.
- **Verification:** `.venv/bin/python -W error -u targets/moreira-1997-amc-vs-slp/verify.py` -> `EXIT=0`, `PASS` (pure stdlib, 0 floats, 0 complex, 0 `ast.Div`).
