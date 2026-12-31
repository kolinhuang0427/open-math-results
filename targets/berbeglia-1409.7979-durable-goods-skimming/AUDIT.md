# Independent Adversarial Audit — `berbeglia-1409.7979-durable-goods-skimming`

- **Verdict:** **`PASS`** (all components: Model Fidelity, Lemma 1, Theorem 1 [1A & 1B], Theorem 2 [`F_3`], Theorem 3A [`F_{4a}`], Theorem 3B [`F_{4b}`], and Theorem 4 [`CE4`, 100% SMP-tie-free]).
- **Date:** `2026-12-31`
- **Audited Deliverables:**
  - `targets/berbeglia-1409.7979-durable-goods-skimming/COUNTEREXAMPLE.md` (252 lines)
  - `targets/berbeglia-1409.7979-durable-goods-skimming/verify.py` (1005 lines)
  - `targets/berbeglia-1409.7979-durable-goods-skimming/TARGET.md` (36 lines)
- **Primary Source Verified Live:**
  - `arXiv:1409.7979v3` (`durable_goods_paper_TE_FINAL_VERSION.tex`, dated 2016-12-01, fetched via `.venv/bin/python tools/arxiv_fetch.py`), Section 2 (`L299–336`), Section 3 (`L784–906`), Section 4 (`L1039–1416`), Section 5 (`L1420–1615`), Section 6 (`L1617–1622`), Appendix 1 (`L1633–1759`).
  - CrossRef metadata for the published *Journal of Mathematical Economics* **82**:171–183 (May 2019, `doi:10.1016/j.jmateco.2018.11.002`; no erratum/corrigendum found; paywalled JME PDF not read directly, honestly disclosed in `COUNTEREXAMPLE.md` §1 and `TARGET.md`).
- **Audit Trail:** Initial adversarial audit (`notes/audit-audit-1-20261231.md`) + independent from-scratch zero-float probe (`notes/audit1_probe_berb.py`, zero imports from `verify.py`) identified 2 mathematical proof gaps in Lemma 1, 1 false intermediate inequality in Theorem 3B, 1 mandatory scope-wording overclaim, and minor polish/verifier nits. All fixes were applied in `COUNTEREXAMPLE.md` and `verify.py`, diff-verified, and re-executed below.

---

## 1. Model & Equilibrium Fidelity (`PASS` — No Model Mismatch)

Verified directly against `durable_goods_paper_TE_FINAL_VERSION.tex`:
- **Model (§2, `L299–336`):** Complete-information, undiscounted finite-horizon ($T$ periods) durable goods monopoly with unit cost $c = 0$, $N$ atomic consumers $v_1 \ge \dots \ge v_N \ge 0$, seller price $\mu_t \in \mathbb{R}_{\ge 0}$ (`L328`), simultaneous buyer accept/reject decisions (`L315`), buyer utility $v_i - \mu_t$ on purchase and $0$ otherwise.
- **Equilibrium scope (§2 `L321, L328`, §5 `L1611`, §6 `L1620`):** The Section 5 Conjecture (`L1611`) explicitly quantifies over **"all sub-game perfect Nash equilibria"** (not only strong-Markov SPNEs; `L321` explicitly conditions strategies on price history $\mu_1, \dots, \mu_{t-1}$). The paper imposes no generic-valuation, unique-SMP, or fixed seller tie-breaking assumption (and §4.1 `L1400` itself uses exact SMP ties $1 \cdot v_H = n \cdot v_L$).
- **Scope precision verified:** `COUNTEREXAMPLE.md` now explicitly states (§1, summary table, §§3–6) that the published $T = 2$ theorem (`Theorem \ref{lemma:2Skim}`) and skimming-SPNE bounds (`Lemma \ref{thm:up-prices}`, `Theorem \ref{thm:main}`) remain valid, and that the counterexamples specifically refute their conjectured $T \ge 3$ non-skimming extensions (§5 Conjecture `L1611` and §6 Open Question `L1620`).

---

## 2. Post-Patch Verification of All Mandatory Fixes & Theorems

1. **Lemma 1 (§2.3, `COUNTEREXAMPLE.md` L65–99) — `PASS`:**
   - **Upper bound (`R <= Pi_2^*(S)`):** Fixed cleanly using `Theorem \ref{lemma:2Skim}` (`L1457`) + direct $k = 0$ and $k \ge 1$ arguments on SMP-tie-free $S$ (removed the earlier invalid invocation of strong-Markov-only `Corollary \ref{cor:uniquemax}`).
   - **Lower bound (`R >= Pi_2^*(S)`):** Fixed cleanly using the direct dominance proof on $E_+$, $E_{\mathrm{mid}}$, $A_{p^*}$, $A_v$ proving $|E| \ge |S[k^*:]| \implies \mathrm{smp}(E) \ge p^*$ without sequential `Claim \ref{claim:smp1}`/`\ref{claim:smp2}` replacements. Independently tested across 500 random SMP-tie-free instances in `notes/audit1_probe_berb.py`.
