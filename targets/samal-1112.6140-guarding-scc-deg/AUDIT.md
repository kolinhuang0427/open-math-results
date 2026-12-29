# Blind Pro R1 Audit — `samal-1112.6140-guarding-scc-deg`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next, blind R1 — `notes/` unread)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **FAIL (`NEEDS_FIX`)** — `1` blocking defect (`B1`, easily repairable in 1 line of `PROOF.md` + `verify.py`), `5` non-blocking nits (`N1`–`N5`).
- **Core Mathematical Assessment:** Theorems 1, 2, and the main construction/simulation of Theorem 3 are **mathematically sound** and independently verified by clean-room exact solvers (including multi-variable $|R|=2, |C|=1$, $|R|=1, |C|=2$, and multi-clause $|F_R|=2, |F_C|=2$ tests not covered by `verify.py`). However, Theorem 3's proof of "Forced start at $r_{\mathrm{init}}$" (`PROOF.md:L201`, echoed by `verify.py:L1070–1083`) prescribes a **losing** Turn-2 Cop placement for every $r \in R_1 = \{r_1^0, r_1^1, r_1^{\mathrm{s}}\}$ (Robber wins in 3 plies on $r_1^\sigma \to r_2^\sigma$). The repair (`b = k_safe`, `b'_d = M_{b'_d}` on Turn 2 for $r \in R_1$) has been independently verified to make all non-$r_{\mathrm{init}}$ starts dynamically Cop-win.

## Audited Artifact SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/samal-1112.6140-guarding-scc-deg/TARGET.md` | `8a5231f9f52dc53228183d69910a0d5dd4205da9840da0290094730572a5388e` |
| `targets/samal-1112.6140-guarding-scc-deg/PROOF.md` | `34eeb74f6d1e11726cb3992a7f7803feb810e02401632cdc63f1a68c1691823e` |
| `targets/samal-1112.6140-guarding-scc-deg/verify.py` | `4a73fa1e5565255b202d5b472b652f76c3d2c53c579997d3abcfd803a0a19057` |
| `tools/.arxiv_cache/eprint/1112.6140.src` (`cops.tex`) | `986c47cd59f05f598e3a70efee415f0d75e0c4d624353c7f1e38605533beea10` |

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Completeness

- **Verbatim match (`cops.tex:L1392–1396`):** Checked character-for-character against `arXiv:1112.6140v2` (`tools/.arxiv_cache/eprint/1112.6140.src`, `cops.tex`, 1,551 lines). Exact match. The side question on bounded degree (`cops.tex:L1397`) is explicitly noted as out of scope.
- **Game rules & complexity conventions (`cops.tex:L144–169, L262–274, L306–325, L344–359, L456–482, L586–599, L866–933`):** Exact match. Specifically:
  - Directed `Guard` without prescribed starting positions: Robber places on $r \in V_R$ (Turn 1), Cops place $c$ indistinguishable cops on $V_C$ allowing multiple cops per vertex (Turn 2), alternating moves along closed out-neighborhoods $N^+$ avoiding occupied vertices; Robber wins iff reaching unoccupied $V_C$ in finitely many moves.
  - `FormSAT` (`cops.tex:L456–482`, Theorem `t:stocha`): $\mathsf{E}$-complete under log-space reductions of length order $n \log n$, bit-encoding size convention $O((|V|+|E|)\log(|V|+|E|))$ (`cops.tex:L908–933`).
  - Book [1974] ($\mathsf{E} \neq \mathsf{PSPACE}$, `cops.tex:L344–359`) and $\mathrm{BLOCK}(u, S)$ (`cops.tex:L586–599`) citations verified exact.
- **`CHARTER.md` L15 completeness:** **PASS.** The verbatim open question asks *"what happens if we restrict the size of strongly connected components of $G$? ... Is there some threshold for $\mathcal{G}$ to become $\mathsf{E}$-complete from being $\mathsf{PSPACE}$-complete?"* Theorems 1 + 3 settle this question affirmatively by establishing that `Guard[SCC(G) <= 2]` is $\mathsf{PSPACE}$-complete while `Guard[SCC(G) <= 8]` is $\mathsf{E}$-complete (so a finite threshold exists and lies in $\{3, 4, 5, 6, 7, 8\}$, stated transparently without overclaiming minimality of $8$), and Theorems 1 + 2 determine the exact threshold $s_C^* = 3$ for $\mathrm{SCC}(G[V_C])$ ($\le 2$ $\mathsf{PSPACE}$-complete vs. $\le 3$ $\mathsf{E}$-complete).

---

## 2. Blocking Defect

### B1 (BLOCKING) — Losing Cop Turn-2 placement for $r \in R_1$ in Theorem 3 (`PROOF.md:L201`, `verify.py:L1070–1083`)

**Location:** `PROOF.md:L201` (Theorem 3, *"Forced start at $r_{\mathrm{init}}$"*):
> *"If Robber starts at any $r \in V_R \setminus \{r_{\mathrm{init}}\}$, Cops occupy $a''$, the other $|F_C| - 1$ vertices $a_{\psi'}$, all $T_v$, $\mathrm{FLG}_R = F_R^{\mathrm{f}}$, $\mathrm{FLG}_C = F_C^{\mathrm{f}}$, and set $b = b' = k_{\mathrm{safe}}$ (for $r \in R_2$, set $b = k_{\mathrm{safe}}, b' = 0$; for $r = r_3$, set every $b_d = M_{b_d}$ and $b' = 0$, moving $b$ to $0$ on $r_3 \to r_0$); thereafter Cops neutrally tick the counter around $\mathbb{Z}_{2^L}$ forever while $a''$ blocks all `ROBG` and `COPG` threats"*

**Exact 3-ply Robber win refuting the prescribed strategy:**
1. **Turn 1:** Robber places at any $r_1^\sigma \in R_1 = \{r_1^0, r_1^1, r_1^{\mathrm{s}}\}$.
2. **Turn 2:** Following `PROOF.md:L201`, Cops set $b = b' = k_{\mathrm{safe}} = 2^L - 1$, placing every $b_d$ on $T_{b_d}$ and every $b'_d$ on $T_{b'_d}$ ($0 \le d < L$).
3. **Turn 3:** Robber moves $r_1^\sigma \to r_2^\sigma$.
4. **Turn 4 (Cops at $r_2^\sigma$):**
   - The double enforcer `blk` locks $b_d \in \{T_{b_d}, F_{b_d}\}$ on both $R_1$ and $R_2$, so every $b_d$ must stay at $T_{b_d}$ ($\mathrm{dist}(T_{b_d}, F_{b_d}) = 2$ in $\mathrm{CNT}(d) \cong P_3$), keeping $b = k_{\mathrm{safe}}$ (hence $E_{k_{\mathrm{safe}}}$ is empty).
   - The counter-increment blocker $\mathrm{BLOCK}(r_2^\sigma, E_{k_{\mathrm{safe}}} \cup \{F_{b'_d}\})$ requires $b'_d = ((k_{\mathrm{safe}} + 1) \bmod 2^L)[d] = 0$, i.e. $b'_d = F_{b'_d}$, for every $0 \le d < L$.
   - Since every $b'_d$ was placed at $T_{b'_d}$ on Turn 2 and $\mathrm{dist}(T_{b'_d}, F_{b'_d}) = 2$ in $\mathrm{CNT}'(d) \cong P_3$, **no legal single Cop move can move $b'_d$ from $T_{b'_d}$ to $F_{b'_d}$**.
5. **Turn 5–7:** Robber moves $r_2^\sigma \to p_{r_2^\sigma, E_{k_{\mathrm{safe}}} \cup \{F_{b'_0}\}} \to q_{r_2^\sigma, E_{k_{\mathrm{safe}}} \cup \{F_{b'_0}\}} \in V_C$ and **wins**.

**Why `verify.py` missed `B1`:** `verify.py:L1070` encodes the exact buggy placement `bp_target = 0 if (u.startswith("r2_") or u == "r3") else k_safe` (leaving $b' = k_{\mathrm{safe}}$ at $r \in R_1$), and `verify.py:L1083` checks only 1-turn static safety `assert safe_state(u, p_safe)` at Turn 2 without checking dynamic survival across subsequent moves.

**Clean-room verification of `B1` and of the surgical repair:**
- Exact backward induction from the literal `PROOF.md:L201` placement on the Suite-3 instance (`|R|=1, |C|=1`, $|R_{\text{nodes}}|=10556, |C_{\text{nodes}}|=20608$) gave:
  - `start=r1_0 | literal L201 rob_wins=True`
  - `start=r1_1 | literal L201 rob_wins=True`
  - `start=r1_s | literal L201 rob_wins=True`
  - `start in {r0, r2_0, r2_1, r2_s, r3} | literal L201 rob_wins=False`.
- Under the repaired Turn-2 placement for $r \in R_1$ — **set $b = k_{\mathrm{safe}}$ and every $b'_d = M_{b'_d}$, moving $b'$ to $0$ on $r_1^\sigma \to r_2^\sigma$** (valid because `bplk` is NOT active on $R_1$ and no blocker on $R_1$ references $b'$):
  - All 8 non-$r_{\mathrm{init}}$ backbone starts (`r0, r1_0, r1_1, r1_s, r2_0, r2_1, r2_s, r3`) gave `rob_wins=False` on both `|R|=1, |C|=1` AND multi-clause `|R|=2, |C|=1, |F_R|=2, |F_C|=2`.

**Required surgical fixes for R2:**
1. **`PROOF.md:L201`:** Add the explicit $r \in R_1$ case (`for r in R_1, set b = k_safe and every b'_d = M_{b'_d}, moving b' to 0 on r_1^\sigma -> r_2^\sigma`), and refine *"thereafter Cops neutrally tick the counter around $\mathbb{Z}_{2^L}$ forever"* to state explicitly that Cops follow the legal counter-increment schedule, obey Robber's Phase-1 variable switches and flag resets (never flipping any $C$-variable), and keep $a''$ and the other $|F_C|-1$ Arnolds on $a_{\psi'}$ fixed forever (which covers `alk`, `ROBG`, `aneq`, and `COPG` forever).
2. **`verify.py`:**
   - Fix `bp_val` for `u.startswith("r1_")` at `L1070–1071` to `tuple(f"Mbp_{d}" for d in range(l_bits))`.
   - Upgrade non-$r_{\mathrm{init}}$ checks in both Suite 2 (`L846–858`) and Suite 3 (`L1066–1083`) from 1-ply static `safe_state` to **full dynamic backward-induction Cop survival** (`(u, p_safe) not in win_r`).
   - Expand Suite 3 to test $|R| \ge 2$ (`FLG_R` anti-double-flip), $|C| \ge 2$ (`FLG_C` anti-double-flip), and $|F_C| \ge 2$ (multi-Arnold `alk`), and replace the tautological adjacency check `"FC_f" in gm.adj["FC_t"]` at `verify.py:L1196–1197` with a real dynamic backward-induction game check verifying `g_win != fs` under the 3-cycle `FLG_C` mutation.

---

## 3. Non-Blocking Nits

- **N1 (`PROOF.md:L119` — Theorem 2 `f_init` out-degree inequality):** States that any `f` or `p_{u,S}` vertex has out-neighbors in $V_C$ of size *"at most $\max(|R \cup C|, |F_C|, L_C) \le c$"*. For `f_init` (`initial pinning`), the out-degree is $|R \cup C| + |F_C|$, which exceeds $\max(|R \cup C|, |F_C|, L_C)$ (e.g., $3 > 2$ for $|R|=|C|=|F_C|=1$, $6 > 4$ for $|R|=|C|=|F_C|=2$) while remaining $\le c = |R \cup C| + |F_C| + L_C$. Replace the bound by $|R \cup C| + |F_C| \le c$.
- **N2 (`PROOF.md:L72` — ordering of `FormSAT` normalization edge cases):** Lists *"if a tautological clause exists in $F_R$ (resp. $F_C$), or if $\tau = 1$ and $F_C(\alpha) = 1$, or if $\tau = 2$ and $F_R(\alpha) = 1$"*. If *both* $F_R$ and $F_C$ contain a tautological clause, the winner is determined strictly by $\tau$ (`cops.tex:L465–468`: $\tau = 1 \land F_C(\alpha) = 1 \implies$ Cop-win; $\tau = 2 \land F_R(\alpha) = 1 \implies$ Robber-win). State the $\tau$-dependent terminal check *before* checking remaining tautological clauses, and clarify that for $F_C = \emptyset$ when $|C| = 0$ the dummy clause $\psi_\perp$ uses any $v_0 \in R \cup C$ (or the dummy $x_d \in C$ added in the next sentence).
- **N3 (`PROOF.md:L161` — unused notation):** Defines $E'_k := \{F_{b'_d} : k[d] = 1\} \cup \{T_{b'_d} : k[d] = 0\}$, which is never used later in Theorem 3. Remove for cleanliness.
- **N4 (`PROOF.md:L46` — redundant disjunct in Theorem 1 $W_t$):** Since every $\vec q \in M(r)$ covers $T(r) = N^+(r) \cap V_C$, the first disjunct $\exists r' \in N^+(r) \cap (V_C \setminus \{q_1, \dots, q_c\})$ in the definition of $W_t$ is identically false (harmless; Theorem 1 is completely sound).
- **N5 (`PROOF.md:L120, L201` — explicit anti-sink invariance argument):** Adding one explicit sentence in Theorems 2 and 3 confirming why no cop can ever benefit from moving into a blocker/forcer sink $q$ after Turn 2 (sinks have out-degree $0$, while every non-Arnold component has a double enforcer at $r_0$ / $S_2$ / $S_{\mathrm{all}}$ and Arnolds have a double enforcer at $R_1 \cup R_2 \cup \{r_3\}$ / $S_1$) makes the reduction to non-sink factored play completely self-contained.

---

## 4. Detailed Verification Summary (Theorems 1, 2, 3 & `verify.py`)

### Theorem 1 ($\mathrm{SCC}(G[V_C]) \le 2 \implies \mathsf{PSPACE}$-complete) — **SOUND**
- Every step checked line-by-line: Key Observation (diameter $1$ on $|K| \le 2$ SCCs with self-loops), $S(r)/U(r)$ partition, Claim 1 ($\le |R_a|$ round convergence because $(r, \vec p) \in W_t$ given $(r, \vec p) \in U(r)$ is independent of $\vec p$), Claim 2 (strict decrease of $\Phi(r, \vec p) \le \Phi - 1$), edge cases ($c = 0$, $c \ge |V_C|$, $|V_C| \le 1$), and exact bound $B = 1 + (1 + c(|V_C|-1))|V_R| \le |V|^3$ (verified algebraically: $(a+b)^3 - (1 + (a^2 - 2a + 2)b) = (a^3 - 1) + (2a^2 + 2a - 2)b + 3ab^2 + b^3 \ge 6 > 0$ for all $a = |V_C| \ge 1, b = |V_R| \ge 1$).

### Theorem 2 ($\mathrm{SCC}(G[V_C]) \le 3 \implies \mathsf{E}$-complete) — **SOUND** (nits `N1, N2, N5`)
- Verified: $\mathrm{SCC}(G[V_C]) \le 3$; pigeonhole uniqueness of all $c = |R \cup C| + |F_C| + L_C$ cops at $r_{\mathrm{init}}$ via disjoint double `init` + double `selector lock` enforcers; no sink-parking advantage; exact `FormSAT` simulation for $\tau \in \{1, 2\}$, Robber passing at every vertex (note passing at `CM` only gives Cops extra moves, never helping Robber), `Sw_y^b -> RT_y^b -> RT` switches, `CM` selector blockers, `ROBG`/`COPG` with shared `a''`, log-space complexity $O((p+f)\log p)$ edges / $O(|\mathcal{F}|(\log |\mathcal{F}|)^2)$ bits / length order $n (\log n)^3$.
- Clean-room dynamic non-$r_{\mathrm{init}}$ test: all `9` (Case 0) and `13` (Case 1) non-$r_{\mathrm{init}}$ backbone starts dynamically verified `rob_wins = False`.

### Theorem 3 ($\mathrm{SCC}(G) \le 8 \implies \mathsf{E}$-complete) — **CORE SOUND; BLOCKING BUG `B1` AT `L201`**
- Verified: $\mathrm{SCC}(G) \le 8$ ($K_R$ size 8, $\mathrm{FLG}_R$ size 5, $\mathrm{FLG}_C$ size 4, `VAR`/`CNT`/`CNT'` size 3, all other vertices size 1); pigeonhole uniqueness of all $c = |R \cup C| + |F_C| + 2L + 2$ cops at $r_{\mathrm{init}}$; double-buffered counter $(b, b')$ synchronization and increment across $r_0 \to r_1^\sigma \to r_2^\sigma \to r_3 \to r_0$; `FLG_R` 5-cycle and `FLG_C` 4-cycle anti-double-flip invariants; Phase 4 `aneq`/`copg` Arnold transition at $r_0$ with $b = k_C$; $k_0 \notin \{k_R, k_C\}$ for $|R|, |C| \ge 1$; Robber passing at every vertex of $K_R$; log-space complexity $O((p+f)(\log p)^2)$ edges / $O(|\mathcal{F}|(\log |\mathcal{F}|)^3)$ bits / length order $n (\log n)^4$.
- Blocking defect `B1` at `PROOF.md:L201` (for $r \in R_1$, prescribing $b = b' = k_{\mathrm{safe}}$ loses in 3 plies on $r_1^\sigma \to r_2^\sigma$).

### `verify.py` & Clean-Room Raw Outputs
- **AST audit of `verify.py`:** Stdlib-only (`collections.deque`, `itertools.{combinations_with_replacement, product}`, `random`), `0` floating-point/complex constants, `0` `/`, `//`, `**` operators.
- **Verbatim execution (`python3 targets/samal-1112.6140-guarding-scc-deg/verify.py`, exit `0`, 68s):**
  ```text
  SUITE 1 PASS: 251 instances (rob=169, cop=82), max_dist/bound=2/3
  SUITE 2 PASS: 41 FormSAT (tau,alpha) instances matched (rob=9, cop=32), SCC(G[V_C])==3, K_2 mutation caught
  SUITE 3 PASS: 6 FormSAT (tau,alpha) instances matched on full SCC(G)<=8 graph (rob=2, cop=4), max_SCC(G)=8, vc_SCCs=[1, 3, 4, 5], FLG_C 3-cycle mutation caught
  ALL SUITES PASS
  ```
- **Independent clean-room adversarial checks:**
  1. Theorem 3 non-$r_{\mathrm{init}}$ dynamic backward induction (`|R|=1, |C|=1`): literal `L201` fails on `r1_0, r1_1, r1_s` (`rob_wins=True`); repaired `b'_d = Mbp_d` passes all 8 non-$r_{\mathrm{init}}$ starts (`rob_wins=False`, `|R|=10556, |C|=20608`).
  2. Theorem 3 `|R|=2, |C|=1` (`FLG_R` anti-double-flip): `checked=10 (rob=3, cop=7), mismatches=0, |R|=41178, |C|=80521` (4.71s).
  3. Theorem 3 `|R|=1, |C|=2` (`FLG_C` anti-double-flip): `checked=10 (rob=7, cop=3), mismatches=0, |R|=38108, |C|=74509` (4.95s).
  4. Theorem 3 `|R|=1, |C|=2` with dynamic 3-cycle `FLG_C` mutation: `checked=10, mismatches=1` (`tau=2, alpha={r0:F, c0:F, c1:F}: g_win=False vs fs=True`, `|R|=36164, |C|=70621`, 4.93s) — confirming dynamically why 4-cycle `FLG_C` is essential.
  5. Theorem 3 multi-clause `|R|=2, |C|=1, |F_R|=2, |F_C|=2` (2 Arnolds, `|V|=652, c=13, max_SCC(G)=8`): `checked=11 (rob=4, cop=7), mismatches=0, bad_non_rinit=[]` (repaired $R_1$ placement, `|R|=89640, |C|=175988`, 31.43s).
  6. Theorem 2 dynamic non-$r_{\mathrm{init}}$ backward induction: `Case 0` (`9` starts) and `Case 1` (`13` starts), `robber_wins=[]`.


---

# Blind Pro R2 Delta Re-Audit — `samal-1112.6140-guarding-scc-deg`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next, blind R2 delta — `notes/` unread)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `0` remaining nits; `B1` and `N1`–`N5` all verified closed)
- **Classification Label:** `written proof, internally audited`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/samal-1112.6140-guarding-scc-deg/verify.py` (exit `0`, 49s, `AST_CLEAN_OK`, `ALL SUITES PASS`)

## Post-R2 Artifact SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/samal-1112.6140-guarding-scc-deg/TARGET.md` | `748901ac93a01b62d4e1a90d9fe0932199999df2151a0a55276f3bd3a5c8427c` |
| `targets/samal-1112.6140-guarding-scc-deg/PROOF.md` | `65a884d14d19aaf750d3296b8a8ddfb4b30382da089c18e41bf89c2b0f80a2d0` |
| `targets/samal-1112.6140-guarding-scc-deg/verify.py` | `cdadf15d39c803306ccd991292811103285a3b189cfa8e04d7cd80a7df2a6105` |
| `tools/.arxiv_cache/eprint/1112.6140.src` (`cops.tex`) | `986c47cd59f05f598e3a70efee415f0d75e0c4d624353c7f1e38605533beea10` |

## R2 Delta Verification Checklist

1. **`B1` (`PROOF.md:L202–211`, `verify.py:L807, L1290–1424`) — CLOSED:**
   - `PROOF.md` now specifies the exact 4-case Turn-2 counter placement for $r \in K_R$, explicitly setting $b = k_{\mathrm{safe}}$ and every $b'_d = M_{b'_d}$ for $r \in R_1$ (valid since `bplk` is inactive on $R_1$ and no blocker on $R_1$ references $b'$), moving $b' \to 0 = (k_{\mathrm{safe}} + 1) \bmod 2^L$ on $r_1^\sigma \to r_2^\sigma$; and spells out the full infinite Cop survival schedule (keeping $a''$ and the other $|F_C| - 1$ Arnolds on $a_{\psi'}$ fixed forever, following the double-buffered counter-increment schedule, obeying Phase-1 Robber switches / $\mathrm{FLG}_R$ transitions and Phase-4 $\mathrm{FLG}_R$ reset, never flipping any $C$-variable so $\mathrm{FLG}_C$ stays at $F_C^{\mathrm{f}}$ forever, and passing when Robber passes).
   - `verify.py` Suite 2 now verifies dynamic backward-induction Cop survival `(u, p_safe) not in win_r` for every non-$r_{\mathrm{init}}$ backbone start across all 41 instances.
   - `verify.py` Suite 3 now runs exact bitmask-accelerated reachable-state backward induction across all three families `R1C1`, `R2C1_multiArnold` (`|R|=2, |C|=1, |F_R|=2, |F_C|=2`), and `R1C2_FLGC` (`|R|=1, |C|=2`) — `26` FormSAT `(tau, alpha)` instances (`rob=14, cop=12`), `max_SCC(G)=8`, `vc_SCCs=[1, 3, 4, 5]`, `16/16` dynamic non-$r_{\mathrm{init}}$ Cop survival checks (`R1C1` + `R2C1_multiArnold`), explicit `B1` negative regression confirming old buggy $b' = k_{\mathrm{safe}}$ loses dynamically on `r1_0, r1_1, r1_s` despite being 1-ply safe, and a real dynamic backward-induction 3-cycle `FLG_C` mutation test confirming `gm_win is False and gm_win != fs_m`.
2. **`N1` (`PROOF.md:L119`) — CLOSED:** Corrected out-degree bound for `f`/`p_{u,S}` in Theorem 2 to $|R \cup C| + |F_C| \le c$ (attained at `f` of `initial pinning`).
3. **`N2` (`PROOF.md:L72`) — CLOSED:** Reordered `FormSAT` normalization so $\tau$-dependent immediate-win conditions are checked first, dummy variables $x_d \in C, y_d \in R$ are added before adding dummy clause $\psi_\perp$ on $x_0 \in C$.
4. **`N3` (`PROOF.md:L161`) — CLOSED:** Removed unused $E'_k$ notation.
5. **`N4` (`PROOF.md:L46, L57`) — CLOSED:** Removed redundant first disjunct from $W_t$ definition and Claim 2 case 2.
6. **`N5` (`PROOF.md:L120, L212`) — CLOSED:** Added explicit anti-sink invariance proofs in both Theorem 2 and Theorem 3.
7. **`TARGET.md` verification receipts (`L45–51`) — VERIFIED:** Exact command and all three SHA-256 digests match.

## Verbatim Verifier & External AST Output

- **External AST audit of `verify.py`:** `imports=['ast', 'from collections', 'from itertools', 'pathlib', 'random']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=40`, `trailing_nl=True`.
- **Verbatim run (`.venv/bin/python -B -W error -u targets/samal-1112.6140-guarding-scc-deg/verify.py`, exit `0`, 49s):**
  ```text
  SUITE 1 PASS: 251 instances (rob=169, cop=82), max_dist/bound=2/3
  SUITE 2 PASS: 41 FormSAT (tau,alpha) instances matched (rob=9, cop=32), dynamic non-r_init verified, SCC(G[V_C])==3, K_2 mutation caught
  SUITE 3 PASS: 26 FormSAT (tau,alpha) instances matched across R1C1/R2C1-multiArnold/R1C2 (rob=14, cop=12), dynamic non-r_init=16/16 + B1 regression, max_SCC(G)=8, vc_SCCs=[1, 3, 4, 5], dynamic FLG_C 3-cycle mutation caught
  AST_CLEAN_OK
  ALL SUITES PASS
  ```
