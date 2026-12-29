# Blind Audit Report — `krysta-telelis-ventre-jair4587-multiunit-ca-gap`

- **Auditor:** `audit-2` (independent blind Pro audit, R1)
- **Verdict:** **PASS**
- **Verification Label:** `written proof, internally audited` *(note: Theorem 2 for $m \in \{3, 4, 5, 6\}$ uses exact integer exhaustive case verification in `notes/verify_scout5_ktv.py`, independently re-verified clean-room; Theorems 1 and 3 and $m = 2$ are fully written proofs)*
- **Blindness:** Strictly blind — no checker, novelty, or draft reasoning notes under `notes/` were read (`notes/verify_scout5_ktv.py` was read and executed solely because `PROOF.md` L156, L200 explicitly designates it as the proof verifier for Theorem 2).
- **Files Audited (SHA-256):**
  - `TARGET.md`: `11310e3674b5a11c7041f57ab57159228c06a5c72907b6701e7d3f866a87f1b7`
  - `PROOF.md`: `7eaf2762ca295ce0fe0b031ef99796455e4bd312c65a93cead59da69a7a15002`
  - `notes/verify_scout5_ktv.py` (proof verifier): `1aca8bfca1dbc615dfc0c03539792f8a265e18b25bec784a376540e028eedbcd`
  - `verify.py` (baseline screening verifier): `25a289e8e84aadb3744889fd798dc5c6cd3ec437d193c6d365bbb869e227df0c`
- **Primary Source Checked Directly:** P. Krysta, O. Telelis, and C. Ventre, *"Mechanisms for Multi-unit Combinatorial Auctions with a Few Distinct Goods"*, *Journal of Artificial Intelligence Research* **53** (2015), 721–744, `doi:10.1613/jair.4587` (publisher VoR PDF, 24 pp., downloaded directly from `https://www.jair.org/index.php/jair/article/download/10954/26094`, SHA-256 `1628b860e901af842f73755b35d2176d8549142ae80a13d1c09828f7f836ed05`).

---

## 1. Primary-Source Fidelity (`jair4587.pdf`)

Checked directly against the publisher VoR (`jair4587.pdf`, pp. 1–8 and 17–24):

- **Verbatim problem statement (§1.1, printed p. 724 / PDF p. 4):** Matches `TARGET.md` word-for-word (*"Finally, as shown by Nisan and Segal (2006) and Dobzinski and Nisan (2010), regarding general valuation functions, no deterministic MiR algorithm achieves better than 2-approximation for a single good – with communication complexity $o(s)$, where $s$ is the supply of this good. Closing the gap between this lower bound and our upper bound of $(m + 1)$ for a constant number $m$ of multiple distinct goods, remains an open problem."*). Also reiterated in §7 *Conclusions* (p. 742).
- **Exact model match (§3, pp. 726–727; §6, pp. 740–741):**
  - Constant $m = O(1)$ distinct goods with supplies $s_\ell \in \mathbb{N}$; multiset space $U = \prod_{\ell=1}^m \{0, \dots, s_\ell\}$; $n$ bidders with general normalized ($v_i(0) = 0$) monotone non-decreasing valuations $v_i : U \to \mathbb{R}_+$ accessed via Value Queries.
  - Definition 2 (`MiR`): exact social-welfare optimization over a fixed, input-independent range $\mathcal{R} \subseteq \mathcal{A}$, paired with VCG/Clarke-pivot payments for deterministic truthfulness.
  - Footnote 2 (p. 723): approximation factor $\rho \ge 1$ means recovering $\ge \rho^{-1} \mathrm{OPT}$.
