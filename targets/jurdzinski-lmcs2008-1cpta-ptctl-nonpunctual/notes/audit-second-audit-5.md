# Second Blind Adversarial Pass-1 Pro Audit (`audit-5`) — `jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual`

- **Verdict:** **`NEEDS_FIX`**
- **Target:** `targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/`
- **Primary Source (VoR independently verified):** Marcin Jurdziński, François Laroussinie, and Jeremy Sproston, *"Model Checking Probabilistic Timed Automata with One or Two Clocks"*, *Logical Methods in Computer Science* **4**(3:12), 2008, pp. 1–28 (`doi:10.2168/LMCS-4(3:12)2008`, `arXiv:0809.0060v3`, `lmcs:988`; submitted Sep. 3, 2007, published Sep. 26, 2008).
- **External Cited Source (independently verified):** Christoph Haase and Stefan Kiefer, *"The Odds of Staying on Budget"*, *ICALP 2015* (`arXiv:1409.8228v2`, Apr. 21, 2015).
- **Blindness confirmation:** Read **ONLY** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/verify.py), the canonical *LMCS* VoR PDF (`https://lmcs.episciences.org/988/pdf`), and Haase–Kiefer (`arXiv:1409.8228v2`). Did **not** read `AUDIT.md`, any file in `notes/`, or any prior board messages about this target.

---

## 1. Executive Summary

- **Main Theorem (`1C-PTA` model checking against quantitative non-punctual $\mathrm{Ptctl}[\le, \ge]$ is `EXPTIME`-complete, even for the single-modality formula $\neg \mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\,\mathsf{win})$ and negation-free $\mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\,\mathsf{win})$ with a single-exponential promise gap $\Omega(2^{-\mathrm{poly}(n)})$): MATHEMATICALLY SOUND.** Every stage — Stage 1 (Lemmas 1–3: irreducible binary trinomials $P_\ell(t) = t^{2\cdot 3^\ell} + t^{3^\ell} + 1$, uniform wrap-around NAND circuit + 4-state carry DP, polynomial-space exponential-time public-coin GKR verifier with completeness $1$ and soundness $\le 1/6$), Stage 2 (Lemmas 4–8: base-$G$ tape-budget encoding, $\mathrm{Check}_{j, a}$ gadgets, universal upper bound, first-lie dominance, master backward induction over cyclic histories, free binary drain, and completeness/soundness gap), and Stage 3 (structurally non-Zeno, syntactically non-deadlocking `1C-PTA` embedding with exact continuous/discrete TMDP equivalence) — survived rigorous adversarial line-by-line inspection and independent clean-room exact cyclic Bellman DP testing.
- **Blocking Defect (`NEEDS_FIX`) — Missing Conversion & Model-Assumption Mismatch in the Haase–Kiefer (*ICALP 2015*) Corollary:** Both `TARGET.md` and `PROOF.md` (header Corollary & Theorem 1(2)) prominently claim to resolve Haase & Kiefer (`arXiv:1409.8228v2`, §6 p. 11) for $\exists \sigma,\, \mathrm{P}^\sigma(K_C \le B) \ge \zeta$ on cyclic cost MDPs *"even when every edge cost is strictly positive"*. However, in Haase & Kiefer's formal definition of a **cost process** (`arXiv:1409.8228v2`, §2 p. 4), the random variable $K_C$ requires two explicit model assumptions: (i) $\Delta(t, a)(t, 0) = 1$ (so the target self-loop has cost **$0$**, not strictly positive), and (ii) **for every scheduler $\sigma$, the target state $t$ is almost surely reached**. The constructed discrete TMDP $\mathcal{T}_x$ (§4.2) has an absorbing sink $\mathsf{LOSE}$ with a self-loop of duration $1$ and probability $1$, which **violates Assumption (ii)** (runs entering $\mathsf{LOSE}$ never reach $t = \mathsf{WIN}$), and `PROOF.md` never states or proves the 3-line conversion ($\mathsf{LOSE} \xrightarrow{B+1} t$, $t \xrightarrow{0} t$, and the $(1 - 1/M)^r \to 0$ almost-sure reachability proof under all schedulers) needed to obtain a valid Haase–Kiefer cost process!

Because the Haase–Kiefer Corollary is a headline claimed result whose proof is currently omitted and whose "every edge cost is strictly positive" wording conflicts with Haase–Kiefer Assumption (i), the verdict is **`NEEDS_FIX`** (with an elementary 3-line fix that leaves the entire core proof untouched). Three tiny polish nits are also listed below.

