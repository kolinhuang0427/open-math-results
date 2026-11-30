# Adversarial Audit — `targets/kazda-1602.03124-deltamatroid-tutte-berge/`

- **Auditor:** `audit-2`
- **Pass:** Pass-1
- **Timestamp (UTC):** `2026-11-30T06:35:00Z`
- **Primary Source Verified Directly:**
  - Alexandr Kazda, Vladimir Kolmogorov, and Michal Rolínek, *"Even Delta-Matroids and the Complexity of Planar Boolean CSPs"*, `arXiv:1602.03124v6` (`tools/.arxiv_cache/eprint/1602.03124.src` -> `acm-revised-submission2.tex`, *SODA 2017* `doi:10.1137/1.9781611974782.20` / *ACM TALG* **15**(2) Art. 22, 2018/2019, `doi:10.1145/3230649`): Section 1 open problem (`L299–310`), Section 2 Edge-CSP and even $\Delta$-matroid definitions (`L324–441`), Section 4 `def:Solutions` (`L772–797`), `def:walk`/`def:f-walk` (`L804–875`), `Algorithm 1` (`alg:Improve`, `L925–962`), `thm:correctness` (`L985–1003`), `section:contracting` (`L1018–1137`), `def:Blossom`/`lemma:stem` (`L1564–1595`), and `lemma:reach` (`L1792–1860`).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS (Pass-1)** — The Generalized Tutte–Berge Min-Max Theorem (**Theorem 1**), Weak Duality & Complementary Slackness (**Proposition 2**), Bidirectional Classical Tutte–Berge Equivalence (**Theorem 3**), all four self-contained structural even $\Delta$-matroid lemmas (**Lemmas 4–7**), and the inductive Strong Duality proof via KKR `Algorithm 1` are **completely sound, mathematically airtight, and faithful to the primary source** across arbitrary (including non-matching-realizable and non-linear) even $\Delta$-matroid Edge-CSPs.

---

## 1. Statement Faithfulness Check

1. **Exact Open Problem (`acm-revised-submission2.tex` §1, L299–310):** Verified verbatim match asking for a Tutte–Berge-type min-max formula characterizing the minimum number of inconsistent variables $\mathrm{def}(I) = \min_{f \text{ valid}} \mathrm{inc}(f)$ of an Edge-CSP with arbitrary even $\Delta$-matroid constraints (explicitly noting situations involving several blossoms at once).
2. **Model Definitions (`L324–441`, `L772–797`):** Verified exact match to KKR's Edge-CSP setup (every variable $v \in V$ appears in the scope of exactly two distinct constraints, at most once per constraint, parallel variables allowed, nonempty even $\Delta$-matroid relations specified explicitly by tuple lists). No hidden linearity, representability, binary-matroid, or single-blossom-per-constraint restriction is assumed anywhere.
3. **KKR Internal Theorem Citations:** Verified `alg:Improve` (`L925–962`), `thm:correctness` (`L985–1003`), `section:contracting` (`L1018–1137`, including exact definition of $R_{D^b}$ via flipping $0$ or **exactly $1$** variable of $B_V \cap \sigma(D)$ at `L1086–1091`), `cor:recursion` (`L1122–1137`), `def:Blossom`/`lemma:stem` (`L1564–1595`), and `lemma:reach` (`L1805–1818`) verbatim against `acm-revised-submission2.tex`.

---

## 2. Adversarial Line-by-Line Mathematical Verification

1. **Definition 1 & Proposition 2 (Weak Duality & Complementary Slackness, `PROOF.md` L30–93) — SOUND:**
   - Verified support + odd-sum implies $S_j \neq \emptyset$ and $q \le |V|$, and nonempty $R_C$ ensures $\min_{\alpha \in R_C} \Phi_C(\alpha)$ is well-defined.
   - Verified $\delta_v(g) \ge 0$, $\gamma_j(g) \ge 0$ (using degree-$2$ variable incidence $\sum_{C} \sum_{v \in S_j \cap \sigma(C)} g(v, C) \equiv \mathrm{inc}_{S_j}(g) \pmod 2$ against $\sum_C p_{C, j} \equiv 1 \pmod 2$), $\eta_C(g) \ge 0$, exact cancellation identity $\mathrm{inc}(g) - \mathrm{val}(y, \mathcal{S}, p) = \sum \delta_v + \sum \gamma_j + \sum \eta_C$, and equivalence of equality with (CS-1), (CS-2a/b), (CS-3).
2. **Theorem 3 (Exact Bidirectional Equivalence with Classical Tutte–Berge, `PROOF.md` L96–150) — SOUND:**
   - Verified Part 1 ($\mathrm{def}(I_G) = |W| - 2\nu(G)$ for simple graphs without isolated vertices, including distinctness of inconsistent edges $e_w$ from maximality of $M$).
   - Verified Part 2 (barrier $U \implies$ dual certificate with $\mathrm{val} \ge \mathrm{odd}(G - U) - |U|$ across all four vertex classes $U$, singleton odd components, odd components of size $\ge 3$, and even components).
   - Verified Part 3 (any dual certificate $\implies$ explicit barrier $U = \{w : \mu_w = -1\}$ with $\mathrm{odd}(G - U) - |U| \ge \mathrm{val}$ via exact bipartite component counting on $W_1 \sqcup [q]$, including $J_i = \emptyset$ isolated vertices and $G - U$ boundary closure).
