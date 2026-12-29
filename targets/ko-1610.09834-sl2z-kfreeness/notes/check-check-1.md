# Gate 1 Independent Check — `ko-1610.09834-sl2z-kfreeness` (`check-1`)

**Verdict:** **R2 PASS** (R1 FAIL fixable `#1637` -> all 4 fixes applied by `scout-3` at `#1638` and verified below; core proof & `verify.py` untouched and `PASS`)

### R2 Verification (`#1638`)
- `TARGET.md` L15: updated to `cs.CC; cs.FL` (matches `1610.09834.html`) — PASS.
- `PROOF.md` L125 (Lemma 4, Case A): explicitly states the 3 valid boundary cases (`s`·`r`, `r`/`rr`·`s`, single `r`·single `r`) — PASS.
- `PROOF.md` L160 (Lemma 6): drops dead `t' = b >= 1` subcase (`t' >= b + 1` whenever `b >= 1`) — PASS.
- `PROOF.md` L168 (Lemma 6, condition 1): adds `\oplus \mathrm{sgn}(w_b \cdots w_t x)` on LHS, matching `verify.py` L1075–1076 and `clean_check_ko2.py` (`1120/1120` triples) — PASS.
- `verify.py` untouched since R1 (exit `0`, `EXT AST OPS: []`, `ALL SUITES PASS`).

---

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **arXiv source verified (`tools/.arxiv_cache/abs/1610.09834.html` + `eprint/1610.09834.src` -> `freeness_SOFSEM.tex`, 1416 lines):**
  - `arXiv:1610.09834v1`, Title: *Matrix Semigroup Freeness Problems in $\mathrm{SL}(2,\mathbb{Z})$*, Authors: Sang-Ki Ko, Igor Potapov, Subjects: `Computational Complexity (cs.CC); Formal Languages and Automata Theory (cs.FL)`, `Comments:` empty, `Journal-ref:` empty.
  - Verbatim match confirmed against `freeness_SOFSEM.tex`:
    - Generators $\mathbf{S} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, $\mathbf{R} = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix}$ at L377–378.
    - Theorem 1 (`\begin{theorem}[Lyndon and Schupp~\cite{LyndonS77}]\label{thm:Lyndon}`) at L400–404 — matches `PROOF.md` L17 `[KoP17] Theorem 1`. (Note L483 is Theorem 2.)
    - Section 4 (`\section{On the finite number of factorizations}`), definitions of $\mathrm{dec}(M)$, prime, $k$-free, and open `problem` at L922–954; `thm:kfreenesshard` at L956–961.
- **CrossRef DOI verification (all 3 references in `PROOF.md` L202–204):**
  - `10.1007/978-3-319-51963-0_21`: *SOFSEM 2017*, pp. `268-279`, `2017` — match.
  - `10.1137/1.9781611974782.13`: *SODA 2017*, pp. `187-206`, `2017-01` — match.
  - `10.1051/ita:2005007`: *RAIRO - TIA* **39**(1):`125-131`, `2005-01` — match.
- **`CHARTER.md` L15:** Full problem settled (`DECIDABLE` for all finite $G \subseteq \mathrm{SL}(2, \mathbb{Z})$ and positive integers $k \in \mathbb{N}$). Not a partial case or numerical record.

---

## 2. Independent Clean-Room Exact-Arithmetic Verification (run before reading `verify.py`)

Scripts in `<appDataDir>/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/`, executed with `.venv/bin/python -B -W error -u`:

