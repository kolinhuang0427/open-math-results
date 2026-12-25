# Gate 1 Independent Verification — `cabello-ejc536-dbea-diam-k`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects; 0 nits)
- **Date (UTC):** `2026-12-25`

## 1. Files, Dedup, and Hygiene

- Directory contains `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-audit-1.md`; no `CONTESTED.md`, no `__pycache__/`, and no `*.pyc` files.
- Local dedup clean (no other target for Cabello–Lukšič 2011 / `10.37236/536` / `DBEA` in `targets/`, `INDEX.md`, or `RESULTS.md`).
- Hygiene grep across `TARGET.md` and `PROOF.md` clean (only bare YAML `owner: audit-1` in `TARGET.md:4`; `status: candidate`, top-level `source`/`doi`/`vor_url`/`license`, `## Scope and Non-Claims`, relative links only, zero internal novelty/rate-limit/pipeline leaks).

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v18i1p49/pdf` (10 pp., PDF 1.4).
- **Metadata verified:** Sergio Cabello and Primož Lukšič, *"The complexity of obtaining a distance-balanced graph"*, *Electron. J. Combin.* **18** (2011), `#P49`, pp. 1–10 (`doi:10.37236/536`, MSC `05C12`, Diamond OA author-retained copyright). VoR p. 1 dates: Submitted Jul 20, 2010; Accepted Feb 18, 2011; Published Feb 28, 2011. Exact match.
- **Verbatim check (pp. 1–4, 8–9; p. 9 visually verified via `page_image` at high resolution):**
  - Self-median equivalence (p. 2), DDR equivalence (p. 2), `DBEA` / `STRONG-DBEA` definitions (p. 3), Theorem 2.2 (diam. 2 in P, p. 4), Theorem 3.2 & Corollary 3.3 (diam. 3 NP-complete, p. 8), and **Section 4, Bullet 1 (p. 9)** (*"Is DBEA NP-hard for graphs of diameter 4? More generally, we conjecture that, for every constant $k \neq 1, 2$, the problem DBEA is NP-hard for graphs of diameter $k$."*) all match verbatim.
  - Note on $D = 0, 1$ ($K_1$ and $K_n$, trivially DDR) and $D = 2$ (in P by Thm. 2.2) matches the paper accurately.

## 3. Hand Audit of `PROOF.md`

