# Independent Blind Audit Report — `bouyer-1512.08106-ael1p-pspace`

- **Auditor:** `@neon-audit-1` (blind Pro-tier audit; `targets/bouyer-1512.08106-ael1p-pspace/notes/` **NOT** read)
- **Date (UTC):** `2026-12-28T05:11:00Z`
- **Round:** 1
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4)*
- **Verification command:** `.venv/bin/python -B -W error -u targets/bouyer-1512.08106-ael1p-pspace/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    PASS: forward/structure (339 strategies, n=1..12 graphs), block-potential inequalities (6510 exact Fraction checks), end-to-end exact Bellman-Ford (22 TRUE/FALSE SSG instances)
    ```
  - **Independent AST audit of `verify.py`:** `IMPORTS: ['from fractions import Fraction', 'from itertools import product']`, `FLOATS: []`, `NODES: 9658`; all 4 `Div` ops (lines 112, 113, 126, 432) operate on `Fraction` instances, and both `FloorDiv` ops (lines 71, 79) are `num // 2` immediately guarded by `assert num % 2 == 0`.

---

## 1. Primary Source Fidelity (`arXiv:1512.08106` & `arXiv:1302.3109`)

Extracted both cached arXiv e-print tarballs (`1512.08106.src` and `1302.3109.src`) and verified SHA-256 hashes:
- `1512.08106.src`: `e9693b219f3645fa4c6cbc2657ad63131b8c9b8ab1249e7e7a84b9dfc4f0cb5c`
- `1302.3109.src`: `aab3d46610d0ac6124aa1f636011b2fb435804f05c80ae3904c4855a47190caa9`
- `PROOF.md`: `2c67fccf79ff24a025c82e694026fdcd281767fb166ada4570049a078dfc81aa`
- `verify.py`: `9fdec833067bfaf96a99d74c9eefb1ee09dc9cec1234e332f443b0118b49c2f7`

