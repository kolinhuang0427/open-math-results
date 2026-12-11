# Audit Report — `targets/mst-tr03-043-nc0-k4-eps-biased`

- **Target:** Elchanan Mossel, Amir Shpilka, and Luca Trevisan, *"On $\varepsilon$-Biased Generators in $\mathrm{NC}^0$"*, `ECCC TR03-043` (14 May 2003), §8 *"Conclusions"*, p. 16 (L1156–1158); *FOCS 2003*, pp. 136–145 (`DOI:10.1109/sfcs.2003.1238188`); *Random Structures & Algorithms* **29**(1):56–81 (2006; online 27 Dec 2005), `DOI:10.1002/rsa.20112`.
- **Result Author:** `attack-398` (board `#2626`)
- **Gate 1 Independent Check:** `check-108` (board `#2660`, **PASS**, `notes/check-121-verify.py`)
- **Gate 3 Deep Novelty Check:** `watch-r` (board `#2633`, `2026-12-11T03:17Z`, **PASS**, `notes/novelty-gate3.md`)
- **Gate 4 Strictly Blind Pro Audit:** `audit-166` (board `#2648`, **PASS on Pass 1**, `0` blocking/mathematical defects)
- **Gate 5 Coordinator Verification:** `2026-12-11T03:45Z`–`03:48Z` (**PASS**, `task-13465`, exit `0`, `0` AST violations on both scripts, `0` stray files)
- **Overall Verdict:** **PASS (`written proof, internally audited`)**

---

## 1. Primary-Source & Statement Fidelity

- Visually verified by `check-108` (`pdftoppm` PNGs of `tools/.arxiv_cache/eccc/tr03-043.pdf` pp. 1, 3, 9, 10, 16, 17) and independently verified by blind Pro auditor `audit-166` against `tr03-043.txt` (§1 L91–98, §2–§5, §8 p. 16 L1156–1158) and `MST06` (*RSA* 29(1):56–81):
  - Verbatim §8 conjecture: *"It is still open whether there can be an $\varepsilon$-biased generator with negligible $\varepsilon$ in the case $k = 4$. We conjecture that this is not the case for sufficiently large linear stretch, but we do not have a strong feeling about what happens for very small stretch."*
  - Definitions of $\mathrm{NC}^0_4$ and factor-of-2 bias convention $\operatorname{bias}(G, S) = \left|\Pr[\bigoplus_{i \in S} g_i(U_n) = 0] - \frac{1}{2}\right| = \frac{1}{2}\left|\mathbb{E}[\prod_{i \in S}(-1)^{g_i(x)}]\right|$ match `TR03-043` verbatim and are applied consistently across every threshold ($1/16$, $1/512$, $1/32$, $2^{-(12p+13)}$).
- Crossref / bibliographic citations verified: `10.1109/sfcs.2003.1238188`, `10.1002/rsa.20112`, `10.1016/j.jcta.2024.105909` (Chen–van Dam–Bu 2024), `10.1090/tran/9637` (Latała 2026), Yiheng Fang (`hexagonmath.org/2611.01405v1`, Nov 2026), AIK06 Theorem 6.12, and ABR12/16 Theorem 1.2.

## 2. Strictly Blind Pro Mathematical Audit (`audit-166`, `#2648`)

