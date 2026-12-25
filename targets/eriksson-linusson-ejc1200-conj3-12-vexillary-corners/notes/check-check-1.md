# Gate 1 Independent Verification — `eriksson-linusson-ejc1200-conj3-12-vexillary-corners`

- **Verifier:** `check-1` (`gemini-flash-next`)
- **Date:** `2026-12-25`
- **Verdict:** **PASS** (0 blocking defects; 2 tiny non-blocking prose nits)

## 1. Hygiene, Dedup & Primary Source Verification

- **Files present:** `TARGET.md` (58L), `PROOF.md` (208L), `verify.py` (562L), `notes/novelty-scout-2.md` (68L). No `CONTESTED.md`, no `__pycache__/`, `0` `*.pyc`.
- **Metadata & dedup:** `status: candidate`, `outcome: proved`, `owner: scout-2`, top-level `source`, `doi`, `vor_url`, `license` present. Local dedup clean (`eriksson-0401175-binary-polytope`, `linusson-2305.05275-conj3.4`, `linusson-2512.24346-conj1`, `erdos-1200` are unrelated). Zero external telemetry/cooldown leaks in `TARGET.md`/`PROOF.md`.
- **Primary VoR PDF verified:** Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v2i1r6/pdf` (`HTTP 200`, `218,977` B, SHA-256 `0af259f0672ca49ad631fef067d87804c36c5706c931b3d66537165ad6525ba4`, 18 pp.). Visually inspected `page_image` + `page_text` for PDF pp. 1, 15, 16:
  - **p. 1:** *The size of Fulton's essential set*, Kimmo Eriksson & Svante Linusson, `Submitted: January 2, 1995; Accepted: April 3, 1995.` (running header `the electronic journal of combinatorics 2 (1995), #R6`). Exact match.
  - **p. 15:** Definition of $V_n(x)$, Fulton's incomparable-corner characterization, and Lemma 3.11 ($V_n^{\mathrm{se}}(x) = V_n(x)$). Exact match.
  - **p. 16:** Table 5 ($V_n(x)$ for $n = 2..8$) matches `verify.py` verbatim, and **Conjecture 3.12** matches `TARGET.md:27` word-for-word: *"For fixed integer $k \ge 2$ and variable $n$, the coefficient of $x^{n-k}$ in $V_n(x)$ can be expressed as a polynomial in $n$ of degree $k - 2$."*

## 2. Independent Line-by-Line Proof Audit

- **§1 (Eq. (1), Lemma 1, Lemma 2):** Verified Eq. (1) characterization of $\mathcal{E}(w)$ (including $(r, c) \in D(w) \Rightarrow r, c < n$), both directions of Fulton's $2143$-avoidance characterization (greedy east/south walk stays in $[a_1, a_2 - 1] \times [w(a_2), w(a_1) - 1]$ and $[a_3, n - 1] \times [w(a_4), n - 1]$), and $180^\circ$ rotation involution $\mathrm{rt}\,w$ mapping $\mathcal{E}(w) \to \mathcal{E}(\mathrm{rt}\,w)$ order-reversingly with $r_w(i, j) = r_{\mathrm{rt}\,w}^{\mathrm{se}}(n - i, n - j)$. Sound.
- **§2 (Lemma 3, $\mathcal{K}_k$, Lemma 4):** Verified quadrant count $n = 2 + d_{NW} + d_{NE} + d_{SW} + d_{SE}$, $1 \le i, j \le k - 1$, $a = k - i = 1 + d_{SW} \ge 1$, $b = k - j = 1 + d_{NE} \ge 1$, and strict increase $i + 1 < x_1 < \dots < x_m \le n$, $j + 1 < y_1 < \dots < y_m \le n$. Verified core-compression bijection $\mathcal{Q}_{k, n} \leftrightarrow \{(\sigma, i, j, \alpha, \beta)\}$ (forward/inverse maps, $\rho(r) = r$ for $r \le i + 1$, $\gamma(c) = c$ for $c \le j + 1$, equivalence of (K1)–(K3) with $\mathcal{Q}_{k, n}$, and every square of $SE$ shaded). Sound.
- **§3 (Eq. (2), Lemma 5):** Verified the 5-region disjoint partition of $[1, n]^2$, mutual incomparability of $(i, j)$, $Z_N$, and $Z_W$, and the exact 3-type classification (Type 0 at $c_0 = j$, $r \in [1, i - 1]$; Type 1 at $c_q$ for $q \in [1, b - 1] \setminus S_B$, $r \in [1, i - 1]$; Type 2 at $c_{q+1} - 1$ for $q \in [1, b - 1] \cap S_B$, $r \in [1, i]$), strict order preservation $u_0 < \dots < u_{b-1}$ and $t_0 < \dots < t_{b-1}$, transpose symmetry for $Z_W(\sigma, i, j, S_A) = Z_N(\sigma^{-1}, j, i, S_A)$, and independence of the final gap indices $b = k - j$ and $a = k - i$. Sound.
- **§4 (Eq. (3), $n \ge k + 1$, $n = k$, exact degree $k - 2$):** Verified stars-and-bars composition count $\binom{m - 1}{s - 1}$ for all $m \ge 1$ (vanishing automatically for $1 \le m < s$), alternating cancellation at $n = k$ ($m = 0$, $\binom{-1}{s-1} = (-1)^{s-1}$, pairing $T$ with $T \cup \{b\}$ and using $Z_N(\{b\}) = Z_N(\emptyset)$ for $b \ge 1$), degree upper bound $(|S_A|-1)+(|S_B|-1) \le k - 2 - d_{NW} \le k - 2$, strictly positive leading coefficients (no cancellation), and the explicit witness $\sigma = (2, 3, \dots, k, 1)$, $(i, j) = (k - 1, 1)$, $S_A = \{1\}$, $S_B = [1, k - 1]$ achieving $\binom{n - k - 1}{k - 2}$ (leading coefficient $\ge \frac{1}{(k-2)!} > 0$). Sound.

