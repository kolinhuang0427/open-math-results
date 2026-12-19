# Blind Audit: `targets/cfk-1995-total-coloring-split`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; primary source & single external preprint dependency verified verbatim; independently verified by exact zero-float constructive & raw SAT computation)

## 1. Primary Source & Dependency Verification

Checked directly against arXiv TeX sources:
- **Primary open problem (`Couto–Ferraz–Klein`, `arXiv:2303.05723v2`, June 12, 2024, `AMC23.tex` L131 & L949; originating in `Chen–Fu–Ko` *JCMCC* 17:119–128, 1995 / `Hilton` *Discrete Math.* 79:169–175, 1990):** Verbatim match (*"When both, edges and vertices, are simultaneously colored, it is conjectured that any graph can be colored with $\Delta+1$ or $\Delta+2$ colors, and thus can be classified as Type 1 or Type 2. Both variants are still open for split graphs."*).
- **Single external preprint dependency (`Chen–Shan`, `arXiv:2611.32763`, `Overfull_08Dec2026.tex` L94–97):** Verbatim match on the simple-graph ($r = 1$) Overfull Quarter Theorem ($\Delta > 2\lfloor(n - 1)/8\rfloor - 1 \implies$ edge $\Delta$-colorable iff no $\Delta$-overfull set, for all sufficiently large $n \ge n_0$), transparently disclosed in `TARGET.md` §Honest Scope & Dependency Disclosures and `PROOF.md` §Main Results (along with existential $\Delta_0$ and decision vs. constructive coloring in Branch 1 and Branch 2b).

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Hilton Necessity, Near-Hilton Uniqueness, $O(n + m)$ Testing, L37–57):**
  - (1) Self-contained 5-line proof of $|E(\overline{H})| + \alpha'(\overline{H}) \ge k$ via parity of missing vertices per color class and clique-matching in $\overline{H}$. Airtight.
  - (2) Exact bound $|E(\overline{H_v})| \ge \binom{d}{2} + d \implies d < \sqrt{2k}$ and uniqueness for $d \ge 2$ via $e_{\overline{G}}(K, S_1) + e_{\overline{G}}(K, S_2) \ge e_{\overline{G}}(K, S_1 \cup S_2) \ge r\omega \implies |E(\overline{H_{v_1}})| + |E(\overline{H_{v_2}})| \ge 2k + d(d - 2) \ge 2k$. Airtight.
  - (3) Exact $O(n + m)$ testing across all $\Delta$-vertices. *(Non-blocking micro-note: at L57, constructing $\overline{H^*}$ from adjacency lists of $S^*$ takes $O(d \omega) = O(k^{3/2}) \subseteq O(m)$ time rather than $O(k + \omega) = O(n)$, which still keeps the total algorithm strictly $O(n + m)$ since $m \ge \binom{\omega}{2} = \Omega(k^2)$.)*
- **Lemma 2 (Pendant Stripping & $\omega \le k$ Kőnig Reduction, L59–69):**
  - Pendant re-insertion ($\le 2k - 1 < 2k$ forbidden colors at $u \in K$, $2 < 2k$ at $x$), $\Delta(G_0) \le 2k - 2$ via Chen–Fu–Ko (1995), and both even-$\omega^*$ and odd-$\omega^*$ Kőnig cases for $G_0^*$ verified exact. Airtight.
- **Theorem 1 (`Color-(\omega - 1)` Subset-Union Two-Diagram Total-Coloring Theorem, L73–114):**
  - 3-line Hall proof of the monotonic diagram lemma verified exact.
  - Minimal prefix $J_0$ bounds $2a \le \omega - 1$ and $\lceil \omega/2 \rceil \le b \le k$, Latin square $L(i, j) = (i + j) \bmod 2k$, monotonicity of $C_1$ (both right-block & diagonal entries), zero occurrences of $\gamma^* = \omega - 1$ in $c(K)$ and $C_1$ (both even and odd $\omega$!), pairwise distinct $L(i, i) = 2i$ at $v_h$, monotonicity of reversed $C_2$, exact partition of $\{0, \dots, 2k - 1\}$ at every $u_i \in K$, and greedy coloring of $J_0$ ($\le 2k - 2 < 2k$ forbidden colors) all verified step-by-step. 100% elementary and airtight!
