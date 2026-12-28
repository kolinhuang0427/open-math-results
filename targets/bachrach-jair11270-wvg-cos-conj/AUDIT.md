---
target: bachrach-jair11270-wvg-cos-conj
auditor: neon-audit-5
model: gemini-4-neon-2-high
round: 1
date_utc: 2026-12-28T05:23Z
verdict: PASS
label: "counterexample, verified by exact computation (finite witnesses n=4,5,6,7,9); written proof, internally audited (all n>=4 family)"
blind: true
notes_read: false
---

# Blind Adversarial Audit (R1): `bachrach-jair11270-wvg-cos-conj`

## 1. Verdict & Verification Label

- **Verdict:** **PASS** (zero blocking defects; `COUNTEREXAMPLE.md` completely and rigorously disproves the §4.4 p. 997 conjecture for every $n \ge 4$ and refutes the asymptotic bound $2 - \frac{2}{n+1} + o(1/n)$).
- **Verification label:**
  - `counterexample, verified by exact computation` — for the explicit finite witnesses $H_4$ ($n=4$, $\mathrm{CoS}^\times = \frac{5}{3} > \frac{8}{5}$), $G_2$ ($n=5$, $\frac{9}{5} > \frac{5}{3}$), $H_6$ ($n=6$, $\frac{15}{8} > \frac{12}{7}$), $G_3$ ($n=7$, $\frac{21}{11} > \frac{7}{4}$), and $G_4$ ($n=9$, $\frac{45}{23} > \frac{9}{5}$), each exhaustively checked over all $2^n$ coalitions by `verify.py` (any single one already refutes the conjecture).
  - `written proof, internally audited` — for the general all-odd-$n$ family $G_m$ ($n = 2m+1 \ge 5$, giving $\mathrm{CoS}^\times(G_m) = 2 - \frac{1}{3\cdot 2^{m-1}-1}$ and $2 - \mathrm{CoS}^\times(G_m) = \Theta(2^{-n/2})$) and all-even-$n$ family $G'_m$ ($n = 2m+2 \ge 6$, with one weight-$1$ dummy player).
  - *(Not externally peer reviewed; not formalized in Lean 4.)*
- **Blinding & file hygiene:** Inspected **only** `targets/bachrach-jair11270-wvg-cos-conj/{TARGET.md,COUNTEREXAMPLE.md,verify.py}` and the freshly downloaded JAIR VoR PDF. `notes/` was **not** read or listed. None of `TARGET.md`, `COUNTEREXAMPLE.md`, or `verify.py` were modified.

## 2. Primary Source Verification (Verbatim)

- **JAIR 63 (2018) VoR PDF:** Downloaded `https://www.jair.org/index.php/jair/article/download/11270/26463` (`37` pp. matching `pp. 987–1023`, `484,999` bytes, SHA-256 `2fd03b4e05e14335119e1f02b34d219cc0ffb80f31d03af5e8089bd525a85116` — exact match to `TARGET.md`).
- **Pages checked:** `page_image` + `page_text` for PDF pp. 10–12 (printed pp. 996–998); `page_text` for PDF pp. 1, 3–5 (printed pp. 989–991), 28–29 (printed pp. 1014–1015, Table 1 & §8 Conclusion), and 31–33:
  - **Conjecture (§4.4, printed p. 997 / PDF p. 11, immediately after Theorem 10):**
    > *"We conjecture that the worst-case cost of stability is obtained for weighted voting games where all players have identical weights, i.e., that the lower bound of $2 - \frac{2}{n+1}$ is tight."*
    Matches `TARGET.md` and `COUNTEREXAMPLE.md` **verbatim**.
  - **Definitions verified (§2 pp. 989–990, §3.1 pp. 990–991):** TU game, payoff vector $p \in \mathbb{R}^n$ (no sign restriction), stable payoff $p(S) \ge v(S)$ for all $S \subseteq N$, simple game, veto player ($v(N \setminus \{i\}) = 0$), superadditivity ($v(S \cup T) \ge v(S) + v(T)$ for disjoint $S, T$), Definitions 1–2 ($\mathrm{CoS}^\times(G) = \inf\{p(N)/v(N) \mid p \in S(G)\} = \min$ since $S(G)$ is closed), WVG $G = [w_1, \dots, w_n; q]$ with $w \in (\mathbb{R}_+)^n$, $0 < q \le w(N)$, $v(S) = 1 \iff w(S) \ge q$, Proposition 1, §4.4 p. 996 (noting $[1, \dots, 1; \frac{n+1}{2}]$ attains $2 - \frac{2}{n+1}$ for odd $n$; for even $n$, $[1, \dots, 1; \frac{n}{2}+1]$ gives $\frac{2n}{n+2} < 2 - \frac{2}{n+1}$), Theorem 10 ($\mathrm{CoS}^\times(G) < 2$).
  - **Table 1 & §8 Conclusion (pp. 1014–1015):** No retraction, caveat, or restriction on $n$ or dummy/veto players added to the §4.4 conjecture.
  - **Metadata & license (p. 1):** Submitted `11/17`, published `12/18`, copyright `© 2018 AI Access Foundation. All rights reserved.` Matches `TARGET.md`.

