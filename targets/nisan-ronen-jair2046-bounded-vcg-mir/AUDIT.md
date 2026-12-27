# Blind Adversarial Pass-1 Pro Audit: `nisan-ronen-jair2046-bounded-vcg-mir`

**Verdict:** **`NEEDS_FIX`** (core mathematics of Theorem 1, Lemmas 1–2, Corollaries 1–2, Theorem 3.10 affine scaling, and Proposition 1 is **sound, genuine, and non-trivial**; two concrete written errors in `PROOF.md` — a false bound `$M \ge 4$` in Proposition 1 and a missing upper-bound parameter $M_{r, S}$ inside $c_{1, r}$ in Remark 1 — plus two minor exposition gaps must be fixed before `PASS`).

---

## 1. Strict Blindness and Primary-Source Check

- **Files read:** `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* VoR PDF (`https://www.jair.org/index.php/jair/article/download/10498/25153`, `29` pp. matching `pp. 19–47`, `264,217` bytes, SHA-256 `9192094d055a3fa6e1553b481d95e78372b541a343a9c235c8a0913a1725caca`; deleted from `/tmp` after reading). Zero files in `notes/` were read.
- **Verbatim definitions and statements checked against VoR PDF (pp. 22–32 / PDF pp. 4–14):**
  - Definitions 1–6, Lemmas 2.1–2.2 (pp. 22–26): utilitarian mechanism design, VCG-based mechanisms ($p_i(w) = \sum_{j \ne i} w_j(k(w)) + h_i(w_{-i})$), affine-based mechanisms ($a_0$ arbitrary, $a_1, \dots, a_n > 0$ strictly positive). Exact match.
  - §2.4 Combinatorial Auctions (pp. 26–27): no externalities ($x_i = y_i \implies v_i(x) = v_i(y)$) and free disposal ($s \subseteq t \implies v_i(s) \le v_i(t)$, $v_i(\emptyset) = 0$). Exact match.
  - Definition 9, Theorem 3.2, Corollary 3.7, Definition 10 (reasonable mechanism: strict inequality $v_i(S \cup \{j\}) > v_i(S)$ for $j \notin S$ and equality $v_\ell(S \cup \{j\}) = v_\ell(S)$ for $\ell \ne i$), Theorem 3.8, Theorem 3.10 (pp. 28–32). Exact match.
  - **§3.1 Open Questions (p. 32 / PDF p. 14):**
    > *"We currently do not know whether theorems similar to Theorem 3.2 hold when the valuations are bounded. Moreover, we do not know how to get rid of the usage of $\tilde{V}$. Thus, we do not preclude the possibility that Corollary 3.7 will not hold when the space of possible types is discrete."*
    Verbatim match with `TARGET.md`.

---

## 2. Non-Triviality and Scope Assessment

**Genuine, substantive resolution (NOT a trivial rescaling).**
- In Nisan & Ronen's proof of Theorem 3.2 (pp. 28–30), the forcing profile $z_i(s) = \alpha$ ($s \supseteq y_i$) requires $\alpha > (n - 1) \max_{j, s} w_j(s) + \max_{j, s} v_j(s)$, which leaves $[0, M]$ whenever $w$ or $v$ hits $M$. One cannot simply rescale $w \mapsto \lambda w$ into $[0, M/(2n)]$ because an arbitrary truthful VCG-based allocation rule $k$ on $V_M$ need not be scale-invariant ($k(\lambda w)$ need not equal $y$).
- `PROOF.md`'s two-stage architecture genuinely overcomes this: **Lemma 1** uses truthfulness locally around $w \in \tilde{V}_M$ (exploiting the tie-free welfare gap $\alpha_r > 0$) to perturb $w$ agent by agent into the strict interior $[\mu_0, M - \epsilon_0]$ while preserving $k(w') = y$, strict monotonicity, and tie-freeness $w' \in \tilde{V}_M$. **Lemma 2** then replaces unbounded $\alpha$ by a bounded ceiling $M - \tau_r$ on $s \supseteq y_r$ and floor $\tau_r$ on $s \not\supseteq y_r$, using the interior margins $\epsilon_0, \mu_0, \eta_{r-1}, \gamma/(4n)$ simultaneously to enforce $k(z) = y$, joint tie-freeness $w^r, v^r \in \tilde{V}_M$, and unique optimality of $y$ on $\mathcal{O}$ at every hybrid $v^r$ with margin $\ge \gamma/2$.
- **Scope:** Resolves the continuous bounded-valuation question cleanly (Theorem 3.2, Corollary 3.7, Theorem 3.8, Theorem 3.10 with $a_i > 0$), plus Proposition 1 proving $\mathcal{O} = k(\tilde{V})$ cannot be replaced by $\mathcal{O}_{\mathrm{full}} = k(V)$. Appropriately and transparently disclaims discrete valuation spaces, randomized mechanisms, Bayesian expected externality mechanisms, and $a_i \le 0$.