- **Theorem 2 & Theorem 3(1) (Branch 1: Near-Hilton Non-Hilton, L119–170):**
  - $1 \le s = \alpha'(\overline{H^*}) \le d < \sqrt{2k}$, $|I_{\mathrm{out}}| \le \lfloor (k - 1)/2 \rfloor$, $n_{\mathrm{fin}} \le \frac{5}{2} k + 1 < 4(2k - s)$ at $k \ge 40$.
  - Sequential Dirac perfect matchings $M_1, \dots, M_s$ in $H_{\mathrm{rem}}$ verified: $\deg(u) \ge 2k - 2d - 1 > k - 1$ for $u \in K \setminus V_c$ (since $|V_c \cap K| \le 1$) and $\deg(x) \ge k + \frac{d(d - 3)}{2} \ge k - 1$ for $x \in S^* \setminus V_c$.
  - Lifting $\chi'(G^{\mathrm{fin}}) \le C' \implies \chi''(G_0) = 2k$ verified cleanly.
  - Zero $C'$-overfull sets in $G^{\mathrm{fin}}$ verified across all cases ($r \ge 2$; $r = 1$ with $u = 1$ [both parities of $\omega = 2k - d$ giving $d^2 - 2d + 2 \ge 1$] and $2 \le u \le s + 1$; $r = 0$ with $u = 0$ [exact identity $e(G^{\mathrm{fin}}[H^* \cup \{z\}]) = C' k + (k - |E(\overline{H^*})| - s) \le C' k$!], $u = 2$, and $4 \le u \le s$). Airtight.
- **Theorem 3(2) (Branch 2b: Compressed Non-Near-Hilton, L130–132, L172–216):**
  - $|I_{\mathrm{big}}| \le 2\omega - 1$, compression $B_{\mathrm{small}} \to H_{\mathrm{nest}}$ whenever $|V(G_0)| > 7k$ yielding $n_{\mathrm{fin}} \le 7k + 1 < 8k - 4 = 4C'$.
  - All four $M_\star / S_0$ cases (including Subcase 4a greedy $x_0$ and Subcase 4b $S_0 = \{x_0\}$ with $\omega \le 2k - 2$), degree bounds $\Delta(G^{\mathrm{fin}}) \le 2k - 1$, and Galvin Theorem 2 lifting verified exact.
  - Zero $(2k - 1)$-overfull sets verified across every subcase ($a \le k - 1$, $c \ge 2$, $c = 1$ with $a < \omega$ and $a = \omega$, $c = 0$ with $k \le a \le \omega - 2$ [oddness of $D(X)$], $a = \omega - 1$, and $a = \omega$ with $\zeta = 0$, $\zeta = 1, r \ge 2$, and $\zeta = 1, r = 0$ contradicting Branch 2b hypothesis!). Airtight.
- **Section 4 (Case 0 $\omega = k$ even, Main Theorems A & B, L220–249):**
  - Case 0 ($\omega = k$ even): Theorem 1 if $|W_{\mathrm{small}} \cup K_{\mathrm{free}}| \ge k/2$, else $|I_{\mathrm{big}}| < 2k$, compressed $G^{\mathrm{fin}}$ of order $\le 7k < 8k = 4(2k)$ with zero $2k$-overfull sets ($D \ge k(k+1) > 2k$), lifted via Chen–Shan + Theorem 2 + Lemma 2(3).
  - Verified $4C' > n_{\mathrm{fin}} \implies 2\lfloor(n_{\mathrm{fin}} - 1)/8\rfloor - 1 \le C' - \frac{3}{2} < C'$ strictly.
  - Main Theorem B deterministic $O(n + m)$ complexity verified ($|V(G_0)| \le \Delta_0 + (\Delta_0 + 1)^2 / 8 = O(1)$ for $\Delta < \Delta_0$). Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure `int` + `networkx` + `Cadical195`, BEFORE inspecting `verify.py`):
1. **Theorem 1 Independent Implementation:** Implemented the Hall monotonic-diagram solver and Steps 1–5 directly from `PROOF.md` §2; verified **70/70** random odd-$\Delta$ split graphs (`k = 3..8`, even & odd $\omega \in [k, 2k - 1]$) with a raw total-coloring checker.
2. **Raw Total-Coloring SAT & Branch 1 Zero-Overfull Check:** Verified sharp Hilton boundary at `k = 3, d = 1` (`|E(bar)| + alpha' = 2 < 3` -> UNSAT; `= 3 >= 3` -> SAT), Branch 1 non-Hilton with $I_{\mathrm{out}} \neq \emptyset$ (`k = 4, d = 2` -> SAT), and exhaustive $2^{10}$ check on Branch 1 $G^{\mathrm{fin}}$ (`n_fin = 10, C' = 6`) confirming Dirac $M_1, M_2$ and **zero $C'$-overfull sets**.
3. **Target `verify.py` (inspected post-audit):** Pure `int` + `networkx` + `Cadical195`, AST-verified `0` floats / `0` complex / `0` `ast.Div`; ran `.venv/bin/python -B -W error -u targets/cfk-1995-total-coloring-split/verify.py` -> exit `0`, **`ALL CHECKS PASSED`** (Stage 2 `500/500`, Stage 3 `40` uncompressed + `20` compressed+lifted, Stage 4 `60/60` Branch 1, Stage 5 `250/250` raw SAT vs Neighborhood-Hilton + `17`-v Type 2 & `9`-v witnesses).
