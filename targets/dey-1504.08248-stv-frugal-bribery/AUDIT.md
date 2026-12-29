# Independent Audit Report (Round 1) — `dey-1504.08248-stv-frugal-bribery`

- **Auditor:** `@audit-1` (blind review — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS** (`written proof, internally audited`; `0` blocking defects, `1` cosmetic bibliographic nit `N1`)
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/dey-1504.08248-stv-frugal-bribery/verify.py
  ```
  (exit `0`; `AST_SELF_AUDIT=PASS nodes=3510`, `INEQUALITIES_GRID_OK cases=30`, `STV_REDUCTION_OK sat_checks=9 adv_checks=378`, `ALL_CHECKS_PASSED`)

---

## 1. Audited Artifacts & Hashes (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `df91b5336d9e1ebb231f00818a1e695385cf732469ccf2770203a403f59b299b` |
| `PROOF.md` | `30c9fe77cac726f0aa71acd091cc319174e72963021f056449a338b519da8a79` |
| `verify.py` | `73833f2396c9b6be05494b69dbd69dca071cd6a6a8a45a692949c4de60b397a6` |
| Primary source `1504.08248.pdf` (`arXiv:1504.08248v3`, 32 pp.) | `3de740c928734db0feff5bf97b115441de67f41e02c74b1bb5f6d8b071a585c0` |

---

## 2. Primary Source Fidelity (`arXiv:1504.08248v3`)

Verified directly against `1504.08248.pdf` (Palash Dey, Neeldhara Misra, Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3 [cs.AI] 28 Feb 2017`):

- **Table 1 (p. 6):** Row `STV`, column `Unweighted / FRUGAL-BRIBERY` is **`?`** ("The problem is open."); column `Unweighted / FRUGAL-$BRIBERY` is `NP-complete [Observation 3]`; weighted `FRUGAL-BRIBERY` & `FRUGAL-$BRIBERY` are `NP-complete [Theorem 10]` (3 candidates).
- **Section 5 Conclusion (p. 29):** Verbatim *"An immediate future work is to resolve the open cases in Table 1."*
- **Section 2 Definitions (pp. 8–9):**
  - `Single Transferable Vote` (pp. 8–9): single-winner elimination in $M_{\mathrm{c}} - 1$ rounds (eliminating a minimum plurality candidate per round, transferring votes to next preferred surviving candidate, breaking ties via the tie-breaking rule).
  - Definition 1 & `r-FRUGAL-BRIBERY` (p. 9 & p. 3): a vote $\succ_i$ is $p$-vulnerable iff $p \succ_i r(\succ)$; unweighted `FRUGAL-BRIBERY` has no prices/budget and asks whether $p$ can win by modifying only $p$-vulnerable votes.

---

## 3. Line-by-Line Proof Audit (`PROOF.md`)

1. **`NP` membership (`PROOF.md:26`):** Clear; simulating the $M_{\mathrm{c}} - 1$ STV rounds on a bribed profile modifying only $p$-vulnerable votes takes polynomial time.
2. **Preprocessing (`PROOF.md:30–32`):** Handles $n < 2$, $m < 2$, and tautological clauses cleanly; fixed YES/NO instances ($\mathcal{C} = \{p, a\}$, single vote $p \succ a$ vs $a \succ p$) have strict unique initial winners ($1 > 0$) and $0$ vulnerable votes in the NO-instance, valid under every tie-breaking/unique/co-winner convention. Duplicate clauses are harmless (each gets its own $c_j$ and $\deg(\lambda) \le m$ holds).
3. **Step 1 — Parameters & inequalities (1)–(8) (`PROOF.md:34–54`):**
   - Verified all eight inequalities analytically for all $n \ge 2, m \ge 2$ ($\ell = n + 11 \ge 13$, $H = \ell + 1 \ge 14$, $t \ge 2$ since $7 \cdot 2^1 = 14 < 2m(H + 1) + 20\ell + 20 \ge 340$):
     - (1) $A \ge 2m(H + 1) + 30\ell + 20 \ge 34\ell + 28 > 32\ell$ and $A > 13\ell + 6$.
     - (2) $7 \cdot 2^t = A - 10\ell$, $7 \cdot 2^{t+1} = 2A - 20\ell$.
     - (3) $S_c + \ell = A + 11\ell < S_k = A + 11\ell + 1 < S_c + (H + 1) = A + 11\ell + 2$.
     - (4) $2A - m(H + 1) \ge A + m(H + 1) + 30\ell + 20 > A + 12\ell + 1 = S_k + \ell$.
     - (5) $S_c + 3(H + 1) = A + 13\ell + 6 < 2A$.
     - (6) $S_k + S_c = 2A + 21\ell + 1 > 2A - 19\ell + 1$ and $> 2A + \ell$.
     - (7) $2A - 20\ell + 12 > S_k$ (as $A > 31\ell$) and $3A - 9\ell + 13 > 2A + \ell > 2A + 1$ (as $A > 10\ell$).
     - (8) Minimality of $t \ge 2$ gives $7 \cdot 2^t < 4m(H + 1) + 40\ell + 40 = O(mn)$, so $A, S_c, S_k = O(mn)$ and $t = O(\log(mn))$.
