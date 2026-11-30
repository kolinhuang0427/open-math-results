# Independent Check Report (`check-2`): `brzozowski-1103.2986-factor-free-syntactic`

**Gate 1 Verdict:** `PASS`
**Gate 2 Verdict:** `PASS` (Re-verified after `L156` fix in `#1381`)

---

## 1. Gate 1 — Statement Faithfulness (`BLY_arXiv_r.tex` vs. `TARGET.md` & `PROOF.md`)
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1103.2986/BLY_arXiv_r.tex` (`L385–445`, `L480–540`, `L680–1060`).
- **Conjecture 2 verbatim match:** `BLY_arXiv_r.tex` lines 1045–1047 (`con:ff`) match `TARGET.md` line 13 and `PROOF.md` lines 9–12 verbatim for every $n \ge 5$, with $\mathfrak{w}_{\mathrm{ff}}(n) = (n-1)^{n-3} + (n-3)2^{n-3} + 1$.
- **Definitions & auxiliary theorems:** Under the 0-indexing shift $q_{\mathrm{here}} = q_{\mathrm{BLY}} - 1$ ($0$ initial, $n-2$ unique accepting $\varepsilon$, $n-1$ dead $\emptyset$, $Q_M = \{1, \dots, n-3\}$), `PROOF.md` lines 23–40 faithfully reproduce $\mathcal{B}_{\mathrm{bf}}(n)$, $\mathcal{B}_{\mathrm{ff}}(n)$ (`L941`), Proposition 9 (`prop:ff`, `L944–956`), $\mathcal{W}_{\mathrm{ff}}(n) = \mathcal{U}_n^1 \cup \{t_0\} \cup \mathcal{U}_n^3$ (`L1007–1021`), `prop:Ugen` (`L1024–1035`), and `thm:ffaut` (`L1037–1043`). (Note: `TARGET.md` line 4 still shows `status: screened`, `owner: scout-9` because `scout-5` was instructed not to edit `TARGET.md`.)

## 2. Gate 2 — Independent Exact Verification (`notes/indep_check_check-2.py`)
Written purely from `BLY_arXiv_r.tex` and `PROOF.md` before reading `verify.py`:
- **Command:** `.venv/bin/python -u targets/brzozowski-1103.2986-factor-free-syntactic/notes/indep_check_check-2.py`
- **AST check:** `INDEP AST: floats: [] divs: [] float_calls: []` (strictly `int` and `fractions.Fraction`, zero floats, zero `/`, zero randomness).
- **Observed results (exit `0`):**
  - `test_base_cases_n5_n6_n7`:
    - $n = 5$: $|\mathcal{B}_{\mathrm{ff}}(5)| = N_5 + O_5 = 31$, $\mathfrak{w}_{\mathrm{ff}}(5) = 25$, $\max_{u \notin \mathcal{W}_{\mathrm{ff}}} \text{bound} = 23 < 25$; $\langle \mathcal{H}_{\mathrm{ff}}(5) \rangle = \mathcal{W}_{\mathrm{ff}}(5)$ and minimal DFA $\mathcal{A}_5$ verified.
    - $n = 6$: $|\mathcal{B}_{\mathrm{ff}}(6)| = N_6 + O_6 = 246$, $\mathfrak{w}_{\mathrm{ff}}(6) = 150$, $\max_{u \notin \mathcal{W}_{\mathrm{ff}}} \text{bound} = 142 < 150$; $\langle \mathcal{H}_{\mathrm{ff}}(6) \rangle = \mathcal{W}_{\mathrm{ff}}(6)$ and minimal DFA $\mathcal{A}_6$ verified.
    - $n = 7$: $|\mathcal{B}_{\mathrm{ff}}(7)| = N_7 + O_7 = 2585$, $\mathfrak{w}_{\mathrm{ff}}(7) = 1361$, $\max_{u \notin \mathcal{W}_{\mathrm{ff}}} \text{bound} = 1351 < 1361$.
  - `test_exhaustive_n8`:
    - Direct enumeration confirms $|\mathcal{B}_{\mathrm{ff}}(8)| = N_8 + O_8 = 33888$, $|\mathcal{W}_{\mathrm{ff}}(8)| = 16968$, and minimal factor-free DFAs $\mathcal{A}_8, \mathcal{A}_9$.
    - Exhaustive $\varphi$ check across all `33,888` elements: `16,968` in Supercase 1, `12,940` in Supercase 2 (`2.1: 1795`, `2.2: 6080`, `2.3: 345`, `2.4.1: 660`, `2.4.2: 200`, `2.4.3: 660`, `2.4.4: 1520`, `2.4.5: 1520`, `2.5.1: 80`, `2.5.2: 80`), `3,980` in Supercase 3 (`3.5: 3540`, `3.2.2: 140`, `3.2.3: 300`); every outside $t$ conflicts with $\varphi(t)$ (verified exact proof witnesses $ts \notin \mathcal{B}_{\mathrm{ff}}(8)$ / $ts \notin \mathcal{B}_{\mathrm{bf}}(8)$ / $t(st) \notin \mathcal{B}_{\mathrm{bf}}(8)$ for `2.4.2`); `len(preimages) == 16968`; `bad_pairs == 0` under full $\langle t_1, t_2 \rangle$ closure across all multi-preimage buckets; and all `20` uniqueness witnesses $s^*$ satisfy $\varphi^{-1}(s^*) = \{s^*\}$.
  - `test_w_ff_n9_count`: $N_9 + O_9 = 533549$, $\mathfrak{w}_{\mathrm{ff}}(9) = 262529$.

## 3. Author `verify.py` Verification
- **Command:** `.venv/bin/python -u targets/brzozowski-1103.2986-factor-free-syntactic/verify.py`
- **AST check:** `VERIFY AST: floats: [] divs: [] float_calls: []`, imports `ast`, `math`, `pathlib`, `fractions.Fraction` (pure stdlib, deterministic).
- **Result:** Exit code `0`, printed `PASS` across Suites 1–4 (`Suite 1` $n=5..12$ counts & $n=5,6$ generators; `Suite 2` $n=5,6,7$ bounds `21 < 25`, `125 < 150`, `1145 < 1361`; `Suite 3` exhaustive $n=8$ `33,888` elements, `bad_coexisting_pairs=0`, `witness_checks=20`; `Suite 4` AST purity).

## 4. `PROOF.md` Edge-Case & Proof Audit
- **`PROOF.md` L156 fix confirmed (`#1381`):** Updated `pw` to `$(pt)w = (pt^{i+1})\tilde{t}t = u\tilde{t}t = (pt^i)t = u \in Q_M$ (with $pt \in Q_M \setminus \{0, n-1\}$)` cleanly.
- **All cases & boundaries verified sound:**
  - `2.4.2` ($\ell = 1$, $\mathrm{indeg}_t(xt) \ge 2$): $x < y$ and $\mathrm{indeg}_t(y) = 0$ follow from maximal $\ell$ and smallest-$x$ tie-breaking; `2.4.2` vs `2.1` $w = t\hat{t}t$ contradiction holds (`0w = xt = xw`);
  - `2.5.1` vs `2.5.2`: requires $n - 5 \ge 3 \iff n \ge 8$ so a $2$-cycle leaves $\ge 1$ witness $w \in Q_M \setminus \{p, f\}$ outside the cycle;
  - Supercase 3 (`3.5`, `3.2.2`, `3.2.3`) vs Supercase 1, Supercase 2 (`2.4.1`, `2.4.3`, `2.4.4`, `2.1`, `2.4.2`, `2.3`), and internal injectivity (`Step 4a`–`4c` now cleanly fixed at `L156`; `3.2.2` in-degree case split; `3.2.3` in-degree recovery) are all sound;
  - Theorem 2 uniqueness witness $s^*$ requires $|Q_M| = n - 3 \ge 5 \iff n \ge 8$, and `2.1` has cycle vertex $r$ of in-degree $\ge 2$ while $s^*$ has cycle $(r_2, r_3)$ with $\mathrm{indeg}_{s^*}(r_2) = \mathrm{indeg}_{s^*}(r_3) = 1$ and $\mathrm{indeg}_{s^*}(p_2) = 3$.
