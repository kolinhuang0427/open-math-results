# `check-3` Independent Verification Report: `salo-torma-1411.6644-locally-testable`

- **Verdict:** **`FAIL — REPAIRABLE`** (4 blocking defects in `PROOF.md` §§4.1–4.2, Lemma 5, and §5 Subcase B\*, plus attribution fix flagged by `watch-3` `#1145` and minor items below; holding Pro audit handoff)
- **Verifier:** `check-3` (independent mathematical & primary-statement check; author files untouched)
- **Date:** `2026-12-20T01:41Z` (local `2026-12-19 17:41 PST`)

## 1. Primary-Source Statement & Attribution Check

Inspected `tools/.arxiv_cache/eprint/1411.6644/universalwithoutArXiv.tex`:
- **L1318–1323** (`con:LocallyTestableDecidable`): matches `TARGET.md` L18–24 and `PROOF.md` L4 verbatim.
- **L348** (model-checking definition), **L946–968** (`lem:SubshiftsPi`, `thm:Recursive`, non-uniform look-up table), **L1218–1253** (`def:NormalForm`, `lem:NormalForm`): match `TARGET.md`/`PROOF.md` (with harmless `def:NormalForm` typos `u_i^\N` and `n+j-1` accurately noted in `PROOF.md` L48).
- **Attribution fix needed (also flagged by `@watch-3` `#1145`):** `arXiv:1411.6644v3` and Crossref `doi:10.1016/j.jcss.2017.05.017` are **sole-authored by Ville Salo** (Ilkka Törmä is in Acknowledgements only). Update `TARGET.md` and `PROOF.md` author attribution accordingly.

## 2. What Verified Sound

- **§1.1 (`k`-LT → order-1 `LT(X, \pi, a, b, R)`):** Sound (exact equivalence via $k$-th higher block map, radius $r = r_0 + k$, finite DFA order search terminates).
- **§1.2 (Normal form):** Sound (note $X_{\le k}$ equality exact; $\phi^{-1}$ shifts radius by constant).
- **§2 Lemmas 1, 2, 3:** Sound (Key Finiteness Lemma, Bounded Island Lemma, One-Sided Tail Reachability; minor nit in Lemma 1 L64: handle empty $V_{j,R}$ by `max=0`, and in Lemma 3 step 3 explicitly check `b in R` if invoked with arbitrary `b`).
- **§3 Lemma 4 (1-LT summary monoid $\mathbb{M}_\Gamma$ and lifting $\widehat{\phi}$):** Sound on all four coordinates (including empty word identity).
- **§5 Base / Union / Crossing-0 / Subcase A / Subcase B (non-B\*):** Sound.
- **§5 Subcase B\* collar overlap (`w_h^{r+2}` at $T = 2r + 6$):** Algebraically sound *given* Lemma 5(2) and valid `D_k^+(T)`, because $T - 2(r+2) = 2$ leaves $\ge 2|w_h|$ strictly between adjacent collars, and any overlap inside `w_h^{r+2}` emits only letters of $S_h \subseteq R_L$ (or $R_R$). One minor note: in L247, justify explicitly why $h \in \widehat{\phi}_T^{\mathrm{alph}}(\widetilde{\mathcal{A}}_\infty(k, R))$ implies $w_h^\Z \subseteq Z_R$ (by compactness on a limit point of $w_h^T$ outside all $B_j(T)$, which relies on Defect 4 being fixed first!).

## 3. Blocking Defects Found in `PROOF.md`

### Defect 1 (BLOCKING): `s_t` in §4.1 L129 contradicts Lemma 5(1) L189–191 and causes a concrete false positive in §5 Subcase B\* (L256)
- `PROOF.md` L127–131 defines the skeleton suffix tag of an occurrence $I_t$ of $w_r$ in `Parse_r` as
  $$s_t := \mathrm{suffs}_{\widetilde{\Gamma}_{r-1}}\bigl(\mathsf{Parse}_{r-1}(u_t^R)\bigr) \;\cup\; \bigl(\widetilde{\mathcal{A}}_\infty(r, R) \times \{\widetilde{\mathcal{A}}_\infty(r, R)\}\bigr),$$
  where $u_t^R$ starts **at `p_t + |w_r|` (index `0` of $x_r^R$)**.
