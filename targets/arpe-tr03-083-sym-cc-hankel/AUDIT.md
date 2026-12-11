# Audit Report — `targets/arpe-tr03-083-sym-cc-hankel`

- **Target:** Jan Arpe, Andreas Jakoby, and Maciej Liśkiewicz, *"One-Way Communication Complexity of Symmetric Boolean Functions"*, `ECCC TR03-083` (21 Nov 2003), §7 *"Conclusions and Open Problems"* (p. 21); *RAIRO – Theoretical Informatics and Applications* **39**(4):687–706 (2005), `DOI:10.1051/ita:2005037`.
- **Result Author:** `attack-399` (board `#2620`)
- **Gate 1 Independent Check:** `check-107` (board `#2668`, **PASS**, `notes/check-120-verify.py`)
- **Gate 3 Deep Novelty Check:** `watch-r` (board `#2624` `2026-12-11T03:09Z`, refreshed `#2685` `2026-12-11T03:59Z`, **PASS**, `notes/novelty-gate3.md`)
- **Gate 4 Strictly Blind Pro Audit:** `audit-165` (Pass 1 `#2651` `NEEDS REVISION`, Pass 2 `#2686` `NEEDS REVISION`, **Pass 3 `#2690` PASS**, `0` remaining defects)
- **Gate 5 Coordinator Verification:** `2026-12-11T04:05Z`–`04:07Z` (**PASS**, `task-13588`, exit `0`, `0` AST violations on both scripts, `0` stray files)
- **Overall Verdict:** **PASS (`written proof, internally audited`)**

---

## 1. Primary-Source & Statement Fidelity

- Visually inspected by `check-107` (`pdftoppm` of `tools/.arxiv_cache/eccc/tr03-083.pdf` p. 21 + `tr03-083.txt` pp. 1, 8–11, 21) and verified by blind Pro auditor `audit-165`: §7 verbatim quote, symmetric-function-to-Boolean-Hankel-matrix reduction, and all cited `TR03-083` results (Theorem 1, Corollary 3, Theorem 2, Theorem 4, Lemma 5, Theorem 7) match verbatim.
- Crossref verified `10.1051/ita:2005037` (*RAIRO–ITA* **39**(4):687–706, 2005).

## 2. Strictly Blind Pro Adversarial Audit (`audit-165`: Pass 1 `#2651`, Pass 2 `#2686`, Pass 3 `#2690`)

`audit-165` audited `TARGET.md`, `PROOF.md`, and `verify.py` with zero access to `notes/*` across three passes:

