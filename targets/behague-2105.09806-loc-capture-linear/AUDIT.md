# Blind Adversarial Audit: `behague-2105.09806-loc-capture-linear`

- **Auditor:** `neon-audit-3` (`2026-12-31`, strictly blind — `notes/` not listed, opened, or read; board `#1122` not read)
- **Verdict:** **`AUDIT PASS`** (zero fatal or major defects; 4 minor editorial/code nits listed in Section 5; Gate 3 novelty/citer check is handled independently by `watch-2`)
- **Files audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`
- **Primary source verified:** `tools/.arxiv_cache/eprint/2105.09806/CaptureTime0520.tex` (`arXiv:2105.09806v1`, latest version confirmed via `.venv/bin/python tools/arxiv_fetch.py query --id-list 2105.09806`)

---

## 1. Verbatim Problem & Game-Rule Verification (`CaptureTime0520.tex`)

1. **Conjecture (`CaptureTime0520.tex:91`, §2):**
   > *Localization Capture Time Conjecture (LCTC): If $G$ is a graph of order $n$, then $\mathrm{capt}_\zeta(G) = O(n)$.*
   Matches `TARGET.md` and `COUNTEREXAMPLE.md` verbatim. Remark at `L88` (*"It may be the case that the capture time is at most $n$"*) also matches.
2. **Exact game rules (`CaptureTime0520.tex:63–65, 71–73, 81`):**
   - Played on a finite, simple, undirected, connected graph $G$ (`L63, L81`).
   - Robber chooses starting vertex $r_0$ before Round 1; cops move first in each round, followed by the robber (`L65`).
   - Cops place a set of $k$ cops on arbitrary vertices $U_t$ (not restricted to edges; if duplicate probes were permitted they give no extra distance information, so $|U_t| \le k$ is equivalent). Each cop records exact shortest-path distance $d_G(u, r_{t-1})$.
   - Capture occurs as soon as the robber's vertex is uniquely identified from the distance history (`L65`), counting that round in $\mathrm{capt}_{\zeta, k}(G)$: confirmed by `L71` ($\zeta(K_{1,n}) = 1$, $\mathrm{capt}_\zeta(K_{1,n}) = n - 1$, so $K_{1,5}$ gives $4$) and `L73` ($k = \beta(G) \implies \mathrm{capt}_{\zeta,k}(G) = 1$, so $C_5$ with $k = 2$ gives $1$).
   - Robber is invisible and omniscient (knows the entire cop strategy, `L67`), moving to any vertex in $N_G[r_{t-1}]$ (including staying put) after the cop probe (`L65`). The belief-set equivalence ($S_0 = V$, distance-vector partition under $U_t$, robber picks a class $C$ with $|C| \ge 2$ and transitions to $S_t = N_G[C]$) is exact: an omniscient robber traces the finite-state deterministic cop strategy forward and backtracks a valid trajectory $r_0, \dots, r_R$ (and by Kőnig's infinity lemma on finite $V$, indefinite survival against $k - 1$ cops yields an infinite evading walk).
3. **Bibliographic note:** *Theoretical Computer Science* **911** (2022), pp. 80–91 confirmed as the published venue (paywalled VoR PDF unread, disclosed honestly in `COUNTEREXAMPLE.md`).

---

## 2. Line-by-Line Mathematical Verification of `COUNTEREXAMPLE.md`

1. **Lemma 1 (Diameter-2 complement reformulation):** **Verified.**
   - Since $G = \overline{H}$ is simple and $\mathrm{diam}(G) = 2$, $d_G(u, v) \in \{0, 1, 2\}$ with $0 \iff u = v$, $2 \iff uv \in E_H$, and $1 \iff u \ne v$ and $uv \notin E_H$.
   - For distinct $v, w \in S \setminus U$, a cop $u \in U$ satisfies $d_G(u, v) = d_G(u, w)$ iff either both are $2$ ($u \in N_H(v) \cap N_H(w)$) or both are $1$ ($u \notin N_H(v) \cup N_H(w)$) — i.e., iff $u \notin N_H(v) \mathbin{\triangle} N_H(w)$. Adding $u \in \{v, w\}$ (where one distance is $0$ and the other is in $\{1, 2\}$) gives $\mathrm{sep}(v, w) = \{v, w\} \cup (N_H(v) \mathbin{\triangle} N_H(w))$ exactly (distance-1 ties are properly handled, not conflated with distance-2).
   - If $U \cap \mathrm{sep}(v, w) = \emptyset$ for distinct $v, w \in S$, then $v, w$ lie in some shared class $C \subseteq S \setminus U$ (possibly larger than $\{v, w\}$), and $F' = V \setminus N_G[C] = \bigcap_{x \in C} N_H(x) \subseteq N_H(v) \cap N_H(w)$, so $N_G[C] \supseteq N_G[\{v, w\}]$. Monotonicity holds.
2. **Construction of $H_{p,q}$, $d(p, q)$, and $n(p, q)$:** **Verified.**
   - For $p, q \ge 2$, $2^d \ge 6p + 3q + 4d + 16 \ge 34 + 4d$ forces $d \ge 6$ ($2^5 = 32 < 54$, $2^6 = 64 \ge 58$). At $d = 6$, $2^{d-1} = 32 > 24 = 4d$, and by induction $2^{d-1} > 4d$ for all $d \ge 6$.
   - In greedy step 2, before picking $(\gamma^0_{\ell,m}, \gamma^1_{\ell,m})$ at most $2 + 4(d-1) + 2 = 4d < 2^{d-1}$ codes are used, so among the $2^{d-1}$ disjoint pairs $\{\gamma, \gamma \oplus e_\ell\}$ at least one has both elements unused. Total codes used: $2 + 4d + (p+q+2) + 4 + 3(p-1) + 2p + 2q = 6p + 3q + 4d + 5 < 2^d$.
   - Exact order: $p + q + d + 2 + 8 + 4d + 4p + 4q + 2p + 2(q-1) + 6(p-1) = 13p + 7q + 5d + 2$. All witnesses checked: $G_{25,25}$ ($d = 9, n = 547, k = 59, \mathrm{capt}_\zeta = 626 > 547$), $G_{40,40}$ ($d = 9, n = 847, k = 89, \mathrm{capt}_\zeta = 1601 \approx 1.890n$), $G_{45,45}$ ($d = 9, n = 947, k = 99, \mathrm{capt}_\zeta = 2026 > 1894 = 2n$).
   - Asymptotics: $n_m = 20m + 5d(m) + 2$ with $d(m) = \log_2 m + O(1)$, giving $m^2 + 1 = (\frac{1}{400} - o(1)) n_m^2$.
3. **Lemma 2 ($\mathrm{diam}(G_{p,q}) = 2$):** **Verified.** $D$ is independent in $H$, $|U_D| = 4d \ge 24$, and $U_D$ has $H$-neighbors exclusively in $D$; both cases ($u, v \notin D$ and $u = d_\ell, v \notin D$ using $\{u'_{\ell,a}, u'_{\ell,b}\} \setminus \{v\}$) yield a length-2 path in $G_{p,q}$.
4. **Lemma 3 (Exact separator partition):** **Verified.** The $k + 2$ regions are pairwise disjoint and sum to $5d + 10 + (10p - 3) + (3p + 7q - 5) = 13p + 7q + 5d + 2 = n$. Every symmetric-difference identity (1)–(5) matches the edge definitions of $H_{p,q}$, and $W_{\mathrm{core}} = V \setminus (U_D \cup A \cup B)$ contains all of $W_{S_1} \cup W_{S_2}$.
5. **Proposition 1 (Upper bound $\zeta \le k$, $\mathrm{capt}_{\zeta,k} \le pq + 1$):** **Verified.**
   - Round 1 ($U_0 = P_A \cup P_B \cup D$, size $k$) leaves precisely the 4 start pairs $(s_{t,m}, s'_{t,m})$ colliding; every choice yields $A_1^+ \cup B_1^+ \subseteq F_1$.
   - Rounds $2, \dots, pq + 1$ ($U_{i,j} = \{p_{S_1}, p_{S_2}\} \cup D \cup (P_A \setminus \{p_i\}) \cup (P_B \setminus \{q_j\})$, size $k$): given $A_i^+ \cup B_j^+ \subseteq F$, all guard pairs, start pairs, and distinct $D$-codes are separated; for $j < q$ only $\{x_i^{(c)}, y_{j+1}^{(c)}\}$ ($c \in \{0, 1\}$) collide (advancing $A_i^+ \cup B_{j+1}^+ \subseteq F'$); for $j = q, i < p$ only $\{z_i^{(c)}, z'^{(c)}_i\}$ ($c \in \{0, 1, 2\}$) collide (advancing $A_{i+1}^+ \cup B_1^+ \subseteq F'$); at $(i, j) = (p, q)$ every class has size $\le 1$, capturing on Round $pq + 1$.
6. **Invariant transitions, Lemma 4, Theorem 1, Theorem 2:** **Verified.**
   - Every claimed inclusion $N_G[\{u, v\}] \supseteq \mathcal{R}_\sigma$ or $\mathcal{I}_{i,j}$ holds (checked analytically by inspecting $N_H(u) \cap N_H(v)$).
   - Lemma 4: $c_t \ge 1 + e_t$ when $V(S_t) \subseteq \mathcal{R}_\sigma$, $c_t \ge e_t$ otherwise, forcing $c_1 + c_2 \ge 1 + e_1 + e_2$; both Case 1 ($e_1 = 0$ or $e_2 = 0$, $|U| \ge k + 1$) and Case 2 ($e_1 = e_2 = 1$, $c_1 + c_2 \ge 3$, $|U| \ge k + 1$) are airtight.
   - Theorem 1: from $\mathcal{I}_{1,1}$, $k$ pairwise-disjoint regions contain uncleared pairs whose separators lie entirely inside those regions, so $k - 1$ cops always miss at least one.
   - Theorem 2: from $\mathcal{I}_{i,j}$ with $(i, j) \ne (p, q)$, Case A forces $e_1 = e_2 = 0$, exactly $1$ cop per active region (hence $U \subseteq W_{\mathrm{core}}$), and $0$ cops in $W_{A,i} \cup W_{B,j}$; both $j < q$ (2 copies of $y_{j+1}^{(c)}$ vs 1 cop in $W_{B,j+1}$) and $j = q, i < p$ (3 copies of $(z_i^{(c)}, z'^{(c)}_i)$ vs 1 cop in $W_{B,1}$ and 1 cop in $W_{A,i+1}$, using $q \ge 2 \implies 1 \ne q$) leave an unseparated pair. Case B ($e_1 = e_2 = 1$) forces $c_1 + c_2 \ge 4$, impossible if $i = 1$ or $j = 1$; for $i, j \ge 2$, forces $c_1 = c_2 = 2$, $U \subseteq W_{\mathrm{core}}$, and $0$ cops in $W_{A,1} \cup W_{B,1} \cup W_{A,i} \cup W_{B,j}$, leaving some $\{x_1^{(c)}, y_2^{(c)}\}$ unseparated and moving to $\mathcal{I}_{1,2}$ with $\rho(1, 2) = pq - 1 > pq - q - 1 \ge \rho(i, j)$. Induction at $M = pq + 1$ gives $\tau(V) \ge pq + 1$.

---

## 3. Verifier Execution & Independent Adversarial Checks

- **Official verifier:** `.venv/bin/python -B -W error -u targets/behague-2105.09806-loc-capture-linear/verify.py` exited **`0`** (`43s`, `ALL CHECKS PASSED`), verifying $K_{1,5}$ (`1, 4`), $C_5$ (`2, 1`), and all 11 pairs $(p, q)$ from $(2, 2)$ through $(45, 45)$ ($n = 947, \zeta = 99, \mathrm{capt}_\zeta = 2026 > 1894$).
- **AST check on `verify.py`:** `ast.Div` = `[]`, `float` constants = `[]`, `math`/`decimal`/`mpmath` attributes = `[]` (pure integer, stdlib `collections.deque`, `itertools.combinations`, `sys` only). Construction in `build_counter_graph` verified to match `COUNTEREXAMPLE.md` (including 0-based to 1-based shifts on `Y`, `Z`, `Z'`).
- **Independent adversarial script (`scratch/audit_behague/check.py`, run with `-B`):**
  1. Verified $d \ge 6$, $2^{d-1} > 4d$, and $6p + 3q + 4d + 5 < 2^d$ for all $2 \le p, q \le 100$.
  2. Verified unique vertex names, exact independence of $D, U_D, T$ in $H$, $N_H(U_D) \subseteq D$, and exact pairwise-distinct $D$-code partition on $G_{2,2}$ and $G_{3,3}$.
  3. Verified **all 48** full branching robber trajectories on $G_{2,2}$ under Proposition 1's strategy capture in **exactly 5 rounds** (and confirmed `verify.py:249`'s `start_idx in (0, 2)` hits both an $S_1$-branch and an $S_2$-branch).
  4. Using literal BFS distance vectors in $G_{p,q}$ (distinguishing $0, 1, 2$), tested **exhaustively** all `51` canonical Case A placements on $G_{2,2}$, **exhaustively** all `5,400` Case B placements on $G_{3,3}$ across $(i, j) \in \{(2, 2), (2, 3), (3, 2)\}$, `15,000` random/duplicate placements (sizes $k$ and $\le k - 1$, including probes on $A, B, U_D, T, V(S_1), V(S_2)$ attempting distance-1 separation), and targeted Case B probes on $G_{2,2}$: **100% evaded safely** into an invariant of rank $\ge \rho(i, j) - 1$ (or a reset invariant).

