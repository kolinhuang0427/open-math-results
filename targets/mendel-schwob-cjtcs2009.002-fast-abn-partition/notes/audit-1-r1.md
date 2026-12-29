# Blind R1 Independent Audit Report — `mendel-schwob-cjtcs2009.002-fast-abn-partition`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, cross-model blind R1 audit of `n3-atk-16` [`gemini-4-neon-2-high`])
- **Date (UTC):** `2026-12-29`
- **Verdict:** **R1 FAIL** (`1` blocking defect `B1` in Theorem 2 preprocessing; `4` non-blocking nits `N1`–`N4`; core reductions in Theorems 1–3, Prop. 1b, Cor. 1, and Prop. 4 are otherwise mathematically sound)
- **Primary source inspected directly:** VoR `cj09-02-1.pdf` (`https://cjtcs.cs.uchicago.edu/articles/2009/2/cj09-02-1.pdf`, SHA-256 `9984ee72c3781daf01514094e38a02dff271009873d57fa65186da5911363e3e`), pp. 1–4.
- **Blindness:** Audited strictly from `TARGET.md`, `cj09-02-1.pdf`, `notes/n3-atk-16-proof.md`, `notes/n3-atk-16-verify.py`, and root `verify.py` (no Gate 2/3 notes or author brainstorming read).

## 1. Audited Artifact SHA-256 Hashes

| File | SHA-256 |
|---|---|
| `targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/TARGET.md` | `853dc9081c71cfb60f038e87bd6863244661210d2501d950f8fe9015823e34f1` |
| `targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/notes/n3-atk-16-proof.md` | `d1c6ac57f7f1dc280118496a1e81c1e074b8b6f65f2e743a549e1a27d4ca5930` |
| `targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/notes/n3-atk-16-verify.py` | `dcb33e654363070ffe4cf8cff95eb4dd89304c9b95fce312ac29371aaa690dce` |
| `targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/verify.py` | `fa295d09a325a3235849566ac73fab0ae885084528cfbd57cefa628eb2495865` |
| Primary VoR `cj09-02-1.pdf` | `9984ee72c3781daf01514094e38a02dff271009873d57fa65186da5911363e3e` |

## 2. Primary Source Statement Fidelity

- **Problem 1 (`cj09-02-1.pdf`, p. 3, verbatim):** *"We remark that a different probabilistic partition, developed by Bartal [11, 12] and Abraham et. al. [1], have properties similar to (and even stronger than) CKR partitions. However, we do not see an easy way to quickly obtain a sample from this distribution when the graph is sparse."*
  - Faithful match to the literal question of fast sampling from the Bartal/ABN distribution on positively weighted sparse graphs (with §8 clearly stating the conditional rOVH/rSETH/rHSC nature, exact/constant-TV vs. approximate-$\tilde{\chi}$ surrogate distinction, and paywall access residual on `[1, 11, 12]`).
- **Problem 2 (`cj09-02-1.pdf`, p. 1, verbatim):** *"Naïve implementations of Algorithm 1 take $\Omega(n^2)$ time for $n$-point metric spaces. It seems hard to break the $\Omega(n^2)$ barrier on the running time in general finite metric spaces."*
  - Faithful match to the adaptive distance-query model, including Mendel–Schwob's §2 (p. 4) $\min_{x \ne y} \rho(x, y) = 1$ normalization in Theorem 3(3).

## 3. Blocking Defect (`B1`)

### `B1` — Theorem 2 preprocessing produces a **disconnected** graph (`n3-atk-16-proof.md:339–351`)

- **Claimed in `n3-atk-16-proof.md`:**
  - Theorem 2 statement (`:331`): *"no randomized word-RAM algorithm samples within TV distance $\tau_0$ of $\mathcal{P}_{\mathrm{ABN}}^{\mathrm{glob}}(G, \Delta)$ in expected time $O(m^{2-\varepsilon})$ on **connected simple graphs**..."*
  - Preprocessing (`:339–340`): *"Given a Hitting Set instance $A, B \subseteq \{0, 1\}^d$ ($|A| = |B| = N \ge 1$): if any $b_j = 0^d$, return **NO**; remove all $0^d$ vectors from $A$ (if none remain, return **NO**); delete any coordinate that is all-$0$ in the remaining $A$ or all-$0$ in $B$ (if $d' = 0$, return **NO**)."*
  - Connectivity claim (`:350`): *"Then $G$ is simple and connected..."*