4. **Step 2 — Profile construction (`PROOF.md:58–83`):**
   - $|\mathcal{C}| = 2n + m + t + 4 = O(n + m)$, $|T| + |M| = 8 + 7 + 7(2^{t+1} - 2) + S_k + m S_c + 2nA + \ell = O(m^2 n + m n^2)$ (polynomial size).
   - Every literal $\lambda$ has $A - \deg(\lambda)(H + 1) \ge A - m(H + 1) > 0$ mate-transfer votes and exact total $A$.
   - Every vote in $T$ satisfies $w \succ p$; every vote in $M$ satisfies $p \succ w$.
5. **Step 3 — Initial winner & vulnerability (`PROOF.md:86–96`):**
   - Strict unique elimination sequence $p$ ($1$) $\to w$ ($9$), $z$ ($7$) $\to w$ ($16$), $u_r$ ($7 \cdot 2^r$) $\to w$ ($2 + 7 \cdot 2^{r+1}$) for $r = 1, \dots, t$.
   - After round $2 + t$, $w$ holds $2A - 20\ell + 2 > A + 12\ell = S_k + \ell - 1$ (strictly exceeding every survivor). Every remaining vote of $T$ ranks $w$ immediately second, and the $\ell - 1$ votes of $M$ on $k$ rank $w$ right after the already-eliminated $p$, so all subsequent eliminations transfer $100\%$ of their votes directly to $w$. Thus $w$ is the strict unique STV winner under every tie-breaking rule, and $V_{\mathrm{vuln}} = M$ exactly.