---

## 4. Hygiene Check (`COUNTEREXAMPLE.md`)

- Balanced `$$` (`36`, even) and inline `$` (`1590`, even).
- `0` `file://` links, `0` `notes/` refs, `0` worker names, `0` `#NNN` board refs; both links are relative `[verify.py](verify.py)`.

---

## 5. Minor Non-Blocking Nits (No Fatal/Major Defects)

1. **Line-number citation (`COUNTEREXAMPLE.md:17`):** Cites `CaptureTime0520.tex`, §1, `lines 69–77` for the localization game rules; the exact rules are at `lines 63–65` (with capture time & $K_{1,n}$ at `L71`, $\beta(G)$ at `L73`, and graph standing assumptions at `L81`).
2. **Shorthand notation (`COUNTEREXAMPLE.md:155, 192`):** Refers to start pairs in "$S_1 \cup S_2$" rather than "$V(S_1) \cup V(S_2)$" (unambiguous in context).
3. **Dict-order reliance (`verify.py:249`):** `for start_idx in (0, 2):` implicitly relies on `buckets.values()` insertion order to test both an $S_1$- and an $S_2$-branch (confirmed to do so in our audit, though explicitly filtering by `S1_verts`/`S2_verts` or iterating all 4 branches is cleaner).
4. **Infinite-walk justification & unproved remark:** Theorem 1 implicitly invokes the standard omniscient-robber / Kőnig's lemma lift from indefinite belief-set survival to an infinite walk on finite $G$ (valid). The parenthetical in §7 (`L249`) noting that $r$-register generalization yields $\Omega((n/r)^r)$ and potentially exponential capture time is an unproved informal remark (not needed for refuting LCTC).