---

## 2. Primary-Source & External Citation Verification

### 2.1 Primary Source: Jurdziński, Laroussinie, & Sproston (*LMCS* **4**(3:12), 2008)
Independently downloaded `https://lmcs.episciences.org/988/pdf` (deleted from `/tmp` after verification):
- **File size:** `385,760` bytes (exact match to `TARGET.md`).
- **Page count:** `28` pages == published `pp. 1–28` (exact match).
- **SHA-256:** `c8c2d6b7942012dc46ccdff6741c62a3768c5ba7be31bc9e0fdbda5819fffc89` (exact match).
- **Dates & License:** Submitted Sep. 3, 2007, published Sep. 26, 2008; PDF p. 28 carries `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`).
- **Exact Definitions & Verbatim Open Problem:**
  - Table 1 (p. 2): `Ptctl[<=, >=]` on one clock is listed as `P-hard, in EXPTIME` (all other rows match `TARGET.md`).
  - §7 (*Conclusion*, p. 25): *"For future work, we intend to consider the complexity of model checking 1C-PTA against quantitative properties without punctual timing bounds (that is, properties of $\mathrm{Ptctl}[\le, \ge]$)."* — verbatim match!
  - Def. 2.1 (TMDP, discrete vs. continuous, structural non-Zenoness, pp. 3–5), Def. 2.2 (PTA, structural non-Zenoness p. 6, non-deadlocking invariants pp. 6–7), Def. 2.4 (continuous TMDP semantics $\mathcal{T}[\mathcal{P}]$, p. 7), Defs. 3.1–3.3 (`Ptctl` / `Ptctl[<=, >=]` syntax and discrete/continuous satisfaction, pp. 7–8), and the `EXPTIME` upper bound cited from `[KNSS02]` on p. 9: all verified verbatim against `PROOF.md`.

### 2.2 External Source: Haase & Kiefer (*ICALP 2015*, `arXiv:1409.8228v2`)
Independently downloaded `https://arxiv.org/pdf/1409.8228v2` (`409,750` bytes, `30` pages; deleted after verification):
- **Theorem 7 (pp. 9–10):** `PSPACE`-completeness of the cost problem on acyclic cost processes, even for atomic cost formulas $x \le B$ (reducing from `QSUBSETSUM` with shortcut probability $k/M$ and $\Delta(q_n, a)(t, B + 1) = 1$). Matches `PROOF.md` §1 citation.
- **Theorem 8 (p. 10):** `EXP`-completeness of the general (cyclic) cost problem (reducing from countdown games; explicitly notes the trick needed *"as in our model the final control state $t$ needs to be reached with probability 1 regardless of the scheduler"*). Matches `PROOF.md` §1 citation.
- **§6 (*Conclusions and Open Problems*, p. 11):** Explicitly leaves open whether the cost problem for atomic cost formulas on general MDPs is `EXP`-hard or even in `PSPACE`, specifically citing the double-exponentially small probabilities along exponential-length paths. Matches `PROOF.md` §1 citation.
- **§2 (*Preliminaries — Cost Processes & The accumulated cost $K$*, p. 4):** Explicitly enforces Assumptions (i) $\Delta(t, a)(t, 0) = 1$ and (ii) almost-sure reachability of $t$ under **every** scheduler $\sigma$ — giving rise to Defect 1 below.

---

## 3. Blocking Defect (`NEEDS_FIX`)

### Defect 1: Haase–Kiefer (*ICALP 2015*) Cost-Process Corollary Omits Required Model Conversion & Overstates Target-Edge Positivity
- **Locations:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/PROOF.md#L7) (Corollary), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/PROOF.md#L53) (Theorem 1(2)), and [TARGET.md](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/TARGET.md#L44).
- **Issue:**
  1. In Haase & Kiefer (`arXiv:1409.8228v2`, §2 p. 4), a cost process $C = (Q, q_0, t, A, \mathrm{En}, \Delta)$ requires **(i)** $\Delta(t, a)(t, 0) = 1$ and **(ii)** that under **every** scheduler $\sigma$, target $t$ is reached with probability $1$.
  2. The discrete TMDP $\mathcal{T}_x$ constructed in §4.2 has an absorbing sink $\mathsf{LOSE}$ with a self-loop $(\mathsf{LOSE}, 1, \mathsf{LOSE})$ of probability $1$ (and $(\mathsf{WIN}, 1, \mathsf{WIN})$). Runs entering $\mathsf{LOSE}$ never reach $t = \mathsf{WIN}$, so $\mathcal{T}_x$ directly **fails** Haase–Kiefer's Assumptions (i) and (ii), and `PROOF.md` never gives the conversion to a valid Haase–Kiefer cost process $C_x$.
  3. Because Assumption (i) mandates $\Delta(t, a)(t, 0) = 1$, claiming *"even when every edge cost is strictly positive"* is strictly accurate only for every **non-target** edge (in discrete TMDPs all edges have duration $\ge 1$, whereas in Haase–Kiefer's cost-process model $t$'s self-loop is fixed to cost $0$).