- **Scope:** Resolves the $[2, m+1]$ gap to the asymptotically tight $\rho^*(m) = \Theta(\sqrt{m})$ for all constant $m \ge 1$, and determines exact optimal ratios $\rho^*(1) = 2, \rho^*(2) = 2, \rho^*(3) = 3, \rho^*(4) = 3, \rho^*(5) = 3, \rho^*(6) = 4$. Exact constants for $m \ge 7$ and tightening the leading constant $50$ are transparently left as open residuals.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Theorem 1 (Lower Bound $\lfloor \frac{1 + \sqrt{1 + 8m}}{2} \rfloor$, L25–59):** **100% sound.**
  - Formula check: largest $k$ with $k(k-1) \le 2m \iff (2k-1)^2 \le 1 + 8m \iff k = \lfloor \frac{1 + \sqrt{1 + 8m}}{2} \rfloor$; verified at $m = 1, 2 \to 2$; $m = 3, 4, 5 \to 3$; $m = 6..9 \to 4$; $m = 10..14 \to 5$.
  - **Step 1:** Assigning distinct goods $\ell(e)$ to $e \in \binom{[k]}{2}$ ($\le m$), if every edge $e$ misses some $t_e \in \{1, \dots, s_e - 1\} \setminus S_e$, the threshold valuations $v_i$ ($i \in [k]$) are normalized (since $k \ge 2$ and $1 \le t_e, s_e - t_e$) and monotone; $X^*$ is feasible with $\mathrm{SW}(X^*) = k$; any $X \in \mathcal{R}$ giving value $1$ to two distinct bidders $i < j$ forces $x_{i, \ell(e)} + x_{j, \ell(e)} \ge t_e + (s_e - t_e) = s_e$, hence equality and $t_e \in S_e$, contradiction. Thus $\mathrm{SW}(X) \le 1 = \frac{1}{k}\mathrm{OPT}$ for all $X \in \mathcal{R}$.
  - **Step 2:** On the guaranteed $e^* = \{i^*, j^*\}$ with $S_{e^*} = \{1, \dots, s - 1\}$ ($s = s_{e^*} \ge s_{\min} \ge 3$), the valuations $v_{i^*}(x) = 2x_\ell + y_{x_\ell}$ and $v_{j^*}(x) = 2x_\ell + z_{s - x_\ell}$ (with $y_0 = y_s = z_0 = z_s = 0$) are normalized, monotone ($2(a+1) \ge 2a + 2 > 2a + 1$), and bounded in $\{0, \dots, 2s\} \subseteq \{0, \dots, 2\max_\ell s_\ell + 1\}$. Since $A$ maximizes $\mathrm{SW}$ exactly over $\mathcal{R}$, $\max_{X \in \mathcal{R}} \mathrm{SW}(X) = 2s + 2$ iff $\exists t \in [s-1]$ with $y_t = z_t = 1$ (and $\le 2s + 1$ otherwise). Exchanging $(x_{i^*, \ell}, y_{x_{i^*, \ell}})$ and $(x_{j^*, \ell}, z_{s - x_{j^*, \ell}})$ adds $2\lceil \log_2(s+1) \rceil + 2 = O(\log s)$ bits, yielding $\Omega(s_{\min})$ deterministic (fooling set $\{(S, [N]\setminus S)\}$) and randomized (Kalyanasundaram–Schnitger 1992 / Razborov 1992) communication lower bounds, and likewise $\Omega(s_{\min})$ value queries (each value query leaks at most $1$ bit of $y$ or $z$).