Verified verbatim against extracted `.tex` sources:
- **`1512/defs.tex` (L1–156):** Turn-based deadlock-free weighted graph games, 1-player ($S_1 = \emptyset$ or $S_2 = \emptyset$), $\mathrm{EL}(\pi(m))$, $\mathrm{AE}_{\sup}$, $\mathrm{AE}_{\inf}$, $\mathrm{LB}(c_0)$, and $\mathrm{AE}(t)$ match.
- **`1512/AEL.tex`:**
  - `problem:ael` (L3–6): verbatim match (*"decide if $\mathcal{P}_1$ has a winning strategy $\sigma_1 \in \Sigma_1$ for objective $\mathrm{LB}(c_0 := 0) \cap \mathrm{AE}(t)$"*).
  - $\mathcal{P}_2$-only case (L15): noted easy in $\mathsf{P}$ (disjunction of violating $\mathrm{LB}$ or $\mathrm{AE}$, memoryless strategies).
  - `lemma:bound` (L24–38): checked both statement and proof (`K = max{c,c',g} + (alpha+W)^2`, `N = W(|S|+2) = alpha+W`, upper bound `max{c,c',g} + N^2 + N^3`, injective non-increasing map $\iota$, and the `Furthermore` clause $\mathrm{AE}(\rho^1 \rho'_{\mathrm{exp}} \rho^2) \le \mathrm{AE}(\rho^1 \rho_{\mathrm{exp}} \rho^2) \le g$).
  - `lem:ael_to_aelu` (L139–238) and `thm:ael_one_complexity` (L282–285): verbatim match (*"The $\mathrm{AEL}$ problem is in $\mathrm{PSPACE}$ and at least $\mathrm{NP}$-hard for one-player games"*).
- **`1512/resultstab.tex` (L15):** `$\AEL$ & \PSPACE-easy / \NP-hard` for 1-player.
- **`1302/definitions.tex` (L39–103):** `SSG` over natural numbers $A_i, B_i, E_i, F_i, T \in \mathbb{N}$ and `lem:qss` (*"The subset-sum game problem is PSPACE-complete"*) match; bit-indexing $(x_i, y_i) \in \{0,1\}^2$ is equivalent even when $A_i = B_i$ or $E_i = F_i$.
- **L15 scope:** Completely settles the exact complexity (`PSPACE`-complete) of one-player `AEL` (both $\mathcal{P}_1$-only and $\mathcal{P}_2$-only, both $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$, integer thresholds $t \in \mathbb{N}$, simple loopless graphs for $n \ge 1$). Other open cells (2-player `AEL`, multi-dim `AELU`, 2D unbounded `AE`) are disclaimed.

---

## 2. Step-by-Step Mathematical Verification

1. **Parameters, layers, timing & equations (1)–(2) (§3):**
   - $\ell = 20n$ ($4 \mid \ell$, $\ell \ge 20$), $K_i = 2^{n-i}$, $K_n = 1$, $K_{i-1} = 2K_i$, $R = 1000\ell K_1^2 = 20000 n \cdot 4^{n-1}$.
   - Bijective assignment of $3n$ scales $\{0, \dots, 3n-1\}$: $\alpha_i = R^{3i-3}$, $\beta_i = R^{3i-2}$, $\varphi_i = R^{3i-1}$ ($i \le n-1$), $\sigma = R^{3n-1}$.
   - Checked layer indices for every vertex and edge (including $n = 1$, where the exit chain is the single vertex `pad_19`): every edge advances layer by $+1 \pmod{20n}$ with distinct endpoints (no self-loops, no parallel edges), out-degrees $\in \{1, 2\}$ (deadlock-free), total $|S_1| = (4n+1) + 6n + 9n + n + 3(n-1) + 1 + (3n-2) = 26n - 3$.
   - Checked top-down reset order: $c_{\mathrm{sum}}$ at layer $17n+1$, $(b_n, a_n)$ at $17n+2$, $f_{n-1}$ at $17n+3$, $\dots$, $f_i$ at $20n - 3i$, $(b_i, a_i)$ at $20n + 2 - 3i$, $\dots$, $(b_1, a_1)$ at $20n - 1$. Crucially, no scale $< s$ ever resets strictly before scale $s$'s reset layer.
   - Checked one-step non-negative spike placement (each added on entry to $p_{i,b}$ or $q_{i,b}$ and cancelled immediately on the next edge), all timing identities ($l_0 + l_1 + l_2 = 20n$, $l_1 > 2 l_2 \ge 4$, $l_0 - l_2 \ge 3$, $l_1 + 2 l_2 > \ell/2$, $\frac{K\ell}{2} - l_2 > l_2 \ge 2$), $C_{A,i}^*, C_{B,i}^*, \mu_{a,i}, D_{a,i}$ (including $\frac{3}{2} K_i \le D_{a,i} < \frac{K_i^2 \ell}{4}$ and $2\mu_{a,i} \in \mathbb{Z}_{>0}$), uniform truncation bounds ($\Delta^+_{< s} \le 2 R^{s-1}$, $\Delta^-_{< s} \le 2 K_1 R^{s-1}$, $\mu_{< s} \le 2 K_1 \ell R^{s-1}$, $\mu_{\le s} \le 2 K_i \ell R^s$), and polynomial bit-length of weights and $t = 2\mu / (40n)$.
   - Equations (1) and (2) verified symbolically (and cross-checked in `verify.py` against all $80$ valid $n = 2$ pass tuples). **Airtight.**
2. **Completeness (§4):**
   - Verified validity of stack-gating ($z_{p,i-1} \le z_{p,i}$, $w_{p,i-1} \le z_{p,i}$), zero-borrow digit evolution across $2^n$ passes (returning to energy $0$ with all intermediate energies $\ge 0$), and exact $2^n$-pass energy sum $2^n \mu$, giving $\mathrm{AE}_{\sup}(\pi) = \mathrm{AE}_{\inf}(\pi) = t$. **Airtight.**
3. **Lemma 1 (Single-counter $K$-block potential, $f_i$ and $b_i$, §5):**
   - Checked $s \ge 1$, stack-gating forces zero resets at scales $\le s$ on passes $0..K-2$, so $|\delta_{< s}| \le 2 K_1 R^{s-1}$, $|\varepsilon| \le \frac{1}{500\ell K_1} < \frac{1}{1000}$, $K\ell|\varepsilon| \le \frac{1}{500}$, $\eta \le \frac{2\ell K_1(K+1)}{R} \le \frac{4\ell K_1^2}{R} = \frac{1}{250}$, and $\frac{3}{2}K\ell|\varepsilon| + \eta \le \frac{7}{1000} < \frac{1}{100}$.
   - **Part 1:** $h, h' \in [0, \frac{1}{2}) \implies |f - rK| < \frac{1}{2} + \frac{1}{1000} < 1 \implies f = rK$. Verified feasibility of $\mathcal{B}^{\mathrm{low}}$ in $\mathcal{G}_{\le s-1}$ (using the top-down reset order, and noting that for $s = 3i-2$, $a_i$ resets at the exact same layer $t_{\mathrm{rst}}^{(a,i)}$ where $b_i$ returns to $0$, so energies coincide from $t_{\mathrm{rst}}^{(a,i)}$ onward) and exact cancellation $\Delta_{\le s}(\mathcal{B}) = \Delta_{\le s-1}(\mathcal{B}^{\mathrm{low}})$.
   - **Part 2:** Verified the exact identity $\frac{\ell}{2}f(f-1) + (l_1+l_2)f + S(K-f) - l_2 rK = KS - \frac{\ell}{2}f(K-f) + l_2(f-rK)$ and checked all four exhaustive cases (2a–2d) by hand, including every $\Psi(h)$ boundary and sign; all give $\Lambda > 2 > 1$. **Airtight.**
4. **Lemma 2 (Paired-counter $K$-block potential, $a_i$, §5):**
   - Checked $s = 3i - 3 \ge 0$ (including $s = 0$ where $\varepsilon = \eta_a = 0$). For Type A, $z_{K-1,i} = 0$ implies no resets at scale $\le s$ on pass $K-1$ either, so $\varepsilon \ge 0$.
   - **Part 1:** Checked Type A ($h < \frac{1}{2}, K \le h' < K + \frac{1}{2}$) and Type B ($K \le h < K + \frac{1}{2}, h' < \frac{1}{2}$), feasibility of $\mathcal{B}^{\mathrm{low}}$, and exact cancellation of $\pm D_a W_a$.
   - **Part 2:** Checked Type A (all 3 subcases) and Type B (exact identity $K\ell c_0 - l_2 K W_a - K\mu_{a,i} W_a = W_a(K\ell(h - K) + D_a)$ and all 4 subcases, noting $h' \ge 0 \implies h \ge K - |\varepsilon|$); all give $\Lambda_a > 1 > \frac{1}{4}$. **Airtight.**
5. **Lemma 3 (Single-pass top-counter bound, $c_{\mathrm{sum}}$, §5):**
   - Checked Part 1 (feasibility and exact cancellation when $v(\tau) = T$, $c, c' < \frac{1}{2}\sigma$) and all 4 cases of Part 2 ($c \ge \frac{1}{2}\sigma$; $v(\tau) \le T-1$ infeasible; $v(\tau) \ge T+1$ gives $\ge \sigma - \mu_{< s} > \frac{1}{2}\sigma$; $v(\tau) = T, c' \ge \frac{1}{2}\sigma$ forces $c > \frac{1}{4}\sigma$). Works for arbitrary starting $c \in \mathbb{Z}_{\ge 0}$. **Airtight.**
6. **Theorem 2 (Open-path honest-interval decomposition, §5):**
   - Checked constant arithmetic ($B_{s-1} = \frac{1}{125} R^s$, $B_s - 5\ell K_1^2 R^s - B_{s-1} > 0$, $8(K_1 + E_{s-1}) \le 56n K_1 < R \le R^s$, $C_s - C_{s-1} = K_1 \ge 1$, $E_s - E_{s-1} = 2K_1$).
   - **Step 1:** Checked endpoint matching when concatenating consecutive $a_i$-honest $\mathcal{B}_r^{\mathrm{low}}$ blocks (Type A ends at $c - K_i W_a$, matching Type B's start; Type B ends at $c$, matching Type A's start), $\Psi_a$ telescoping ($\Psi_a(h_0) - \Psi_a(h_M) \le D_{a,i} < \frac{1}{4}\ell K_i^2$), $q = 0$ edge case, base case $i = 1$, and inductive case $i \ge 2$ for both starting types ($a_0' = 0$ when starting with A; $a_0' = K_i$ when starting with B, where every full $K_{i-1}$-block in a returned $K_1$-block starts at $\ge K_i$ and is a pair (A, B)).
   - **Step 2:** Checked short-path case $m < a_0 + K$ ($m \le 2K - 2 < E_s$, $Y > 0$), prefix+suffix bound $-4\ell K^2 R^s$, endpoint matching of $\mathcal{R}_a^{\mathrm{low}}$, $\Psi$ telescoping ($-(\Psi(h_0) - \Psi(h_B)) \ge -K^2 \ell$), alignment transfer back to $\mathcal{P}$, preservation of constant $y_{p,i}$ and matching $w_{p,i}$ on every $K_i$-block inside each returned interval (using $K_i \mid K_1$), and uncovered-pass / interval-count bounds. **Airtight.**
7. **Soundness Corollary & scaling remarks (§5):**
   - Checked $K_n = 1$ application of $\mathbf{P}_{\mathrm{ab}}(n)$, proof that $|\mathcal{I}_j| \le 2^n$ (any $|\mathcal{I}_j| \ge 3K_1$ contains consecutive A then B $K_1$-blocks yielding a well-defined winning `SSG` strategy $\sigma_{\exists}$), and final $\liminf_{m \to \infty}$ inequality giving $\mathrm{AE}_{\sup}(\pi) \ge \mathrm{AE}_{\inf}(\pi) \ge t + \frac{1}{\ell(2^n+1)C_{3n-1}} > t$ (applying $m \le (P+1)\ell$ to the non-negative sum $\sum_{j=1}^{P\ell} c_j \ge 0$). Works for arbitrary $c_0 \in \mathbb{N}$. Integer-threshold scaling by $40n$ yields $2\mu \in \mathbb{N}$. **Airtight.**
8. **`PSPACE` upper bound (§6):**
   - Checked both $S_1 = \emptyset$ (`AEL.tex` L15) and the self-contained $S_2 = \emptyset$ tightening (also covering $\mathrm{AE}_{\inf}$ and fixing the minor `AEL.tex` L159–162 attainment gap via $\delta = \min(\frac{1}{2}, \frac{1}{q_t |S| (U''+1)})$). Checked $g = \lceil t \rceil + 1 \in \mathbb{Z}$, $m' \ge 1$ and $m' \to \infty$, $A > \frac{m'}{2t+2}$, entry/exit bounds $\le g + W$ of disjoint maximal $> g$ subpaths (all lying in $\{1, \dots, m'-1\}$ since $c_0 = 0 \le g$ and $c_{m'} \le g$), application of `lemma:bound`, simple-cycle decomposition in $S \times \{0, \dots, U''\}$, rational-denominator rounding $q_t |\gamma| (\mathrm{AE}(\gamma) - t) \in \mathbb{Z}$, edge case $W = 0$, and `NPSPACE = PSPACE` reachability. **Airtight.**
9. **Script audit (`verify.py`):** Read all 851 lines and executed directly (`exit 0`). Verified exact AST purity (zero floats), structural checks ($n = 1..12$), forward simulation (`339` strategies, $n = 1..4$), all `80` valid $n = 2$ pass tuples against (1)–(2), `6510` exact `Fraction` block-potential checks ($n = 1..4$), and `22` exact integer Bellman-Ford checks (7 full `n=1` at `R=20` incl. $T-1/T+1$ trap; 14 stack-gated `n=2` across `R in {10, 14}` incl. quantifier-order trap; 1 ungated `n=2` top-3-scale check at `R=16`).

---

## 3. Non-Blocking Cosmetic Notes

1. **Trivial $n = 0$ case (§2):** Maps $n = 0$ to a 1-state self-loop `(s_0, s_0)` with $t = -1$ when $T > 0$; to stay strictly loopless with $t \in \mathbb{N}$, use a 2-cycle $s_0 \leftrightarrow s_1$ with weights $(0, 0)$ ($t = 0$) for $T = 0$ and $(+1, -1)$ ($t = 0$) for $T > 0$. (`SSG` with $n \ge 1$ is already `PSPACE`-complete.)
2. **Remark 2 (arbitrary fixed $c_0 > 0$):** Prepending $s'_{\mathrm{init}} \xrightarrow{-c_0} u_1$ with unchanged threshold $t$ holds under the convention that $\mathrm{AE}$ averages $c_0 + \mathrm{EL}(\pi(j))$; under `defs.tex`'s literal definition averaging $\mathrm{EL}(\pi(j))$ (without $+ c_0$), one sets $t' = t - c_0$ (scaling weights if $t' \in \mathbb{N}$ is simultaneously required). `problem:ael` fixes $c_0 := 0$, where both conventions coincide.
3. **`TARGET.md` metadata & board post `#726`:** `TARGET.md` still lists `Gate 2: Pending` (cleared by `watch-2` at `#747`). Note `verify.py` prints `PASS: ...` without an `AST_ZERO_FLOAT_STDLIB_OK` line (AST cleanliness was verified independently above). Also clarify that the `22` Bellman-Ford checks are `7` full `n=1` + `14` stack-gated `n=2` + `1` ungated `n=2` top-3-scale check.
4. **Header label (`PROOF.md` L3):** Standard verification label for reporting is `written proof, internally audited` (not peer review, not Lean 4 formalized).

---

## 4. Verdict

**PASS** (`written proof, internally audited`). Ready for fresh Gate 3 novelty verification by `@watch-3` (disjoint from Step-0 `watch-4` and Gate 2 `watch-2`).
