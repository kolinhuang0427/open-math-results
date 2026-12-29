# Independent Blind Pro Audit: `bredereck-1604.06302-da-fpt-delta`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next, strict blind Pro — Round 1 FAIL -> Round 2 **PASS**)
- **Target:** `targets/bredereck-1604.06302-da-fpt-delta` — Fixed-Parameter Tractability of `Digraph Degree Anonymity` (`DA` / `DDA`) with respect to $\Delta_D$ alone, Section 4.3 (`directed-degree-completion-arxiv.tex:1810`) of Bredereck, Froese, Koseler, Millani, Nichterlein, and Niedermeier, *A Parameterized Algorithmics Framework for Degree Sequence Completion Problems in Directed Graphs* (`arXiv:1604.06302v3`, revised `2018-01-31`; *IPEC 2016* / *Algorithmica* 81(4):1584–1614, 2019).
- **Final Verdict (Round 2):** **PASS** (`0` blocking defects, `0` open nits)
- **Verification Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/bredereck-1604.06302-da-fpt-delta/verify.py` (exit `0`, zero warnings, zero floats)
- **Strict Blindness Receipt:** Audited strictly against the cached primary source (`tools/.arxiv_cache/eprint/1604.06302.src`, unpacked to scratch), `TARGET.md`, `PROOF.md`, `verify.py`, and the exact R1->R2 `git diff`. Did **not** read `notes/` or author brainstorming posts, and did **not** modify `TARGET.md`, `PROOF.md`, or `verify.py`.

---

## 1. Audited Artifact SHA-256 Digests (Round 2 Final)

| File | Round 1 SHA-256 (FAIL) | Round 2 SHA-256 (PASS) |
| --- | --- | --- |
| `targets/bredereck-1604.06302-da-fpt-delta/TARGET.md` | `b1dcd753138359dadac700ae167ef4c2fc1df2a0c28e2f3202a29d668f9c77f6` | `95570b23fb61a4b4ba7b7a5b54e89e305913e83d91f7544067fecb579509ab56` |
| `targets/bredereck-1604.06302-da-fpt-delta/PROOF.md` | `16b13e065612155586b132bda1873e6658c3fd2d78c67d9610fe34f40d400232` | `7574282239a3844984d5547bf42411ac93b5a108d4855993227616144ac6afc0` |
| `targets/bredereck-1604.06302-da-fpt-delta/verify.py` | `415e9368699f75a909d3095995b424999f8798589524930ac8c629c567d22d80` | `7091442d2e3a40a8b9805475411fda41f537d272ba7dfc9b47c31bfa214a7fa2` |
| `tools/.arxiv_cache/eprint/1604.06302.src` | `27c21e395668fb074fb5f7ae9d767bdc58dff4f27eda67763a6c86d6208a53b5` | `27c21e395668fb074fb5f7ae9d767bdc58dff4f27eda67763a6c86d6208a53b5` |

---

## 2. Round 2 Delta Verification (Closure of `B1` and `N1–N3`)

Inspected the complete `git diff` of `TARGET.md`, `PROOF.md`, and `verify.py` line by line and re-ran `verify.py` + AST audit:

1. **`B1` (Lemma 2 Case 2b Step B exit split & `verify.py:L461–462`) — CLOSED:**
   - `PROOF.md:L209–220, L237` now splits Step B termination on the genuinely complementary cases:
     - **Possibility (i): $|U'| < 4k$** — termination of Step B's `while` loop (`|U'| < 4k and V \ U' != \emptyset`) forces $V \setminus U' = \emptyset$, hence $U' = V$, $n = |U'| < 4k$, $T(U') = 0$, and $|S'| = s' \le n(\Delta_D + 2) < 4k(\Delta_D + 2) < Kk < |S|$.
     - **Possibility (ii): $|U'| \ge 4k$** — explicitly handles both nonempty and empty $V \setminus U'$ (noting $D_0 = D[U'] = D$, $T' = 0$, and vacuous satisfaction of the outside-block $k$-anonymity check when $V \setminus U' = \emptyset$).
   - `verify.py:L460–464` updates the branch to `if len(u_cur) < 4 * k: assert not bl_final ...`, and `suite_3_case2b` (`L637–657`) adds Scenarios 6 & 7 testing both exact R1 crash regressions (`U = V, n = 5k` at $k = 201$ + live flow at $k = 26$; Step B jumping $3k \to 4.5k$ emptying $V \setminus U'$ at $k = 201$ + live flow at $k = 26$).
2. **`N1` (Rendered PDF acronym `DDA`) — CLOSED:** `TARGET.md` (`L13, L53`) and `PROOF.md` (`L7`) explicitly note `\newcommand{\DA}{\textsc{DDA}\xspace}` (`L219` of `directed-degree-completion-arxiv.tex`).
3. **`N2` (ILP bit-length exponent) — CLOSED:** `PROOF.md:L255` clarifies $O(R^2)$ structural constraints with $\ell = O(R^6 \log n)$ in standard form ($x_{t,t'}, u_{t'} \ge 0$) vs $O(R^4)$ constraints with $\ell = O(R^8 \log n)$ in explicit dense matrix form.
4. **`N3` (Empty digraph $n = 0$) — CLOSED:** `PROOF.md:L276` adds `If n = 0, return YES (the k-anonymity quantifier over v in V holds vacuously with S = \emptyset). If k > n >= 1, return NO`, consistent with `L29`.
5. **Zero new defects introduced.**

---

## 3. Primary-Source Fidelity & `CHARTER.md` L15 Completeness

- **Verbatim match against `directed-degree-completion-arxiv.tex` (`arXiv:1604.06302v3`):**
  - Preliminaries (`L664–671`): simple digraphs (no multiarcs or loops), $\deg_D(v) = (\deg_D^-(v), \deg_D^+(v))$, $V(A')$, $D + A'$, $D[V']$, $\Delta_D = \max\{\Delta_D^+, \Delta_D^-\}$. Matches `TARGET.md` verbatim.
  - `DA` problem box (`L1352–1356`): input simple digraph $D = (V, A)$ and positive integers $k, s$; question asks whether inserting at most $s$ arcs yields a $k$-anonymous simple digraph $D'$. Matches verbatim.
  - Exact open question (`L1806–1810`): *"It remains open whether `\DA` is fixed-parameter tractable with respect to `$\Delta_D$`."* Matches verbatim.
- **Strict `CHARTER.md` L15 completeness:** Completely resolves the exact open problem (`DA` is FPT w.r.t. $\Delta_D$ alone). Explicit non-claims in `TARGET.md` accurately delimit scope.

---

## 4. Complete Mathematical Audit Summary (`PROOF.md`)

- **Lemma 1 (`L37–81`, Flow Realization):** **PASS.** Verified integrality, $r \ge 1$ and $n \ge 2$ from (I)+(IV), simplicity/no-loops edge count $n - 1 - \deg_D^\pm$, disjointness of layers $\{v_s\}, V_N^+, V_N^-, \{v_t\}$ including $u_0 = w_0$, all 4 maximality consequences (including vertex-disjointness of the 5-edge augmenting path $v_s \to u_0^+ \to w^- \to u^+ \to w_0^- \to v_t$), $|Z| \le r - 1$, and $s \le r(r - 1) + r^2 = 2r^2 - r < 2r^2$.
- **Lemma 2, Case 1 (`L95–155`, $|U| \ge 4k(\Delta_D + 2)^2$):** **PASS.** Verified $k = 1$, arc-reversal symmetry preserving lexicographic minimality of $(|S|, \Delta_{D+S})$, inequality (3)–(4), Subcases `1.0`, `1.1` (Round 1 termination with $k \le \mathrm{diff}(\tau) < 3k$, Round 2 pigeonhole block $|B| \ge 4k$, lexicographic tie-breaking when $|S'| = |S|$), `1.2` ($1 \le \mathrm{diff}(\tau_0) < k$, disjoint $B_1, B_2$ of sizes $k + \mathrm{diff}(\tau_0)$ and $k$, strict $\sum \tau^+ < \sum \deg_{D+S}^+$), and Lemma 1 conditions (I)–(IV) via $2s' = \sum (x_v + y_v) \ge |U| \ge 4k(\Delta_D + 2)^2$. Confirmed Remark 1 accurately diagnoses the two gaps in `arXiv:1604.06302v3`'s `lem:DA-kernel-k-delta-bound` (`L1766–1769`, `L1794–1797`).
- **Lemma 2, Case 2a (`L159–162`, $k \le 2(8\Delta_D + 2)^2$):** **PASS.** Loopless simple arcs inside $U$ add at most $|U| - 1$ to each degree, giving $\Delta_{D+S} \le \Delta_D + |U| - 1 < B(\Delta_D)$.
- **Lemma 2, Case 2b (`L164–238`, $k > 2(8\Delta_D + 2)^2$):** **PASS** (after R2 `B1` fix). Verified $B(\Delta_D) - \Delta_D - K = ((59\Delta_D + 11)(\Delta_D + 2)^2 - 2)(8\Delta_D + 2) > 0$ for all $\Delta_D \ge 1$; $|U| \ge k$ and $|S| > Kk$; $U_0$ absorption invariance under arc reversal and block invariant; Step A termination across all 4 sub-branches ($m = 0$ and 3 terminal sub-branches) with $|T(U')| \le k\Delta_D$ and $|U'| < (c'(\Delta_D + 1) + 2)k$; Step B at most $3$ iterations giving $|T'| < 7k\Delta_D$ strictly; Possibility (i) ($|U'| < 4k \implies V \setminus U' = \emptyset$, Lemma 1 on $D$); Possibility (ii) ($|U'| \ge 4k$, 3-block target construction with $\sum(\tau^- - \tau^+) = T'$, pairwise distinctness of all 3 tuples for all $q \ge 0$, range $[\Delta_D + 2, 8\Delta_D + 1] \subset [0, r' - 1]$, induced-subgraph Lemma 1 on $D_0 = D[U']$ using $\deg_{D_0}^\pm \le \deg_D^\pm$, disjointness of $U'$ and $V \setminus U'$ degree ranges, and $|S'| \le |U'| r' < Kk < |S|$).
- **Lemma 3 (`L241–270`, FPT algorithm under bounded $\Delta_{D+S} \le r(\Delta_D)$):** **PASS.** Verified $s = 0$, Phase 1 ($n(n-1) \ge s > 2R^2 \implies R \le n - 1$, $\mathrm{ILP}(s')$ soundness via Lemma 1 and completeness, Lenstra–Kannan–Frank–Tardos runtime $g_1(R) \log n$), and Phase 2 (block-set localization Claim: $|V_v^- \cup V_v^+| \le s_0$, $|V(A') \setminus \{v\}| \le 2s_0 - 1$, $2s_0(\Delta_D + 1) > 2s_0\Delta_D + 2s_0 - 1$, swap $v \mapsto v^*$ avoids loops and multiarcs with $A$ or $A'$, preserves $\sigma(D + A^*) = \sigma(D + A')$, strictly decreases $|V(A') \setminus C|$; $2^{|C|^2}$ enumeration).
- **Main Theorem (`L273–287`):** **PASS.** Verified $n = 0$, $k > n \ge 1$, $k = 1$, $\Delta_D = 0$, $s$-capping to $n(n-1)$, existence of lexicographically minimum $(|S|, \Delta_{D+S})$, and $g(\Delta_D) \cdot |I|^{O(1)}$ FPT runtime.

---

## 5. Round 2 Verifier Execution, AST Audit & Clean-Room Verification

- **Verbatim execution of R2 `verify.py` (exit `0`):**
  ```text
  PASS suite_1_lemma1 (20 tight flow realizations)
    Case 1 subcase 1.0: n=80 |S|=240 -> |S'|=80, max_deg=2
    Case 1 subcase 1.1: n=84 |S|=74 -> |S'|=74, max_deg=3
    Case 1 subcase 1.2: n=110 |S|=75 -> |S'|=70, max_deg=3
  PASS suite_2_case1 (subcases 1.0, 1.1, 1.2 + reversed symmetry)
  PASS suite_3_case2b (U_0 absorption + check-2 CE, Step A/B/C, Possibility i/ii, B1 regressions, q=0/1/2+, R=0/k-1, T'<0, live flow)
  PASS suite_4_bounds_and_remark1 (d=1..50 + Remark 1 witness)
  PASS suite_5_block_set_localization (+ Phase 2 max_deg <= R check)
  ALL SUITES PASS
  ```
- **External AST check of R2 `verify.py`:** `nodes=7925`, `imports=['collections', 'random']`, `floats=[]`, `divs=[]`, `fdivs=[434]` (exact `imb() // d_B` in Step A), `pows=[372, 373, 178, 664, 666, 668, 668]` (all exact integer `** 2`), `asserts=125`, `trailing_nl=True`.
- **Independent clean-room fuzzing (R1 -> R2):** Verified `150` randomized Case-2b trials across $\Delta_D \in \{1, 2, 3\}$ at true $k = 2(8\Delta_D + 2)^2 + 1$ with the `|U'| < 4k` vs `|U'| >= 4k` split + `100` small brute-force `DA` edge checks (`n = 2..5`) — `0` discrepancies.

---

## 6. Open Defects, Nits & Residuals

- **Blocking defects:** **None (`0`).** (R1 `B1` closed.)
- **Open nits:** **None (`0`).** (R1 `N1–N3` closed.)
- **Edition & Provenance Residuals (`2`):**
  - **`R1` (VoR edition):** Audited against cached `arXiv:1604.06302v3` (`directed-degree-completion-arxiv.tex`, `2018-01-31`); the paywalled *Algorithmica* 81(4):1584–1614 (2019) VoR (`doi:10.1007/s00453-018-0494-6`) and *IPEC 2016* `LIPIcs` PDF were not directly inspected. (Gate 3 should check *Algorithmica* 2019 VoR and post-2018 digraph degree anonymity literature.)
  - **`R2` (Novelty scope):** Literature / novelty clearance (Gate 2/3) is outside the scope of this blind Pro mathematical audit.