2. **Theorem 1 (1A & 1B, $T = 3, N = 4$) — `PASS`:**
   - `CE1A` ($V = (14, 8, 6, 4)$, rev `22 > 20 = sum p_i = max_skim`) and `CE1B` ($V = (14, 12, 10, 6)$, strictly decreasing equilibrium prices `10 > 9 > 6`, rev `34 > 32`) verified both in `verify.py` and independently from scratch in `notes/audit1_probe_berb.py` over all continuous prices $p \in \mathbb{R}_{\ge 0}$ and all $2^{|S|}$ off-path subsets.
3. **Theorem 2 ($T = 3, N \ge 5$ + family $F_3$, $\Pi^D/(\Pi^M+p_1) \to 4/3$) — `PASS`:**
   - Unified intermediate low-price bound (§2.2, $d = k^2 > a + k - 1$ for $a \le 4, k \ge 3$), `SM_high` validity justification for all $k \ge 3$ (§2.1), literal $k = 3, 4$ instances (`F3(3)`: `73 > 69`, `F3(4)`: `162 > 147`), and round-scaled `CE2` (`820 > 780`) all independently verified full-tree.
4. **Theorem 3A ($T = 4, N \ge 6$ + family $F_{4a}$, $\Pi^D/\Pi^M \to 13/6 > 2$) — `PASS`:**
   - Literal `F4a(3)` (`148 > 146`), `F4a(4)` (`331 > 322`), and round-scaled `CE3A` (`1170 > 1160 = 2\Pi^M`) all independently verified full-tree; closed-form algebra checked for all $k \ge 3$.
5. **Theorem 3B ($T = 4, N \ge 7$ + family $F_{4b}$, $\Pi^D/\Pi^M \to 9/4 = 2.25 > 2$) — `PASS`:**
   - Earlier false intermediate inequality (`2u_1 > (k+3)d`) replaced at `COUNTEREXAMPLE.md` L176 by the true bound `$3u_2 > \max(H, 2u_1, (k+3)d)$` plus §2.2 intermediate-price exclusion. Literal `F4b(3)` (`189 > 186`), `F4b(4)` (`408 > 394`), and round-scaled `CE3B` (`213 > 210 = 2\Pi^M`) all independently verified full-tree; all inequalities verified for $k \in [3, 200]$ in `notes/audit1_probe_berb.py` and up to $k = 500$ in `verify.py`.
6. **Theorem 4 ($T = 4, N = 6$, 100% SMP-tie-free `CE4`) — `PASS`:**
   - `V = (87, 55, 37, 36, 25, 12)` confirmed strictly SMP-tie-free on all $63$ nonempty subsets; `verify.py` L730 now checks `>= 112` (closing the `== 112` gap) across all $32$ subsets of $V_1 = (55, 37, 36, 25, 12)$; every skimming $T = 4$ SPNE (even non-Markovian) earns $\le 148$; explicit pure non-skimming SPNE earns `159 > 148`.
   - Perturbation sensitivity transparently documented in §1 and §6 (and verified in `verify.py` L741–746): perturbing `37 -> 37 +- eps` breaks the $T = 2$ DP tie on $R = (87, 55, 37, 25, 12)$ (`1121` vs `1120` or `1119` vs `1120`), killing `CE4` by Lemma 1, and leaving open whether all-horizon tie-free (generic open-ball) counterexamples also exist.

---

## 3. Mechanical Verification & Cleanliness

- **Deliverable verifier:** `.venv/bin/python -B -W error -u targets/berbeglia-1409.7979-durable-goods-skimming/verify.py` → **exit `0`** (`[PASS] AST self-check: zero floats, zero ast.Div nodes.`, all 12 full-tree continuous-price instances + CE4 perturbation + infinite families `k=3..500`, `ALL CHECKS PASSED.`).
- **Independent probe:** `.venv/bin/python -B -W error -u targets/berbeglia-1409.7979-durable-goods-skimming/notes/audit1_probe_berb.py` → **exit `0`** (`ALL_AUDIT1_BERBEGLIA_PROBES_PASSED`).
- **Hygiene:** Zero internal/worker references or leftover draft bugs in `COUNTEREXAMPLE.md` and `verify.py` (`0` regex hits).
- **One non-blocking cosmetic nit noted for completeness:** In `COUNTEREXAMPLE.md` §2.1 (`L52–53`), the Appendix 1 line numbers for `Lemma \ref{subgame_price_sequence}` and `Lemma \ref{lem:threatmono}` are cited as `L1633–1641` and `L1643–1668`, whereas in `durable_goods_paper_TE_FINAL_VERSION.tex` they appear at `L1642–1647` and `L1649–1667` (`L1633` is the Appendix 1 heading). All main-text line citations (`L299–336`, `L834–838`, `L1065`, `L1080`, `L1097`, `L1396–1416`, `L1457`, `L1611`, `L1620`) are exact.
- **Note on Gate 3:** Independent Gate 3 novelty clearance (beyond `notes/pro-attempt-audit-2-20261231.md` §7.2's self-reported OA check) should be confirmed by a `watch` agent before promotion to `RESULTS.md`.
