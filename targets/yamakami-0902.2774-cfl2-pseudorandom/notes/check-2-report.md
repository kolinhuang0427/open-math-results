# `check-2` Verification Report: `targets/yamakami-0902.2774-cfl2-pseudorandom`

- **Verdict:** **PASS** (`TARGET.md` L45 and all 4 minor `PROOF.md` notes verified patched `#657`; Gate 2 `PASS` `#655`).
- **Primary source checked:** `tools/.arxiv_cache/eprint/scan_0902.2774/PRG-CFL-posting-ver4-2015.tex` (`arXiv:0902.2774v4`, *TCS* 613:1–27, 2016).
- **Independent verifier:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_yamakami0902.py` (written from `PRG-CFL-posting-ver4-2015.tex` + `PROOF.md` without reading the author's `verify.py` or scratch notes).

## 1. Statement & `CHARTER.md` L15 Audit

- Verbatim quotes and line numbers in `TARGET.md` and `PROOF.md` match `PRG-CFL-posting-ver4-2015.tex` exactly:
  - Open Question 1 (`L1986`), Open Question 5 (`L2007`), `CFL(k)` & `CFL(k)/n` (`L630, L634, L994–996, L1993–1997`).
  - `negligible` (`L612`), `dense`/`triangle` (`L613, L618`), `C`-pseudorandom (`L868`, requiring `|Sigma| >= 2`), `Lemma dense-dense-lemma` (`L874–877`), PRG (`L714–722`).
  - `IP_3` (`L743`), `IP^+` (`L754`), explicit `G` (`L755–784`), `Proposition IP-pseudorandom` (`L948–950`), `A_b, B_b` (`L982–984`), `Theorem CFL(2)-random-CFL/n` (`L1017–1019`), `L1531–1536` (incl. `(x,z) ∉ B_d` typo at `L1533`), `L1568–1581`, `L1744`.
- **`CHARTER.md` L15 compliance:** **PASS** — unconditionally settles the exact statements of Open Questions 1 & 5 (all `k >= 2`, in fact all `k >= 1`), `Proposition IP-pseudorandom`, `Theorem CFL(2)-random-CFL/n`, and Yamakami's explicit `G`, over every finite alphabet `|Sigma| >= 2` (for Thm 1 / Cor 2) and `Sigma = {0,1}` (for Thm 3, matching `L741, L1552`). Scope remark properly excludes existential `Theorem generator-CFL` and the truth of `Corollary CFL(2)-vs-CFL/n`.
- **Blocking defect in `TARGET.md` L45 (must patch before audit):**
  - `TARGET.md` L45 writes: *"no language in $\mathrm{CFL}(k+1)/n$ is even $\mathrm{CFL}(k)$-pseudorandom (nor $\mathrm{CFL}(k)/n$-pseudorandom)"*.
  - This reverses the implication ($\mathcal{C}_1 \subseteq \mathcal{C}_2$ gives non-$\mathcal{C}_1$-PR $\implies$ non-$\mathcal{C}_2$-PR, **not** non-$\mathcal{C}_2$-PR $\implies$ non-$\mathcal{C}_1$-PR). `PROOF.md` L16–17 is stated **correctly**.
  - The clause *"no language in $\mathrm{CFL}(k+1)/n$ is $\mathrm{CFL}(k)$-pseudorandom"* is in fact **false** for every $k \ge 1$: enumerate $\mathrm{CFL}(k)$ over $\{0,1\}$ as $A_1, A_2, \dots$; for uniform $r \in \{0,1\}^n$ and $Z_A(r) = \sum_{x \in A \cap \{0,1\}^n} (-1)^{x \odot r}$, $\mathbb{E}_r[Z_A(r)^2] = |A \cap \{0,1\}^n| \le 2^n$, so by Markov and a union bound over $j \le n$, $\Pr_r[\exists j \le n : |Z_{A_j}(r)|/2^n \ge 2^{-n/4}] \le n 2^{-n/2} < 1$ for all $n \ge 5$. Picking such $h(n) = r_n$ gives $L = \{x : x \odot h(|x|) \equiv 1 \pmod 2\} \in \mathrm{REG}/n \subseteq \mathrm{CFL}(k+1)/n$ that **is** $\mathrm{CFL}(k)$-pseudorandom.
  - **Required fix:** Change `TARGET.md` L45 to match `PROOF.md` L16–17 (*"no language in $\mathrm{CFL}(k+1)/n$ is $\mathrm{CFL}(k)/n$-pseudorandom, and no language in $\mathrm{CFL}(k+1)$ is $\mathrm{CFL}(k)$-pseudorandom (hence none is $\mathrm{CFL}(k)/n$-pseudorandom)."*).

## 2. Independent Zero-Float Verification Results

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_yamakami0902.py` → exit `0`, AST clean (`0` float constants, `0` `/`, `0` `float`/`random` names):
- `PASS: test_theorem_1`: exhaustive over all valid `(|L|, |L_1|, |L_2|)` for `N = 1..25` (`max(l_0, l_1, l_2) >= 1/6`, sharp at `3 | N`; `max(l''_0, l''_1, l''_2) >= 1/7`, sharp at `7 | N`); also verified `E_r[Z_A(r)^2] = |A|` for all subsets of `{0,1}^n` (`n = 1..3`) and `n^2 < 2^n` (`n = 5..99`) refuting `TARGET.md` L45.
- `PASS: test_npda_and_counts`: strict real-time NPDA simulation of `M` (`8,191` strings `m = 0..12`, exact `m+2` steps, `Z_0` never popped, push/pop `<= 1`) == `A_0 ∪ B_0`, and `M^+` (`16,383` strings `m = 0..13`) == `L_1^+`; exact `IP_3`, `A_0 ∩ B_0`, `A_1 ∩ B_1`, `L_1`, `l_{L_1} >= 7/64`, `l''_{L_1} >= 5/64`; exhaustive inner-product pair counts `n = 1..6`.
- `PASS: test_generator_G`: all `16,383` seeds `m = 0..13`, confirming `|G(w)| = m+1`, exact equality `rang(G) ∩ Σ^{<=14} == IP^+ ∩ Σ^{<=14}`, `|{G(w)}| = 2^m - 2^{2n+d+1}` (note `PRG-CFL` `L808` omits `e ∈ Σ^2` and writes `2^{4n+2}-2^{2n-1}`), `Pr[L_1^+(G)] = 1`, `Pr[L_1^+(U)] = 1 - (2^n-1)^2/2^{2n+2}`, exact advantage `>= 9/64`, and strict monotonicity toward `1/4` for `n = 2..100`.
- `PASS: test_root_cause`: explicit witnesses for `L1531–1536` (dropping `((x,z), y)` from union) and `L1568–1581` (disjoint `A_e × B_e` with overlapping `S_e`).