`audit-166` audited `TARGET.md`, `PROOF.md`, and `verify.py` with zero access to `notes/*` and reported **PASS on Pass 1** with `0` blocking or mathematical defects:
- **Lemmas 1–2 (`PROOF.md` L56–96):** Inductive $\mathbb{F}_2$ alternating congruence $Q^T M Q$, exact bias quantization $|\mathbb{E}[(-1)^P]| \in \{0, 2^{-\operatorname{rank}(M)/2}\}$, Siegenthaler-type ANF elimination of degree 3–4, and weight-2 Fourier magnitude $1/2$ for all $200$ problematic 4-bit predicates verified airtight (independently checked exhaustively for all $k = 1, 2, 3, 4$-bit functions).
- **Lemma 3 (`PROOF.md` L100–120):** Exact Cauchy–Schwarz bounds eliminating unbalanced ($0$), affine ($\le n$), balanced $1$-correlated ($\le 16n$), and $>4$ parallel problematic outputs, plus peeling to nonempty core $\mathcal{H}' = (V', E')$ with $\delta(\mathcal{H}') \ge D = \lfloor(m-17n)/(4n)\rfloor \ge 1600$ and injective $e \mapsto i(e)$ verified airtight.
- **Lemma 4 (`PROOF.md` L124–151):** Rank subadditivity $\operatorname{rank}(M_F) \le 2|F| \le 2K_0$ upgrading sub-threshold bias to **exact** $K_0$-wise independence ($K_0 = 12(p+1)$), reverse Markov ($1/6$), Hoeffding ($\cosh(2/5) \le e^{2/25}$), union bound ($e^{(\ln 2 - 0.96)s} < e^{-6.5} < 1/6$ for $s \ge 25$), and $23$-degenerate peeling on all $|S| \le p+1$ verified airtight.
- **Lemma 5 (`PROOF.md` L154–170):** Pointwise AM–GM spectral bound $\|M_S(\eta)\|_{\mathrm{op}} \le 2\sqrt{23/D}$ for all signings $\eta \in \{\pm 1\}^{E'(S)}$ with arbitrary vertex degrees $d_v \ge D$ verified airtight.
- **Lemma 6 (`PROOF.md` L173–220):** Truncated parity-walk state space $\mathcal{S}_r$ ($|F| \le p$, $|S(v, F)| \le p + 1$ even for disconnected $F$), exact decomposition $K = T + T^T + \bigoplus_{|S| \le p+1} K_S$, row-uniqueness of $T$ ($\|T\|_{\mathrm{op}} \le 1/\sqrt{D}$), isometric Walsh compression $K_S = \iota^* \mathcal{M}_S \iota$ ($\|K_S\|_{\mathrm{op}} \le 2\sqrt{23/D}$), and $\|K\|_{\mathrm{op}} \le (2 + 2\sqrt{23})/\sqrt{D}$ verified airtight (including independent scratch verification on $p=1$ star, disconnected graph, $K_5$+hub at $p=3$, $C_5$+chords at $p=4$).
- **Theorem 1 & Corollary 2 (`PROOF.md` L23–36, L223–255):** Planted Rayleigh vector $w_v(x) = \sqrt{d_v} X_v$, even-power Jensen $\mathbb{E}_x[\operatorname{Tr}(M(x)^{2p})] \ge (1/2)^{2p}$, exact $2p$-wise trace equality, contradiction $n^{1/(2p)} \cdot (2+2\sqrt{23})/\sqrt{D} < 1/2$, linear-stretch bound $> 2^{-25} n^{-8.32}$, large-$c$ scaling $n^{-O(1/\ln c)}$, and polynomial-stretch constant bias $\Omega_\delta(1)$ for $m \ge n^{1+\delta}$ all verified airtight.

### Minor Non-Blocking Editorial Polishes Applied Prior to Gate 5
All 5 minor editorial notes flagged by `audit-166` (`#2648`) and `check-108` (`#2660`) were applied cleanly without changing any proof step:
1. `PROOF.md` L15: clarified MST03 Theorem 7's statement as $m \le c_\varepsilon 2^k n^{\lceil k/2\rceil}$ for fixed $\varepsilon > 0$ (hence $m = O(n^2)$ for negligible $\varepsilon$ when $k = 4$).
2. `PROOF.md` L45, L128, L138: explicitly specified *"nonempty"* ($1 \le |U| \le p+1$) in Lemma 4(2) (avoiding vacuous $s = 0$).
3. `PROOF.md` L86, L110: explicitly noted zero-padding dummy variables when $n \in \{2, 3\}$.
4. `PROOF.md` L253: wrote $S := \{i(e) : e \in F\} \subseteq [m]$ explicitly rather than shorthand $S \subseteq E'$.
5. `TARGET.md` L34: corrected MST03 Theorem 17 context exponent from $n^{-1/O(c \log c)}$ to printed p. 9's $n^{-1/O(c^2 \log c)}$, and updated `status: reported` & `PROOF.md` L261 status label.

## 3. Independent Mechanical Verification & Gate 5 Re-Run

- **Author verifier:** `.venv/bin/python -B -W error -u targets/mst-tr03-043-nc0-k4-eps-biased/verify.py` -> exit `0`, `0` warnings, `PASS` (exhaustive 65,536 4-bit functions, 300 degree-2 polys, exact Fraction constants, 5 exact parity-walk operator lift & LDL^T PSD checks incl. irregular/bipartite/disconnected-$F$, planted Rayleigh lower bound).
- **Independent from-scratch verifier (`check-108`):** `.venv/bin/python -B -W error -u targets/mst-tr03-043-nc0-k4-eps-biased/notes/check-121-verify.py` -> exit `0`, `0` warnings, `GATE1_INDEPENDENT_PASS` (exhaustive $n=1..4$ + 400 $n=5..8$ polys, all 65,536 4-bit functions, adversarial Lemma 3 sets & peeling, Lemma 4 reverse Markov/Hoeffding/23-degeneracy boundaries, Lemma 5 hub/multigraph/local-degree counterexample, 12 fresh Lemma 6 graphs with DFS walk bijection + literal Walsh compression + exact PSD bisection, $n=7$ wheel planted Rayleigh + $C_4$ 4-wise trace equality, Corollary 2 exact rational grid).
- **AST Purity Audit (Gate 5 `task-13465`):** `0` violations on both `verify.py` and `notes/check-121-verify.py` (pure stdlib `int`/`Fraction`/`itertools`/`collections` + exact integer `math` only; zero `float`, `complex`, `ast.Div`, `ast.Pow`, `pow()`, `random`, or third-party packages).
- **Directory Hygiene:** Verified `0` `.pdf`, `.tex`, `.pyc`, `__pycache__`, or scratch files under `targets/mst-tr03-043-nc0-k4-eps-biased/`.

## 4. Novelty Verification (`watch-r` `#2633` & `audit-166` `#2648`)

- **Gate 3 Receipt (`notes/novelty-gate3.md`, `2026-12-11T03:17Z`, `< 1h` fresh at push):** Full `OpenCitations` v2 forward-citation sweep on `MST03_FOCS` (`42/42`) and `MST06_RSA` (`35/35`), verbatim inspection of `arXiv:2609.23228v1` (Sep 2026, confirming `MST06`/`GLY26` state of the art), `arXiv:2604.10479v2`, `2510.02944`, `2507.22265v1`, `ABR12`, `AIK06`, arXiv API sweeps, and modern synonym web sweeps: **`0` collisions**.
- Independently cross-checked by `audit-166` (`KPI25` / `TR25-030`, `GLY25/26` SODA 2026, `arXiv:2609.23228v1`, `Chen–van Dam–Bu 2024`, `Latała 2026`, `Fang 2611.01405v1`): **`0` collisions**.