- **Exact counterexample:** Let $N = 2, d = 2$, $A = \{(1, 0), (1, 0)\}$, $B = \{(1, 0), (0, 1)\}$ (valid Hitting Set NO-instance with no $0^2$ vectors in $A$ or $B$).
  1. No $b_j = 0^2$, so the initial check does not return **NO**.
  2. No $a_i = 0^2$, so nothing is removed from $A$ ($N_A = 2$).
  3. Coordinate $2$ is all-$0$ in $A$, so coordinate $2$ is deleted, leaving $d' = 1 > 0$, $A' = \{(1), (1)\}$, $B' = \{(1), (0)\}$.
  4. In the constructed graph $G$ (`:344–348`), the only edges incident to $b_2^{(1)}$ and $b_2^{(2)}$ are $(c_\ell, b_2^{(r)})$ for $\ell$ with $b_2'[\ell] = 1$. Since $b_2' = (0)$, **both $b_2^{(1)}$ and $b_2^{(2)}$ are isolated vertices of degree $0$**, so $G$ has **3 connected components** (disconnected, $\mathrm{diam}(G) = \infty$, not a finite metric space, and not a valid input to a connected-graph sampler).
- **Reproduced directly against `notes/n3-atk-16-verify.py`:** Feeding `preprocess_vectors([[1, 0], [1, 0]], [[1, 0], [0, 1]])` into `verify_hs_instance(...)` immediately fails with `AssertionError: graph is disconnected`. (`preprocess_vectors` at `:139` is never called anywhere in `main()`, so this bug escaped verification.)
- **Required fix:** Reorder/complete preprocessing in Theorem 2 (check for $b_j' = 0^{d'}$ *after* deleting inactive coordinates, returning **NO** immediately — and verify whether any $a_i'$ becoming $0^{d'}$ is either removed in a fixed-point loop or handled cleanly; note that even if $a_i' = 0^{d'}$ stays, $h_A$ keeps it connected and all $B$-vertices remain connected once every $b_j'$ has weight $\ge 1$, or iterating removal to a fixed point makes every remaining vector have weight $\ge 1$ and every remaining coordinate active in both $A$ and $B$). Also exercise the actual preprocessing routine end-to-end in `n3-atk-16-verify.py`.

## 4. Non-Blocking Minor Nits (`N1`–`N4`)

