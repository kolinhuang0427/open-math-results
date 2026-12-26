# Independent Blind Pass-1 Audit: `boker-henzinger-lmcs2014-nda-det-blowup`

- **Auditor:** `audit-5` (blind Pro pass; `notes/` unread).
- **Verdict:** **`NEEDS_FIX`**
- **Bottom line:** The **core resolution (`DISPROVED`: $m^{\Omega(n)}$ fails for linear-size alphabets $|\Sigma| = O(m + n)$)** is **mathematically sound and genuinely strong**: Theorem 1's suffix-determined upper bound via the $\bmod\,\lambda^r$ residue identity, Corollary 2's collapse $f_c(n, m, \lambda) = m^{o(n)}$ across $n^{\omega(1)} \le m \le \lambda^{o(n)}$ (and $m^{(\alpha+o(1))n}$ at $m = \lambda^{\alpha n}$), and Theorem 3's self-contained constructions (Proposition 3.5, the $1$-bit clamping shift register, and the $K$-ary shift register $\mathcal{B}_{\lambda, K, l}$ with the $1/128$ bound for $m \ge 2\lambda^4$) are all airtight. However, Pass 1 uncovered **four critical/major mathematical and verification bugs** (including two inherited directly from subtle errors in the 2014 *LMCS* paper's Theorem 3.1 and Theorem 3.7!) plus four medium precision/citation defects that must be fixed before `PASS`.

---

## 1. VoR, Verbatim Fidelity, Framing, and Hygiene

- **VoR PDF (`https://lmcs.episciences.org/1104/pdf`):** `HTTP/2 200`, `550,936` B, SHA-256 `567547e1bc41cec7291f91d94e5d156d4f43ebade1dcf82f8317d63b5f4a4b7b` (exact 64-hex match to `TARGET.md:9`), `33` pages matching `Vol. 10(1:10)2014, pp. 1–33` (visually verified p. 1 masthead, p. 8 Fig. 1, p. 14 §3.3, p. 33 footer), published `2014-02-13`, license `CC BY-ND 2.0` (p. 33 footer: `http://creativecommons.org/licenses/by-nd/2.0/`), `0` errata on landing page.
- **Verbatim open problem (§3.3, p. 14):** `TARGET.md:25` and `COUNTEREXAMPLE.md:17` match p. 14 verbatim character-for-character.
- **Framing:** `TARGET.md` and `COUNTEREXAMPLE.md` appropriately frame the result as disproving $m^{\Omega(n)}$ for linear-size alphabets and honestly disclose the remaining $O(\log n)$ gap window, constant-factor gaps, and non-peer-reviewed/non-Lean-4 status in `## Scope and Non-Claims` (`TARGET.md:60–68`, `COUNTEREXAMPLE.md:187–191`).
- **Hygiene:** `tools/gen_index.parse_target_md` clean (`status='candidate'`, `owner='scout-1'`, `updated='2026-12-26T19:50:12Z'`, `contested=False`); `0` siblings across `targets/*/TARGET.md` and `RESULTS.md`; `0` `CONTESTED.md`; balanced delimiters (`TARGET.md`: `$$=6, $=250`; `COUNTEREXAMPLE.md`: `$$=32, $=1138`); `0` body leaks; `0` `__pycache__`/`.pyc`.
- **Citation & notation issues in `TARGET.md`:** See Bug 7 below (`TARGET.md:23` cites non-existent `"Theorems 3.4, 3.7, and 3.8"` instead of Proposition 3.5 p. 12 and Theorems 3.7–3.8 p. 14; `TARGET.md:21` defines `m := T \cdot L` while `L31, L33` use undefined `d` in `m = dT`).

---

## 2. Adversarial Findings Requiring Fix

### Critical Bug 1 — Theorem 3's `$m \ge 2\lambda + 2$` regime (`COUNTEREXAMPLE.md:13, 126, 163`; `TARGET.md:39–40, 63–65`) is FALSE (inherited from an actual bug in Boker–Henzinger Theorem 3.7, p. 14)