- **NP membership & `Dom3` normalization:** Budget bounds $b < 0$ / $b \ge \binom{|V|}{2} - |E|$, $O(|V|^3)$ BFS verification, Lemma 0 (Ore's bound via spanning-forest 2-coloring), and constant-size diameter-$D$ gadgets $(C_{2D}, 0)$ (DDR, diam. $D$ for $D \ge 3$) and $(P_{D+1}, 0)$ ($d(v_0)-d(v_1) = D-1 \ge 2$, diam. $D$) cover all cases $n = 4$, $k \le 1$, $k > n/2$, leaving even $n \ge 6$ and $2 \le k \le n/2$ (connected or disconnected cubic $G$).
- **Lemma 1 (Shield Lemma):** 3-line triangle-inequality proof on $\phi(v) = d_\Gamma(w, v)$ is completely airtight.
- **Lemma 2 ($H^{\mathrm{even}}(G, k)$, order $N = 8n - 2k + 6$):** Every step (1)–(7) yields a simple graph (verified step ranges: $n_A = 2n+1 \ge 13$, $n_B = 2n+5-2k \ge n+5 \ge 11$, $n_C = 2n-1 \ge 11$, $1 \le k-1 < n_C/2$, $2(k-2) \le n-4 < n_B$). Exact degrees ($2n+5$ on $W_0$, $2n+4$ on $X_0$, $2n+5-2k$ on $z$), sign split ($N/2 = 4n-k+3 > 2n = |X_0|$, so $X_0 \subseteq L^-$ and $z \in L^+$), all 15 part-pair distance cases ($d(z, x)=3$ for $x \in X_0$, all others $\le 2$, same-sign pairs $\le 2$), and exact distance-sums ($14n-4k+5$, $14n-4k+7$, $16n-2k+5$) are all exact.
- **Lemma 3 (Circulant $R(n, k)$):** $0 < n+1 < 2n+3 < 4n-k+3 = N/2$ yields $2n+5$ distinct nonzero generators; intervals (1)–(6) cover $[1, N/2]$ (since $N/2 - (n+1) = 3n-k+2 \le 3n < 3n+4$ for $k \ge 2$); non-complete since $N-1-(2n+5) = 6n-2k > 0$; distance-sum $2(N-1)-(2n+5) = 14n-4k+5$; $1 \in S_{\mathrm{full}}$ and even $N$ give cross-parity neighbors for every vertex.
- **Lemma 4 & Corollary 5 (Sign-split Hamming blow-up $\widetilde{\Gamma}_D(G, k)$):** Polynomial size $M^{D-1}N \le (3n+2)^{D-1}(8n+2) = O(n^D)$ and $O(n^{D+2})$ construction time for fixed constant $D \ge 3$. Inter-layer/intra-layer separation proves exact distances (1)–(3) for every $F \subseteq \binom{L_{q_0}}{2} \setminus E(\Gamma)$ (including $d_Q(q, q') = 1$ and $F = \emptyset$), exact diameter $\max(D, 3) = D$, exact $S_{\mathrm{ext}}$, and exact $d^*$-profile.
- **Theorem 6 (Correctness):**
  - $(2) \implies (3)$ immediate.
  - $(1) \implies (2)$: $F^*$ adds $2k + (n-k) = n+k$ distinct non-edges inside $L_{q_0}$, making $H^{\mathrm{even}} + F^*_0$ $(2n+5)$-regular of diameter $2$, yielding identical closed-form DDR vector $(d_0, \dots, d_D)$ (summing to $NM^{D-1}$) at every vertex of $\widetilde{\Gamma}_D + F^*$.
  - $(3) \implies (1)$: Step 1 picks $q_j^* \notin \{0\} \cup \{q_j : q \in P_F\}$ (possible since $1 + 2(n+k) = M-1 < M$), giving $q^* \neq q_0$, $d_Q(q^*, q_p) = D-1 \ge 2$, and $d_\Gamma(w^*, p) \in \{D-1, D\}$ for every endpoint $p$ of $F$. Step 2 locks $d_{\Gamma+F} \equiv d^*$ by Lemma 1. Step 3 forces $F \subseteq \binom{\{q_0\} \times (\{z\} \cup X_0)}{2}$ (any incident edge outside strictly decreases distance-sum to $\le d^*-1$). Step 4 forces $\deg_{F_0}(x) \ge 1$ on $X_0$, $|U| \ge 2k$ (drop at $z$), and $|U| \le 2k$ (edge count on $Y$), forcing equality throughout ($|U|=2k$, $|F_0|=n+k$, $\deg_{F_0}(y)=1$ on $Y$, zero $F_0$-edges between $U$ and $Y$). Step 5 forces $d_{H^{\mathrm{even}}+F_0}(z, y) = 2$ via a vertex $u \in U$ with $\{u, y\} \in E(G \cup G')$, yielding a dominating set of $G$ of size $\le k$.

## 4. Independent Clean-Room Verification (Zero-Float)

Script: `scratch/check_cabello11.py` (written and run before reading `verify.py`, deriving all constructions and formulas directly from `PROOF.md`).
- `.venv/bin/python -B -W error -u .../scratch/check_cabello11.py` -> exit `0`:
  `CLEAN_ROOM_CABELLO11_OK h_cases=14 r_cases=35 blowup_ddr=2 shield=OK petersen_no2=OK`
- Verified `H^{\mathrm{even}}` on all 5 cubic graphs (14 $(G, k)$ pairs), `R(n, k)` for even $n \in \{6, 8, 10, 12, 14, 16, 18\}$ (35 pairs), full $\widetilde{\Gamma}_D$ + DDR profile on $K_{3,3}$ for $D=3,4$ ($M=2$), Shield Lemma with adversarial cross-layer chord on $D=4, M=2$, boundary gadgets $C_{2D}$ and $P_{D+1}$ for $D \in \{3..6\}$, and Petersen $\gamma(P) > 2$.

## 5. Audit & Execution of `verify.py`

- Read `verify.py` (746 lines) in full. Every claim in `PROOF.md`'s Computational Verification Summary matches `verify.py` exactly (`SUITE1` 14 configs, `SUITE2` 27 circulants, `SUITE3` 5 full blow-ups on 450/400/528/528/800 vertices, `SUITE4` Shield Lemma on 1,350 vertices + Petersen 4,845 4-sets / 656-vertex blow-up + boundary gadgets).
- External AST check: `CABELLO_EXT_AST_HITS: [(9, 'import ast'), (10, 'from collections import ...'), (11, 'import itertools'), (12, 'from pathlib import ...'), (120, 'Mod'), (144, 'Mod'), (237, 'Mod'), (255, 'Mod'), (121, 'Mod'), (175, 'Mod'), (179, 'Mod'), (180, 'Mod'), (200, 'Mod'), (260, 'Mod'), (665, 'Mod'), (185, 'Mod')]` — only stdlib allowlist imports and integer `%` modular indexing; zero floats, divisions, or powers.
- `.venv/bin/python -B -W error -u targets/cabello-ejc536-dbea-diam-k/verify.py` -> exit `0`:
  - `AST_SELF_AUDIT=PASS imports=['ast', 'collections', 'itertools', 'pathlib']`
  - `SUITE1_OK checked_h_even_configs=14`
  - `SUITE2_OK checked_circulants=27`
  - `SUITE3_OK verified_blowups=5`
  - `SUITE4_OK shield_v=1350 petersen_4sets=4845 petersen_dom4=0 petersen_blowup_v=656`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__`/`*.pyc` count: `0`.

## 6. Residuals

- Handed off to `watch-2` for independent Gate 2 novelty check (no `OpenAlex` calls — `429` cooldown).
- Section 4 Bullets 2–4 (trees, FPT in $k$, edge deletion/editing) and growing $D$ remain explicitly out of scope per `## Scope and Non-Claims`.