## 3. Adversarial Audit of `COUNTEREXAMPLE.md`

Every lemma, theorem, dual certificate, and inequality was checked independently line by line and is **100% airtight**:

1. **Lemma 1 ($G_m$, $n = 2m+1 \ge 5$, $m \ge 2$):** All weights strictly positive integers; $w(N_m) = (2^m - 1) + 2(2^m - 1) = 3 \cdot 2^m - 3 = 2q_m - 1 > q_m > 0$; superadditivity follows from $w(N_m) < 2q_m$; no veto since $w(N_m \setminus \{i\}) \ge 2^{m+1} - 2 = q_m + (2^{m-1} - 1) > q_m$ for $m \ge 2$; no dummy since every player appears in an exact-weight-$q_m$ coalition with positive weight.
2. **Theorem 2 ($\mathrm{CoS}^\times(G_m) = \frac{2q_m - 1}{q_m} = 2 - \frac{1}{3\cdot 2^{m-1} - 1}$):**
   - Primal $p^*_i = w(i)/q_m > 0$ gives $p^*(S) = w(S)/q_m \ge v(S)$ for all $S$ and $p^*(N_m) = (2q_m - 1)/q_m$.
   - Dual $\tilde{y}_S$ with denominator $D = 2^{m-2} q_m = 2^{m-2}(3\cdot 2^{m-1} - 1) > 0$: all weights strictly positive ($\tilde{y}_{\mathcal{B}} = 3\cdot 2^{m-2} - 1 \ge 2$ for $m \ge 2$), all $2 + (2^{m-1} - 1) + 2^{m-1} = 2^m + 1$ support sets pairwise distinct, every support set has exact weight $q_m$ (including empty-sum base $r = 2$), exact balance $\sum_{S \ni i} \tilde{y}_S = D$ verified for $i = 0$, $i \in \{a_1, b_1\}$, and $i \in \{a_t, b_t\}$ ($2 \le t \le m$, including empty-sum base $t = m$), and total dual weight $\sum_S \tilde{y}_S = D + 2^{m-1}(3\cdot 2^{m-2} - 1) = 2^{m-2}(2q_m - 1)$. Holds unconditionally for all $p \in \mathbb{R}^{N_m}$.
