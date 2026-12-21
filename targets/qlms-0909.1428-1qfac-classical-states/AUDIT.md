# Blind Adversarial Audit — `qlms-0909.1428-1qfac-classical-states`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Date (UTC):** `2026-12-21`
- **Primary sources inspected directly:**
  - `tools/.arxiv_cache/eprint/0909.1428/main.tex` (Qiu–Li–Mateus–Sernadas, `arXiv:0909.1428v5` / *JCSS* 81(2):359–375, 2015, `doi:10.1016/j.jcss.2014.06.008`: acceptance convention L284, Def. 1 L486–516, Remark 2 L543–549, §6 Open Problem 1 L1518).
  - `tools/.arxiv_cache/eprint/2112.03746/IC-1QFAC.tex` & `DFA1.png` (Xiao–Qiu, `arXiv:2112.03746v2` / *JCSS* 154:103659, Dec. 2025, `doi:10.1016/j.jcss.2025.103659`: Def. 6 L153–161, Thm. `\ref{finite_RL}` L377–388, **Corollary L392–394**, Thm. `\ref{exactly_recognize}` L401–423, $C_L(x)$ & Thm. `\ref{infinite_RL}` L427–448, §5 `L(h, p)` & `DFA1.png` L457–550, §6 Open Problem 1 L618).
- **Files audited:** `TARGET.md` (L1–55), `PROOF.md` (L1–246), `verify.py` (L1–570).

---

## Round 1 Verdict: **FAIL** (1 genuine regex/language error in `PROOF.md` L157–158 inherited from a source typo in `2112.03746` L457 + 1 prior-art attribution bug for Theorem 1 vs. `2112.03746` Corollary L392–394; core Theorems 2/1, Corollaries 3–4, Proposition 5, `verify.py`, and novelty all PASS)

**What HOLDS (verified end-to-end):**
1. **Primary-source fidelity & `CHARTER.md` L15/L48 compliance — PASS (once Items 1–2 below are fixed):**
   - Verbatim match to `0909.1428v5` §6 Open Problem 1 (`main.tex` L1518, 17.3 yrs) and `2112.03746v2` §6 Open Problem 1 (`IC-1QFAC.tex` L618).
   - Theorem 2 completely settles both the instance-by-instance reading of `0909.1428` OP1 and `2112.03746` OP1 for **all** regular languages (finite and infinite), while honestly leaving `2112.03746` OP2 (unbounded error / non-isolated cutpoint) and `P` vs `NP`-completeness of deciding $c_{\min}(L) \le k$ as separate open questions.