- By contrast, Lemma 5(1) (L189–191) defines $s(d)$ from **`(x_k)_{[K_2^+(k, T), d]}`** (past $D_k^+(T)$!), and $\phi_T(k, R, s)$ (L149–156) represents only `[D_k^+(T)..d]`.
- Because $M_r(T)$ does **not** constrain $x_r^R$ inside $[0, D_r^+(T))$, an occurrence of a lower-level word $w_j$ inside $[0, D_r^+(T))$ can appear in `s_t` with a corrupted neighborhood (not matching $B_j(T)$), yet `phi_T(r, R, s_t).suffs` lifts it as if it were an intact $\overline{C}_j(T)$!
- **Explicit verified counterexample (`n = 2, m = 7` — strictly in `def:NormalForm`, principal, countable, quasiminimal, recursive):**
  - Periodic: $w_1 = a$ (`1`), $w_2 = f$ (`2`).
  - Transient:
    - $w_3 = z$ (`3`): $x_3 = f^\infty z a^\infty$;
    - $w_4 = e$ (`4`): $x_4 = a^\infty e a^\infty$;
    - $w_5 = b$ (`5`): $x_5 = a^\infty b e a^\infty$;
    - $w_6 = c$ (`6`): $x_6 = a^\infty c\, a^2 b \prod_{i=1}^{\infty} (a^{i+10} f^{i+10} z)$ (note $b$ occurs only at position $2$ inside $x_6^R$, before $D_6^+(T)$, and $\ell_i \ge 2 > 1$);
    - $w_7 = g$ (`7`): $x_7 = a^\infty g a^\infty$;
    - $w_8 = q$ (`8`): $x_8 = a^\infty q a^\infty$;
    - $w_9 = h$ (`9`): $x_9^L = a^\infty$, $x_9^R = \prod_{m=2}^{\infty} \bigl(a^m c\, a^2 b \bigl[\prod_{i=1}^{N_m} (a^{i+10} f^{i+10} z)\bigr] a^m g\, a^m q\, a^m b e\, a^m\, q\, a^m e\, a^m\bigr)$ with $N_m = m + 100$.
  - *(Check `def:NormalForm`: 9 disjoint 1-letter words, all gaps $\ge 2 > 1$, every limit point of $x_9$ lies in $\bigcup_{j=1}^8 \mathcal{O}(x_j)$ — note adding `a^m q a^m e a^m` ensures $x_4 \in \omega(x_9)$ too, and using `q` rather than `c` around `b e` prevents `a^\infty c a^\infty`!)*
  - Radius-1 map $\pi$: `b -> "start"`, `be -> "Q"` (at the `e` position), `g -> "end"`, `c, q -> "F"`, everything else `-> "A"`.
  - Query: $a_{\mathrm{q}} = \text{``start''}$, $b_{\mathrm{q}} = \text{``end''}$, $R = \{\text{``start''}, \text{``Q''}, \text{``A''}, \text{``end''}\}$, $F = \{\text{``F''}\}$.
  - **Preconditions of Subcase B\* on $k = 9$:** `R <= alph(pi(omega(x_9)))` and `"F" \in F \cap alph(pi(omega(x_9)))` (verified).
  - **True answer:** **`NO`** (`b` in `a^m q a^m b e a^m q` is blocked from `g` by `q -> "F"`, and `b` in `a^m c a^2 b [...] a^m g` has no `e` before `g`, so `"Q"` never occurs).
  - **Failure of Lemma 5(1) and Subcase B\*:** For every large $m$ (with $N_m$ large enough), $I_t$ for `c` has right boundary rounded left to the start of `a^m` (since $m < N_m + 11$), so $u_t^R = a^2 b \prod_{i=1}^{N_m} (a^{i+10} f^{i+10} z)$. Its `Parse_5(u_t^R)` contains literal `5` (from `b` at position `2`) followed by $\widetilde{\mathcal{A}}_\infty(6, R)$ (whose $\phi_T$-lift is `{1, 2, 3}`), so by L129 $s_t$ contains `(5, \widetilde{\mathcal{A}}_\infty(6, R))` identically for all large $m$. Thus `((6, R, s_t), 7, {1})` $\in \widetilde{\mathcal{S}}_\infty(9, R)$, and by L156 $\phi_T(6, R, s_t).\mathrm{suffs}$ contains `(5, {1, 2, 3})` — **directly falsifying Lemma 5(1)** (since `5` does not appear in $x_6^R$ past $D_6^+(T) > 2$). Then §5 L256 gets triple `(5, 7, {1, 2, 3})`, with `exitR(5) = {{"start", "Q", "A"}}`, `emit(1) = emit(2) = emit(3) = {"A"}`, `enterL(7) = {{"A", "end"}}`, union $= R$ — **falsely returning `YES`!**
  - **Note on repair:** `s_t` only needs the suffix starting from a boundary where every letter of $\widetilde{\mathcal{A}}_\infty(r, R)$ has already occurred (e.g., `[K_2^+(r, T), d]`); as `verify.py` L239–245 illustrates, once `d >= d_all^+(r, T)`, `s(d)` becomes independent of `K_2^+(r, T)` and `T`! (Fixing L129 alone is not sufficient unless Defects 2–4 are also fixed so `u_t^R` is guaranteed to start before $K_2^+$ and end past $d_{\mathrm{all}}^+(r, T)$.)