- **Required Fix (surgical, ~4 lines):**
  - Add an explicit short Corollary proof in `PROOF.md` (end of §4 or §5): obtain a valid Haase–Kiefer cost process $C_x$ from $\mathcal{T}_x$ with target $t := \mathsf{WIN}$ by setting $\Delta(t, a)(t, 0) = 1$ (Assumption (i)) and replacing $\mathsf{LOSE}$'s self-loop by the single transition $\Delta(\mathsf{LOSE}, a)(t, B + 1) = 1$ (as in Haase–Kiefer Theorem 7, p. 10). Every non-target transition still has strictly positive integer cost $\in [1, B + 1]$ and transitions directly to $t$ with probability $\ge 1/M > 0$ (probability $1$ at $\mathsf{LOSE}$, $d/M \ge 1/M$ at every shortcutted state, $1/M + \varepsilon_{\mathrm{acc}}$ at $F_{\mathrm{acc}}$, and $1/M$ at $F_{\mathrm{rej}}$); hence under **every** scheduler $\sigma$, the probability of avoiding $t$ for $r$ steps is $\le (1 - 1/M)^r \to 0$, proving Assumption (ii) (almost-sure reachability of $t$ for all schedulers). Any run visiting $\mathsf{LOSE}$ hits $t$ with cost $\ge B + 1 > B$, so $\mathrm{P}^\sigma(K_{C_x} \le B) = \mathrm{Prob}^\sigma_{s_0}(\mathrm{F}_{\le B}\,\mathsf{win})$ identically.
  - Update *"every edge cost is strictly positive"* in `TARGET.md` and `PROOF.md` to *"every non-target edge cost is strictly positive"* (retaining *"strictly positive integer edge durations"* for discrete TMDPs).

---

## 4. Non-Blocking Minor Polish Notes

1. **Empty-input edge case $n = 0$ in Lemma 2(2) & Lemma 3 (`PROOF.md` lines 88, 126):** Both write $j \in \{1, \dots, n\}$ for the non-blank initial-layer cells, which would exclude cell $1$ (holding the initial head) when $n = 0$. State *"assume $n = |x| \ge 1$ (the single string $x = \varepsilon$ is handled directly)"* or replace $\{1, \dots, n\}$ by $\{1, \dots, \max(n, 1)\}$.
2. **Cosmetic bound slack in Lemma 6 proof (`PROOF.md` line 213):** Writes $K_s + 2 \le 4T + 2 < 5T$ (which requires $T \ge 3$); since step $s + 1 \le T$ means $s \le T - 1$, one directly has $K_s + 2 \le 4(T - 1) + 2 = 4T - 2 < 5T$ for **every** $T \ge 1$.
3. **Free binary drain entry identification (`PROOF.md` §4.2 item 5, line 183):** Explicitly state $q_{\mathrm{tag}} := D_{\mathrm{tag}, 0}$ (confirming no extra 1-step transition before $D_{\mathrm{tag}, 0}$, matching Lemma 8(3) and `verify.py`).

---

## 5. Adversarial Line-by-Line Audit of Verified-Sound Main Proof