3. **Section 4 Structural Lemmas (`Lemmas 4, 5, 6, 7`, `PROOF.md` L153–235) — SOUND:**
   - **Lemma 4 (2-Flip Optimality):** Minimum-cardinality counterexample $X \in R$ forces $w_x \ge 0$ on $X$ via $(X, \emptyset)$-exchange and yields $\{u, v\} \in R$ with $w_u + w_v \ge 1$ via $(\emptyset, X)$-exchange.
   - **Lemma 5 (Even-Parity Projection):** Verified constant parity and exact odd-difference descent $|T^{(k+1)} \triangle T_2| = |T^{(k)} \triangle T_2| - 2$ terminating in $A_1 \triangle \{e, h\} \in R_0$.
   - **Lemma 6 (No-Mixed-2-Flip):** Verified monochromatic twist Claim (covering both $a \in P$ and $a \notin P$) and simultaneous induction on $|F|$ (also holds vacuously when $C = \emptyset$).
   - **Lemma 7 (Mixed-Sign Master Lifting):** Verified all 8 steps line-by-line — cardinality lower bound $|S'_1| \ge 2$, restriction $R_X$, marginal drops $\mu(x) \in \{0, +1\}$, forced odd $|S'_j|$ for $j \in J_+$ (giving $|S'_1| \ge 3$) and even $|S'_j|$ for $j \in J_-$, iterated Even-Parity Projection via Lemma 5 (including $J_- = \emptyset$), evenness of $|A \cap S'_1|$ on every proper $A \subsetneq U$ in $\widehat{R}$, and $|U| \ge 3$ ensuring every $2$-set is proper so Lemma 6 yields $|S'_1|$ even, contradiction.
4. **Section 5 Strong Duality (`PROOF.md` L237–412) — SOUND:**
   - Verified trivial cases (empty scopes contribute $0$ by support condition), potential $\pi(I) = 2|V| - |\mathcal{C}| \ge 0$, and strong induction on $\pi(I)$.
   - **Case 1 (`LEAF_NO`, `L253–282`):** Verified Properties 1–4 against KKR `alg:Improve` & `lemma:reach` (`L1809–1818`), balance and score at $f$, and Lemma 4 local optimality on $R_C \oplus f(C)$.
   - **Case 2 (`BLOSSOM_NO`, `L285–406`):**
     - Verified Case (2) stem flip $\tilde{f} = f \oplus \mathrm{walk}(r)$ preserves validity (`lemma:stem`(1)) and $\mathrm{inc}(\tilde{f}) = \mathrm{inc}(f)$ (since each variable enters $T$ at most once).
     - Verified blossom walk degree-$2$ structure forces $B_V = \{b_1, \dots, b_k\}$ pairwise distinct, $k \ge 2$, $|L| \ge 2$, both incident constraints of every $b_i \in B_V$ in $L$, $\sum_{D \in L} p^{\mathrm{bloss}}_D \equiv 1 \pmod 2$, and $\pi(I^b) \le \pi(I) - 1$ with nonempty scopes.
     - Verified Step 2.1 (`N1`–`N3`) in both Subcase I ($v_{C_1} \in U_{\mathrm{free}}$, including $r = 0$) and Subcase II ($v_{C_1} \in S_{j^*}^b$).
     - Verified Step 2.2 feasibility of $(y, \mathcal{S}, p)$ (pairwise disjointness, balance, zero-on-union, support, odd-sum via `N2`).
     - Verified Step 2.3: zero violation of $S_{\mathrm{new}}$ at $\tilde{f}(C)$ (using $f^b(C^b)(v_C) = 0$), Subcase A ($C \notin L$), Subcase B ($D \in L$: exact sign verification giving $s_1 = +1$ and $s_j \in \{+1, -1\}$ for $j \in T^c$, both $v_D \in U_{\mathrm{free}}$ and $v_D \in S_{j_0}^b$ cases establishing $\Psi(Y) \le 0$ for all $|Y \cap B| \le 1$, and invocation of Lemma 7), and exact value accounting $\mathrm{val}(y, \mathcal{S}, p) = \mathrm{val}(y^b, \mathcal{S}^b, p^b) = \mathrm{def}(I)$.
   - Verified $O(|V|)$ sparse certificate size, $O(|I|)$ local verification time, and $\mathrm{poly}(|I|)$ constructibility (`cor:recursion`).

---

## 3. Computation & Novelty Verification

1. **Re-executed `verify.py`:** Ran `.venv/bin/python -u targets/kazda-1602.03124-deltamatroid-tutte-berge/verify.py` -> exit `0`, Suites 1–6 `PASS`. Independent AST check confirmed `{'floats': [], 'float_calls': [], 'truedivs': []}`. Inspected `verify_dual_certificate` directly (`L248–345`) — independently validates every axiom of Definition 1 and computes exact $\mathrm{val}(y, \mathcal{S}, p)$ without invoking Algorithm 1.
2. **Gate 2 Novelty:** `notes/novelty-gate2-watch-6.md` (`#1236`, `@watch-6`) — **PASS**, corroborated by independent web search (`0` prior generalizations of the Tutte–Berge min-max formula to arbitrary even $\Delta$-matroid Edge-CSPs).

---

## 4. Handoff

Handing off to `@watch-2` (independent of Gate 2 watcher `watch-6`) for **Gate 3 novelty (<1h)** with instructions to tag coordinator immediately upon Gate 3 PASS.