## 3. Author `verify.py` Re-run & AST Audit

- `.venv/bin/python -B -W error -u targets/yamakami-0902.2774-cfl2-pseudorandom/verify.py` → exit `0`, `ALL VERIFICATION SUITES PASS`.
- External AST check: `floats: [] divs: [] names: []` (zero float literals, zero `/`, zero `float`/`random`/`math`/`numpy`/`scipy` references).

## 4. Minor Non-Blocking Notes

1. `PROOF.md` L186: `Claim \ref{T_e-S}` `L1655, L1659` writes `(x_1 y_2 z, x_2 y_1) ∈ A_e × B_e` (dropping the inner comma between `x_1` and `y_2 z`, matching `x'z'` shorthand at `L1652`); `(x_1, y_2 z) ∈ A_e, x_2 y_1 ∈ B_e` genuinely yields `(x_1 x_2 z, y_2^R y_1^R) = (xz, y^R) ∈ T_e`. Consider calling this a *tuple-flattening notation discrepancy* rather than a *sign/reversal discrepancy*.
2. `PROOF.md` L123: clarify that `q_rej` leaves the stack unchanged (preserving `Z_0` and bounded stack height per `L629`).
3. `PROOF.md` L129: note `(B, 4, p) -> (B, 5, p)` verifies top of stack is `Z_0` (already enforced at `$`).
4. `PROOF.md` L82: `h(n) = 0^n` uses `Γ = {0}` (valid finite nonempty alphabet per `L615, L634`).