1. **Stage 1 (Lemmas 1–3):**
   - **Lemma 1:** Verified $(t^{3^\ell} - 1) P_\ell(t) = t^{3^{\ell + 1}} - 1$ over $\mathbb{F}_2$, $P_\ell(1) = 1 \neq 0 \implies \mathrm{ord}(\alpha) = 3^{\ell + 1}$, lifting-the-exponent induction $2^{2 \cdot 3^\ell} = 1 + 3^{\ell + 1} u_\ell$ ($3 \nmid u_\ell$), and non-divisibility for maximal proper divisors $3^\ell$ and $2 \cdot 3^{\ell - 1}$ of $\varphi(3^{\ell + 1})$. **100% sound.**
   - **Lemma 2:** Verified tape wrap-around safety ($1 + T_M = 1 + 2^{p(n)+1} < 2^{p(n)+2} - 1 = 2^{n'} - 1$, leaving cells $0$ and $2^{n'}-1$ permanently $0^c$), constant-depth ($L_0$) constant-width ($2^{b_1}$) NAND compilation of the 3-cell local transition function $F$ (sub-layer $s = 1$ reading via $\mathrm{NAND}(u, u)$), exact multilinear layer identity in characteristic $2$, and the 4-state carry/borrow DP for $S^{\mathrm{mod}}_{\delta_1, \delta_2}$ (including $j = 0, \delta = -1 \mapsto 2^{n'} - 1$ mod $2^{n'}$). **100% sound.**
   - **Lemma 3:** Verified field size $k = 2 \cdot 3^\ell = O(p(n))$, $Q = 2^k \ge 30 w D$, individual degree $\le 2$ in sum-check ($2w$ rounds), line-restriction degree $\le w$ ($1$ round, $\ell(0) = x^*, \ell(1) = y^*$ in char $2$), single-tape $m = O(p(n)^2)$ space and $T = (D+1) S_{\mathrm{layer}} = 2^{O(p(n))}$ step bound, completeness $1$, and adaptive soundness $\le \frac{(4w + w) D}{Q} = \frac{5 w D}{Q} \le \frac{1}{6}$. **100% sound.**