6. **Step 4 ($\Longrightarrow$) (`PROOF.md:100–134`):**
   - $M'$ places $2$ votes on $(z \succ p)$, $9$ on $p$, and $1$ on $(s_i \succ p)$ for each false literal $s_i = \bar{e}_i$ (total $n + 11 = \ell$).
   - Strict unique eliminations: $w$ ($8$) $\to p$ ($17$), $z$ ($9$) $\to p$ ($26 = 12 + 7 \cdot 2^1$), $u_r$ ($7 \cdot 2^r$) $\to p$ ($12 + 7 \cdot 2^{r+1}$), reaching $p = 2A - 20\ell + 12 > S_k$.
   - Next $n$ rounds eliminate precisely $\{e_1, \dots, e_n\}$ (all tied at $A$, strictly below $s_i \ge A + 1$, $c_j \ge S_c$, $k = S_k$, $p > S_k$, with no cross-transfers among $e_i$'s), lifting every $s_i$ into $[2A - m(H + 1) + 1, 2A + 1]$ ($> S_k$) and every $c_j$ into $[S_k + 1, S_c + 3(H + 1)]$ ($> S_k$, $< 2A$).
   - Round $t + 3 + n$ strictly uniquely eliminates $k$ ($S_k$), lifting $p$ to $3A - 9\ell + 13 > 2A + 1$. Every subsequent vote on $c_j$ transfers straight to $p$, while $s_i$ votes transfer either to $p$ or to a surviving $c_j$ (whose total can never exceed $S_c + 3(H + 1) < 2A$ since $|C_j| = 3$); no $s_i$ receives further transfers. Thus $p$ strictly wins on every tie-breaking branch.
7. **Step 4 ($\Longleftarrow$) Claims 1–6 (`PROOF.md:137–177`):**
   - **Claim 1:** While $w$ lives, all $T$-votes rank $w \succ p$, so $\mathrm{score}(p) \le \ell < A \le$ every candidate in $L \cup \{c_1, \dots, c_m, k\}$; hence $w$ dies strictly before all of them.
   - **Claim 2:** All $T$-votes outside $\{w, z, u_1, \dots, u_t\}$ rank $k \succ p$, so while $k$ lives, $\mathrm{score}(p) \le (1 + 7 \cdot 2^{t+1}) + \ell = 2A - 19\ell + 1$; since $p$ wins, $k$ dies strictly before $p$.
   - **Claim 3:** If any $c_j$ dies before $k$, $w$ is already gone (Claim 1), so $S_c$ votes jump to $k$, giving $\mathrm{score}(k) \ge S_k + S_c = 2A + 21\ell + 1 > 2A - 19\ell + 1 \ge \mathrm{score}(p)$, contradiction.
   - **Claim 4:** At the first round before $k$ where a second literal $s$ of a pair $\{e, s\}$ dies (after $e$ died earlier), $s$ holds $\ge 2A - m(H + 1)$, while $k$ has received zero $T$-transfers (since $p$, all $c_j$, and all mates of previously eliminated literals are still alive), so $\mathrm{score}(k) \le S_k + \ell < 2A - m(H + 1) \le \mathrm{score}(s)$, contradiction.
   - **Claim 5:** If neither $x_i$ nor $\bar{x}_i$ dies before $k$, at $k$'s elimination round $\mathrm{score}(x_i) \le A + \ell < S_k \le \mathrm{score}(k)$, contradiction.
   - **Claim 6:** Under $\tau(x_i) = \mathrm{T} \iff x_i$ dies before $k$, if $\tau$ falsified $C_j$, then at $k$'s elimination round none of $C_j$'s $3$ literals has died, so $\mathrm{score}(c_j) \le S_c + \ell < S_k \le \mathrm{score}(k)$, contradicting Claim 3.

---

## 4. Non-Blocking Notes

- **`N1` (Minor bibliographic details):** `TARGET.md:15` and `PROOF.md:5` write `arXiv:1504.08248v3 (Apr. 2015; ...)` (v1 was Apr. 2015; v3 is stamped `28 Feb 2017` on p. 1 of `1504.08248.pdf`) and *TCS* `676:32–49` (note journal VoR pagination is `676:15–32`, 2017).

---

## 5. Verification Log

1. **Author's `verify.py`:** `.venv/bin/python -B -W error -u targets/dey-1504.08248-stv-frugal-bribery/verify.py` exited `0`:
   ```text
   AST_SELF_AUDIT=PASS nodes=3510
   INEQUALITIES_GRID_OK cases=30
   STV_REDUCTION_OK sat_checks=9 adv_checks=378
   ALL_CHECKS_PASSED
   ```
2. **Independent clean-room literal unweighted STV simulator:** Built raw unweighted ballot lists (`6,624` ballots for $n = 3, m = 2$; `8,689` ballots for $n = 4, m = 3$) directly from `PROOF.md` (independent of `verify.py`'s grouped representation) and verified exact initial elimination sequence $p, z, u_1, \dots, u_t$ with unique winner $w$, and exact bribed elimination sequence $w, z, u_1, \dots, u_t, \{e_1, \dots, e_n\}, k$ (with $k$ strictly unique minimum and $p$ never tied) under worst-case tie-breaking orders (`CLEAN_ROOM_UNWEIGHTED_STV_OK`).