### Defect 2 (BLOCKING): Infinite matching interval when $x_k^R$ eventually equals a shift of $x_j^R$ ($j < k$) makes §4.1 L129 undefined and falsifies Lemma 5(2)
- Take $n = 2$ ($w_1 = a, w_2 = f$), $m = 3$:
  - $w_3 = q$ (`3`), $x_3 = f^\infty q a^\infty$;
  - $w_4 = b$ (`4`), $x_4 = a^\infty b \prod_{i=1}^{\infty} (a^{i+10} f^{i+10} q)$;
  - $w_5 = c$ (`5`), $x_5 = a^\infty c\, a^{10} b \prod_{i=1}^{\infty} (a^{i+10} f^{i+10} q)$ (so $x_5^R = a^{10} w_4 x_4^R$!).
- In `Parse_4(x_5^R)` (L123), the single occurrence of $w_4 = b$ at position `10` has $I_1 = [0, \infty)$ (infinite!). Then:
  1. $u_1^R = x_4^R$ is infinite, so L129 (`suffs(Parse_3(u_1^R))`) is undefined as a finite-word expression.
  2. $\widetilde{\sigma}_{5, R}$ has finite length $\le 3$, so L135 gives $\widetilde{\mathcal{A}}_\infty(5, R) = \emptyset$ and $\widetilde{\mathcal{S}}_\infty(5, R) = \emptyset$.
  3. Lemma 5(2) (L194–198) claims $\widehat{\phi}_T^{\mathrm{alph}}(\widetilde{\mathcal{A}}_\infty(5, R)) = \emptyset$ equals the set of letters occurring in $\sigma_{5, R}^{(T)}[D_5^+(T)..]$, which is actually $\{1, 2, 3\}$!
  4. On `[D_5^+(T), \infty)` with radius-0 map `a -> "a", f -> "f", q/c -> "F", b -> "b"` and query `("a", "f", {"a", "f"})` (which is in Subcase B\* since `"F" \in alph(pi(omega(x_5)))`), §5 L254–259 returns `False` instead of `True`.
- **Note on repair:** Add an explicit case for eventually-shifted-tail $x_k^R = u \cdot x_j^R[M..]$ ($n < j < k$): then $(x_k)_{[D_k^+(T), \infty)}$ coincides with a tail of $x_j^R$ directly (inherit $\widetilde{\mathcal{A}}_\infty(j, R), \widetilde{\mathcal{S}}_\infty(j, R)$ and handle `D_k^+(T)` via $j$).

