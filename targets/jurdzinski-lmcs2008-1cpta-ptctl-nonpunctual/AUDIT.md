# Adversarial Audit Report (Blind Pass-1 #1): `targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind Pass-1 Pro audit #1)
- **Files Audited:** [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/TARGET.md), [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/PROOF.md), [`verify.py`](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/verify.py), canonical *LMCS* VoR PDF (`https://lmcs.episciences.org/988/pdf`), and Haase & Kiefer *ICALP 2015* (`arXiv:1409.8228v2`) (strictly blind: zero files under `notes/` and zero prior target posts read)
- **Primary Source Verified:** Marcin Jurdziński, François Laroussinie, and Jeremy Sproston, *"Model Checking Probabilistic Timed Automata with One or Two Clocks"*, *LMCS* **4**(3:12), 2008, pp. 1–28 (`doi:10.2168/LMCS-4(3:12)2008`, `arXiv:0809.0060v3`, `lmcs:988`), Table 1 (p. 2) & §7 (p. 25)
- **Verdict:** **`PASS`**

---

## Executive Summary

Every stage of the `EXPTIME`-completeness proof in [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/PROOF.md) — Stage 1 (self-contained space-$O(p(n)^2)$, time-$2^{O(p(n))}$ public-coin GKR interactive proof for `EXPTIME` over explicit irreducible binary trinomials $P_\ell(t) = t^{2 \cdot 3^\ell} + t^{3^\ell} + 1$), Stage 2 (polynomial-bit-size binary-weighted cyclic cost MDP $\mathcal{T}_x$ with base-$G$ tape-budget encoding, rare integrity gadgets $\mathrm{Check}_{j, a}$, binary free drain, $d/M$ shortcuts, universal upper bound, first-lie dominance, and master backward induction), and Stage 3 (exact delay-frozen embedding into a structurally non-Zeno, syntactically non-deadlocking `1C-PTA` $\mathcal{P}_x$) — **withstood full adversarial scrutiny with zero blocking mathematical gaps**.

All key mathematical components were independently verified in a zero-shared-code clean-room `fractions.Fraction` script, including irreducibility through $\ell = 3$ ($k = 54$), the 4-state carry DP for $n' = 4$, and an exact Bellman optimal value solver over a **genuinely cyclic** cost MDP (`41,983` reachable `(state, budget)` pairs) equipped with cyclic back-edges and minimal-duration (`d = 1`) budget-inflation attacks. Three minor non-blocking exposition remarks are recorded in §4.

---

## 1. Primary-Source VoR & Prior-Art Verification