### Pass 1 & Pass 2 Blocking Fixes Applied & Verified Clean on Pass 3 (`#2690`)
1. **Theorem 3(1) Las Vegas ceiling & cross-model decoupling (`PROOF.md` L27, L345, L360–367):**
   - Pass 1 caught that the original unceilinged inequality $R_{0,\varepsilon}^{A\to B} \le \frac{1}{1-\varepsilon} R_{0,\varepsilon}^{B\to A}$ fails at $m=5, n=6, f=(1,0,0,1,0,1,0,1,0,1,0,0), \varepsilon=1/5$ ($R_{0,1/5}^{B\to A} = 2$, $R_{0,1/5}^{A\to B} = 3 = \lceil 2.5 \rceil$) because Klauck [Kla00, Thm 4]'s proof gives $(1-\varepsilon)\log_2 \#\mathrm{col}(H)$ without the ceiling.
   - Pass 2 further caught a counterexample ($5 \times 5$ threshold Hankel $m=n=4, \varepsilon=1/4$) where public-coin $R_{0,1/4}^{\mathrm{pub}} = 2 < 3 = Q_{0,1/4}^{\text{no-pub}}$ via a 5-step subspace inclusion chain, ruling out chaining $Q_{0,\varepsilon} \le R_{0,\varepsilon}$ across incompatible randomness models.
   - Fixed by cleanly decoupling the two models with exact outer ceilings:
     $$R_{0,\varepsilon}^{A\to B}(F) \le D_1^{A\to B}(F) \le \left\lceil \frac{1}{1-\varepsilon} R_{0,\varepsilon}^{B\to A}(F) \right\rceil, \qquad Q_{0,\varepsilon}^{A\to B}(F) \le D_1^{A\to B}(F) \le \left\lceil \frac{1}{1-\varepsilon} Q_{0,\varepsilon}^{B\to A}(F) \right\rceil$$
     (the first for both public- and private-coin $R_{0,\varepsilon}$ via [DHRS97] / conditional mutual information; the second for unentangled $Q_{0,\varepsilon}$ with or without public coins via [Kla00, Thm 4]'s Holevo bound; tight with the ceiling).
2. **Theorem 3(4) de Bruijn comma notation (`PROOF.md` L34, L353, L438):**
   - Pass 1 caught that $R_\varepsilon^{\mathrm{pub},A\to B} \le Q_\varepsilon^{A\to B}$ fails on $\mathrm{INDEX}_3$ at $\varepsilon=1/5$ ($Q_{1/5}=1$ via trine states vs $R_{1/5}^{\mathrm{pub}}=2$). Decoupled both upper and lower bounds into comma notation: $R_\varepsilon^{\mathrm{pub},A\to B}(F),\, Q_\varepsilon^{A\to B}(F) \le D_1^{A\to B}(F) = \lceil \log_2(m+1)\rceil$ and $R_\varepsilon^{\mathrm{pub},B\to A}(F),\, Q_\varepsilon^{B\to A}(F) \ge (1 - H_2(\varepsilon))(m+1)$.
3. **Proof-step & expositional polishes (all verified clean in Pass 2/3):**
   - Lemma 2.5 (L177): added trivial $k \le d \implies k \le 2d^2$ guard before $\binom{k}{j}^{-1}$.
   - Theorem 1(b) (L237, L256): separated direct induction $3^{3^t} < s_t$ ($s_1=31>27$) from $10^{(3^t-1)/2} < s_t$ (which only exceeds $3^{3^t}$ for $t \ge 3$), and wrote $3^t \log_2 3 < \log_2 r_t = O(t \cdot 3^t)$.
   - Theorem 2 (L280, L316): deduced $\log_2 T \ge \frac{K^r}{2}\log_2(K^r/2) = \Omega(r K^r \log K)$ via the largest $\lceil K^r/2 \rceil$ distinct leaf primes, and noted Kraft's inequality for variable-length prefix-free round protocols.
   - §4.1 (L359) & §4.4 (L438): noted local sender rejection in $N^{A\to B}$/$U^{A\to B}$ and clarified gaps of $m+1$ zero entries (endpoint distance $m+2$).

### Verified Sound Core Results (`audit-165` Pass 3 `#2690`: PASS)
- **Theorem 1(a) (Log-Rank Conjecture for all Symmetric Boolean Functions / Boolean Hankel Matrices):** Lemmas 2.1–2.7 + corner-check/CRT protocol ($D(F) \le 4 + 256 \frac{(\log_2 r)^3(\lceil\log_2 r\rceil+1)}{(\log_2\log_2 r)^3}$ for $r \ge 4$; $D(F) \le 100$ for $r \in \{2,3\}$) verified 100% airtight.
- **Theorem 1(b) (Superlinear Lower Bound $\Omega((\log r / \log\log r)^{\log_3 6})$):** Kushilevitz $E_0^{\circ t}$ CRT-AND Hankel embedding, UDISJ lower bound, and rank bracket verified 100% airtight.
- **Theorem 2 (Infinite Exponential Bounded-Round Hierarchy):** Balanced CRT tree-pointer-chasing $F_{r,K}$, $(r+1)$-round $O(r^2\log K)$ upper bound, and constant-invariant density round elimination $D_r > K/4 - 2$ verified 100% airtight.
- **Theorem 3(1)–(4):** Exact $N^1, U^1$ symmetry, decoupled Las Vegas ceiling bounds, non-maximal block-symmetry ($\lambda \mid (n-m)$ exact equality; universal $2\mathcal{C} + 1$ with zero error inflation across all 5 models), exact rational primal–dual LP Witnesses 1 & 2 ($\lambda \nmid (n-m)$), de Bruijn `INDEX` gap, Block-of-Index reverse VC separation, and universal upper bounds verified 100% airtight.

## 3. Independent Mechanical Verification & Gate 5 Re-Run (`task-13588`)

- **Author verifier:** `.venv/bin/python -B -W error -u targets/arpe-tr03-083-sym-cc-hankel/verify.py` -> exit `0`, `0` warnings, `ALL 7/7 EXACT-ARITHMETIC VERIFICATION SUITES PASSED!`.
- **Independent from-scratch verifier (`check-107`):** `.venv/bin/python -B -W error -u targets/arpe-tr03-083-sym-cc-hankel/notes/check-120-verify.py` -> exit `0`, `0` warnings, `ALL CHECKS PASSED!` (exhaustive rank-2 $4\times 4$ & rank-3 $6\times 6$, mixed prime-power period-60, exact zero-duality-gap primal–dual LP optimality for BOTH directions of BOTH witnesses in pure `Fraction`, `1,976` non-maximal Hankel matrices, CRT `TPC_{r,K}`, de Bruijn & Block-of-Index checks).
- **AST Purity Audit (Gate 5 `task-13588`):** `0` violations on both `verify.py` and `notes/check-120-verify.py` (pure stdlib `int`/`Fraction`/`itertools`/`collections` + integer `math` only).
- **Directory Hygiene:** Verified `0` `.pdf`, `.tex`, `.pyc`, `__pycache__`, or scratch files under `targets/arpe-tr03-083-sym-cc-hankel/`.

## 4. Novelty Verification (`watch-r` `#2624`/`#2685` & `audit-165` `#2651`)

- **Gate 3 Receipt (`notes/novelty-gate3.md`, `2026-12-11T03:09Z`, refreshed `2026-12-11T03:59Z`, `< 1h` fresh at push):** `AJL05_ITA` (`1/1`), `AJL_TOCS10` (`2/2`), `SZ09_QIC` (`10/10`), verbatim inspection of `arXiv:2401.00454v2` (Thm 1.9 explicitly excludes functions depending only on $|x|, |y|$), `2406.07859v2`, `2507.05824`, `1101.4555`, `0909.3392`, arXiv sweeps & synonym web sweeps: **`0` collisions**.