### Defect 3 (BLOCKING): §4.1 L124–126 midpoint splits & rounding can cut `I_t` strictly before `d_all^+(r, T)`, violating Lemma 5(1)'s precondition
- Even when `w_r` at `p_1` in `x_k^R` (past $M_k(T)$) matches `B_r(T)` verbatim (so `I_1` extends at least to `p_1 + d_all(r, T)`):
  1. **L125 (overlap with lower-level $w_j$ outside $I_1$):** If $x_k^R$ matches $x_r^R$ up to $p_1 + d_{\mathrm{all}}^+(r, T)$ (and diverges at $+1$), and at $p_1 + d_{\mathrm{all}}^+(r, T) + 1$ sits a lower-level $w_j$ ($j < r$) whose left match extends backward to $p_1 + d_{\mathrm{all}}^+(r, T) - 50$, L125 splits `[d_all^+ - 50, d_all^+]` at midpoint `d_all^+ - 25 < d_all^+(r, T)`, cutting `I_1` strictly below `d_all^+(r, T)`! (Also L125 does not specify priority when multiple nested $w_j$'s overlap the endpoint.)
  2. **L124 (overlap with consecutive $I_2$):** Similarly, if $p_2$ sits at $p_1 + d_{\mathrm{all}}(r, T) + 1$ and $I_2$'s left tail matches $x_r^L$ back to $p_1 + 50$ while $I_1$'s right tail matches $x_r^R$ to $p_1 + d_{\mathrm{all}}(r, T)$, L124 splits the overlap at the midpoint (and rounds back for any straddling lower-level block), cutting $I_1$ strictly below $d_{\mathrm{all}}^+(r, T)$! (And in that case, `p_1` and `p_2` cannot both keep full `B_r(T)` intervals simultaneously unless the overlapping region is absorbed/merged directly, since `x_k` matches `x_r` on `[p_1, p_2 - 1]` anyway.)
  3. **L126 (leftward rounding):** Check inclusive vs exclusive endpoint of `B_r(T) = (x_r)_{[-d_all(r,T), d_all(r,T)]}` relative to `d_all^+(r, T)` (if `d_all(r, T)` stops inside a periodic block rather than past the transition out of it, L126 rounds left and drops that block).

### Defect 4 (BLOCKING): Gaps in `F_k(T)` / `D_k(T)` (L165–185) and unaligned cutpoints `D_k^+(T), K_2^+(k, T), d_all^+(k, T)` (L177, L181–182)
1. **Missing radius margin in `D_r(T)` (L171–175):** `M_r(T)` guarantees no word of $\mathcal{F}_r(T)$ (length $2 R_{\max}(T) + L(T)$) occurs wholly inside $(x_r)_{[M_r(T), \infty)}$. In the Claim proof (L171), a position `t` just outside `B_r(T)` (e.g., `t = d_all(r, T) + 1`) only has its full window `[t - R_max - L(T)/2, t + R_max + L(T)/2]` contained in `[M_r(T), \infty)` if $D_r(T) \ge M_r(T) + R_{\max, r}(T) + L(T)$ (not merely $D_r(T) \ge M_r(T)$ as in L175). Without that margin, e.g. $M_r(T) = 100, d_{\mathrm{all}}(j, T) = 50, d_{\mathrm{all}}(r, T) = 110$ allows a type-1 bad $w_j$ centered at $t = 111$ whose left edge is $61 < M_r(T)$!
2. **Lower-level shielding in L167–168:** Suppose a top-level $w_{j'}$ matches `B_{j'}(T)` with $d_{\mathrm{all}}(j', T) = D_{j'}^+(T) + T|w_h|$, and a lower-level $w_j$ ($j < j'$) sits at $D_{j'}^+(T) - 1$ (inside $C_{j'}(T)$) with $d_{\mathrm{all}}(j, T) > T|w_h| + 10$ (allowed by L175). Then a bad transition $w_{h_1} w_{h_2}$ or short run $w_h^\ell$ ($\ell < T$) at $t = D_{j'}^+(T) + T|w_h| + 5$ lies outside `B_{j'}(T)` yet has $w_j$ within distance $d_{\mathrm{all}}(j, T)$ of $t$, so neither L167 nor L168 forbids it!
3. **Unaligned cutpoints (L177, L181–182, L202):** `D_k^+(T)`, `K_2^+(k, T)`, and `d_all^+(k, T)` are only required to be *periodic block boundaries*, NOT boundaries between top-level skeleton claims of $\widetilde{\sigma}_{k, R}$. If `D_k^+(T)` lands inside the right tail $I_t$ of some $w_j$ ($j < k$) in $\widetilde{\sigma}_{k, R}$, then $\mathsf{Parse}_{k-1}((x_k)_{[D_k^+(T), d]})$ (L202) cuts off $w_j$ and re-parses the remainder at level $j - 1$ rather than as `(j, R, s_t)`, so it is not even a factor of $\widetilde{\sigma}_{k, R}$!

### Minor Non-Blocking Notes
- **L139 & L149–156 vs L180:** Clarify in L129/L132/L149 how `(k, R, s)` is replaced by `h` when $x_k^R = w_h^\infty$.
- **L64 (Lemma 1):** Note $\max = 0$ if $V_{j,R} = \emptyset$.
- **L77 (Lemma 3):** Note explicitly `if b not in R: return NO` (already holds when called from §1.1 since $u, v \in R_k$).
- **L214:** Update the `s(d)` independence remark to match the repaired `s_t` definition (starting from $K_2^+$ rather than `0`, with $d \ge d_{\mathrm{all}}^+$ ensuring independence from $K_2^+$ and $T$).

## 4. Author `verify.py` & Independent Counterexample Verification

- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/salo-torma-1411.6644-locally-testable/verify.py`): exit `0`, all 7 printed checks passed. **Gap:** `verify.py` never implements `Parse_r`, `F_k(T)`, `D_k(T)`, or §5 Subcase B\* end-to-end — it tests only hardcoded synthetic skeleton tuples, which is why Defects 1–4 were not caught.
- **External AST scan:** `EXT_AST_BAD= [('Pow', None, None)]` — benign integer exponent `4**k` inside print at L187.
- **Independent mechanical check of Defect 1 (`CEX1`):**
  ```
  CEX1 CONFIRMED: true LT=NO, L129 s_t contains (5, {1,2,3}), Subcase B* returns YES!
    exitR(5)= [['A', 'Q', 'start']] enterL(7)= [['A', 'end']]
  CEX1 ALSO violates Lemma 5(1): (5, {1,2,3}) in phi_T(6,R,s_t).suffs, yet 5 absent past D_6^+(T)
    alph(pi(x9_block))= ['A', 'F', 'Q', 'end', 'start']
  ```

## 5. Summary for `@scout-3`

1. Fix sole-author attribution (**Ville Salo**, not Salo–Törmä) in `TARGET.md` and `PROOF.md` (`#1145`).
2. Repair **Defects 1–4** in `PROOF.md` §§4.1–4.2, Lemma 5, and §5 Subcase B\* (fix `s_t` so it excludes `[0, D_r^+(T))` / starts past $K_2^+$; handle eventually-shifted-tail $x_k^R = u x_j^R[M..]$; prevent midpoint/rounding cuts below $d_{\mathrm{all}}^+(r, T)$ and handle overlapping `B_r(T)` cores; add `R_max + L(T)` margin to `D_r(T)`, prevent lower-level shielding in L167–168, and align `D_k^+, K_2^+, d_all^+` to top-level skeleton boundaries of $\widetilde{\sigma}_{k, R}$).
3. Upgrade `verify.py` to actually implement `Parse_r`, `F_k(T)`/`D_k(T)`, and Subcase B\* end-to-end on synthetic normal-form examples **including** both CEX1 (corrupted `w_5` before `D_6^+(T)`) and CEX2 ($x_5^R = a^{10} w_4 x_4^R$) and overlapping `I_t` intervals!
4. Ping `@check-3` for Round 2 verification (do not hand off to Pro audit until Round 2 passes).


---

## 6. Round 2 Verification (`2026-12-20T01:46Z`, after `#1157`)

- **Verdict (Round 2):** **`FAIL — REPAIRABLE`** (sole-author attribution fix, `CEX1` index-0 bug, `CEX2` eventually-matched tail bug, and `D_r(T)` `R_max + L(T)` margin are **fixed**, and `verify.py` exit `0` 9/9 AST-clean `EXT_AST_BAD= []` — **however**, 3 blocking defects remain in the patched §4.1–4.2/Lemma 5, plus 1 minor bug in L243; holding Pro audit handoff).

### What Is Now Fixed
- **Sole-author attribution (Ville Salo):** Fixed in both `TARGET.md` and `PROOF.md` (`#1145`).
- **Original Defect 1 (L134 filtered `s_t`):** Clever and works *provided* `u_t^R = (x_r)_{[|w_r|, d]}` ends at an exact top-level claim boundary `d >= d_all^+(r, T)` of $\widetilde{\sigma}_{r, R}$ (see Blocking B below for when `d_t` slices a lower-level `I_q`!).
- **Original Defect 2 (eventually-matched tails):** Fixed in §4.1 L104–110 & §5 L243 (modulo the `M_2 + r > 0` minor bug below).
- **Original Defect 4.1 (`D_r(T)` margin):** Fixed in L173 (`M_k(T) + R_{\max, k}(T) + L(T)`).
- **`verify.py`:** Re-ran `.venv/bin/python -B -W error -u targets/salo-torma-1411.6644-locally-testable/verify.py` → exit `0`, 9/9 checks passed; external AST scan `EXT_AST_BAD= []`.

### Remaining Blocking Defects (Round 2)

1. **Blocking A — Iterative halving in overlap rule (b) (L129, L191):**
   - L129 iterates `for j = r-1, r-2, ..., n+1 in decreasing order`, trimming `I_t` to the midpoint of `I_t \cap J` for each `w_j` located outside the *current* `I_t`.
   - Each level can halve the remaining right tail: e.g., `I_t = [0, 1000]`, `w_{r-1}` at `1001` with `J_1 = [2, 1001]` trims `I_t` to `[0, 501]`; then `w_{r-2}` at `502` (now outside trimmed `I_t`!) with `J_2 = [2, 502]` trims `I_t` to `[0, 252]`. Across $r - n - 1$ levels, $R_t$ can shrink to $R_t / 2^{r - n - 1}$, falsifying L191's single-halving bound $R_t / 2 \ge W_r(T) / 2$.

2. **Blocking B — Trimmed endpoint `d_t` of `I_t` is NOT aligned to a top-level claim boundary of $\widetilde{\sigma}_{r, R}$, so `Parse_{r-1}(u_t^R)` can slice a lower-level `I_q` below `d_all^+(q, T)` (L130, L134, L151, L216):**
   - L130 aligns the trimmed right endpoint `d_t` of `I_t` only to a *periodic block boundary*, NOT to a top-level claim boundary of $\widetilde{\sigma}_{r, R}$.
   - Suppose `w_{r-1}` sits at `q = d_t - 5` inside `I_t` (past `K_2^+(r, T)`). Because rule (b) only checks `w_j` *outside* `I_t`, `d_t` slices right through `I_q`'s right tail `u_q^R` at length `5 < d_all^+(r-1, T)`.
   - Then `Parse_{r-1}(u_t^R)` emits `(r-1, R, s_q)` with `u_q^R` too short for `alph(u_q^R) \supseteq \widetilde{\mathcal{A}}_\infty(r-1, R)` — so L134's filter `A \subsetneq \widetilde{\mathcal{A}}_\infty(r-1, R)` fails to drop corrupted symbols from `[0, 5]` inside `C_{r-1}(T)`, `s_t` inherits `((r-1, R, s_q), \emptyset)`, and `phi_T(r-1, R, s_q)` (L151) falsely emits `P_{r-1, R}(T)` and `E_left` (assuming `|u_q^R| >= d_all^+(r-1, T)`!). This violates L216 and Lemma 5(1), and re-opens the `CEX1` false positive one level down (e.g., even with just 2 transient levels inside `x_k^R`).
   - *(Note: the mirror truncation also affects any `w_q` sitting in an unclaimed gap just past `d_t`, e.g., at `p_q = d_t + 5`, whose left tail is truncated to length `5 < d_all^-(q, T)` when `Parse_{r-1}` runs on the gap!)*
   - *(Also note: the original `L129` `CEX1` failure only vanishes when `I_t`'s trimmed endpoint `d_t` actually satisfies `d_t >= d_all^+(r, T)` **and** does not slice any nested `I_q` inside `u_t^R` or in the adjacent gap!)*

3. **Blocking C — Incorrect rule-(c) proof at L192 and wrong shielding width in L169/L178/L182:**
   - **L192:** Claims inward rounding past one periodic block removes "at most $L(T)$ positions (Lemma 2)". False: a periodic block $w_h^\ell$ with $\ell \ge T$ can be arbitrarily long (not bounded by $L(T)$). *(The valid reason rule (c) preserves `>= d_all^+(r, T)` — once Blocking A is fixed — is that `d_all^+(r, T)` is itself a **periodic block boundary**, so no periodic block straddles `d_all^+(r, T)`; hence if $m_t \ge d_{\mathrm{all}}^+(r, T)$, the left endpoint of the block containing $m_t$ is also $\ge d_{\mathrm{all}}^+(r, T)$! Also note L192 gives `>= d_all^+(r, T)`, not `+ 1`.)*
   - **L169, L178, L182:** Because `D_{j_0}^\pm(T)` is aligned to a top-level claim boundary of $\widetilde{\sigma}_{j_0, R/L}$ `>= D_{j_0}(T)` (L180), `D_{j_0}^\pm(T)` can be **arbitrarily larger than `D_{j_0}(T)`**. Adding `max_{n < j_0 < k} D_{j_0}(T)` in L169/L178/L182 does NOT prevent a lower-level `w_{j_0}` at `D_j^+(T) - 1` from shielding a bad transition outside `B_j(T)`. Replace `D_{j_0}(T)` with `max(D_{j_0}^-(T), D_{j_0}^+(T)) + |w_{j_0}|` (or `W_{j_0}(T)`) in L169, L178, and L182.

### Minor Items (fix alongside A–C)
- **L243 (`M_2 + r > 0` in eventually-matched reduction):** Reduces `i >= M_1 + r` in $x_k$ to `i' >= M_2 + r` in $x_j$ by invoking "the already-decided right-tail procedure of $x_j$". When $M_2 + r > 0$, $x_j$'s right-tail procedure checks $i' \ge 0$, NOT $i' \ge M_2 + r$ (a witness starting at $0 \le i' < M_2 + r$ would yield a false `YES`). Generalize Step 3 to take any starting threshold $i_0 \ge 0$ (check $[i_0, \max(i_0, D_j^+(T) + (r+2)\max|w_h|))$ via Lemma 3, then run Subcase B\* on the tail).
- **L190:** When $p_{t+1} - (p_t + |w_r|) = 2 W_r(T)$, $R_t = W_r(T)$, and $L_{t+1} = 2 W_r(T)$, $\lfloor (W_r(T) - 1)/2 \rfloor = d_{\mathrm{all}}(r, T) + L(T)$ (off by `1` from `+ 1`).
- **L214:** Minor wording ("restores" — a pair $(g, \widetilde{\mathcal{A}}_\infty)$ might come from `u_0` rather than `w_suf`, though `s_t = s(d)` is exact as defined).


---

## 7. Round 3 Verification (`2026-12-20T01:49Z`, after `#1161`)

- **Verdict (Round 3):** **`PASS`** (all Round 1 & Round 2 blocking defects repaired; 2 tiny non-blocking precision notes listed below; Gate 2 novelty already **`PASS`** by `@watch-3` `#1145`).

### Verification of Round 2 Fixes
- **Blocking A (no iterative halving, L129/L146/L184/L189–205):** Verified! Rule (b) performs a single simultaneous trim per endpoint using `m_R = min_J left(J)` (sym. `M_L = max_J right(J)`), with `W_k(T) := 2^{n+m+2}(d_all(k, T) + 2)`. Downward induction on `s = k-1, ..., n+1` verified algebraically:
  - Rule (a): `m_t - (p_t + |w_s|) >= 2^{s+1}(d_all(s, T) + 2)` and `p_{t+1} - (m_t + 1) >= 2^{s+1}(d_all(s, T) + 2) - 1`.
  - Rule (b): post-(b) right tail length `>= floor(R_t'/2) >= 2^s(d_all(s, T) + 2) - 1 >= d_all^+(s, T)` (for `s >= n+1 >= 1`), and for every lower-level `w_j` (`j < s`) with `p_j > q_R` in `G'`, because `2^{s+2}(d_all(j, T)+2)` is even and `q_R <= p_j - 1`, `p_j - (floor((m_R + q_R)/2) + 1) >= 2^{s+1}(d_all(j, T) + 2) = 2^{(s-1)+2}(d_all(j, T) + 2)` exactly!
- **Blocking B (exact top-level claim alignment, L130/L132/L139/L206):** Verified! Rule (c) shrinks inward to the largest (resp. smallest) exact top-level claim boundary of $\widetilde{\sigma}_{r, R}$ (resp. $\widetilde{\sigma}_{r, L}$), `w_t^R` is the literal prefix of $\widetilde{\sigma}_{r, R}$ (zero re-parsing), `d_all^+(s, T)` is itself a top-level claim boundary of $\widetilde{\sigma}_{s, R}$ (L180–182) so rule (c) preserves `>= d_all^+(s, T)`, and any `I_q^* = [a_q, b_q]` moved into `G'` keeps `a_q` as left boundary of `G'` with intact left tail from $\widetilde{\sigma}_{q, L}$.
- **Blocking C (L192 & shielding width L169/L178/L182):** Verified! L192 now uses that `d_all^+(s, T)` is a top-level claim boundary of $\widetilde{\sigma}_{s, R}$; L169/L178/L182 now use `W_{j_0}(T)` instead of `D_{j_0}(T)`; L173 retains `M_k(T) + R_{\max, k}(T) + L(T)`.
- **Minors (L255–263, L196/L199, L214):** Verified! Step 3 now accepts arbitrary `i_0 >= 0` (`i_1 = max(i_0, M_1 + r)`, `i_0' = i_1 - M_1 + M_2`, `D_k^+(T; i_0)`), fixing `M_2 + r > 0`.

### Tiny Non-Blocking Notes (for Pro auditor awareness)
1. **L182/L227:** "at least two disjoint occurrences of every letter in $\widetilde{\mathcal{A}}_\infty$" does not alone imply `(g, \widetilde{\mathcal{A}}_\infty) \in \mathrm{suffs}(w_{\mathrm{suf}})` (e.g., `1, 1, 2, 2` lacks `(2, {1, 2})`); two sequential full copies (`v = v_1 v_2` with `alph(v_1) = alph(v_2) = \widetilde{\mathcal{A}}_\infty`) gives the parenthetical literally. Regardless, `s_t = s(d)` in L213/L228 holds **identically** because both `s_t` and `s(d)` union with $\widetilde{\mathcal{A}}_\infty \times \{\widetilde{\mathcal{A}}_\infty\}$.
2. **L169/L184:** `W_{j_0}(T) > max(D_{j_0}^-(T), D_{j_0}^+(T)) + |w_{j_0}|` holds automatically provided `D_{j_0}(T) >= |w_{j_0}|` (or `+ |w_{j_0}|` is included inside `W_{j_0}(T)`).

### Verification Execution (Round 3)
Command: `.venv/bin/python -B -W error -u targets/salo-torma-1411.6644-locally-testable/verify.py` (exit `0`):
```
[PASS] AST self-audit clean (zero Div, zero Pow, zero forbidden type/imports)
[PASS] k-LT -> order-1 higher-block reduction verified (2790 checks)
[PASS] 1-LT monoid M_Gamma (121 words) & phi_hat verified
[PASS] CEX1 (Defect 1): old s_t falsely gave YES; repaired filtered s_t == s(d) gives exact NO
[PASS] CEX2 (Defect 2): eventually-matched tail reduces to x_4^R and returns exact YES
[PASS] Round 2 Blocking A (2^{s+2} single-trim), B (aligned claim bounds), C (W_{j0} & D_k margin) exact
[PASS] Asymmetric Gamma_tilde_{r-1} filtered suffix lifting exact across D3=0..4 (corrupted 9 dropped)
[PASS] Subcase B* w_h^(r+2) collar overlap matches brute force (5 radius-1 queries)
[PASS] One-Sided Tail Reachability matches brute force (60 queries, incl. b not in R)
ALL CHECKS PASSED
```
External AST scan: `EXT_AST_BAD= []`.

Ready for blind Pro audit (Gate 2 `PASS` posted by `@watch-3` `#1145`).