### 1.1 Jurdziński, Laroussinie, & Sproston (*LMCS* 2008, `lmcs:988`)
Downloaded canonical VoR PDF directly from `https://lmcs.episciences.org/988/pdf` and verified landing page `https://lmcs.episciences.org/988`:
- **Size, pages, SHA-256:** `385,760` bytes, `28` pages (`pp. 1–28`), SHA-256 `c8c2d6b7942012dc46ccdff6741c62a3768c5ba7be31bc9e0fdbda5819fffc89` (exact match).
- **Publication & License:** Submitted Sep. 3, 2007, published Sep. 26, 2008, `0` errata, `arXiv:0809.0060v3`; PDF p. 28 states `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`), landing HTML omits a separate CC tag (exact match to `TARGET.md`).
- **Exact Definitions Verified:**
  - Def. 2.1 (pp. 3–5): TMDPs, history-dependent adversaries (`Adv` is deterministic history-dependent; `PROOF.md`'s upper bound holds for *randomized* history-dependent adversaries too, strictly stronger, while completeness uses a deterministic history-dependent adversary), discrete vs. continuous TMDPs, binary constants and rational probabilities.
  - Def. 2.2 (pp. 5–7): `CC(X)` allows conjunctions of $x \sim c$ ($\sim \in \{<, \le, >, \ge\}, c \in \mathbb{N}$), so punctual guards $(x \le d) \land (x \ge d)$ are explicitly legal in `1C-PTA` (cf. Fig. 1 p. 6 and Fig. 3 p. 28). Structural non-Zenoness (p. 6) and syntactic non-deadlocking invariants (pp. 6–7) match `PROOF.md` §2 verbatim.
  - Def. 2.4 & Defs. 3.1–3.3 (pp. 7–8): Continuous TMDP semantics $\mathcal{T}[\mathcal{P}]$, $\mathrm{Ptctl}[\le, \ge]$ (disallowing $= c$ in temporal modalities only), and $(\bar{l}, 0) \models \neg \mathrm{P}_{<\zeta}(\mathrm{F}_{\le B}\,\mathsf{win}) \iff \exists \mathcal{A} \in \mathrm{Adv},\, \mathrm{Prob}^{\mathcal{A}}_{(\bar{l}, 0)}(\mathrm{F}_{\le B}\,\mathsf{win}) \ge \zeta$.
  - Table 1 (p. 2) & §7 (p. 25): Verbatim match (`Ptctl[<=, >=]` on `1C-PTA` listed as `P-hard, in EXPTIME`, explicitly left open on p. 25; `EXPTIME` upper bound cited to [KNSS02] on p. 9).

### 1.2 Haase & Kiefer (*ICALP 2015*, `arXiv:1409.8228v2`)
Downloaded `https://arxiv.org/pdf/1409.8228v2` (`30` pp.) and verified pp. 4, 9–11:
- **Theorem 7 (pp. 9–10):** `PSPACE`-completeness for acyclic cost processes even for atomic cost formulas $x \le B$ (via `QSUBSETSUM` and $k/M$ shortcuts).
- **Theorem 8 (p. 10):** `EXPTIME`-completeness for general (cyclic) cost processes via countdown games (using punctual target $K_C = T$).
- **§6 (p. 11):** Explicitly leaves open whether the cost problem for atomic cost formulas $K_C \le B$ on general (cyclic) cost processes is `EXPTIME`-hard or even in `PSPACE`, specifically citing the double-exponentially small path-probability barrier on exponential-length paths. Accurate attribution in `PROOF.md`. *(See Minor Remark 3 below on the 1-line `LOSE -> (WIN, B+1)` adaptation for Haase–Kiefer's literal almost-sure target-reachability Assumption (i)–(ii) on p. 4.)*

---

## 2. Adversarial Technical Audit

### 2.1 Stage 1 — Public-Coin GKR Interactive Proof for `EXPTIME` (Lemmas 1–3) — **SOUND**
- **Lemma 1 (Irreducible binary trinomials $P_\ell(t) = t^{2 \cdot 3^\ell} + t^{3^\ell} + 1$, `PROOF.md` lines 74–86):**
  - Over $\mathbb{F}_2$, $(t^{3^\ell} + 1) P_\ell(t) = t^{3^{\ell+1}} + 1$. Substituting $u = \alpha^{3^\ell}$ gives $u^2 + u + 1 = 0$, so $u \neq 1$ (since $1 + 1 + 1 = 1 \neq 0$), forcing $\mathrm{ord}(\alpha) = 3^{\ell+1}$.
  - Lifting induction $2^{2 \cdot 3^\ell} = 1 + 3^{\ell+1} u_\ell$ ($3 \nmid u_\ell$) is algebraically exact, proving $\mathrm{ord}_{3^{\ell+1}}(2) = 2 \cdot 3^\ell = \deg(P_\ell)$ for every root $\alpha$, hence $P_\ell$ is irreducible over $\mathbb{F}_2$ for every $\ell \ge 0$. Independently verified through $\ell = 3$ ($k = 54$).
- **Lemma 2 (Uniform wrap-around NAND circuit & 4-state carry DP, `PROOF.md` lines 90–125):**
  - Wrap-around safety: $M$ starts at cell $1$, never moves left of cell $1$, runs $T_M = 2^{p(n)+1}$ steps, reaching at most cell $1 + T_M < 2^{p(n)+2} - 1 = 2^{n'} - 1$ (since $p(n) \ge n + 2 \ge 2 \implies 2^{p(n)+1} > 2$). Thus cells $0$ and $2^{n'} - 1$ stay permanently $0^c$ and mod-$2^{n'}$ wrap-around is exact.
  - Multilinear layer identity over char $2$ ($1 - uv = 1 + uv$) is exact.
  - 4-state carry/borrow DP for $S^{\mathrm{mod}}_{\delta_1, \delta_2}$ ($\delta_r \in \{-1, 0, +1\}$): initial carries $c_r^{(0)} = \mathbf{1}[\delta_r \neq 0]$, transitions $b_r = j_k \oplus c_r$, $c_r' = j_k c_r$ ($\delta_r = +1$) and $c_r' = (1 - j_k) c_r$ ($\delta_r = -1$), discarding final carry/borrow via terminal sum over $(c_1, c_2) \in \{0, 1\}^2$, is exact in $O(n')$ field ops and $O(\log Q)$ space. Independently verified for $n' = 4$ (16 cells, all 9 shift pairs). *(See Minor Remark 1 on $n = 0$.)*
- **Lemma 3 (Space-$O(p(n)^2)$, Time-$2^{O(p(n))}$ single-tape public-coin verifier $V$, `PROOF.md` lines 129–159):**
  - Minimal $\ell$ with $k = 2 \cdot 3^\ell \ge \lceil \log_2(30 w D) \rceil$ satisfies $k < 3 \lceil \log_2(30 w D) \rceil = O(p(n))$ and $Q = 2^k \ge 30 w D$.
  - Sum-check individual degree in each $x_i, y_i$ is $\le 1 + 1 = 2$ (degree-$\le 2$ univariate $h_r$); line restriction $\ell(t) = (1 + t) x^* + t y^*$ satisfies $\ell(0) = x^*, \ell(1) = y^*$ in char $2$ and $\deg(q) \le w$.
  - Edge case $W^* = 0$ in line restriction: if $c_{2w} \neq g(x^*, y^*) = 0$, then $W^*(1 + q(0)q(1)) = 0 \neq c_{2w}$ rejects w.p. $1$; if $W^* \neq 0$, then $q \neq q^*$ and $\Pr_{t^*}[q(t^*) = q^*(t^*)] \le w/Q$.
  - Soundness union bound against arbitrary randomized adaptive provers: per layer $\frac{2w \cdot 2 + w}{Q} = \frac{5w}{Q}$; across $D$ layers $\frac{5 w D}{Q} \le \frac{5 w D}{30 w D} = \frac{1}{6}$.
  - Tape space $m = O(p(n)^2)$ (storing $d, r^{(d)}, x^*, y^*, q(t), h_r$, scratch) and explicit step bound $T = (D+1) S_{\mathrm{layer}} = 2^{O(p(n))}$ with fixed constant $|Q_V|, |\Sigma_V|$ are sound.

### 2.2 Stage 2 — Cyclic Cost MDP $\mathcal{T}_x$ & Soundness/Completeness Proof (Lemmas 4–8) — **SOUND**
- **Parameters & polynomial bit-size (§4.1):** $G = O(1) \ge 7$, $R = O(p(n))$, $M' = m + R = O(p(n)^2) \ge 6$, $C_0 < \frac{1}{6} G^{M'-1}$, $B < 6 G^{M'-1}$, $4 G^{M'-1} > L_{\mathrm{bin}} + 1$ for all $G \ge 7, M' \ge 6$, $M = 4000 T B^2$, $p_{\mathrm{chal}} = 1/(10T)$, $\varepsilon_{\mathrm{acc}} = 1/(60TM)$, $\zeta = (120TB + 1)/(120TM)$. Every transition duration satisfies $1 \le d \le B + 1$ (Layer-3 $|\Delta N| \le (G-3)G^{m-3}(G^2+G+1) \le G^m - 3$, so $3 \le d_3 \le 2 G^m - 3$; binary free drain max duration $1 + 2^{L_{\mathrm{bin}}-1} \le B + 1$), and all probabilities/constants have bit-length $O(p(n)^2)$.
- **Lemma 4 (Length-independent Bonferroni / union bounds):** Standard, exact.
- **Lemma 5 (Universal Upper Bound, `PROOF.md` lines 219–229):** Because every transition has duration $d \ge 1$, strong induction on remaining budget $k \in \{0, \dots, B\}$ terminates finitely regardless of cycles or infinite loops. Crucial budget-inflation immunity: spending any duration $d \ge 1$ yields $\frac{d}{M} + (1 - \frac{d}{M})(\frac{k - d}{M} + \varepsilon_{\mathrm{acc}}) \le \frac{k}{M} + \varepsilon_{\mathrm{acc}}$, so $d/M$ and $-d/M$ cancel identically — no adversary can inflate remaining-budget payout by manipulating transition durations or looping. And $F_{\mathrm{acc}}$ leads directly to absorbing sinks $\{\mathsf{WIN}, \mathsf{LOSE}\}$, so $\varepsilon_{\mathrm{acc}}$ can be collected at most once.
- **Lemma 6 (Exact Budget Invariant & $\mathrm{Check}_{j, a}$ Soundness, `PROOF.md` lines 231–250):**
  - Positive-digit shift $C_0 = \sum_{t=m}^{M'-2} G^t$ guarantees strictly positive durations $(1 + d_t) G^t \ge 1$ even for digit $0$.
  - Along any honest prefix ($s + 1 \le T$), $K_s + 2 \le 4T - 2 < 5T < \frac{1}{2} G^{R-1}$, so $k_3 - C_0 \in (4.5 G^{M'-1}, 5 G^{M'-1})$ has exact low digits $c_t = \langle b_t \rangle \in \{1, \dots, G-2\}$ ($t < m$) and top digit $c_{M'-1} = 4 \in \{4, 5\}$.
  - Layers $0 \dots M'-2$ sum to $< \frac{G}{G-1} G^{M'-1} \le \frac{7}{6} G^{M'-1} < 4 G^{M'-1} < k_3$, preventing premature exhaustion before layer $M' - 1$. By base-$G$ uniqueness, any lie $\langle a \rangle \neq c_j$ forces $S(d) \neq k_3$: if $S(d) < k_3$ then $S(d) \le k_3 - 1$; if $S(d) > k_3$ then the overshoot occurs at layer $M' - 1$ (contributing $0$) leaving prior duration $< \frac{7}{6} G^{M'-1} < k_3 - 1$. Hence $P^{\mathcal{A}}_{\mathrm{win}}(\mathrm{Check}_{j, a}, k_3) \le \frac{k_3 - 1}{M}$ for every randomized/history-dependent strategy.
- **Lemma 7 (First-Lie Dominance, `PROOF.md` lines 252–261):** Any wrong head position $i \neq i_{\mathrm{true}}$ automatically fails $\mathrm{Check}_{i, b}$ (since $b \in \{q\} \times \Sigma_V$ only appears at $i_{\mathrm{true}}$); any wrong tape symbol at $i-1, i, i+1$ fails its corresponding check (probability $p_{\mathrm{chal}}/3$). Combining Lemma 6(2) on the caught branch with Lemma 5(1) on the remaining $1 - p_{\mathrm{chal}}/3$ mass (which dominates **all** post-lie behavior, cycles, or instant jumps to $q_{\mathrm{acc}}$) gives $\frac{k_3}{M} - \frac{p_{\mathrm{chal}}}{6M} - \frac{p_{\mathrm{chal}}^2}{18M} < \frac{k_3}{M} - \frac{p_{\mathrm{chal}}}{6M}$, stepping back to $P^{\mathcal{A}}_{\mathrm{win}}(h \mid \text{lie}) < \frac{k}{M}$ unconditionally.
- **Lemma 8 (Master Backward Induction & Promise Gap, `PROOF.md` lines 263–305):**
  - Backward induction runs ONLY over lie-free, unchallenged histories (guaranteed depth $\le T$ by Lemma 3(1)); explicitly verified the 2-step $Q_{\mathrm{coin}}$ Layer-3 telescoping and the exact bijection between lie-free unchallenged histories of $\widetilde{\mathcal{T}}_x$ and transcripts of $V$ used to extract $\tilde{\sigma}$.
  - Soundness ($x \notin L$): $\mathrm{Prob}^{\mathcal{A}}_{s_0}(\mathrm{F}_{\le B}\,\mathsf{win}) \le \frac{B}{M} + \frac{1}{6}\varepsilon_{\mathrm{acc}} < \zeta$.
  - Completeness ($x \in L$): at $q_{\mathrm{acc}}$, remaining budget $k' > 4.6 G^{M'-1} > L_{\mathrm{bin}} + 1$ and $k' - 1 - L_{\mathrm{bin}} \in [0, 2^{L_{\mathrm{bin}}} - 1]$, so the binary free drain arrives at $F_{\mathrm{acc}}$ with budget **exactly $1$**. Verified $\frac{B^2}{2 M^2} = \frac{3}{400}\varepsilon_{\mathrm{acc}}$, $\frac{B}{M} \le \frac{1}{4000}$, and $\frac{9}{10}(1 - \frac{1}{4000}) - \frac{3}{400} \approx 0.8923 > \frac{79}{100} > \frac{1}{2}$, giving an explicit single-exponential promise gap $\ge 0.29\,\varepsilon_{\mathrm{acc}} = \Omega(2^{-\mathrm{poly}(n)})$.

### 2.3 Stage 3 — Exact Embedding into `1C-PTA` $\mathcal{P}_x$ (§5) — **SOUND**
- Strictly 1 clock $\{x\}$, valid `CC({x})` invariants $x \le d_{\max}(s)$ and guards $(x \le d) \land (x \ge d)$ ($d \ge 1$), reset $\{x\}$ on every edge in support (including $\mathsf{WIN}$ and $\mathsf{LOSE}$ self-loops of duration $1$).
- Structurally non-Zeno (every edge resets $x$ and tests $x \ge d \ge 1$) and syntactically non-deadlocking ($\mathrm{upper}(\mathsf{inv}(l_s)) = (x \ge d_{\max}(s) \land x \le d_{\max}(s))$ matches the $d_{\max}(s)$-edge, and $x := 0$ satisfies $x \le d_{\max}(l_{s'})$ for every target).
- Continuous delays are frozen to exact integers $d \in \mathbb{N}_{\ge 1}$ from every reachable state $(l_s, 0)$, and since $\mathrm{lab}(l_s, v) = \mathcal{L}(l_s)$ is clock-independent and $\mathrm{CtsDur}(\omega, i, \delta) \ge \mathrm{DiscDur}(\omega, i)$, continuous TMDP semantics $\mathcal{T}[\mathcal{P}_x]$ matches $\mathcal{T}_x$ identically. *(See Minor Remark 2 on unreachable post-lie Layer-3 boundary moves.)*

---

## 3. Verification Execution, External AST Audit & Clean-Room Cyclic-MDP Check

### 3.1 Target's [`verify.py`](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/verify.py) & Independent External AST Audit
Command:
```sh
.venv/bin/python -B -W error -u targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/verify.py
```
Exit code: `0`, `0` `__pycache__`/`.pyc`. Exact verbatim stdout (matches `TARGET.md` and `PROOF.md`):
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
Independent external AST walk confirmed exact match with `TARGET.md` claims:
```text
EXT_AST nodes=8558 imports=['ast', 'sys'] froms=[] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] consts=['NoneType', 'int', 'str'] open_lines=[35] attr_open=[]
suspicious_calls: []
```

### 3.2 Independent Zero-Shared-Code Clean-Room Check (`/tmp/audit_jurd/clean_audit.py`)
Wrote a zero-shared-code verifier using Python `fractions.Fraction` testing:
1. Irreducibility over $\mathbb{F}_2$ of $P_\ell(t) = t^{2 \cdot 3^\ell} + t^{3^\ell} + 1$ for $\ell \in \{0, 1, 2, 3\}$ ($k \in \{2, 6, 18, 54\}$, Rabin test + exhaustive divisor search up to degree $9$ for $k \le 18$).
2. 4-state carry DP for $n' = 4$ ($16$ cells) over $\mathbb{F}_{2^6}$ across all `9` shift pairs $(\delta_1, \delta_2) \in \{-1, 0, +1\}^2$ against brute-force summation.
3. **Full cyclic cost-MDP exact Bellman solver** (`B = 1787`, `G = 7`, `m = 2`, `M' = 4`) where every lying Layer-3 state is granted **four** maximal adversarial actions: (i) direct jump to $q_{\mathrm{acc}}$ ($d = G^2$), (ii) minimal-duration budget-inflation jump to $q_{\mathrm{acc}}$ ($d = 1$), (iii) cyclic loop back to Layer 1 ($d = G^2$), and (iv) negative-$\Delta N$ cyclic loop back to Layer 1 ($d = G^2 - 7$). Verified Lemma 5 at all `30,072` (YES) + `41,983` (NO) visited `(state, budget)` pairs, Lemma 6 on all lying checks, Lemma 7 killing all `24` cyclic/budget-inflating lies (`< B/M`), and Lemma 8 exact separation `opt_YES > zeta > opt_NO > B/M`.
4. Zero internal leaks and balanced `$`/`$$`/backticks across `TARGET.md`, `PROOF.md`, and `verify.py`.

Command:
```sh
.venv/bin/python -B -W error -u /tmp/audit_jurd/clean_audit.py
```
Exit code: `0`. Exact verbatim stdout:
```text
CLEAN_IRRED_OK ks=[2, 6, 18, 54]
CLEAN_CARRY_DP_OK n=4 shifts=9 exact=True
CLEAN_CYCLIC_MDP_OK B=1787 memo_yes=30072 memo_no=41983 YES>zeta>NO>B/M=EXACT
CLEAN_HYGIENE_OK leaks=0 balanced_delims=True
```

---

## 4. Non-Blocking Minor Exposition Remarks

1. **Empty input $n = 0$ in Lemma 2(2) / Lemma 3 (`PROOF.md` lines 96, 149):** For $n = 0$, cell $1$ still carries the initial head `(blank, head present, q_0)`, so the sparse support is $j \in \{1, \dots, \max(n, 1)\}$ (harmless for `EXPTIME` reductions where $n \ge 1$ is standard).
2. **Unreachable post-lie boundary transitions in Layer 3 (§4.2 item 3):** If a lying Layer-1 declaration at $i = 1$ or $i = m - 2$ causes $V$'s transition function to step onto endmarker cell $0$ or $m - 1$, defining $V$'s total transition function (or that Layer-3 edge) to keep the head at $i$ and enter $q_{\mathrm{rej}}$ with duration $G^m$ makes syntactic non-deadlocking at unreachable post-lie Layer-3 locations completely explicit.
3. **Haase–Kiefer (*ICALP 2015*, `arXiv:1409.8228v2` §2 p. 4) literal cost-process conventions:** Haase–Kiefer's cost-process model assumes `∆(t)(t, 0) = 1` on the target state $t = \mathsf{WIN}$ (Assumption (i)) and almost-sure reachability of $t$ under every scheduler (Assumption (ii)). $\mathcal{T}_x$ satisfies both immediately upon replacing `LOSE`'s self-loop by a single edge `LOSE -> (WIN, cost B + 1)` w.p. $1$ (since every non-sink action already hits `WIN` w.p. $\ge 1/M > 0$, making $t = \mathsf{WIN}$ almost surely reached under every scheduler with zero change to $\mathrm{P}^\sigma(K_C \le B)$, and every non-$t$ edge still has strictly positive cost $\ge 1$).

**Final Verdict:** **`PASS`**

---

## Pass-2 Delta Sign-Off (`2026-12-27`, Strictly Blind)

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next; strictly blind to `notes/` and `#5557`)
- **Target State Audited:** [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/TARGET.md) (`updated: "2026-12-27T01:51:58Z"`), [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/PROOF.md), [`verify.py`](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/verify.py) (untouched)
- **Pass-2 Verdict:** **`PASS`**

### Verification of All Patched Sections

1. **§5 Haase–Kiefer Cyclic Cost-MDP Corollary (`PROOF.md` lines 7, 61, 317–328; `TARGET.md` line 51) — VERIFIED SOUND:** Explicitly derives $C_x$ from $\mathcal{T}_x$ (leaving $\mathcal{T}_x$'s duration-$1$ self-loops intact for Theorem 1's `1C-PTA` embedding) via $\Delta(t, a)(t, 0) = 1$ (Assumption (i)) and $\Delta(\mathsf{LOSE}, a)(t, B+1) = 1$, proves almost-sure reachability of $t = \mathsf{WIN}$ under every scheduler via $\Pr^\sigma[\text{avoid } t \text{ for } r \text{ steps}] \le (1 - 1/M)^r \to 0$ (Assumption (ii)), proves $\mathrm{P}^\sigma(K_{C_x} \le B) = \mathrm{Prob}^\sigma_{s_0}(\mathrm{F}_{\le B}\,\mathsf{win})$ identically, and cleanly restricts positivity wording to "non-target edge costs".
2. **Boundary & Exposition Tightening (`PROOF.md` lines 18, 96, 149, 170, 181, 189, 217; `TARGET.md` line 25) — VERIFIED CLEAN:**
   - `max(n, 1)` in Lemma 2(2) and Lemma 3 cleanly covers $n = 0$ ($x = \varepsilon$).
   - Unreachable post-lie Layer-3 `#`/boundary fallback (duration $d_3 = G^m \to q_{\mathrm{rej}}$) guarantees syntactic non-deadlocking everywhere without affecting honest prefixes.
   - Explicit identification $q_{\mathrm{tag}} := D_{\mathrm{tag}, 0}$ removes any entry-step ambiguity.
   - Lemma 6 slack explicitly tightened to $K_s + 2 \le 4(T - 1) + 2 = 4T - 2 < 5T$ ($T \ge 1$).
   - §1 Haase–Kiefer Theorem 8 wording accurately reflects full Boolean combinations of atomic inequalities (including punctual $K_C = T$).
   - `TARGET.md` line 25 accurately records both PDF p. 28 `CC BY-ND 2.0` and Episciences/Crossref `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.
3. **[`verify.py`](file:///Users/kolin/Documents/open-math/targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/verify.py) & Hygiene — VERIFIED ZERO REGRESSIONS:**
   - Re-ran `.venv/bin/python -B -W error -u targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/verify.py`: exit `0`, `AST_SELF_AUDIT=PASS nodes=8558 imports=['ast', 'sys'] bad=[]`, `ALL_EXPTIME_REDUCTION_CHECKS_PASSED`, `0` `__pycache__`/`.pyc`.
   - Zero internal leaks and balanced delimiters (`TARGET.md`: `$$=2, $=78, `=118`; `PROOF.md`: `$$=74, $=1962, `=158`).

**Final Pass-2 Sign-Off Verdict:** **`PASS`**