- `clean_check_ko.py` (passed checks 1–4 before hitting a sign omission in the script's own L232 assertion for Lemma 5(3), corrected in `clean_check_ko2.py`):
  - `MATRIX_REDUCTION_PASS (all words len<=9, 1023 words)`
  - `LEMMA1_UNAMBIGUOUS_PASS (511 words len<=8)`
  - `LEMMA4_PROD_EXACT_PASS (961 reduced pairs)`
  - `LEMMA6_TEND_EXACT_PASS (648 (z',w_suf) pairs, W_max=2)`
- `clean_check_ko2.py` (exit `0`, `CLEANROOM_KO2_PASS`):
  - `LEMMA5_CUT_WITH_SIGN_PASS (1120 (w,t,x) triples)`
  - `L168_OMITTED_SGN_FAILURES=355, sample=('', 0, 'ss', 1, 0, '', 1, 0, '')` (confirms `PROOF.md` L168 omits $\oplus \mathrm{sgn}(w_b \cdots w_t x)$!)
  - `LEMMA5_B_GE_1_PASS (99 triples)`
  - `LEMMA6_MAX_CONSUMED_FOR_W2=2 (<= 8)`
  - `LEMMA6_W1_BOUNDARY_PASS`
  - `LEMMA4_NFA_CANCEL_EXACT_PASS` (syllable-alternating `Cancel` closure + Case A/B merge `rr·rr -> -r` tested against exact `red_sgn(a + b)`).

---

## 3. Line-by-Line Proof Audit (`PROOF.md`)

### Blocking Fix (1 real equation typo)
1. **`PROOF.md` L168 (Lemma 6, condition 1):** Currently reads:
   $$(\sigma \oplus \mathrm{sgn}_{\mathrm{run}}(x), \mathrm{red}(w_b \cdots w_t x)) = (\sigma_1 \oplus \delta_{\mathrm{loc}}, u_{\mathrm{loc}})$$
   This **omits** the reduction sign $\oplus \mathrm{sgn}(w_b \cdots w_t x)$ on the LHS (fails on `355/1120` clean-room triples, e.g., $w = \varepsilon, t = 0, x = ss$ where $\mathrm{sgn}(w_b \cdots w_t x) = 1$, $\mathrm{red} = \varepsilon$). Fix LHS to:
   $$(\sigma \oplus \mathrm{sgn}_{\mathrm{run}}(x) \oplus \mathrm{sgn}(w_b \cdots w_t x), \mathrm{red}(w_b \cdots w_t x)) = (\sigma_1 \oplus \delta_{\mathrm{loc}}, u_{\mathrm{loc}})$$
   *(Note: `verify.py` L1075–1076 already includes this sign via `reduce_sr(wb + w_M[b:t] + rw, sg ^ rs)`.)*

### Minor Wording / Metadata Nits (please fold into the same edit)
2. **`TARGET.md` L15:** Lists `(`cs.FL`, 2016-10-31; ...)` — arXiv abs lists `cs.CC; cs.FL`.
3. **`PROOF.md` L125 (Lemma 4, Case A):** *"the boundary pair $(\mathrm{tail}(u), \mathrm{head}(v))$ is in $\{(s, r), (r, s), (r, r)\}$"* is imprecise: as single letters, $(r, r)$ matches $rr\cdot rr$ (Case B), $r\cdot rr$, and $rr\cdot r$; as maximal syllables, it omits $(s, rr)$ and $(rr, s)$. State explicitly: $(u\text{ ends in }s\text{ and }v\text{ starts with }r)$, $(u\text{ ends in }r/rr\text{ and }v\text{ starts with }s)$, or $(u\text{ ends in a single }r\text{ and }v\text{ starts with a single }r)$.
4. **`PROOF.md` L160 (Lemma 6):** Parenthetical *"noting $t' \ge b$ and when $t' = b \ge 1$ checking $w_{b-1} w_b$..."* — since $b = \max(0, t' - 3 W_{\max} - 1)$ and $3 W_{\max} + 1 \ge 1$, $t' = b \ge 1$ cannot actually occur ($t' \ge b + 1$ whenever $b \ge 1$). Optional polish to drop the dead subcase.

### Verified Sound
- **Lemma 1 (`G_red`):** Unambiguous left-to-right stack trace (`E, E_s, E_r, P_s, P_r`).
- **Case 0 (`I ∈ S`):** Nonempty $g_1 \cdots g_t = \mathbf{I}$ gives infinitely many distinct-length factorizations $u (g_1 \cdots g_t)^m$ for all $M \in S$, so $\mathrm{dec}(M) = \infty$ and $M = M \cdot \mathbf{I}$ rules out all primes (vacuously $k$-free). Empty $G = \emptyset$ also vacuously $k$-free.
- **Lemma 2 (`Inf`, `W_max`):** Every recursive production consumes $\ge 2$ terminals; pumping preserves net sign $\delta$; pigeonhole on fixed-length backbone paths proves $\Leftarrow/\Rightarrow$.
- **Corollary 3 (`S_∞`, `S_{\ge 2}`, `S_{>k}^{fin}`):** Truncated semiring $(\{0, \dots, K\}, \oplus_K, \otimes_K)$ is exact with strict $E \leftrightarrow L$ alternation and `e_advance` before each letter and before accepting.
- **Lemma 4 (`L_1 · L_2`):** Because $L(\mathcal{M}_1), L(\mathcal{M}_2) \subseteq \mathrm{Red}$, `Cancel` closure (alternating $s$- and $r/rr$-syllables) plus Case A forbidden-pair exclusion and Case B ($rr\cdot rr \to -r$, sign $\oplus 1$) is exact even without repeating `last_syl` at the jump (though tracking it, as `verify.py` does, is clean).
- **Lemma 5 & 6 (`N_S^{fin}`):** Left-cancellation, bounded-offset window $[b, t_{\mathrm{end}}]$ with width $\le 7 W_{\max} + 4$, `exists_avoid` boundary exclusions ($x=\varepsilon$ at $t=0$, $x=e_L$ at $t=L$, empty prefix $x=\varepsilon$ at $t\ge 1$), and $t_{\mathrm{end}} = \min(L, t' + 4 W_{\max} + 2)$ (with $\bar{z}'$ consuming $\le 4 W_{\max}$ letters in Case A and $\le 4 W_{\max} - 2$ in Case B) are sound once L168 is fixed.
- **Section 6:** `(a)` $S_\infty \setminus (S_{\ge 2} S_\infty \cup S_\infty S_{\ge 2}) = \emptyset$ and `(b)` $(S_{>k}^{\mathrm{fin}} \setminus S_\infty) \setminus N_S^{\mathrm{fin}} = \emptyset$ correctly characterize $k$-freeness.

---

## 4. Author `verify.py` Audit & Execution (after clean-room check)

- **Execution:** `.venv/bin/python -B -W error -u targets/ko-1610.09834-sl2z-kfreeness/verify.py` -> exit **`0`**, printed:
  - Suite 1: `PASS: 2047 words verified (exact matrix equality + unique parse).`
  - Suite 2: `PASS: 3 exact product languages verified exhaustively (0 mismatches).`
  - Suite 3: `PASS: 22 tests (all matched expected + exact brute-force cross-checks).` (includes `G_prop_recurrent_k10` with $\pm\mathbf{I} \notin S, S_\infty \neq \emptyset$, `G_sign_twist_k{3,4,6}`, `G_rr_merge_k{1,2}`, `G_sign_pair_k{1,2,4}`, `G_spike4/5`, `G_prime3`, `G_fib_k5`.)
  - Final line: `ALL SUITES PASS`.
- **External AST audit:**
  - `IMPORTS: [(21, "from collections import ['deque']"), (22, ['itertools'])]`
  - `EXT AST OPS: []` (zero `Div`/`FloorDiv`/`Pow`/`Mod`)
  - `FLOAT/COMPLEX CONSTS: []`
  - `BAD NAMES: []`
- **Minor non-blocking `verify.py` notes:**
  - Docstring L13 says "11 diverse semigroups" while `tests` runs `22` cases across `13` distinct semigroups.
  - Dead unused code: `acc` (L391–394), `all_red` (L520), `brute_force_k_free` (L1130–1158), `w_enc` (L1166–1173).
  - Scope honesty: `check_via_window_nfa` (L1102–1124) tests up to the shortest 25 accepted words of `cand_fin` per sign using the exact Lemma 6 sliding-window predicate `is_nonprime_fin_window` (and `hit_m1` from one accepting run) rather than materializing the full $\mathcal{A}_{\mathrm{np}}$ DFA; already transparently noted at L1103–1105.
  - `verify.py` L1075–1076 correctly includes the reduction sign that `PROOF.md` L168 omitted.