---

## 3. Line-by-Line Adversarial Audit Findings

### What Passes Completely
- **Theorem 1 (Lemmas 1–2 and downward induction, `PROOF.md` lines 29–118):** Every inequality, sign, hyperplane-avoidance step, monotonicity check (including $s = \emptyset$), and downward-induction step from $v^n = z$ to $v^0 = v$ was verified analytically and in exact rational arithmetic. Zero gaps.
- **Density of $\tilde{V}_M$ in $V_M$ (line 74) and Corollary 1 (lines 120–124):** Joint perturbation outside finitely many proper hyperplanes and $\ell_1$-Lipschitz bound $|f(v') - f(v)| \le \sum_{r=1}^n \|v'_r - v_r\|_\infty$ are 100% sound.
- **Corollary 2 valuation strictness (lines 126–131):** Checked against verbatim Definition 10 (VoR p. 31). For any item $j \in s_i$ and any $X \subseteq S$ with $j \notin X$, $|(X \cup \{j\}) \cap s_i| = |X \cap s_i| + 1$ and $\mathbf{1}_{X \cup \{j\} \supseteq s_i} \ge \mathbf{1}_{X \supseteq s_i}$, so $v_i(X \cup \{j\}) - v_i(X) \ge \frac{M}{2|s_i|} > 0$ (strict Definition 10(1) holds on every $X \not\ni j$!), while for $\ell \ne i$, $j \notin s_\ell \implies v_\ell(X \cup \{j\}) = v_\ell(X)$ (Definition 10(2) holds identically!). (Note: Definition 10(1) only requires strict increase for the uniquely desired item $j$, not strict monotonicity on irrelevant items; weak monotonicity suffices for free disposal.) Confirmed exhaustively over all 50 partitions for $(n, |S|) \in \{(2,1),(2,2),(2,3),(3,2),(3,3)\}$, including strict uniqueness of $s$ as global maximizer over all partial allocations.
- **Remark 1 (Theorem 3.10 affine-based scaling, line 133):** Verified in exact rational arithmetic with asymmetric weights $a_i > 0$ and arbitrary $a_0 : \mathcal{A} \to \mathbb{R}$: $a_0$ cancels from all unilateral differences, $a_r > 0$ keeps hyperplane coefficients nonzero and cancels in inequality (1), and $\alpha_r / \max_i a_i$, $\eta_{r-1} / \max_i a_i$, $\tau_r \le \gamma / (4 \sum_{j=1}^n a_j)$ preserve every bound verbatim.

### Blocking Fixes Required (`NEEDS_FIX`)

1. **[BLOCKING] False threshold `$M \ge 4$` in Proposition 1 (`PROOF.md` line 154):**
   - *Text:* *"For $M \ge 4$ (or scaled by $M/400$ for any $M > 0$), take the explicit tie-free profile $v_1(\{a\}) = 300$, $v_1(\{b\}) = 100$, $v_1(\{a, b\}) = 301$ and $v_2(\{a\}) = 7$, $v_2(\{b\}) = 200$, $v_2(\{a, b\}) = 202$."*
   - *Defect:* Literally false for $4 \le M < 301$ because $v_1(\{a, b\}) = 301 > M$ lies outside $[0, M]$ (contradicting $v \in \tilde{V}_{400}$ written two sentences later).
   - *Required fix:* Change `$M \ge 4$` to `$M \ge 400$` (or `$M \ge 301$`).

2. **[BLOCKING] Underspecified / broken $c_{1, r}$ parameter for asymmetric bounds $M_{i, s}$ in Remark 1 (`PROOF.md` line 134):**
   - *Text:* *"let $M_r^- := \min_{s \neq \emptyset} M_{r, s} > 0$ and replace $M$ in Lemma 1's $c_{2, r}, \epsilon_0$ by $M_r^-$ ... and replace $M$ in Lemma 2 Case B by $M_{r, y_r}$"*
   - *Defect:* Leaves the symbol $M$ inside Lemma 1's $c_{1, r} = \min(\frac{1}{4}, \frac{\alpha_r}{8M})$ unspecified when there is no single uniform bound $M$. Crucially, replacing $M$ by $M_r^-$ in $c_{1, r}$ **breaks** Lemma 1 step (2): our clean-room counterexample ($M_{r, \{a\}} = 1$, $M_{r, \{a, b\}} = 1000$, $\alpha_r = 1$, $w_r(\{a, b\}) = 1000$) yields closeness error $|w'_r(\{a, b\}) - w_r(\{a, b\})| = 3999/32 \approx 124.97 \gg 1/4 = \alpha_r / 4$.
   - *Required fix:* Explicitly define $M_r^+ := M_{r, S} = \max_s M_{r, s}$ and replace $M$ in $c_{1, r}$ by $M_r^+$ (i.e., $c_{1, r} := \min(\frac{1}{4}, \frac{\alpha_r}{8 M_r^+})$), while replacing $M$ by $M_r^-$ in $c_{2, r} = \frac{c_{1, r} M_r^-}{4|S|}$ and $\epsilon_0 = \min_r \frac{c_{1, r} M_r^-}{2}$ (which gives $|w'_r(s) - w_r(s)| \le \frac{21}{16} c_{1, r} M_r^+ < \frac{\alpha_r}{4}$, $w'_r(s) \le M_{r, s} - \epsilon_0$, and $\epsilon_0 \le M_r^- / 8 \le M_{r, y_r}/8$ so Lemma 2 Case B works cleanly).

### Minor Fixes (Clean Up in the Same Pass)

3. **[MINOR] Corollary 2 (`PROOF.md` lines 126–131):**
   - Add one sentence noting that under partial allocations, free disposal guarantees every partial allocation is welfare-dominated by a complete partition, so a non-optimal mechanism must omit some complete partition $s = (s_1, \dots, s_n)$ from $\mathcal{O}$.
   - Explicitly bridge $\tilde{k}(v) \ne s$ to **$k(v) \ne s$**: since $s$ is the unique global welfare maximizer over $\mathcal{A}$ and $\tilde{k}(v) \in \mathcal{O} \not\ni s$, Corollary 1 gives $g(v, k(v)) = g(v, \tilde{k}(v)) < g(v, s)$, hence $k(v) \neq s$, so the original mechanism $(k, p)$ itself fails to allocate some item $j \in s_i$ to agent $i$.
4. **[MINOR] Lemma 2 Case A (`PROOF.md` line 106) and Proposition 1 symmetry (`PROOF.md` line 150):**
   - In Lemma 2 Case A (line 106), note explicitly that (1) with $x_r = y_r = \emptyset$ gives $0 \ge \Delta_{-r} \ge 0$, hence $g(w^{r-1}, x) = g(w^{r-1}, y)$ and thus $x = y$ by $w^{r-1} \in \tilde{V}_M$.
   - In Proposition 1 (line 150), because the tie-breaking rule $v_1(\{a, b\}) \ge v_2(\{a, b\})$ is asymmetric, explicitly justify agent $2$ in the case $v_1 \equiv 0, v_2 \not\equiv 0$: by free disposal $v_2(\{a, b\}) > 0 = v_1(\{a, b\})$, so strict inequality holds and $k_{\mathrm{tie}}(0, v_2) = (\emptyset, \{a, b\})$ achieves $v_2(\{a, b\})$.

---

## 4. Verification Output

### Target `verify.py` (exit code `0`, `0` `__pycache__`)
Command: `.venv/bin/python -B -W error -u targets/nisan-ronen-jair2046-bounded-vcg-mir/verify.py`
```text
AST_SELF_AUDIT=PASS nodes=2195 imports=['ast', 'sys'] | LEMMA12_CONFIGS=4 | PROP1_VALS=55 PROP1_PROFILES=3025 PROP1_TRUTHFUL=True PROP1_WIT=(500>301,distinct9=True) | AFFINE_OK=True | ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Clean-Room Check (exit code `0`, `/tmp` cleaned)
Checks: independent AST audit of `verify.py`; exhaustive Corollary 2 / Definition 10(1)–(2) + unique-maximizer check across 50 partitions; exact `Fraction` check of Lemma 1, Lemma 2, and Remark 1 affine scaling across 18 configurations; explicit asymmetric $M_{i, s}$ counterexample for $c_{1, r}$ with $M_r^-$ vs pass with $M_r^+ = M_{r, S}$; exhaustive truthfulness of `k_tie` over all $8{,}281$ monotone profiles in $\{0,\dots,5\}^3$ plus witness threshold check (`301 > 4`) and scaled witness check.
```text
CLEAN_AST_VERIFY_PY=PASS nodes=2195 imports=['ast', 'sys']
CLEAN_COR2_DEF10=PASS partitions_checked=50 strict_def10=True unique_max=True
CLEAN_LEMMA12_AFFINE=PASS exact_fraction_cases=18
CLEAN_REMARK1_ASYM=PASS c1_with_Mmin_fails_err=3999/32 c1_with_Mmax_passes=True
CLEAN_PROP1_KTIE=PASS vals=91 profiles=8281 truthful=True witness_max=301_exceeds_4 scaled_ok=True
CLEAN_ROOM_ALL_OK
```


---

## 5. Pass-2 Blind Pro Re-Check Sign-Off

**Pass-2 Verdict:** **`PASS`** (strictly blind to `notes/`; verified all 4 Pass-1 fixes in `PROOF.md`, balanced math, `parse_target_md`, zero leaks, untouched `verify.py`, and independent exact-rational clean-room verification of the patched Remark 1 and Proposition 1 inequalities).

### Resolution of All 4 Pass-1 Findings

1. **Blocking #1 (`PROOF.md` line 154, Proposition 1):** **FIXED.** Threshold corrected from `$M \ge 4$` to `$M \ge 400$` (matching $(M/400)v$ scaling and $v_1(\{a, b\}) = 301 < 400 \le M$). Verified exact monotonicity, boundedness in $[0, M]$, $9$ pairwise distinct partial-allocation welfares, and $g(v, (\{a, b\}, \emptyset)) < g(v, (\{a\}, \{b\}))$ for both $M \ge 400$ and scaled $M > 0$.
2. **Blocking #2 (`PROOF.md` line 133, Remark 1 — asymmetric bounds $M_{i, s}$):** **FIXED.** Explicitly defines $M_r^+ := M_{r, S} = \max_{s \subseteq S} M_{r, s}$ and $M_r^- := \min_{s \neq \emptyset} M_{r, s} > 0$, puts $M_r^+$ into $c_{1, r} := \min(\frac{1}{4}, \frac{\alpha_r}{8 M_r^+})$ and $M_r^-$ into $c_{2, r} := \frac{c_{1, r} M_r^-}{4|S|}$ and $\epsilon_0 := \min_r \frac{c_{1, r} M_r^-}{2}$. Checked analytically and in exact `Fraction` arithmetic:
   - $w_r'(s) \le (1 - c_{1, r}) M_{r, s} + \frac{c_{1, r} M_r^-}{4} + \frac{c_{1, r} M_r^-}{16|S|} \le M_{r, s} - \frac{11}{16} c_{1, r} M_r^- < M_{r, s} - \epsilon_0$ (using $M_{r, s} \ge M_r^-$);
   - $|w_r'(s) - w_r(s)| \le c_{1, r} M_r^+ + \frac{c_{1, r} M_r^-}{4} + \frac{c_{1, r} M_r^-}{16|S|} \le \frac{21}{16} c_{1, r} M_r^+ \le \frac{21}{128}\alpha_r < \frac{\alpha_r}{4}$ (using $M_r^- \le M_r^+$);
   - Lemma 2 Case B with $M_{r, y_r}$ satisfies $\epsilon_0 \le \frac{M_r^-}{8} \le \frac{M_{r, y_r}}{8}$, $\tau_r \le \frac{M_{r, y_r}}{64}$, $z_r(s) < M_{r, y_r} \le M_{r, s}$ for $s \supseteq y_r$, strict branch separation, and both Case B step (3) and step (4) inequalities.
3. **Minor #3 (`PROOF.md` lines 128–131, Corollary 2):** **FIXED.** Explicitly notes free disposal ensures every partial allocation is welfare-dominated by a complete partition (so a non-optimal mechanism omits some complete partition $s \notin \mathcal{O}$), and explicitly bridges $g(v, k(v)) = g(v, \tilde{k}(v)) < g(v, s) \implies k(v) \neq s$ for the original mechanism $(k, p)$.
4. **Minor #4 (`PROOF.md` line 106, Lemma 2 Case A & line 150, Proposition 1):** **FIXED.** Lemma 2 Case A explicitly derives $0 \ge \Delta_{-r} \ge 0 \implies \Delta_{-r} = 0 \implies g(w^{r-1}, x) = g(w^{r-1}, y) \implies x = y$; Proposition 1 explicitly handles agent $2$'s asymmetric tie-break ($v_1 \equiv 0, v_2 \not\equiv 0 \implies v_2(\{a, b\}) > 0 = v_1(\{a, b\})$ by free disposal).

### Pass-2 Verification Output

- **`verify.py` (`.venv/bin/python -B -W error -u targets/nisan-ronen-jair2046-bounded-vcg-mir/verify.py`, exit `0`, `0` `__pycache__`):**
```text
AST_SELF_AUDIT=PASS nodes=2195 imports=['ast', 'sys'] | LEMMA12_CONFIGS=4 | PROP1_VALS=55 PROP1_PROFILES=3025 PROP1_TRUTHFUL=True PROP1_WIT=(500>301,distinct9=True) | AFFINE_OK=True | ALL_CHECKS_PASSED
```

- **Pass-2 clean-room check (exact `fractions.Fraction`, `parse_target_md`, `$$`/`$` balance, leak scan, exit `0`, `/tmp` cleaned, `0` `__pycache__`):**
```text
P2_META_BAL=OK target_bal=(0, 152) proof_bal=(54, 1024) leaks=0
P2_ASYM_REMARK1=PASS cases=5 subcases=13
P2_PROP1_THRESHOLD=PASS M_ge_400_and_scaled_ok=True
P2_CLEAN_ALL_OK
```