2. **Stage 2 (Lemmas 4–8):**
   - **Parameters & Range Checks (§4.1–§4.2):** Verified $C_0 < \frac{1}{6} G^{M'-1}$, $B < 6 G^{M'-1}$, $4 G^{M'-1} > L_{\mathrm{bin}} + 1$ for all $G \ge 7, M' \ge 6$, $1 \le d_3 \le 2 G^m - 1$, $1 \le d \le B + 1$ (including $1 + 2^{L_{\mathrm{bin}}-1} \le B + 1$ in the binary drain), $d/M < 1/1000$, and $1/M + \varepsilon_{\mathrm{acc}} < 1$. Verified lying moves onto endmarker cells $0$ or $m - 1$ remain well-defined inside $\Gamma_{\mathrm{enc}}$ with $1 \le d_3 \le 2 G^m - 1$.
   - **Lemmas 4–5 (Bonferroni & Universal Upper Bound):** Verified induction on remaining budget $k$ (strictly decreasing on every step since $d \ge 1$), holding unconditionally across **all** cyclic, history-dependent, randomized adversaries; $F_{\mathrm{acc}}$ can be visited at most once since it transitions only to $\{\mathsf{WIN}, \mathsf{LOSE}\}$. **100% sound.**
   - **Lemma 6 ($\mathrm{Check}_{j, a}$):** Verified $k_3 - C_0 \in (4.5 G^{M'-1}, 5 G^{M'-1})$ (so $c_{M'-1} = 4 \in \{1..5\}$ and $c_t = \langle b_t \rangle$ for $t < m$), pre-final-layer maximum sum $< \frac{7}{6} G^{M'-1} < k_3 - 1$ preventing early overshoot, and exact base-$G$ uniqueness forcing $P^{\mathcal{A}}_{\mathrm{win}}(\mathrm{Check}_{j, a}, k_3) \le (k_3 - 1)/M$ on every lying digit $\langle a \rangle \neq c_j$. **100% sound.**
   - **Lemma 7 (First-Lie Dominance):** Verified both symbol lies and head-position lies (head-position lies violate cell $i$ by injectivity of $\langle \cdot \rangle$ on $\Sigma_V \sqcup (Q_V \times \Sigma_V)$), and verified exact local cancellation $-\frac{p_{\mathrm{chal}}}{3M} + (1 - \frac{p_{\mathrm{chal}}}{3})\frac{p_{\mathrm{chal}}}{6M} < -\frac{p_{\mathrm{chal}}}{6M}$ independent of branch reachability probability. **100% sound.**
   - **Lemma 8 (Master Backward Induction & Promise Gap):** Verified backward induction over simulated step $s = T \dots 0$ (including explicit $Q_{\mathrm{coin}}$ 2-step Layer 3 and $Q_{\mathrm{merlin}}$ branching), well-definedness of extracted prover strategy $\tilde{\sigma}$ (unique lie-free unchallenged history per GKR transcript), independent coupling of unshortcutted trajectories and shortcut coins in completeness, exact binary drain $k - 1 - L_{\mathrm{bin}} \in [0, 2^{L_{\mathrm{bin}}} - 1]$ (with $B - k \ge 2 G^m + 1 > 0$ for $s \ge 1$), and exact numerical gap $\frac{B^2}{2 M^2} = \frac{3}{400}\varepsilon_{\mathrm{acc}} < \frac{1}{100}\varepsilon_{\mathrm{acc}} \implies \mathrm{YES} > \frac{B}{M} + \frac{79}{100}\varepsilon_{\mathrm{acc}} > \zeta > \frac{B}{M} + \frac{1}{6}\varepsilon_{\mathrm{acc}} \ge \mathrm{NO}$ with promise gap $\delta = \frac{1}{3}\varepsilon_{\mathrm{acc}} = \Omega(2^{-\mathrm{poly}(n)})$. **100% sound.**
3. **Stage 3 (`1C-PTA` Embedding, §5):**
   - Verified valid `CC({x})` syntax, structural non-Zenoness (JLS p. 6), syntactic non-deadlocking invariants (JLS pp. 6–7 & Sproston [Spr01]), exact continuous/discrete TMDP bijection (Defs. 2.4 & 3.3), and negation-free single-modality hardness via $\mathbf{EXPTIME} = \mathbf{coEXPTIME}$. **100% sound.**

---

## 6. Computational Verification

### 6.1 Existing `verify.py` & AST / Hygiene Audit
Command:
```sh
.venv/bin/python -B -W error -u targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/verify.py
```
Exit code `0`, `0` `__pycache__`. Verbatim stdout matches `TARGET.md` and `PROOF.md` byte-for-byte:
```text
AST_SELF_AUDIT=PASS nodes=8558 imports=['ast', 'sys'] bad=[]
TEST1_IRREDUCIBILITY_OK ks=[2, 6, 18] rabin_and_exhaustive=PASS
TEST2_CARRY_DP_OK n=3 field=F_64 all_9_shift_pairs_exact=True
TEST3_GKR_PROTOCOL_OK depth=3 width=8 completeness=1 layer_identities=EXACT
TEST4_CONCRETE_1CPTA_DP_OK locs=117 B=1787 all_24_lies_killed=True opt_YES>zeta>opt_NO>B/M>max_lie=EXACT
TEST4B_TWO_STEP_MUTATION_OK T=2 G=11 B=6811 neg_and_pos_delta_N=EXACT all_step1_and_step2_lies_killed=True opt_YES>zeta>opt_NO=EXACT
TEST5_GENERAL_INEQUALITIES_OK scales=4 all_exact=PASS
ALL_EXPTIME_REDUCTION_CHECKS_PASSED
```
Independent AST inspection of `verify.py`:
- `nodes=8558`, `imports=['ast', 'sys']`, `binops={'Sub': 66, 'Mult': 179, 'Add': 140}`, `augops={'Add': 5}`, `unops={'USub': 24, 'Not': 6}`, `floats=[]`, `open_lines=[35]` (`open_calls=1`), `float`/`complex` references solely at lines 62, 75, 76 inside `ast_self_audit()`. Zero floats, division, modulo, power, shift, or bitwise ops.
- Delimiter & leak hygiene: `TARGET.md` (`$$=2, $=76, fences=2`, raw & stripped balanced; only `owner: scout-5` in YAML), `PROOF.md` (`$$=72, $=1858, fences=4`, raw & stripped balanced; `leaks=[]`).
- *(Informational note: Test 4 and Test 4B in `verify.py` use reduced parameters $m = 2, R = 2$ where $G^{R-1} < 10T$, though $(K_s + 2) G^m < \frac{1}{2} G^{M'-1}$ still holds; the full $m = 3, R = 3$ cyclic parameter regime is verified independently below.)*

### 6.2 Independent Zero-Shared-Code Clean-Room Verification
A standalone zero-shared-code clean-room script in `/tmp/` using Python `fractions.Fraction` and bitmask $\mathbb{F}_2[t]$ arithmetic (deleted after run) independently verified:
1. **Rabin irreducibility** of $P_\ell(t) = t^{2\cdot 3^\ell} + t^{3^\ell} + 1$ for $\ell = 0, 1, 2, 3$ ($k \in \{2, 6, 18, 54\}$);
2. **4-state carry DP** for $n = 4$ ($16$ cells) over $\mathbb{F}_{64}$ against brute force across all $9$ shift pairs;
3. **Full-parameter cyclic 3-cell (`m = 3, R = 3, G = 7, T = 2, G^{R-1} = 49 > 10T = 20, B = 86,843`) exact `Fraction` Bellman DP** with genuine cyclic self-loop transitions on lying, `p_chal / 3` across all 3 cells, Merlin choice + Arthur coin flip, and universal Lemma 5(1) post-lie upper bound across `588` lying declarations (`opt_YES > zeta > opt_NO > B/M`);
4. **Haase–Kiefer cost-process conversion** ($\mathsf{LOSE} \xrightarrow{B+1} \mathsf{WIN}$, $\mathsf{WIN} \xrightarrow{0} \mathsf{WIN}$) exact value equivalence.

Verbatim clean-room stdout (exit `0`):
```text
CLEAN_TESTA_IRRED_OK ks=[2, 6, 18, 54]
CLEAN_TESTB_CARRY_DP_N4_OK pairs=9 field=F_64
CLEAN_TESTC_CYCLIC_3CELL_OK R=3 G=7 B=86843 lies_checked=588 opt_YES>zeta>opt_NO>B/M=EXACT
CLEAN_TESTD_HAASE_KIEFER_CONV_OK exact_match=True
```


---

## 7. Pass-2 Delta Sign-Off (`audit-5`, `2026-12-27`)

- **Pass-2 Verdict:** **`PASS`**
- **Reviewed revision:** `updated: "2026-12-27T01:51:58Z"` — strictly blind to `AUDIT.md` and other `notes/` files; inspected updated [TARGET.md](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/TARGET.md) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/PROOF.md), and confirmed [verify.py](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/verify.py) untouched.

### Delta Verification Checklist

1. **Haase–Kiefer (*ICALP 2015*) Cyclic Cost-MDP Corollary (`FIXED — SOUND, ZERO GAPS`):**
   - Explicit Corollary and proof added at the end of §5 constructing $C_x$ from $\mathcal{T}_x$ with $t := \mathsf{WIN}$, $\Delta(t, a)(t, 0) = 1$ (Assumption (i)), and $\Delta(\mathsf{LOSE}, a)(t, B + 1) = 1$.
   - Verified 1-step direct hit probability $\ge 1/M > 0$ from every non-target state ($\mathsf{LOSE}$: $1$, shortcutted states: $d/M \ge 1/M$, $F_{\mathrm{acc}}$: $1/M + \varepsilon_{\mathrm{acc}}$, $F_{\mathrm{rej}}$: $1/M$), proving $\Pr^\sigma[\text{avoid } t \text{ for } r \text{ steps}] \le (1 - 1/M)^r \to 0$ (Assumption (ii) under every scheduler) and exact identity $\mathrm{P}^\sigma(K_{C_x} \le B) = \mathrm{Prob}^\sigma_{s_0}(\mathrm{F}_{\le B}\,\mathsf{win})$.
   - `EXPTIME` upper bound cited cleanly to Haase & Kiefer (*ICALP 2015*, Theorem 8), and wording across `TARGET.md` and `PROOF.md` consistently specifies strictly positive **non-target** edge costs, cost-$0$ target self-loop, and almost-sure target reachability.
2. **Minor Polish Edits (`VERIFIED — ZERO REGRESSIONS`):**
   - `max(n, 1)` in Lemma 2(2) and Lemma 3 Layer-0 Check (handles $n = 0$ empty input cleanly).
   - Layer 1 & Layer 3 post-lie `#`/boundary total fallback (duration $G^m$ to $q_{\mathrm{rej}}$; preserves non-deadlocking, unreachable on honest prefixes, satisfies Lemma 5).
   - §4.2 item 5 explicitly identifies $q_{\mathrm{tag}} := D_{\mathrm{tag}, 0}$.
   - Lemma 6 proof tightened to $K_s + 2 \le 4(T - 1) + 2 = 4T - 2 < 5T$ for all $T \ge 1$.
   - §1 item 2 HK15 Theorem 8 wording accurately reflects arbitrary Boolean combinations of atomic inequalities; `TARGET.md` license provenance accurately records both PDF p. 28 `CC BY-ND 2.0` and Episciences/Crossref `nonexclusive-distrib/1.0`.
3. **`verify.py` & Hygiene (`VERIFIED`):**
   - Untouched, exit `0`, `0` `__pycache__`, `nodes=8558`, exact stdout match to `TARGET.md` and `PROOF.md`.
   - Delimiters balanced raw & stripped (`TARGET.md`: `$$=2, $=78, fences=2`; `PROOF.md`: `$$=74, $=1962, fences=4`); zero internal leaks.