- **Why Boker–Henzinger Theorem 3.7 (p. 14) fails:** Theorem 3.7 defines a 3-state $\lambda$-NDA $\mathcal{A}_k$ with integer weights $\{-k, -\lambda + 1, \dots, 0, 1\}$ and claims every equivalent $\lambda$-DDA needs $\ge k - \lambda$ states, writing $u_x = u_y \cdot \text{`}x - \lambda y\text{'}$ for $y = \lceil x/\lambda \rceil$. This drops the outer factor of $\lambda$ in $\mathrm{gap}(q_2, u_y \cdot \sigma) = \lambda(\mathrm{gap}(q_2, u_y) + \sigma)$. By Lemma 3.2 (p. 9), **every** finite gap of an integer-weight $\lambda$-NDA is a multiple of $\lambda$, and in $\mathcal{A}_k$ only gaps $g \le \frac{\lambda k}{\lambda - 1}$ are recoverable, leaving at most $\lfloor k / (\lambda - 1) \rfloor + 1$ recoverable gaps for $q_2$ (and $0$ positive recoverable gaps for $q_1$ when $\lambda \ge 3$). Clean-room exact Moore minimization of $\mathcal{A}_k$ confirms:
  - $(\lambda = 5, k = 20)$: Theorem 3.7 claims $\ge 15$ states; minimal $5$-DDA has only **`7`** states.
  - $(\lambda = 10, k = 21,\, m = 2\lambda + 2 = 22)$: Theorem 3.7 / `COUNTEREXAMPLE.md:163` claims $\ge 11$ states; minimal $10$-DDA has only **`5`** states (`det_states = 12`).
  - $(\lambda = 100, k = 201,\, m = 2\lambda + 2 = 202)$: claims $\ge 101$ states; minimal $100$-DDA STILL has only **`5`** states (`det_states = 12`).
- **Why Theorem 3's claimed statement at `m >= 2\lambda + 2` is false (not merely a proof gap):** Fix $n = 4$ and take $m = 2\lambda + 2$ with $\lambda \to \infty$. By Boker–Henzinger Lemma 3.2 (p. 9), for **every** complete $\lambda$-NDA with $n = 4$ states, **any** rational weights with $m = dT = 2\lambda + 2$, and **any** alphabet $\Sigma$, the gap set $\bar{G} = \{\frac{\lambda c}{d} \mid 0 \le c < 2m/\lambda\} \cup \{\infty\}$ has size $|\bar{G}| = \lceil 2(2\lambda + 2)/\lambda \rceil + 1 = 6$ (for $\lambda \ge 4$), so every determinization $\mathcal{D}$ has $|Q'| \le 6^4 - 5^4 = 671$, giving
  $$\log_2 f_1(4, 2\lambda + 2, \lambda) \le \log_2 671 < 9.4 = O(1),$$
  which **contradicts** Theorem 3's claimed lower bound $\Omega\bigl(n + \min(n\log m, \log_\lambda(m)\log m)\bigr) = \Omega(\log_2 \lambda) \to \infty$!
- **Required fix:** Remove the reliance on Boker–Henzinger Theorem 3.7 in Case 2 (`COUNTEREXAMPLE.md:163`). Two clean options:
  1. *(Strongest)* Replace Case 2 with a self-contained corrected 3-state base-$\lambda$ construction (weights $\{-k, 0, 1, \dots, \lambda - 1\}$, $k = m - \lambda + 1$, $|\Sigma| = \lambda + 1 < m + n$, reaching all gaps $\lambda c$ for $c \in \{0, 1, \dots, \lfloor k/\lambda \rfloor\}$), yielding $L \ge \lfloor k/\lambda \rfloor + 1 = \Omega(m/\lambda)$, which establishes $\log_2 f_1 = \Omega(n + \min(n\log m, \log_\lambda(m)\log m))$ for all **$m \ge 2\lambda^2$** (where $m/(2\lambda) \ge \sqrt{m/2}$), AND note that for $1 \le m \le 2\lambda$, Lemma 3.2 ($5^n$) + Prop. 3.5 ($2^{n-3}$) actually pin down $\log_2 f_c = \Theta(n)$ unconditionally even for unbounded $\lambda$!
  2. *(Simplest)* Restrict the uniform-in-$\lambda$ Theorem 3 asymptotic bound to **$m \ge 2\lambda^4$** (already 100% proved by Case 1 using $\mathcal{B}_{\lambda, K, l}$ + Prop. 3.5 alone), while keeping the fixed-$\lambda$ statement for all $m \ge 1$.
  Sync `TARGET.md:39–40, 63–65` and `COUNTEREXAMPLE.md:13, 126, 163, 190` accordingly.

### Critical Bug 2 — Corollary 2(1)'s `$m^n$` and `$\min(n\log m, \dots)$` upper bounds (`COUNTEREXAMPLE.md:9, 107, 109`; `TARGET.md:21, 36`) are FALSE at `$m = 1$` and at `$\lambda = 2, m = 2$` (inherited from Boker–Henzinger Lemma 3.2 / Theorem 3.1)

- In Lemma 3.2 (p. 9), $\bar{G} = \{\frac{\lambda c}{d} \mid 0 \le c < 2m/\lambda\} \cup \{\infty\}$ has size $\lceil 2m/\lambda \rceil + 1$ (not $m$: Boker–Henzinger omitted the `$+1$` for `0` and `∞`).
- Plugging $m = 1$ into `COUNTEREXAMPLE.md:107` gives $f_c(n, 1, \lambda) \le 1^n = 1$ and into `L109` / `TARGET.md:36` gives $\log_2 f_c(n, 1, \lambda) = O(\min(n \log 1, \dots)) = O(0)$, directly contradicting Theorem 3(1) ($f_1(n, 1, \lambda) \ge 2^{n-3}$; clean-room check at $n = 4$ gives `prop35_m1_min=5 > 1`).
- Even at $m = 2, \lambda = 2, n = 2$, our clean-room 2-state complete $2$-NDA with weights $\{0, 1, 2\}$ ($m = 2$) has minimal equivalent $2$-DDA of size **$5 > 4 = 2^2 = m^n$** over **both** finite and infinite words (`m2n2_min=5`, `m2n2_inf_sigs=5`, via the 5 distinct `(val(e^\omega), val(f^\omega))` pairs `(0,4),(0,2),(0,0),(2,0),(4,0)`).
- **Required fix:** Replace $m^n$ in Corollary 2(1) with Lemma 3.2's exact bound $(\lceil 2m/\lambda \rceil + 1)^n - \lceil 2m/\lambda \rceil^n \le (m + 1)^n - m^n < (m + 1)^n$ (noting where $m^n$ holds vs. fails in Boker–Henzinger Theorem 3.1), and update the asymptotic bound in `COUNTEREXAMPLE.md:9, 109` and `TARGET.md:36` to $\log_2 f_c(n, m, \lambda) = O\bigl(\min(n\log(2 + m/\lambda),\; n\log n + \log_\lambda(2m)\log(m + n))\bigr)$ (or $n\log(m+1)$ and $\log_\lambda(2m)$).

### Critical Bug 3 — False `$2^{O(n \log n)}$` / `$O(n \log n)$` claim across all of `$n^{\omega(1)} \le m \le \lambda^{o(n)}$` (`TARGET.md:37`; `COUNTEREXAMPLE.md:111`)

- `TARGET.md:37` asserts: *"for $n^{\omega(1)} \le m \le \lambda^{o(n)}$ (e.g., $\lambda = 2$, $m = 2^{\lceil \sqrt{n}\rceil}$), $f_c(n, m, \lambda) = 2^{O(n \log n)} = m^{o(n)}$."* `COUNTEREXAMPLE.md:111` makes the identical claim (`\log_2 f_c = O(n \log n) = o(n \log m)`).
- **Counterexample:** Take $\lambda = 2$ and $m = 2^{\lfloor n/\log_2 n \rfloor}$. Then $n^{\omega(1)} \le m \le 2^{o(n)}$, yet Theorem 3's valid Case-1 lower bound gives $\log_2 f_1(n, m, 2) = \Omega\bigl(\frac{n^2}{(\log_2 n)^2}\bigr) = \omega(n \log n)$ (at $n = 65536$, $\mathcal{B}_{2, K, l}$ yields $\log_2 f_1 \ge 4{,}190{,}208 > 3 \cdot n \log_2 n = 3{,}145{,}728$).
- **Required fix:** In `TARGET.md:37` and `COUNTEREXAMPLE.md:111`, state $\log_2 f_c(n, m, \lambda) = o(n \log m)$ (i.e., $f_c = 2^{o(n \log m)} = m^{o(n)}$) throughout $n^{\omega(1)} \le m \le \lambda^{o(n)}$, and restrict $O(n \log n)$ / $2^{O(n \log n)}$ to the subregime $\log_\lambda(m)\log_2 m = O(n \log n)$ (e.g., $m = \lambda^{\lceil \sqrt{n}\rceil}$).

### Major Bug 4 — `verify.py` encodes the WRONG automaton for Boker–Henzinger Figure 1, caps BFS at depth `r + 2`, and has stale docstring / loose `ast_self_audit`

- **`verify.py:345–350` (`fig1`):** Three of the four transition lists do **not** match Boker–Henzinger Figure 1 (p. 8)! Actual Figure 1 (scaled by $d = 3$) is:
  - `(0, "a"): [(0, 0), (1, 1)]`
  - `(0, "b"): [(0, -3), (1, 0)]` (`verify.py` has `[(0, 0), (1, -6)]`)
  - `(1, "a"): [(0, 3), (1, -6)]` (`verify.py` has `[(0, 3), (1, -3)]`)
  - `(1, "b"): [(0, 3)]` (`verify.py` has `[(0, 3), (1, -6)]`, adding a nonexistent `b`-self-loop on $s_1$!)
  As a result, `verify.py` reaches state `<0, 0>` instead of `<0, 3>` (`fig1_ver_matches_act=False`), contradicting `TARGET.md:53` and `COUNTEREXAMPLE.md:180`.
- **`verify.py:295–340` (`verify_nda`):** Only explores words up to `max_depth = r + 2` rather than saturating BFS over all reachable states of $\mathcal{D}$, and tests neither the exact $2m = \lambda^r$ boundary nor negative fractional weights nor $m = 1$/$n = 1$.
- **Additional `verify.py` cleanups:** Update module docstring (`L1–11`) to cover all 6 checks; tighten `ast_self_audit` (`L194–213`) to check `ast.AugAssign`, `complex` constants, and banned calls (`eval`, `exec`, `__import__`, `float`, `complex`, `round`, `divmod`, `pow`); replace hardcoded `n_checked=5` (`L455`) with `str(len(checks))`.

### Medium Bugs 5–8 (Precision, Edge Cases, and Citations)

5. **Corollary 2(4) (`COUNTEREXAMPLE.md:12, 114, 117`; `TARGET.md:37`) fails for $|\Sigma| = 1$:** For a unary alphabet $|\Sigma| = 1$, $\sum_{t=0}^{r-1} |\Sigma|^t = r = \Theta(\log_\lambda m)$ rather than $O(|\Sigma|^r) = O(m^{\log_\lambda 1}) = O(1)$. Indeed, the 2-state unary $2$-NDA $q_1 \xrightarrow{2^k} q_1, q_1 \xrightarrow{2^{k+1}-1} q_2, q_2 \xrightarrow{0} q_2$ ($m = 2^{k+1} - 1$) requires exactly $k + 2 = \Theta(\log_2 m)$ states in any equivalent finite-word $2$-DDA (`unary_k6_min=8`). Fix by requiring fixed $|\Sigma| \ge 2$ (and stating $O(\log_\lambda m)$ for $|\Sigma| = 1$).
6. **Missing $\log_2 \lambda$ factor in `COUNTEREXAMPLE.md:12`:** For fixed $\lambda \ge 2$ and $m = \lambda^{\alpha n}$, $m^n = 2^{\alpha n^2 \log_2 \lambda}$ and Theorem 1 gives $2^{(\alpha^2 + o(1)) n^2 \log_2 \lambda}$ (matching `L113`; `L12` omitted $\log_2 \lambda$).
7. **Wrong theorem number and undefined `d` in `TARGET.md:23, 31, 33`:** `TARGET.md:23` writes *"In §3.3 (p. 14), Theorems 3.4, 3.7, and 3.8"* — Lemma 3.4 (p. 10) is the correctness lemma, not a lower bound; replace with *"Proposition 3.5 (p. 12) and Theorems 3.7 and 3.8 (p. 14)"*. Also `TARGET.md:21` defines $m := T \cdot L$ while `L31, L33` switch to $m = dT$ without defining $d$; standardize on $d$ (matching Lemma 3.2, p. 9).
8. **Minor wording precision (`COUNTEREXAMPLE.md:127, 190`):** At `L127`, *"neither edge is reachable along any word $u_{\mathbf{b}}, u_{\mathbf{v}}$ or after any prefix"* should read *"after any nonempty prefix"* (since $q_{\mathrm{in}}$ is active at $\varepsilon$), and clarify how exact maximal difference $m > 1$ is achieved in (1) if desired. At `L190`, note that at $m = \lambda^{cn}$, $1 - 1/c$ applies via $l = n - 2$ (optimal for $c \ge 2$, whereas for $1 < c < 2$, $l = \lfloor \frac{1}{2} c n \rfloor$ yields $c/4 > 1 - 1/c$).

---

## 3. Verified Sound Components & Computational Evidence

- **Sound core verified independently:**
  - **Theorem 1 (`COUNTEREXAMPLE.md:45–100`):** Exact recurrence (1), choice of $(h^*, j^*)$ yielding $\widetilde{C}(q_{j^*}, v, q_{h^*}) = \widetilde{C}_{\min}(q_{j^*}, v)$, residue identity (2) modulo $\lambda^r$ even at $2m = \lambda^r$ and with negative fractional weights, and exact triple count $|\Sigma|^r \cdot n((n+1)^n - n^n)$ (including $m = 1$ and $n = 1$) are **100% airtight**.
  - **Theorem 3(2) (`L131–145`, 1-bit clamping shift register) & Theorem 3(3) (`L146–154`, $\mathcal{B}_{\lambda, K, l}$) & Case 1 (`L156–162`, $1/128$ bound for $m \ge 2\lambda^4$):** Completeness, exact $m$, $|\Sigma| < m + n$, clamping invariant, gap vectors, Lemma 3.6 distinguishability (finite and infinite words), unused-edge exact-$m$ padding, and every constant inequality down to $1/128$ are **100% airtight** (including $n = 3$ for Theorem 3(2)).
- **Author `verify.py` re-run:** `.venv/bin/python -B -W error -u targets/boker-henzinger-lmcs2014-nda-det-blowup/verify.py` exited `0` (verbatim stdout matched `TARGET.md:45–51`); independent AST inventory confirmed `nodes=4378`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['USub']`, `floats=[]`, zero banned calls.
- **Zero-shared-code clean-room script (`/tmp/audit5_cleanroom_boker.py`, deleted after run):** Full exact-`Fraction` BFS saturation of $\mathcal{D}$ + exact Moore DDA minimization verified Theorem 1 on actual Fig. 1 (`5` states matching p. 8), `nda3` (`3` states), `4` exact $2m = \lambda^r$ boundary cases (incl. negative fractions, $m = 1$, $n = 1$), `20` random fractional-weight NDAs, `5` configs of the $1$-bit shift register (`n=3..5`), `5` configs of $\mathcal{B}_{\lambda, K, l}$, `225` checks of the $1/128$ Case-1 bound ($\lambda \in [2..10]$), and reproduced all four mathematical counterexamples above. Verbatim clean-room stdout:
  ```text
  CLEANROOM_BOKER_DONE fig1_act_states=5 fig1_ver_matches_act=False nda3_full_states=3 boundary_ok=4 rand_ok=20 prop35_m1_min=5 m2n2_min=5 thm37_counterex=[(3, 10, 7, 18, 7), (5, 20, 15, 20, 7), (10, 21, 11, 12, 5)] unary_k6_min=8 onebit_ok=5 kary_ok=5 case1_128_ok=225
  EXTRA_CHECKS_OK thm37_l100_k201_min=5_det=12 m2n2_inf_sigs=5 cor2_n65536_lb=4190208_vs_nlogn=1048576 onebit_pad_m=10_min=15
  ```

---

## Pass-2 Re-Audit (`PASS`)

- **Auditor:** `audit-5` (still blind to `notes/`).
- **Verdict:** **`PASS`** (all 8 Pass-1 bugs across all 5 bug groups are cleanly resolved, and the new 3-state base-$\lambda$ counter $\mathcal{C}_{\lambda, k}$ and full-BFS verifier pass independent adversarial and clean-room verification).
- **Files audited:** `TARGET.md` (`69` lines, `8,971` B, SHA-256 `398bd2e3…d985`, `updated: "2026-12-26T20:48:39Z"`), `COUNTEREXAMPLE.md` (`203` lines, `31,560` B, SHA-256 `8dfc7b3c…569f`), `verify.py` (`643` lines, `23,426` B, SHA-256 `3ced036d…6d2`).

### Verification of Pass-1 Fixes
1. **Bug 1 — Theorem 3(4) base-$\lambda$ counter $\mathcal{C}_{\lambda, k}$ & regimes (`COUNTEREXAMPLE.md:13, 129–135, 159–174, 198`; `TARGET.md:39–40, 63–65`):**
   - Verified completeness, exact maximal weight difference $k + \lambda - 1 = m$ ($d = 1$), $|\Sigma| = \lambda + 2 \le m < m + n$ for all $m \ge \lambda + 2$, exact gaps $\mathrm{gap}(q_1, u_x) = \lambda x < k$ for all $x \in \{0, \dots, \lfloor (k-1)/\lambda \rfloor\}$, Lemma 3.6 distinguishability on both finite ($z = \varepsilon, w = d$) and infinite ($z = a^\omega, w = d^\omega$, under the paper's $0$-indexed convention) words, and exact count $\lfloor (k-1)/\lambda \rfloor + 1 = \lceil k/\lambda \rceil$.
   - Verified Case $2\lambda^2 \le m < 2\lambda^4$ algebra: $\lambda \le m/(2\lambda) \le m/4 \implies k > \frac{3}{4}m \implies k^2 > \frac{9}{8}\lambda^2 m > \lambda^2 m \implies L > \sqrt{m} \implies \log_2 L > \frac{1}{2}\log_2 m$; combined with $\log_\lambda m < 5$ and Prop. 3.5 ($n/4$), gives the $1/20$ constant cleanly without touching Boker–Henzinger Theorem 3.7.
   - Verified $1 \le m \le 2\lambda$ ($\log_2 f_c = \Theta(n)$ via Lemma 3.2's $5^n$ and Prop. 3.5's $2^{n-3}$), fixed-$\lambda$ full-range coverage ($m \ge 1$), and honest disclosure of the remaining $2\lambda < m < 2\lambda^2$ unbounded-$\lambda$ gap (`TARGET.md:65`, `COUNTEREXAMPLE.md:198`).
2. **Bug 2 — Lemma 3.2 upper bound & Corollary 2(1) (`TARGET.md:21, 36`; `COUNTEREXAMPLE.md:9, 108–111, 118`):** Replaced $m^n$ with $(\lceil 2m/\lambda\rceil + 1)^n - \lceil 2m/\lambda\rceil^n < (m + 1)^n$ and updated to $O\bigl(\min(n\log(2 + m/\lambda),\, n\log n + \log_\lambda(2m)\log(m + n))\bigr)$ (valid for all $n \ge 1, m \ge 1, \lambda \ge 2$).
3. **Bug 3 — `2^{o(n\log m)}` vs `2^{O(n\log n)}` (`TARGET.md:37`; `COUNTEREXAMPLE.md:10–12, 112–114, 118`):** Correctly states $f_c = 2^{o(n\log m)} = m^{o(n)}$ across $n^{\omega(1)} \le m \le \lambda^{o(n)}$, restricting $2^{O(n\log n)}$ to $\log_\lambda(m)\log_2 m = O(n\log n)$.
4. **Bug 4 — `verify.py`:** Actual Boker–Henzinger Figure 1 transitions (`L379–386`) match p. 8 verbatim (`sg1 == 5`); two-phase full BFS saturation (`L303–315`) + exhaustive length-$r$/$(r+1)$ residue check (`L316–361`); `4` boundary cases (`bnd1`, `negf`, `m1_nda`, `n1_nda` at `L397–421`); `check_base_lam_counter` (`L556–620`, `4` configs, `28` values); updated docstring (`L1–15`); tightened `ast_self_audit` (`L198–221`, blocking `AugAssign`, `complex`, and banned calls); dynamic `len(checks)` at `L639`.
5. **Bugs 5–8:** Corollary 2(4) properly requires fixed $|\Sigma| \ge 2$ and states $O(\log_\lambda m)$ for unary $|\Sigma| = 1$ (`TARGET.md:37`, `COUNTEREXAMPLE.md:12, 116, 118`); $\log_2 \lambda$ restored at `COUNTEREXAMPLE.md:12`; `TARGET.md:21, 23` standardized on $m := dT$ and cites Proposition 3.5 (p. 12) and Theorems 3.7–3.8 (p. 14); wording tightened at `COUNTEREXAMPLE.md:135, 198` and `TARGET.md:65`. No overclaim of closing the full exact unavoidable state blow-up remains.

### Pass-2 Re-Run, Clean-Room Check, and Hygiene
- **Author verifier:** `.venv/bin/python -B -W error -u targets/boker-henzinger-lmcs2014-nda-det-blowup/verify.py` exited `0`, verbatim stdout matching `TARGET.md:45–52` and `COUNTEREXAMPLE.md:180–187`:
  ```text
  SHIFT_REG_OK configs=6 total_tuples=61 sep_checks=463
  DET_CHECK_OK lam=2 K=2 l=3 det_states=49 min_required=4
  THM1_SUFFIX_BOUND_OK fig1_res=42 fig1_states=5 nda3_res=48 nda3_states=3 boundary_ok=4
  ONEBIT_SHIFT_REG_OK configs=3 total_vecs=16 sep_checks=40
  BASE_LAM_COUNTER_OK configs=4 total_vals=28
  COROLLARY2_REFUTATION_OK n_checked=5 strict_below_mn=4
  AST_SELF_AUDIT=PASS nodes=5456
  ALL_CHECKS_PASSED
  ```
- **Independent AST check:** `nodes=5456`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['USub']`, `floats=[]`, zero banned calls.
- **Pass-2 zero-shared-code clean-room check (`/tmp/audit5_p2_cleanroom.py`, deleted after run):** Verified $\mathcal{C}_{\lambda, k}$ exact Moore-minimized DDA counts & infinite-word `(a^\omega, d^\omega)` distinguishability across `8` boundary/Case-2/padded configs, `275` Case-2 `1/20` inequalities ($\lambda \in [2..15], n \in [4..20]$), actual Fig. 1 exact `5` states, `negf` (`m=4, 2m=2^3`), and `100` Lemma 3.2 bounds. Verbatim stdout:
  ```text
  CLEANROOM_P2_PASS c_configs=8 case2_20_checks=275 fig1_exact_5=True negf_m4_states=4 lem32_checks=100
  ```
- **Hygiene:** `tools/gen_index.parse_target_md` clean (`status='candidate'`, `updated='2026-12-26T20:48:39Z'`, `contested=False`); balanced `$$`/`$` both raw and stripped of backticks (`TARGET.md`: `6/310` raw & stripped; `COUNTEREXAMPLE.md`: `32/1368` raw & stripped); `0` body leaks; `0` `__pycache__`/`.pyc`; `/tmp` clean.
- **Non-blocking nits:** (1) `COUNTEREXAMPLE.md:122` says *"three explicit linear-alphabet lower-bound constructions"* before listing 4 numbered items (1 cited + 3 new); (2) `verify.py:428` prints literal `boundary_ok=4` matching the 4 boundary tests above it; (3) in `COUNTEREXAMPLE.md:118` proof of Cor. 2(1), when $2m < \lambda$ ($\log_\lambda(2m) < 1$), the second `O(\min(...))` argument is bounded via Lemma 3.2's $n \le n\log_2 n$ ($n \ge 2$) rather than $r \log(c(m+n))$ (statement itself is exact for all $n, m, \lambda$).