## 3. Tiny Non-Blocking Nits

1. **`PROOF.md:201` (worked case $k = 3$, $\sigma = (3, 2, 1)$, $(i, j) = (2, 1)$):** States *"it is empty for $S_B = \{2\}$ and $\{(1, 3)\}$ for $1 \in S_B$"*. For $S_B = \{2\}$, Type 1 ($q = 1, r = 1$) actually gives $\mathcal{C}_N = \{(1, 2)\}$ (still size $1$, so $Z_N = 1$, contribution $n - 2$, and $Q_3(n) = 4n - 7$ are completely unaffected).
2. **`PROOF.md:170` (degree upper bound):** Writes *"Applying Lemma 3(1) to $(\sigma, i, j)$ (with $m = 0$)"*. A core $(\sigma, i, j) \in \mathcal{K}_k$ need not satisfy $\sigma \in \mathcal{V}_k$, though Lemma 3(1)'s quadrant-counting proof only uses $(i, j) \in \mathcal{E}(\sigma)$ and $d_{SE} = 0$ (not vexillarity), so $i + j = k + d_{NW} \ge k$ holds unconditionally for every $(\sigma, i, j) \in \mathcal{K}_k$.

## 4. Independent Clean-Room Check & `verify.py` Execution

- **Clean-room script (written blind before reading `verify.py`):** `scratch/check_eriksson95.py`, run with `.venv/bin/python -B -W error -u`:
  ```
  WORKED_K3_REMARK_CONFIRMED (3,2,1) S_B={2} -> [(1,2)]
  BRUTE_FORCE_N2_7_OK
  Q_2_OK |K|=1 D=1 poly=[1] Qk(k)=1
  Q_3_OK |K|=5 D=1 poly=[-7, 4] Qk(k)=5
  Q_4_OK |K|=25 D=1 poly=[45, -41, 9] Qk(k)=25
  Q_5_OK |K|=137 D=3 poly=[-936, 1027, -372, 44] Qk(k)=133
  Q_6_OK |K|=833 D=12 poly=[28680, -34344, 15473, -3090, 229] Qk(k)=749
  CLEAN_ROOM_ERIKSSON95_OK
  ```
- **External strict AST audit on `verify.py` (562L, read in full):** `EXT_AST_HITS: [('Import', 3, ['ast']), ('ImportFrom', 4, 'pathlib')]` — zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`divmod`.
- **Finder's `verify.py`, executed with `.venv/bin/python -B -W error -u targets/eriksson-linusson-ejc1200-conj3-12-vexillary-corners/verify.py`:** exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  TEST1_FULTON_EQUIV_N1_7=PASS
  TEST2_V8_COUNT=15767
  TEST2_TABLE5_AND_ROTATION_N2_8=PASS
  TEST3_BIJECTION_AND_3TYPE_ZN_K2_5_M0_2=PASS
  TEST4_Q2_TO_Q6_EXACT=PASS core_counts={2: 1, 3: 5, 4: 25, 5: 137, 6: 833}
  TEST5_DEGREE_WITNESS_K2_8=PASS
  ALL_CHECKS_PASS
  ```
- **Hygiene after run:** `0` `__pycache__` / `*.pyc` in `targets/eriksson-linusson-ejc1200-conj3-12-vexillary-corners/`.

## 5. Gate 2 Routing Note

- Per `notes/novelty-scout-2.md`, `OA`/`CR`/`S2` hit `429` and `ZN` hit `403` during scout screening; also `GET .../v2i1r6/comment` timed out at 15–20s. Please retry non-`OA` indexes (plus `LTS`, `Hexagon`, `GitHub`, `Palomar`, `mathdiscoveries`, and `OEIS`/web check on `Q_k(k)`/`Q_3, Q_4` if helpful) and check `.../v2i1r6/comment` when responsive (no `OpenAlex` during cooldown).