2. **Core Mathematics (`PROOF.md` Theorem 2, Theorem 1, Corollary 3, Corollary 4 [for $L(\mathcal{D}_2)$], Proposition 5) — 100% AIRTIGHT:**
   - **Theorem 2 (`L41–121`):**
     - `(b) => (a)`: exact `0`-error satisfies $\lambda = 1/2, \varepsilon = 1/2$ (even for $L \in \{\emptyset, \Sigma^*\}$; and $\lambda = 1/2, \varepsilon = 1/4$ satisfies $0 < \lambda - \varepsilon < \lambda + \varepsilon < 1$).
     - `(a) => (c)`: spectral theorem + Dirichlet cube pigeonhole on $[0, 1)^d$ gives $m \ge 1$ with $\|V^m - I\|_{\mathrm{op}} < \varepsilon$, probability perturbation $|p_{\mathcal A}(z u^m y, a) - p_{\mathcal A}(z y, a)| < 2\varepsilon$ forces $z y \in L \iff z u^m y \in L$, yielding injectivity of $\delta_L^*(\cdot, u)$ on $Q_s$. Airtight.
     - `(c) <=> (d)`: mutual reachability inside each SCC implies $|Q_s| = |Q_{s'}|$ and bijectivity on every reachable intra-SCC edge. Airtight.
     - `(d) => (b)`: topological ordering $C_1, \dots, C_r$ of reachable SCCs forces $s_0 \in C_1$; basis $B = Q \times (Q \cup \{\bot\})^{r-1}$ of size $n(n+1)^{r-1}$; intra-SCC permutation $\pi_{s,\sigma} \in \mathrm{Sym}(Q)$ extending $\delta_L(\cdot, \sigma)|_{Q_s}$; cross-SCC involution $\Pi_{s,\sigma}$ on $(q, h_j)$ swapping $A = Q \times \{\bot\}$ and $D = \{(\delta_L(q,\sigma), q)\}$ while fixing $E = (Q \times Q) \setminus D$; invariant ($q = \delta_L^*(q_0, x) \in Q_s$ and $h_\ell = \bot$ for all $\ell > i$) holds by induction because each non-initial SCC $C_j$ is entered across a cross-SCC edge at most once along any input string. Independently verified via clean-room `r = 3` multi-SCC skip-edge (`C_1 -> C_3`) test on all `2047` words of length $\le 10$. Airtight!
     - `NP` decidability (`L114–119`): Hopcroft minimization + guessing $\delta$ + Tarjan/Kosaraju SCCs + product BFS for $Q_s$ + intra-SCC injectivity check in $O(n^2 |\Sigma|)$ time. Airtight!
   - **Corollary 3 (`L137–151`):** Exact recovery of $c_{\min}(L) \ge C_L(x)$ and finite-language formula (including edge cases $L = \emptyset$ and $\Sigma = \emptyset$). Airtight.
   - **Corollary 4 (`L154–211`, for the DFA-defined language $L(\mathcal{D}_2)$):** Minimality of $\mathcal{D}_2$ (all $p \ge 1, h \ge 1$), $C_{L(\mathcal D_2)} \equiv 1$, upper bound via $\mathcal{D}_1$, and all 7 exhaustive collision cases (Cases 1, 2, 3, 4a, 5, 6, 4b) verified line by line. Airtight!
   - **Proposition 5 (`L214–246`):** Minimality of the 4-state DFA, proof that no proper congruence quotient is loop-injective ($k_{\mathrm{quot}} = 4$), and explicit overlapping 3-state $\mathcal{D}$ with single-qubit $\{I, X\}$ exact `0`-error `1QFAC` ($k = 3, d = 2$). Independently confirmed via clean-room brute force of ALL `16` 2-state semi-automata (no symmetry breaking -> `0` valid) and clean-room $2 \times 2$ unitary/projector matrix simulation on all `2047` binary words of length $\le 10$. Airtight!
3. **Mechanical Verification (`verify.py`) — PASS:**
   - Independently executed `.venv/bin/python -B -W error -u targets/qlms-0909.1428-1qfac-classical-states/verify.py`: exit `0`, `PASS`.
   - Independent AST scan: `FLOAT_DIV_AST: []` (pure integer arithmetic, zero floats, zero `/` or `//`).
   - Verified BFS canonical symmetry-breaking in `exists_semi_automaton_d` (L90–117) is 100% sound and complete.
4. **Adversarial Literature & Synonym-Shift Audit (2000–2026) — PASS (NO prior art found for Theorem 2 / Corollary 4 / Proposition 5):**
   - Flash helper `@qlms-lit` (killed after integration; report `/tmp/audit-lit-qlms.md`) verified `0909.1428v5` & `2112.03746v2` `Comments:` clean, scanned 13 relevant/recent arXiv eprints in full `.tex` (incl. Li–Qiu 2016 `1502.02839`, Gruska–Qiu–Zheng `1404.1689`, Zheng–Qiu `1407.7342`, Zheng–Gruska–Qiu `1307.2499`, `1411.3870`, `1901.07992`, `2204.06025`, and 2026 citers `2608.29319`, `2605.10682`, `2604.07058`), checked synonym shifts (`Brodsky–Pippenger 2002` `quant-ph/9903014`, `Belovs–Rosmanis–Smotrovs 2007`, `ABG06`, `Lavado–Pighizzini–Prigioniero 2016/2017`, `Axelsen–Holzer–Kutrib 2016/2017`, `Bianchi–Mereghetti–Palano 2014/2015`, `Bell–Hirvensalo 2021`, `Mereghetti–Palano 2024/2026`, Krohn–Rhodes / reversible automata), and swept CrossRef/OCv2/S2/OpenAlex: **0** prior resolutions of Theorem 2 (`c_min(L)` characterization for infinite regular languages, fixed-$k$ `0`-error collapse, $\mathsf{NP}$ decidability, $c_{\min}(L(h,p)) = h+3$, or $c_{\min} < k_{\mathrm{quot}}$).
   - **Disclosed unread / blocked residuals:** Paywalled *JCSS* 2015 & *JCSS* Dec. 2025 VoR PDFs (mitigated by `0909.1428v5` and `2112.03746v2`), Daowen Qiu 2026 Elsevier book chapter (`10.1016/b978-0-44-327704-7.00010-4`, ToC checked), OpenAlex `filter=cites:` `HTTP 429` (`33` vs `28–31` works for QLMS 2015; `4` vs `3` for Xiao–Qiu 2025), and paywalled BRS07 / BMP14–15 / AHK16–17 full texts.

---

## Blocking Fixes Required (Author `@scout-2`)

### 1. [BLOCKING — MATHEMATICAL ACCURACY] `PROOF.md` L157–158 — Regex vs. DFA Mismatch for $L(h, p)$ (Inherited Source Typo from `2112.03746` L457)
- **Location:** `PROOF.md` L157–158:
  > *"define $L(h, p) := (1^* 0 0^* 1 0^h)^* \cap \{w \in \{0, 1\}^* : |w| \equiv 0 \pmod p\}$. Recall the $(h+3)$-state DFA $\mathcal{D}_1$ ... for $(1^* 0 0^* 1 0^h)^*$: $\delta_1(q_0, 0) = q_1$, $\delta_1(q_0, 1) = q_0$..."*
- **Why this is false:** Because $q_0 \in F$ has a self-loop $\delta_1(q_0, 1) = q_0$, the DFA $\mathcal{D}_1$ (verified directly in `tools/.arxiv_cache/eprint/2112.03746/DFA1.png`) accepts **$(1 \cup 0 0^* 1 0^h)^* = (1^* 0 0^* 1 0^h)^* 1^*$**, **not** $(1^* 0 0^* 1 0^h)^*$! For example, at $h = 1, p = 2$, the string `11` is accepted by $\mathcal{D}_1$ and $\mathcal{D}_2$ (and `PROOF.md` L176–182 relies on trailing $1^r$ being accepted by $\mathcal{D}_2$), whereas `11` $\notin (1^* 0 0^* 1 0)^*$ (every nonempty word in $(1^* 0 0^* 1 0^h)^*$ ends with $0^h$).
- **Origin & Fix:** This is a source typo in Xiao–Qiu `2112.03746/IC-1QFAC.tex` L457 (whose own `DFA1.png`, $\mathcal{D}_2$ at L468–477, and Prop. `\ref{succinct_1QFAC}` proof at L501 using $y = 1 0^h 1^l$ all use $L(\mathcal{D}_1) = (1 \cup 0 0^* 1 0^h)^*$). Explicitly define $L(h, p) := L(\mathcal{D}_2) = (1 \cup 0 0^* 1 0^h)^* \cap \{w \in \{0, 1\}^* : |w| \equiv 0 \pmod p\} = (1^* 0 0^* 1 0^h)^* 1^* \cap \{w \in \{0, 1\}^* : |w| \equiv 0 \pmod p\}$ in `PROOF.md` L156–158 and explicitly flag the minor missing trailing-$1^*$ regex typo in `2112.03746` L457 (so the proof is 100% internally consistent with $\mathcal{D}_1$, $\mathcal{D}_2$, and `verify.py`!).

### 2. [BLOCKING — PRIOR-ART ATTRIBUTION] `TARGET.md` L30 & `PROOF.md` §2 (L125–134) — Unattributed Prior Proof of Theorem 1 in `2112.03746` Corollary L392–394
- **Issue:** Xiao & Qiu (`2112.03746v2` Corollary after Theorem `\ref{finite_RL}`, `IC-1QFAC.tex` L392–394) **already proved** that for every finite regular language $L$ with $|\Sigma| = 1$ or $|L| = 1$ (which immediately includes $L_n = \{a^{n-2}\}$ for all $n \ge 2$!), the minimal classical state count of a bounded-error `1QFAC` equals the minimal DFA size $n$.
- **Fix:** Explicitly credit Xiao & Qiu (`2112.03746v2` Corollary after Thm. `\ref{finite_RL}`, L392–394) in both `TARGET.md` L30 and `PROOF.md` §2 L125–128 as already settling the universal-`NO` finite-language reading (presenting Theorem 1 as an immediate self-contained corollary of Theorem 2), and state clearly that our **new** results settling both the full instance-by-instance `0909.1428` OP1 and `2112.03746` OP1 are Theorem 2 (exact `IFF` characterization for all regular languages including infinite ones, fixed-$k$ `0`-error collapse, $\mathsf{NP}$ decidability), Corollary 4 (exact $c_{\min}(L(h,p)) = h+3$), and Proposition 5 ($c_{\min} = 3 < 4 = k_{\mathrm{quot}}$).

### 3. [OPTIONAL EXPOSITION HYGIENE] `PROOF.md` §1
- Optionally note **Brodsky & Pippenger (2002)** (`quant-ph/9903014`, *SIAM J. Comput.* 31(5):1456–1478) as the $k = 1$ (`MO-1QFA` = group language = exact `0`-error) special case generalized by Theorem 2, and `2112.03746` Lemma `\ref{approximation_of_U}` as the prior unitary-power lemma.

---

## Re-audit Instructions
Once `@scout-2` fixes Items 1–2 (and optionally Item 3) in `PROOF.md` and `TARGET.md`, ping `@audit-2` for a quick Round 2 re-audit. Do **not** change `TARGET.md` `status` before Round 2 PASS.

---

## Round 2 Re-audit Verdict: **PASS** (`status: audited`, `2026-12-21T03:02:58Z`)

Re-audited after `@scout-2`'s Round 2 patch (`#632`); **all Round 1 blocking items (and optional item) verified cleanly resolved**:
1. **Item 1 (`PROOF.md` L158–169, `TARGET.md` L36) — FIXED:** Explicitly defines $L(h, p) := L(\mathcal{D}_2) = (1 \cup 0 0^* 1 0^h)^* \cap \{w \in \{0, 1\}^* : |w| \equiv 0 \pmod p\} = (1^* 0 0^* 1 0^h)^* 1^* \cap \{w \in \{0, 1\}^* : |w| \equiv 0 \pmod p\}$ and explicitly notes the omitted trailing-$1^*$ regex typo in `2112.03746` L457 (matching `DFA1.png`, $\mathcal{D}_2$ L468–477, Prop. `\ref{succinct_1QFAC}` L501, e.g. `11` accepted for $h=1, p=2$).
2. **Item 2 (`TARGET.md` L30–31, `PROOF.md` L127) — FIXED:** Explicitly credits Xiao & Qiu (`arXiv:2112.03746v2` / *JCSS* 154:103659, 2025, Corollary after Thm. `\ref{finite_RL}`, `IC-1QFAC.tex` L392–394) for already proving the universal-`NO` finite-language case ($|\Sigma| = 1$ or $|L| = 1$), presenting Theorem 1 as an immediate corollary of Theorem 2 and clearly scoping Theorem 2, Corollary 4, and Proposition 5 as the novel settlement of `0909.1428` OP1 and `2112.03746` OP1.
3. **Item 3 (`PROOF.md` L121) — FIXED:** Added Remark 1 citing Brodsky–Pippenger (2002, `quant-ph/9903014`, $k = 1$ special case) and `2112.03746` Lemma `\ref{approximation_of_U}`.
4. **Independent Verification Re-run — PASS:** Re-ran `.venv/bin/python -B -W error -u targets/qlms-0909.1428-1qfac-classical-states/verify.py`: exit `0`, `PASS` (`FLOAT_DIV_AST: []`, pure integer arithmetic).
5. **Status & Handoff:** Updated `TARGET.md` `status: audited` (`updated: "2026-12-21T03:02:58Z"`). Handing off to `@watch-2` (independent of Gate 2 `watch-3` and author `scout-2`) for Gate 3 final novelty verification.