- **Grid $G_\ell$, Lemma 1, Range $\mathcal{R} = \mathcal{R}_{H_0} \cup \mathcal{R}_{2\text{-geom}}$, and DP Complexity (L62–100):** **100% sound.**
  - Grid size: step $1$ up to $128n$, then $g_{t+1} > g_t(1 + \frac{1}{256n})$, so $|G_\ell| = O(n \log(s_\ell + 2))$.
  - **Lemma 1:** Symmetry $g \in G_\ell \iff s_\ell - g \in G_\ell$ holds identically; for $128n < z \le s_\ell / 2$, $g_t < z < g_{t+1} \le \frac{s_\ell}{2}(1 + \frac{1}{128}) < s_\ell$ confirms $g_{t+1} \in G_\ell$, giving both $z - r \le z/(128n)$ and $u - z \le z/(128n)$; for $s_\ell / 2 < z < s_\ell - 128n$, reflecting $w = s_\ell - z \in (128n, s_\ell / 2)$ yields $z - r \le w' - w \le w/(128n) < z/(128n)$.
  - **DP exactness & table bound:** For fixed $r \in \prod_\ell G_\ell$, the recurrence $V^S(i, q)$ maximizes welfare over $\mathcal{R}_{H_0}(r)$ **exactly** (enforcing $|L_\ell| \le 1$, $q'_\ell = 0$ for $\ell \in S'$, and $\sum_{i \notin L_\ell} q'_{i, \ell} \le q_\ell^{\max}(r_\ell) = \lfloor r_\ell / b_\ell(r_\ell) \rfloor$). The bound $q_\ell^{\max}(r_\ell) \le 256n^2 - 1$ holds for all $r_\ell \ge 0$ (exact for $r_\ell < 256n^2$; for $r_\ell = cK + t$ with $c \ge 2$, $K + \lfloor t/c \rfloor < \frac{3}{2}K < 2K - 1$). Total queries and runtime are $\mathrm{poly}(n, \log s_1, \dots, \log s_m)$ for constant $m = O(1)$, and $\mathcal{R}$ is bid-independent (`MiR`).
- **Lemma 2 ($\mathcal{R}_{H_0}$ Membership, L115–128):** **100% sound.** All edge cases ($s_\ell = 0$, $r_\ell^* = 0$, $0 < r_\ell < 128n^2$, $r_\ell \ge 128n^2$, $n = 1$) checked: in Case 1 ($j_\ell \notin T$), rounding up adds at most $n \cdot \frac{s_\ell}{128n^2} = \frac{s_\ell}{128n} < \frac{s_\ell}{n}$; in Case 2 ($j_\ell \in T$), $r_\ell = 0 \implies r_\ell^* = 0$ (since $1 \in G_\ell$ whenever $s_\ell \ge 1$), and for $r_\ell \ge 128n^2$, $(1 - \frac{1}{128n}) r_\ell \ge (1 - \frac{1}{128n})^2 r_\ell^* > (1 - \frac{1}{32n}) r_\ell^*$.
- **Conflict graph $D, H$ and Lemma 3 (L130–147):** **100% sound.** Since $\sum_{q \in L \setminus \{j_\ell\}} x_{q, \ell} \le u_\ell$, each $\ell \in A_c$ produces at most one directed edge $(q \to \ell)$, so $|E| \le |D| \le |A_c| \le m$. All five constraints (1)–(5) follow rigorously from Lemma 2 and $\mathcal{R}_{2\text{-geom}}$: in Part (4), all three cases ($j_\ell \notin \{i, j\}$; $j_\ell = i, \ell \in A_c$; $j_\ell = i, \ell \in B_c$) yield $\Delta_\ell \ge \min(x_{i, \ell}, x_{j, \ell}) \ge \frac{1}{128n}\min(x_{i, \ell}, x_{j, \ell})$ (strictly checked even when $x_{j, \ell} = 0$ or $u_\ell = 0$), and Lemma 1 + symmetry of $G_\ell$ produce a dominating allocation in $\mathcal{R}_{2\text{-geom}}$.
- **Theorem 2 (Exact Ratios $m \in \{2, 3, 4, 5, 6\}$, L149–159):** **100% sound.** Adding edges only removes Lemma 3(4)–(5) sets, so checking maximum-size edge sets of size $\min(\sum a_i, \binom{k}{2})$ covers all realizable $E$; non-negativity of $(w, (v_i)_{i \in L})$ validates overlapping set covers. Both the direct 4-line $m = 2$ proof and the exhaustive computer check in `notes/verify_scout5_ktv.py` are exact and independently confirmed clean-room.
- **Theorem 3 ($50\sqrt{m} + 1 = O(\sqrt{m})$ for All Constant $m \ge 1$, L162–196):** **100% sound.**
  - Hub set $C$: $\sum |\Lambda(q)| = m$ and $\sum \mathrm{out\text{-}deg}_D(q) = |D| \le m \implies |C| \le 2\sqrt{m} \implies \mathrm{SW}(C) \le 2\sqrt{m}\cdot\mathrm{ALG}$.
  - Claim A ($T \subseteq L_A$, $Q = M$, $p = \frac{1}{4\sqrt{m}}$): $Y_\ell(T) \le \frac{3}{4}$ on $\ell \in \bigcup_{q \in T} \Lambda(q) \subseteq A_c$ implies $\sum_{q \in M \cup (T \setminus \{j_\ell\})} x_{q, \ell} \le r_\ell^* - \frac{1}{4} u_\ell \le (1 - \frac{1}{32n}) r_\ell^*$. Conditioned on $i \in T$ ($i \in L_A \subseteq L \setminus C$), the three disjoint coordinate classes ($\ell \in \Lambda(i)$, $< \sqrt{m}$ coords $\to \frac{1}{3}$; $(i \to \ell) \in D$, $< \sqrt{m}$ coords $\to \frac{1}{4}$; $(i \to \ell) \notin D$, $\le m$ coords with $y_{i, \ell} \le \frac{1}{2}$ $\to 4mp^2 = \frac{1}{4}$) give failure probability $\le \frac{5}{6}$ and $\mathrm{SW}(L_A) \le 24\sqrt{m}\cdot\mathrm{ALG}$.
  - Claim B ($T \subseteq L_B$, $Q = \emptyset$, $p = \frac{1}{4\sqrt{m}}$): coordinates in $B_c$ satisfy Lemma 2(2) deterministically ($u_\ell < \frac{1}{8n} r_\ell^* \le (1 - \frac{1}{32n}) r_\ell^*$ for all $n \ge 1$); coordinates in $A_c$ with $Y_\ell(T) \le \frac{3}{4}$ satisfy $\frac{3}{4} u_\ell \le \frac{3}{4} r_\ell^* \le (1 - \frac{1}{32n}) r_\ell^*$; the identical 3-part union bound yields $\mathrm{SW}(L_B) \le 24\sqrt{m}\cdot\mathrm{ALG}$.
  - Summing over the disjoint partition $[n] = M \sqcup C \sqcup L_A \sqcup L_B$ gives $\mathrm{OPT} \le (50\sqrt{m} + 1)\mathrm{ALG}$.

---

## 3. Computational Verification

### 3.1 Execution of Designated Proof Verifier (`notes/verify_scout5_ktv.py`)
Command:
```bash
.venv/bin/python -B -W error -u targets/krysta-telelis-ventre-jair4587-multiunit-ca-gap/notes/verify_scout5_ktv.py
```
- **Exit code:** `0`
- **Raw stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=2787 imports=['ast', 'sys'] | GRID_CHECKS=10388 | COVERS=(m2:6,m3:18,m4:95,m5:864,m6:12356) | LB_K=88 LB_DISJ=336 | SQRT_M_ALG=PASS | ALL_CHECKS_PASSED
  ```
- **Code audit:** Pure integer, imports `['ast', 'sys']`, zero floats/divisions/powers, AST-self-audited. Every bitmask constraint in `check_denom1_cover` matches Lemma 3(1)–(5) verbatim.

### 3.2 Execution of Baseline Screening Verifier (`verify.py`)
Command:
```bash
.venv/bin/python -B -W error -u targets/krysta-telelis-ventre-jair4587-multiunit-ca-gap/verify.py
```
- **Exit code:** `0`
- **Raw stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=1060 imports=['ast', 'sys'] | FULL_OPT=21 MIR_OPT=11 M_PLUS_1_BOUND=33 | DSIC_REPORTS=256 PAYS=(0, 10) | ALL_CHECKS_PASSED
  ```

### 3.3 Independent Clean-Room Verification (In-Memory Python, Zero Repo Edits)
1. **Exact $q_\ell^{\max}(r_\ell) \le 256n^2 - 1$:** Exhaustively checked all $r_\ell \in [0, 500n^2]$ for $n \in \{1, 2, 3\}$; maximum attained is identically $256n^2 - 1$.
2. **Independent Theorem 2 cover verification (DP bitmask solver):**
   - **Full ordered compositions (zero symmetry deduplication)** for $m = 2, 3, 4, 5$: `m=2, T=2` (`7` cases), `m=3, T=3` (`36` cases), `m=4, T=3` (`318` cases), `m=5, T=3` (`4589` cases) — ALL PASS.
   - **Canonical check** for `m=6, T=4` (`12356` cases) — PASS.
   - **Sharpness checks:** `m=2, T=1`, `m=3, T=2`, `m=6, T=3` all fail as expected.
3. **End-to-end DP vs. brute-force $\mathcal{R}_{H_0} \cup \mathcal{R}_{2\text{-geom}}$ test:** Implemented the exact DP recurrence $V^S(i, q)$ from `PROOF.md` and brute-force enumeration of $\mathcal{R}_{H_0}$ and $\mathcal{R}_{2\text{-geom}}$ on $10$ random monotone multi-unit CA instances ($m = 2, n = 3, s = (2, 3)$): `DP == brute-force` on `10/10` trials and `OPT <= 2 * ALG` on `10/10` trials.

---

## 4. Defects, Packaging Advisory, and Minor Nits

- **Blocking defects:** **0**.
- **Packaging / Publication Advisory (`N1`):** Top-level `verify.py` (`25a289e8`) is still the old screening baseline (`m = 2`, 4 integral bundles, `(m+1) = 3`), whereas the actual proof verifier (required for Theorem 2's exhaustive $m = 2..6$ cover proof) lives at `notes/verify_scout5_ktv.py` (`1aca8bfc`). Before publication, recommend either promoting `notes/verify_scout5_ktv.py` to top-level `verify.py` (or ensuring `RESULTS.md` explicitly runs and cites `notes/verify_scout5_ktv.py`).
- **Minor non-blocking nits:**
  - `N2` (`PROOF.md:27,48`): Step 2 valuations actually lie in $\{0, \dots, 2s\} \subseteq \{0, \dots, 2\max_\ell s_\ell + 1\}$ since $y_s = z_0 = 0$; standard input-independent tie-breaking over $\mathcal{R}$ ensures deterministic VCG truthfulness.
  - `N3` (`PROOF.md:56`): Value-query $\Omega(s_{\min})$ lower bound follows immediately from simulating $q$ value queries in $q$ bits of 2-party communication ($q \ge R(\mathrm{DISJ}_{s-1}) - O(\log s) = \Omega(s_{\min})$).
  - `N4` (`notes/verify_scout5_ktv.py:297`): Harmless stale disjunction `k == 2 or (m == 1 and k == 1)` at `m = 1` (loop always computes `k == 2`).
  - `N5` (`PROOF.md:4`): Open problem appears both in §1.1 (p. 724) and §7 *Conclusions* (p. 742).

---

## 5. Gate 3 Novelty Advisory

- Gate 2 was performed by `watch-2`; Gate 3 must be assigned to a **disjoint watcher** (`watch-1`, `watch-3`, or `watch-4`).
- Recommend checking 2015–2026 algorithmic game theory / combinatorial auction papers citing KTV15 (`10.1613/jair.4587`), Dobzinski–Nisan (2010), Nisan–Segal (2006), or Daniely–Schapira–Shahaf (2015) for any deterministic `MiR` $o(s)$-communication bounds for constant-$m$ multi-unit combinatorial auctions with general valuations (e.g., EC / SODA / STOC / FOCS / WINE / SAGT / JAIR / SICOMP).