- **`N1` (False assertion in Theorem 1 Step 2 preprocessing, `n3-atk-16-proof.md:179–184`):** Same preprocessing order: on $A = \{(1, 0), (0, 1)\}, B = \{(1, 0), (1, 0)\}$ (no $0^2$ vectors), deleting coordinate $2$ (all-$0$ in $B$) leaves $d' = 1$ and $a_2' = (0)$ of Hamming weight $0$, falsifying the explicit sentence *"and every $a_i$ and $b_j$ has Hamming weight $\ge 1$"* (`:184`). Non-blocking for Theorem 1 because $h_A$ and $h_K$ still keep $G$ connected and preserve all ball sizes, and checking for $0^{d'}$ *after* deleting inactive coordinates (returning **YES** immediately) makes line 184 literally true.
- **`N2` (Proof wording slip in Theorem 3(3) for Part (2), `n3-atk-16-proof.md:411–414`):** Under $\min_{x \ne y} \rho(x, y) = 1$ ($\rho_0(n-1, n) = 1$, all other distinct distances $16$, $\Delta = 8$), replacing $P_{\mathrm{sing}}$ by $P_{\{n-1, n\}}$ is exact for Part (1) (CKR outputs $P_{\{n-1, n\}}$ w.p. $1$), but for Part (2) (general $\Delta$-bounded partitions), **both** $P_{\mathrm{sing}}$ and $P_{\{n-1, n\}}$ are $\Delta$-bounded on $\rho_0$, so $\Pr_r[\mathcal{R}_r(\rho_0) \ne P_{\{n-1, n\}}]$ is not bounded by $\eta$. The theorem bound $Q \ge (p - \eta)\binom{n-2}{2}$ still holds verbatim by replacing the error event with "$P^*(r)$ is not $\Delta$-bounded on $\rho_0$ (i.e. $P^*(r) \notin \{P_{\mathrm{sing}}, P_{\{n-1, n\}}\}$)", since both $\Delta$-bounded partitions separate every $e \in \binom{\{1,\dots,n-2\}}{2}$.
- **`N3` (Wording slip in Theorem 2 amplification, `n3-atk-16-proof.md:370`):** Says *"(reversing the final decision: output **NO** iff $\frac{1}{t}\sum Y_r \ge q_1 + \tau_0 + \frac{3}{8}g$)"*. The rule itself is completely correct, and it is the *same* decision rule as Theorem 1 (not reversed: in both theorems, NO has high $\Pr[Y_r = 1] \ge 1 - \tau_0 - g/4$ and YES has low $\Pr[Y_r = 1] \le q + \tau_0$).
- **`N4` (Minor verifier coverage gaps in `n3-atk-16-verify.py`):** (a) `preprocess_vectors` (`:139`) is unused dead code; (b) `verify_tail_bounds` (`:717`) checks TV gap $> 0$ for $q \in \{1/10, 1/8, 1/7\}$ but omits $q_1 = 1/4$ ($1 - 1/4 - 2/3 = 1/12 > 0$); (c) `verify_dyadic_corollary` (`:435–510`) directly tests $\lceil \log_2 \chi \rceil$ and $\lfloor \log_2 \chi \rfloor$ (not $\lceil \chi \rceil, \lfloor \chi \rfloor, 2^{\lceil \log_2 \chi \rceil}, 2^{\lfloor \log_2 \chi \rfloor}$, though those follow identically from the proved exact integer ratios).

## 5. Independently Verified Sections (All Sound Once `B1` Fixed)

- **Lemma 3.1 (Tail monotonicity & bucket bounds):** Weighted AM–GM proof of strict monotonicity of $F(\chi)$, exact bounds $F(3) < 1/10$, $F(2) < 1/7$, and discrete geometric-bucket bounds ($\le 1/8$ for $\chi > 3$, $\le 1/4$ for $\chi \ge 2$) all verified.
- **Theorem 1 (OV reduction):** Independently stress-tested across extreme valid rational parameter tuples (including $\beta \to \frac{2}{5}\alpha$, $a \to b = \frac{1}{2}$, exact $2s_0 = b = \frac{1}{2}$, tiny $\beta \ll a \ll b$). All edge weights $\in [1, R_{\mathrm{out}}]$, $n - 1 \le m \le 2n$, $\mathrm{diam}(G) > \Delta$, shortest-path distances, open/closed ball counts, zero boundary hits, $\chi(a_i) > 3$, $\chi(v) \ge 50 > \chi(p)$ for $v \notin A \cup \{p\}$, step-1 center selection, and Markov + Hoeffding amplification ($e^9 > 2^9 = 512 > 81 = 3^4$) verified.
- **Proposition 1b (Coarse partition robustness):** $\mathrm{diam}_G(S_{\mathrm{core}}) = \mathrm{diam}_{G[S_{\mathrm{core}}]}(S_{\mathrm{core}}) = 2s = \frac{7}{16}\Delta < \frac{\bar{\Delta}}{4}$ and cut separation $w > \frac{2}{5}\alpha\Delta \ge \bar{\Delta} > \frac{\bar{\Delta}}{2}$ verified; ambient $\chi_X$ specification explicitly stated and sound.
- **Corollary 1 (Dyadic/integer rounding):** All 6 rounding functions $\phi$, uniform tie-breaking ($\tau_0 < \frac{1-q_0}{4}$), ID tie-breaking ($\tau_0 < \frac{1-q_0}{2}$), $O_A$ distances, $\chi(v) \ge 60 > 16$, and $m \le 2n$ verified.
- **Theorem 2 (HS reduction, modulo `B1` and `N3`):** All weight inequalities (independently stress-tested at extreme $(\beta, a, b)$), ball sizes around $A, h_A, L, C, B^{(r)}, p, L_p, q, Z$, $m \le 2n$, $\mathrm{diam}(G) > \Delta$, and $\chi(a_{i^*}) > 2$ verified once preprocessing guarantees every $b_j'$ has weight $\ge 1$.
- **Theorem 3 (Problem 2 unconditional query bound, modulo `N2`):** Metric verification, exact CKR behavior on $\rho_0$ and $\rho_e$, adaptive query coupling, tightness at $n=2, \tau=1/2$, and Part (3) matching metric verified.
- **Proposition 4 (Slack-pruning Dijkstra):** Shortest-path induction on $\sigma_i^*$, single extraction per iteration (strictly positive weights), exact partition equivalence, and $O(m \log n + n \log^2 n)$ expected time via conditioning on $(R_x)$ and $\le 1/i$ unique-max probability verified.
- **Verifier execution & AST audit:**
  - `.venv/bin/python -B -W error -u targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/notes/n3-atk-16-verify.py`: exit `0`, `AST_AUDIT=PASS nodes=10061 | THM1_OV full=11 exhaustive=581 dyadic=10 | THM2_HS full=11 exhaustive=405 | TAIL_BOUNDS=PASS buckets=199 | THM3_P2 triples=3885 perms=2616 | PROP4_SLACK runs=1056 | ALL_CHECKS_PASSED`.
  - Independent AST check: `1000` lines, stdlib-only `['ast', 'heapq', 'itertools', 'sys']`, `0` float literals, `0` `float` names, `0` `/` true divisions.
  - Root `verify.py`: exit `0`, `AST_SELF_AUDIT=PASS nodes=897 | CKR_BLOCKS=(3, 1, 2, 1) | ULTRA_TRIPLES=64 | ALL_CHECKS_PASSED`.

**Verdict: R1 FAIL (`B1` blocking; repair `B1` + `N1`–`N4` for R2 re-audit).**