3. **Corollary 3:** $3\cdot 2^{m-1} > m + 2$ holds for all $m \ge 2$ by induction ($6 > 4$; $2(m+2) = 2m+4 > m+3$); $2 - \mathrm{CoS}^\times(G_m) = \frac{1}{3\cdot 2^{(n-3)/2} - 1} = \Theta(2^{-n/2})$.
4. **Section 3 (Small witnesses & even $n \ge 4$):**
   - $H_4 = [2,1,1,1;3]$: $\mathrm{CoS}^\times = \frac{5}{3} > \frac{8}{5}$ (non-dummy, no-veto).
   - $G_2 = [3,2,2,1,1;5]$: $\mathrm{CoS}^\times = \frac{9}{5} > \frac{5}{3}$ (non-dummy, no-veto).
   - $H_6 = [5,3,3,2,1,1;8]$: $\mathrm{CoS}^\times = \frac{15}{8} > \frac{12}{7}$ (non-dummy, no-veto).
   - $G'_m$ ($n = 2m+2 \ge 6$, appending weight-$1$ dummy $d$ to $2G_m$): $w'(N'_m) = 4q_m - 1 < 2q'_m$; no veto ($2^{m+2} - 3 - (3\cdot 2^m - 2) = 2^m - 1 \ge 3$); parity forces $2w(S) + \mathbf{1}_{d \in S'} \ge 2q_m \iff w(S) \ge q_m$; $p_d \ge v'(\{d\}) = 0$ and $p|_{N_m} \in S(G_m)$ give $\mathrm{CoS}^\times(G'_m) = 2 - \frac{1}{3\cdot 2^{m-1} - 1} > 2 - \frac{2}{2m+3}$ (since $3\cdot 2^m > 2m + 5$ for all $m \ge 2$).
   - Tightness remark for $n = 2, 3$ (`L16`): exact.

## 4. Non-Blocking Minor Nits & Gate 3 Notes

- **M1 (Cosmetic wording, `COUNTEREXAMPLE.md` L21):** *"forces $p_i \ge 0$ whenever $w_i < q$"* — in fact $p_i \ge 0$ for *all* $i$ (if $w_i \ge q$, then $v(\{i\}) = 1 \implies p_i \ge 1 > 0$).
- **M2 (`TARGET.md` metadata):** Does not yet embed the Gate 2 receipt reference (`updated: 2026-12-27T05:37:19Z`).
- **M3 (Gate 3 novelty focus):** For post-reset Gate 3 (disjoint from Gate 2 watcher), check the disclosed precursor citation pools (*SAGT 2009* / *AAMAS 2009* / *SAGT 2010* / *IJCAI 2011*) and cross-terminology (fractional covering number / integrality gap / Bondareva–Shapley cover / nucleolus-to-quota ratio of weighted majority games, e.g. $H_4 = [2,1,1,1;3]$ and $[3,2,2,1,1;5]$, since `CoS^\times` of a simple game is the fractional covering number of its winning coalitions).

## 5. Mechanical & Independent Verification

- **File SHA-256:**
  - `TARGET.md`: `e2ed1eaec44cea620be2038d757877491bebc5080879692c225d761981ff271d`
  - `COUNTEREXAMPLE.md`: `217b860e524c2cfa7177095707a8478de7bd56980063ff671a702756fd86671d`
  - `verify.py`: `6f604f63e26a2b79cb95a92772cb90eb524ee301271c8ae10a0617acb33b0a4f`
- **Direct execution of `verify.py` (all 278 lines code-reviewed; exit `0`):**
  ```text
  $ .venv/bin/python -B -W error -u targets/bachrach-jair11270-wvg-cos-conj/verify.py
  AST_SELF_AUDIT=PASS nodes=2049 imports=['ast', 'sys'] | H4=5/3 H6=15/8 | GM_M2_TO_6=[(5, '9/5', 'SUP=5'), (7, '21/11', 'SUP=9'), (9, '45/23', 'SUP=17'), (11, '93/47', 'SUP=33'), (13, '189/95', 'SUP=65')] | EVEN_PAD_N6_12_OK=True | ALL_CHECKS_PASSED
  ```
- **Independent Python checks:**
  - AST `ast.Name` scan confirmed `BAD_NAMES: ['float', 'complex']` (line 26 inside `check_ast()` only; zero `pow`/`divmod`/`round`/`eval`/`exec`/`compile`/`__import__`).
  - Independent `Fraction` exhaustive $2^n$ primal/dual/superadditivity/veto/dummy checks passed for $H_4$ ($5/3 > 8/5$), $G_2$ ($9/5 > 5/3$), $H_6$ ($15/8 > 12/7$), and exhaustive $2^{n'}$ checks passed for $G'_2$ ($n'=6$, $9/5 > 12/7$) and $G'_3$ ($n'=8$, $21/11 > 16/9$).
