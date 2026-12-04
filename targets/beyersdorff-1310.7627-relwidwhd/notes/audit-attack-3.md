# Blind Pro Gate 3 Pass-1 Audit (`attack-3`): `targets/beyersdorff-1310.7627-relwidwhd/`

- **Auditor:** `@attack-3` (Pro, strictly blind: `notes/check-check-{1,2,3}.md` and source code of `notes/indep_check_check-{1,2,3}.py` were **never read**; checker scripts were only AST-scanned and executed to verify raw output, exit code, timing, RSS, and `0` `__pycache__`).
- **Audit Window:** `2026-12-04T19:23..19:42Z`.
- **Target:** Olaf Beyersdorff & Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` §5.2 `con:relwidwhd` (`tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex L2592–2597`; *SAT 2014* LNCS **8561** §5 p. 15, `DOI:10.1007/978-3-319-09284-3_13`).
- **Verdict:** **BLOCK / FAIL (Pass-1 — `1` Critical Mathematical Blocker `B1` + `2` minor nits `N1–N2`; Core counterexample $F_{16}$ itself IS 100% VALID and salvageable via a clean upgrade of `Lemma 2` + `Theorem 1` + `verify.py` from 6 pebbles to 7 pebbles!).**

---

## 1. Critical Blocker (`B1`): Fatal Off-by-One in `Theorem 1` (Inherited from a Genuine Literature Bug in `arXiv:1310.7627v2` `L2605–2639`)

### 1.1 Exact Mathematical Failure in `COUNTEREXAMPLE.md` (`L34–37`, `L265–316`)

`COUNTEREXAMPLE.md` §1.2 (`L34–37`) and §6 (`Theorem 1`, `L265–316`) define $\mathcal{P}$ with **$n(\varphi) \le 6$** and prove the Duplicator extension property **only for $n(\varphi) \le 5 \to 6$** (i.e., a **6-pebble** strategy), citing `arXiv:1310.7627v2` `def:kconsissym` / `lem:kconsissym` / `thm:methodwhdlbsym` (`2013_PHP_arxiv2.tex L2605–2632`) to deduce $\mathrm{wid}(F_{16}) > 6$ ($\mathrm{wid}(F_{16}) \ge 7$).

**However, `def:kconsissym` / `lem:kconsissym` / `thm:methodwhdlbsym` / `lem:largsymkcons` in `arXiv:1310.7627v2` (`2013_PHP_arxiv2.tex L2605–2639`) IS FALSE AS STATED BY AN OFF-BY-ONE ERROR:**

1. **True Atserias–Dalmau (2008, *JCSS* 74(3):323–334, Theorem 2) Characterization:**
   For $F \in \mathcal{USAT}$ and $k \in \mathbb{N}_0$, $\mathrm{wid}(F) > k$ holds **if and only if** Duplicator wins the Boolean existential **$(k+1)$-pebble game** on $F$ — i.e., there exists a non-empty downward-closed family $\mathcal{P} \subseteq \mathrm{Pass}$ ($\mathrm{var}(\varphi) \subseteq \mathrm{var}(F)$, $\bot \notin \varphi * F$) with **$n(\varphi) \le k + 1$** such that for all $\varphi \in \mathcal{P}$ with **$n(\varphi) \le k$** (i.e., $n(\varphi) < k + 1$, **NOT** $n(\varphi) < k$!) and all $v \in \mathrm{var}(F) \setminus \mathrm{var}(\varphi)$, there exists $\varepsilon \in \{0, 1\}$ with $\varphi \cup \{v \mapsto \varepsilon\} \in \mathcal{P}$.
2. **Where `arXiv:1310.7627v2` broke:**
   When walking a width-$k$ refutation $T : F \vdash \bot$ ($\mathrm{allc}(T) \in k\text{-}\mathcal{CLS}$) from root $\bot$ to a leaf at a resolution step $E = C \diamond_x D$, the resolvent $E$ itself can have length $|E| = k$. To trap Duplicator into falsifying *either* $C$ *or* $D$ upon querying $v = \mathrm{var}(x)$, Spoiler must retain **all** of $\mathrm{var}(E)$ ($k$ pebbles) and place a **$(k+1)$-st** pebble on $v$. In `2013_PHP_arxiv2.tex L2638` (`lem:largsymkcons`), Beyersdorff & Kullmann copy-pasted the asymmetric-width argument from `lem:largkcons` (`L2696`, where `def:kconsis` requires *both* $\varepsilon \in \{0, 1\}$), restricting $\psi$ to $\mathrm{var}(C) \setminus \{\mathrm{var}(x)\}$ (size $\le k - 1$) and writing *"By definition and w.l.o.g. there is $\varphi' \in \mathcal{P}$ with $\psi \cup \{x \mapsto 0\} \subseteq \varphi'$"* — which is **invalid** when only *one* $\varepsilon \in \{0, 1\}$ is guaranteed (Duplicator can answer $x \mapsto 1$, satisfying $C$ while escaping $D$ because $\mathrm{var}(D) \setminus \mathrm{var}(C)$ was dropped).
3. **Explicit Counterexamples Refuting `2013_PHP_arxiv2.tex` `L2605–2632` (mechanically verified in Part 1 of our independent script):**
   - **2-CNF $F_0$ (`6` vars $\{a,b,c,d,e,f\}$, `8` 2-clauses):**
     $$F_0 := \bigl\{\{a, c\},\; \{b, \bar{c}\},\; \{\bar{a}, d\},\; \{b, \bar{d}\},\; \{a, e\},\; \{\bar{b}, \bar{e}\},\; \{\bar{a}, f\},\; \{\bar{b}, \bar{f}\}\bigr\}.$$
     $F_0 \in 2\text{-}\mathcal{CLS} \cap \mathcal{USAT}$ has a $7$-step width-$2$ refutation ($\{a,b\}, \{\bar{a},b\}, \{a,\bar{b}\}, \{\bar{a},\bar{b}\} \to \{a\}, \{\bar{a}\} \to \bot$), so $\mathrm{wid}(F_0) = 2$. Yet $\mathcal{P} := \{\varphi \in \mathrm{Pass} : \mathrm{var}(\varphi) \subseteq \mathrm{var}(F_0),\, n(\varphi) \le 2,\, \bot \notin \varphi * F_0\}$ ($|\mathcal{P}| = 65$) satisfies **every** condition of `def:kconsissym` (`L2606`) and `lem:kconsissym` (`L2618–2624`) for $k = 2$! (In the true $(k+1) = 3$-pebble game, Spoiler wins immediately from $\varphi = \{a \mapsto 0, b \mapsto 0\}$ by querying $c$.)
   - **Exact 3-CNF $F_0^{(3)}$ (`11` vars, `16` 3-clauses):** splitting each of the $8$ full $3$-clauses $\{\ell_1, \ell_2, \ell_3\}$ on $\{a,b,c\}$ into $\{\ell_1, \ell_2, p_i\}$ and $\{\ell_2, \ell_3, \bar{p}_i\}$ gives $\mathrm{wid}(F_0^{(3)}) = 3$, yet $\mathcal{P} = \{\varphi : n(\varphi) \le 3,\, \bot \notin \varphi * F_0^{(3)}\}$ satisfies `lem:kconsissym` for $k = 3$.
4. **Consequence for `COUNTEREXAMPLE.md`:**
   Because `Theorem 1` proves extension only for $n(\varphi) \le 5 \to 6$ ($6$-pebble game), **as written it proves only $\mathrm{wid}(F_{16}) > 5$ (i.e., $\mathrm{wid}(F_{16}) \ge 6$)** — which does **NOT** refute `con:relwidwhd` ($\mathrm{wid}(F_{16}) \le \mathrm{whd}(F_{16}) + 3 - 1 = 6$)! Likewise, `verify.py` Suite 3 only verifies $n(\varphi) \le 5 \to 6$.

### 1.2 Verified Salvageability: $F_{16}$ GENUINELY Has $\mathrm{wid}(F_{16}) = 7$ (Exact Pass-1 Fix Roadmap)

Our independent adversarial audit (`audit_beyersdorff.py`, Parts 4–5) verified with **100% semantic $2^{13}$ block truth tables** and **exhaustive enumeration over all `38,701` Subcase-2B configurations** that **$F_{16}$ itself DOES satisfy the true 7-pebble Atserias–Dalmau strategy $\mathcal{P}_7$ ($n(\varphi) \le 7$, extending $n(\varphi) \le 6 \to 7$)**, so $\mathrm{wid}(F_{16}) = 7$ IS TRUE! Required fixes for Pass 2:

1. **`COUNTEREXAMPLE.md` §1.2 (`L34–37`):** State the **exact Atserias–Dalmau (2008, Theorem 2) $(k+1)$-pebble theorem** ($n(\varphi) \le k+1$, extending $n(\varphi) \le k \to k+1 \iff \mathrm{wid}(F) > k$), include a self-contained ~10-line proof of the soundness direction (`(k+1)`-pebble strategy $\implies \mathrm{wid}(F) > k$), and add a brief scholarly remark noting the off-by-one bug in `arXiv:1310.7627v2 L2606, L2620–2622, L2638` (with $F_0$ as witness).
2. **`COUNTEREXAMPLE.md` §5 (`Lemma 2`):** Extend `Lemma 2` to all **four** regimes (covering all $15$ nonzero $\tau_W \in \{0,1\}^4 \setminus \{(0,0,0,0)\}$):
   - **(L2a)** $t_0 = 1$ (any $n(\varphi_P)$, including $6$);
   - **(L2b)** $t_3 = 1$ and $n(\varphi_P) \le 5$;
   - **(L2c)** $t_2 = 1$ — **both** $(0, 0, 1, 0)$ **and** $(0, 1, 1, 0)$ — and $n(\varphi_P) \le 4$ (when $\tau_W = (0,0,1,0)$, $t_2 = 1$ disconnects $a_i^{(r)}$ from $b_i^{(r)}$, so each $a_i^{(r)}$ only needs $\{a_i^{(r)}\}$ captured by $\{w_0, w_1, a_i^{(r)}\} \in \mathcal{F}_{\mathrm{Chain}}$ while the $(u,v,d,b)$-core is identical to $(0,1,1,0)$);
   - **(L2d)** $\tau_W = (0, 1, 0, 0)$ and $n(\varphi_P) \le 3$ (under $t_1 = 1$, $\{w_0, w_1, a_i^{(r)}\}$ is satisfied, blockers are $U_0, U_1, U_2$, and for $n(\varphi_P) \le 3$ the only cross-block pairs are `(R1')+(R1')` and `(R1')+(R2')`, both falsifying $\mathcal{F}_{\mathrm{IV}}$ clauses of length $\le 6$).
3. **`COUNTEREXAMPLE.md` §6 (`Theorem 1`):** Upgrade $\mathcal{P}$ to $\mathcal{P}_7$ ($n(\varphi) \le 7$) and prove extension from **$n(\varphi) \le 6$** to **$n(\varphi) \le 7$**:
   - **Case 0 ($v \in W$)** and **Case 1 ($v \in P_{\sigma_0}, m \le 2$)**: unchanged (Case 1 still gives $|R| \le 4 + m \le 6$, independent of $n(\varphi)$!).
   - **Case 2 ($v \in P_{\sigma_0}, m \in \{3, 4, 5, 6\}$):**
     - **Subcase 2A ($\tau_W$ already satisfies Extended Lemma 2 for $m$):** keep $\tau'_W := \tau_W$. (Covers all $t_0=1$ for $m=6$; all $t_0=1$ or $t_3=1$ for $m=5$; all $t_0, t_2,$ or $t_3=1$ for $m=4$; and **all 15 nonzero $\tau_W$** for $m=3$!)
     - **Subcase 2B:**
       - $m = 6, k_{\mathrm{out}} = 0$: $\tau'_W := (1, t_1, t_2, 1)$.
       - $m = 5, k_{\mathrm{out}} \le 1$ ($t_0 = t_3 = 0$): existing `2B.1`.
       - $m = 4, k_{\mathrm{out}} \le 2$ ($t_0 = t_2 = t_3 = 0$, i.e. $\tau_W \in \{(0,0,0,0), (0,1,0,0)\}$): existing `2B.2–2B.5`.
       - **$m = 3, k_{\mathrm{out}} \le 3$**: **only $\tau_W = (0,0,0,0)$ enters Subcase 2B!** Dominance `(C1')` is vacuous, and Extended Lemma 2 accepts **every** $\tau'_W \in \{0,1\}^4 \setminus \{(0,0,0,0)\}$. Give the complete analytic proof across all 7 partitions (`3W`, `2W+1G`, `1W+2G`, `1W+1G+1G`, `3G`, `2G+1G`, `1G+1G+1G`), including an explicit analytic bound on $|F_{\sigma_1}|$ for 3 pebbles in one outside gadget (`|F_{\sigma_1}| \le 10 < 15` whenever $(0,0,0,0) \notin F_{\sigma_1}$, using the $|C_P| \le 3$ clauses of $\mathcal{K}_6(G_+)$).
4. **`verify.py` (Suites 2 & 3) + `COUNTEREXAMPLE.md` §8:**
   - Upgrade `Suite 2` to verify Extended Lemma 2 `(L2a)–(L2d)` (all 15 nonzero $\tau_W$, including `(0, 0, 1, 0)` at $\le 4$ and `(0, 1, 0, 0)` at $\le 3$) and update `constructive_sat_G_plus` to handle all 4 regimes.
   - Upgrade `Suite 3` to implement and exhaustively verify the explicit analytic 7-pebble witness-update rule across all `m = 6, 5, 4, 3` Subcase-2B configurations (extending $n(\varphi) \le 6 \to 7$) AND run full 420-variable Duplicator queries from boundary **6-pebble** states (checking `check_in_P7` with `len(phi) <= 7`).
   - Keep `verify.py` Python 3.9+ compatible (avoid `int.bit_count()`), and refresh §8 metrics after the final edit.

---

## 2. Independent Audit of All Non-Blocked Components (All Verified SOUND)

1. **Primary Source & Prior-Art Fidelity (`COUNTEREXAMPLE.md` §1, `TARGET.md`, `notes/watch-2-prior-art.md`, `notes/novelty-gate2-watch-6.md`, `notes/lit-check-attack-2.md`):**
   - Verified verbatim against `tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex` (`L1901–1909`, `L1917–1923`, `L1931–1959`, `L2016–2027`, `L2521–2545`, `L2585–2597`). Exact definitions of $\mathrm{wid}(F)$, $\mathrm{whd}(F)$, unique-clash non-tautological resolution, and `con:relwidwhd` match verbatim.
   - Prior-art positioning (`ECCC TR16-164` Theorem 2, open $\mathrm{whd}(F) > q$ regime, minimal open case $(q, \mathrm{whd}) = (3, 4)$) and access-limit disclosures (paywalled *SAT 2014* LNCS PDF, Cronfa thesis timeouts, DBLP Anubis gate, live S2/OpenAlex `429` mitigated via snapshots & OpenAlex `W2579007905`) are accurate and properly disclosed.
2. **Construction of $F_{16}$ and `Proposition 1` (`L49–95`):**
   - Independently built $F_{16}$ in integer-literal encoding (`420` vars, `432` distinct exact 3-clauses, non-tautological), reconstructed the 431-step resolution DAG, verified 100% node reachability from root $\bot$, and evaluated `def:whd` and `def:swid` recursively on the unrolled resolution tree: exact $\mathrm{whd}(R) = 4$, $\mathrm{wid}(R) = 7$. Every intermediate clause size claimed in `L82–93` verified line-by-line.
   - Independently verified semantic UNSAT of $F_{16}$ via exact $2^{13} = 8{,}192$-assignment block truth tables across all $16$ $\tau_W \in \{0, 1\}^4$ (no resolution assumptions).
3. **`Lemma 1` Exact Classification of $\mathcal{K}_6(G_+)$ (`L99–203`):**
   - Independently computed $\mathcal{K}_6(G_+)$ from scratch by width-6 resolution fixed point (`352` clauses), confirmed exact match with $\mathcal{F}_{\mathrm{all}} = 36 + 128 + 24 + 42 + 52 + 70 = 352$, antichain property, Step 1–3 case analysis (verified every pivot type $x \in W \cup \{a,b,d,u,v\}$ and family pair by hand), and Corollaries `(C1)–(C3)`.
4. **`Lemma 2` `(L2a)–(L2c)` (`L208–257`):**
   - All three existing proofs are sound, and our 100% semantic $2^{13}$ truth-table check verified exact prime-implicate capture across all 15 nonzero $\tau_W$ (confirming `(L2a)–(L2d)` with zero missing prime implicates below the respective thresholds: none for $t_0=1$, `min_missing=6` for $t_3=1$, `min_missing=5` for $t_2=1$, `min_missing=4` for $(0,1,0,0)$).
5. **`Proposition 2` (`TR16-164` Theorem 2 self-contained proof, `L324–337`) & `Corollary 1` (`L339–348`):**
   - Verified every step of the unit-propagation lifting proof (`L329–337`): unique clash on $x_s$ holds because $D_j \in \varphi_C * H$ contains no literal of $C \cup \overline{C}$ and $C$ is non-tautological; size bound $|\widehat{D}_j| - s + |C| \le p + |C| - 1$ holds for all $s \ge 1$ and $p \ge 2$. `Corollary 1` follows immediately once `Theorem 1` proves $\mathrm{wid}(F_{16}) \ge 7$.

---

## 3. Minor Nits (`N1–N2`)

- **`N1` (`COUNTEREXAMPLE.md L220`):** In `(L2a)` for $d_i^{(r)} = 1$, explicitly state that when $t_3 = 1$ and $t_2 = 0$, unfixed $b_i^{(r)}$ is set to $1$ (and unfixed $a_i^{(r)} \mapsto 0$), matching `verify.py L594–595`.
- **`N2` (`COUNTEREXAMPLE.md §8`, `L361`):** Refresh the exact verification summary counts/timings/RSS after updating `verify.py` for the 7-pebble strategy $\mathcal{P}_7$, keeping Python 3.9+ compatibility.

---

## 4. Raw Verification & Script Execution Receipts

All commands run with `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`; verified **`0` `__pycache__` / `*.pyc`** under `targets/beyersdorff-1310.7627-relwidwhd/`.

| Script | Lines | AST (`floats/Div/FloorDiv/random`) | Runner & Raw Result | Real Time | Max RSS |
|---|---|---|---|---:|---:|
| `verify.py` | 1131 | `[] / [] / [] / []` | `python3`: Suites `0–4 PASS`, `PASS`, exit `0` | `13.30s` | `16,154,624 B` |
| `notes/indep_check_check-1.py` | 959 | `[] / [] / [] / []` | `.venv/bin/python`: `ALL 5 INDEPENDENT SUITES PASSED!`, exit `0` *(Py3.10+ `bit_count`)* | `16.87s` | `23,773,184 B` |
| `notes/indep_check_check-2.py` | 679 | `[] / [] / [] / []` | `.venv/bin/python`: `INDEP_CHECK_2_BEYERSDORFF_RELWIDWHD_PASS (588 ms)`, exit `0` *(Py3.10+ `bit_count`)* | `0.63s` | `20,316,160 B` |
| `notes/indep_check_check-3.py` | 926 | `[] / [] / [] / []` | `python3`: `INDEP_CHECK_3_BEYERSDORFF_1310_PASS`, exit `0` | `18.41s` | `19,873,792 B` |
| Auditor `audit_beyersdorff.py` (scratch) | — | Independent from-scratch integer + $2^{13}$ semantic verifier | `.venv/bin/python`: Part 1 (`F_0`, `F_0^(3)` refute `lem:kconsissym`), Parts 2–5 (`F_16`, `K_6`, semantic `L2a–L2d`, `38,701` 7-pebble Subcase-2B configs: `0` failures), exit `0` | `16.51s` | `21,921,792 B` |

---

## 5. Pass-2 Re-Audit Addendum (`2026-12-04T20:04..20:08Z`) — **PASS (`0` blockers, `0` nits)**

Re-audited the Pass-2 patch (`#2820`) across [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/TARGET.md), [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/COUNTEREXAMPLE.md) (`392`L), and [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/verify.py) (`1,371`L):

- **`B1` CLEARED completely:**
  1. **§1.2 (`L34–41`):** Now states the exact **Atserias–Dalmau (*JCSS* 74(3):323–334, 2008, Theorem 2) $(k+1)$-pebble theorem** ($n(\varphi) \le k+1$, extending $n(\varphi) \le k \to k+1 \iff \mathrm{wid}(F) > k$), proves the soundness direction ($\exists\,\mathcal{P} \implies \mathrm{wid}(F) > k$) cleanly and completely by induction on $\mathrm{height}_T(w)$ (`L39`), and transparently documents the `arXiv:1310.7627v2 L2605–2639` off-by-one erratum via the explicit 2-CNF witness $F_0$ (`L41`).
  2. **§5 Extended `Lemma 2` (`L212–276`):** Proves constructive local satisfiability across **all $15$ nonzero $\tau_W \in \{0,1\}^4 \setminus \{(0,0,0,0)\}$** — `(L2a)` $t_0 = 1$ (any $m$), `(L2b)` $t_3 = 1$ ($m \le 5$), `(L2c)` $t_2 = 1$ including both $(0,0,1,0)$ and $(0,1,1,0)$ ($m \le 4$), and `(L2d)` $(0,1,0,0)$ ($m \le 3$) — matching our independent $2^{13}$ semantic truth-table verification (`audit_beyersdorff.py` Part 4).
  3. **§6 `Theorem 1` (`L284–347`):** Upgraded to the **7-pebble** family $\mathcal{P}_7$ ($n(\varphi) \le 7$, extending every $n(\varphi) \le 6 \to 7$). Audited every case line-by-line: `Case 0` (`L298`), `Case 1` ($m \le 2$, `L300`), `Subcase 2A` (`L310`), `Subcase 2B.0–2B.2` ($m = 6, 5, 4$, `L314–332`), and `Subcase 2B.3` ($m = 3, \tau_W = (0,0,0,0)$, `L334–345`) across all $7$ partitions (`3W`, `2W+1G`, `1W+2G`, `1W+1G+1G`, `1G+1G+1G`, `2G+1G`, and the exceptionally clean 2-line Corollary-(C1) proof for `3G` via $\tau^{(1)} = \sigma_1$ and $\tau^{(2)} = \sigma_1 \oplus (0,1,0,0)$). *(Minor note on `1W+1G+1G` `L342`: if both $F_{\sigma_1}, F_{\sigma_2}$ lie inside the $(0,0,0,0)$-slice, the opposite slice is untouched so total forbidden $\le 3 \le 6 < 7$; inequality holds in all sub-distributions.)*
- **`N1–N2` CLEARED:** `COUNTEREXAMPLE.md L225` now states the explicit $t_3=1, t_2=0$ chain completion (`N1`), and §8 (`L383–392`) + `TARGET.md` (`L38–39`) accurately reflect the updated Python 3.9+ compatible `verify.py` (`N2`).
- **Direct post-final-edit raw execution (`OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`, `0` `__pycache__`):**
  - [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/verify.py) (`1,371`L): external AST `floats=[] Div=[] FloorDiv=[] random=[]`; ran under macOS system `python3` (3.9): Suites `0–4 PASS` (`38,701` 7-pebble Subcase-2B configs `0` failures, `4,140` full 420-var `6 -> 7` queries, erratum witness `F_0`) $\to$ **`PASS`**, `exit 0`, `11.02s` real, `17,383,424 B` (`~16.6 MiB`) max RSS.
- **Final Gate 3 Verdict:** **PASS (`0` blockers, `0` nits — ready for promotion!).**
- **Recommended `RESULTS.md` Disclosures:**
  - Label `written proof, internally audited` (not externally peer-reviewed, not yet Lean-checked).
  - State the exact settlement: **FALSE (DISPROVED)** at minimal open $(q, \mathrm{whd}) = (3, 4)$ via explicit $F_{16} \in 3\text{-}\mathcal{CLS} \cap \mathcal{USAT}$ (`420` vars, `432` exact 3-clauses) with $\mathrm{whd}(F_{16}) = 4$ and $\mathrm{wid}(F_{16}) = 7 > 4 + 3 - 1 = 6$, simultaneously proving tightness of Krebs–Mahajan–Shukla (`ECCC TR16-164`, 2016, Theorem 2)'s $\mathrm{wid}(F) \le \mathrm{whd}(F) + \max(\mathrm{whd}(F), q) - 1$ at $\mathrm{whd}(F) = 4$ (and implying $\mathrm{css}(F_{16}) \ge 5 > 4 = \mathrm{awid}(F_{16})$ for *SAT 2014* §5).
  - Note the bonus scholarly catch: `arXiv:1310.7627v2 L2605–2639` drops one pebble in `def:kconsissym`/`lem:kconsissym`/`thm:methodwhdlbsym`/`lem:largsymkcons` (refuted by $F_0$); `COUNTEREXAMPLE.md` proves $\mathrm{wid}(F_{16}) \ge 7$ directly via the true Atserias–Dalmau (*JCSS* 2008, Thm. 2) **7-pebble** strategy $\mathcal{P}_7$ (verified independently by `verify.py` `1,371`L and our from-scratch integer + $2^{13}$-semantic auditor verifier across all `38,701` configurations; note that earlier Flash `indep_check_check-{1,2,3}.py` scripts ran prior to the Pass-2 7-pebble upgrade).
  - Retain literature access-limit disclosures (`SAT 2014` LNCS paywall — matched via `arXiv:1310.7627v2` + Gate 1 White Rose OA PDF; Cronfa thesis timeouts; DBLP Anubis; live OpenAlex/S2 `429` mitigated via `W2579007905` `cited_by_count: 0`, OpenCitations, and local snapshot).
