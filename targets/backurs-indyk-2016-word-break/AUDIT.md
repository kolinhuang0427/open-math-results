# Blind Adversarial Audit — `targets/backurs-indyk-2016-word-break`

**Auditor:** `audit-2` (blind audit; inspected only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-1.md`, and primary arXiv sources `1611.00918v2`, `2311.10204v2`, `2612.28350v1`, `2307.07970v2`).
**Round 1 Verdict:** `FAIL — REPAIRABLE` (core breakthrough & all 25 exponent derivations sound; 4 required repairs + 5 minor hygiene items).
**Round 2 Verdict:** **`PASS`** (all 4 required repairs and all 5 minor hygiene items verified cleanly in both `PROOF.md` and `verify.py`; zero-float AST-clean `verify.py` exits `0` with `PASS`).

---

## Round 2 Verification Addendum

All four required repairs and all five minor hygiene items from Round 1 were cleanly resolved by `attack-10` and independently verified line-by-line:
1. **Hitting-set domain for `start = m` (`PROOF.md` L194, L237–238; `verify.py` L886–894, L1309–1338):** $R$ is now independently sampled on $[(k_0 - 2)M, N)$ (with $k_0 \ge 4$, covering $[kM - 2q_{\mathrm{hi}}, kM) \subseteq B_{k-2} \cup B_{k-1}$ for every active $k \ge k_0$, including $k = k_0$ when $\mathrm{start} = m$), with explicit $(K + 2)m^{-18} \le m^{-15}$ Chernoff union bound and no extra backward columns in $Y_k$. `verify.py` directly asserts $j \ge (k_0 - 2)M$ and $j \in R \Rightarrow i \in H_k$ for every Tier-1 edge across all 140 cases (including all 20 windowed `start_pos > 0` tests).
2. **Lemma 4.3 deduplication, pivot domain, and clamping (`PROOF.md` L134–153; `verify.py` L547–595):** Restricts $B := \{0, \dots, \ell' - 3\}$ (keeping every $W_{b_0}$ strictly in bounds, with $|B| < \ell'$ propagated cleanly through $A, T$ and $\Pr[|E_{\mathrm{rem}}| \ge \ell'\Theta_{\mathrm{stop}}] \le \Pr[|E_{\mathrm{rem}}| \ge |B|\Theta_{\mathrm{stop}}] < m^{-25}$); replaces the broken 1D array by an injective size-$2N$ global timestamp array indexed by $b_1 \cdot (2q') + (\Delta + q') \in [0, 2N)$ initialized once in $O(N)$; and explicitly clamps $[u_L, u_R) \subseteq [b_1 q' + \max(0, -\Delta), \min((b_1 + o + 1)q' - 1, (b_1 + 3)q' - \Delta))$ (verified for all shared words $(j_1, i_1)$ at L146).
3. **§7 item 3 chain inequality & boundary alignment (`PROOF.md` L307–316; `verify.py` L192–256):** Restricted to $\omega' \in (2, 3), \alpha' \in (0, 1)$ matching Theorem 1.1 and Lemma 6.2 L217; L312 repaired to $\le 1 - \gamma + 5.1 t_e + 12\delta \le 1 - 0.49\gamma + 0.012\gamma^2 < 1 - 0.47\gamma < 1$; every intermediate inequality asserted in exact `Fraction` arithmetic across 56 extreme corners including $(54/25, 17/20)$.
4. **Deterministic $O(n)$ witness reconstruction (`PROOF.md` L37, L261; `verify.py` L1345–1390, L1469–1506):** Global reversed trie $\mathcal{T}_{\mathrm{rev}}$ ($O(m)$ expected build) + first-insertion dyadic scale $\mathrm{scale}[i]$ (and $\mathrm{long\_scale}[i]$ for $T_{\mathrm{long}}$) reconstructs a valid witness partition in $\sum (2 \cdot \mathrm{scale}[i] - 1) < 2n = O(n)$ worst-case steps across every regime (including $m^2$-windowing), verified on all 99/99 YES instances in `verify.py`.
5. **All 5 minor hygiene items verified:** explicit $\varepsilon_2 \ge 2 t_e$ constraint (L69, L186; `verify.py` L124, L216); deterministic zero-deduplication Lemma 4.1(2) emitting iff $a' > x_t - g$ (L109–110; `verify.py` L339–342 asserts `len(emitted) == len(out)`); explicit $S_v$ definition (L230); clarified §7 table caption (L267); and `verify.py` AST check enforces zero floats and `Fraction(...)`-only `/` (independently confirmed: `floats: []`, `calls: []`, all 5 `ast.Div` nodes are `Fraction(1, 1) / ...`).

Re-ran `.venv/bin/python -W error -u targets/backurs-indyk-2016-word-break/verify.py` → exit `0`, `PASS`. Ready for Gate 3 independent pre-publication novelty check (`watch-3`).

---

## Round 1 Audit Record (Archived)

---

## Executive Assessment

The **core algorithmic breakthrough and exponent architecture are mathematically sound**: the regime reduction (§2), Fine–Wilf run peeling and LCE-grid run finder (Lemma 4.1), 10-Anchor Constant-Anchor Lemma (Lemma 4.2), Cauchy–Schwarz + Jensen + Markov pivot progress (Lemma 4.3), exact $u_{\mathrm{eff}}$-based uncovered enumeration (Lemma 4.4), 3-way periodic-run split (§5.1), macro-block reachability decomposition (Lemma 6.1), rectangular transitive closure (Lemma 6.2), synchronized backward pass (`lem:sample-ancestors`), forward `lem:complete` with $C_g$-grouping and Hölder/$c$-blocking, and all 25 asymptotic exponent bounds in §7 hold up under independent re-derivation and exact rational verification (`verify.py` passes with zero floating-point arithmetic, and all 50 rounded decimal upper bounds in the §7 table are exact).

However, the written proof contains **four concrete mathematical / algorithmic gaps** (two major, two moderate) plus minor hygiene issues that must be patched before `PASS`:

---

## Required Repairs

### 1. [MAJOR] Broken hitting-set probability guarantee in the `start = m` windowed regime (`PROOF.md` L194, L234, L237–238, L257)
- **What is written:**
  - L194 samples the hitting set $R$ **only** from $[m', N)$ (*"Independently include every vertex $v \in [m', N)$ into the hitting set $R$ with probability $p_{\mathrm{samp}} := q^{r_e - 1}$"*).
  - L237 computes $H_k$ from $(R \cap T \cap B_k) \cup (R \cap T \cap [kM - 2q_{\mathrm{hi}}, kM))$, and L238 asserts: *"Since each vertex enters $R$ independently with probability $q^{r_e - 1}$, any heavy $(i, q', o)$ misses $H_k$ with probability $\le (1 - q^{r_e - 1})^{20 q^{1 - r_e} \ln m} \le m^{-20}$."*
  - L257 invokes this exact claim (*"Whenever every heavy vertex lies in $H_k$ (probability $\ge 1 - m^{-15}$)"*) to bound the Las Vegas scan-budget fallback probability.
- **Why it fails:** In the long-text windowed regime (§2 item 4, $\mathrm{start} = m$), $m' = k_0 M$ has a non-empty finalized prefix $T \cap [m' - 2q_{\mathrm{hi}}, m')$. At the first active macro-block $k = k_0$ ($B_{k_0} = [m', m' + M)$), every vertex $i \in [m', m' + b_0)$ has **100%** of its $E_{q'}$ ($q' \in [b_0, q_{\mathrm{hi}}/2]$) in-neighbors strictly in $[m' - 2q', m')$, outside $[m', N)$. Because $R \cap [m' - 2q_{\mathrm{hi}}, m') = \emptyset$ deterministically under L194, every heavy $(i, q', o)$ with $i \in [m', m' + b_0)$ misses $H_{k_0}$ with **probability $1$** (not $\le m^{-20}$). Note that L234(ii) adds endpoints to $T$, *not* to $H_{k_0}$, so `lem:complete` (L240, L247) still includes those vertices in $I_{b+o} \setminus H_{k_0}$ and scans $\mathcal{L}_j^{(k_0)}$ for $j \in T \cap [m' - 2q_{\mathrm{hi}}, m')$. (Notice `verify.py` L832–835 replicates L194 by sampling `R` only on `range(k0, k_end)` and only checks correctness of `T`, never the hitting guarantee.)
- **Clean repair (either option works):**
  - **(a)** In L194, sample $R$ independently on $[\max(0, m' - 2q_{\mathrm{hi}}), N)$ (vertices in $[m' - 2q_{\mathrm{hi}}, m')$ already have known membership in $T = p_L + T_{\mathrm{init}}$, so they need no backward columns in $Y_k$; by Chernoff, $|R \cap [m' - 2q_{\mathrm{hi}}, m')| \le r_{\mathrm{macro}}$ with probability $\ge 1 - m^{-15}$, adding $O(r_{\mathrm{macro}} q_{\mathrm{hi}})$ to L237 and making L238 literally true); **or**
  - **(b)** For $k = k_0$ when $\mathrm{start} = m$, mark all vertices in $B_{k_0}$ reached by L234(ii) directly into $H_{k_0}$ and skip L247 for $k = k_0$ (since L234(ii) has already evaluated all $E_{<4M}$-jumps from $[m' - 4M, m') \cap T$ into $B_{k_0}$, only Tier-1 edges starting inside $B_{k_0}$ remain, all of whose tails lie in $[m', N)$).
  - Sync `verify.py` (`L832–835` or `L1108–1164`) to match the chosen fix.

### 2. [MAJOR] Broken 1D timestamp deduplication and out-of-bounds indexing in Lemma 4.3 (`PROOF.md` L134–138)
- **(2a) Timestamp array collides across different blocks $b_1$ (L136):** L136 checks whether $(b_1, \Delta)$ has already been processed in the current pivot round *"in $O(1)$ via a timestamp array of size $2q'$ indexed by $\Delta + q'$"*. Because suffix-array occurrences $x$ are visited in lexicographic order across *distinct* blocks $b_1$, any two distinct blocks $b_1 \neq b_1'$ sharing the same shift $\Delta$ (e.g., two copies of $W_{b_0}$ at $b_1 = 0$ and $b_1 = 3$ with $\Delta = 0$) hash to the exact same slot $\Delta + q'$, causing the second block's valid rectangle to be **dropped** and breaking the $\ge g(b_0)$ coverage claim at L146. (Note `verify.py` L744 avoids this bug by using a 2D set `seen_bd` keyed by `(b1, delta)`.)
  - *Repair:* Either use a global size-$2N$ timestamp array indexed by $(b_1, \Delta + q')$ initialized once in $O(N)$ time across all rounds of scale $q'$ (absorbed by Lemma 4.1(2)/4.4), or group the $O(N/p_{\max})$ candidate pairs $(b_1, \Delta)$ of the round by $b_1$ via a size-$\ell'$ timestamped active-block list and deduplicate $\Delta$ per active $b_1$ with the size-$2q'$ timestamp array.
- **(2b) Pivot window $W_{b_0}$ out of bounds (L134–135):** L134 samples $b_0 \sim \mathrm{Unif}(\{0, \dots, \ell' - 1\})$, and L135 evaluates $W_{b_0} = s'[b_0 q' \dots (b_0 + 3)q' - 1]$, which indexes past $N = \ell' q'$ when $b_0 \in \{\ell' - 2, \ell' - 1\}$. Since $p_R \ge 8M \ge 4q'$, blocks $\ell' - 2, \ell' - 1$ lie entirely inside sentinel padding `#` and carry no edges. Either sample $b_0 \sim \mathrm{Unif}(B)$ with $B = \{0, \dots, \ell' - 3\}$ (updating $\ell'$ accordingly in L140–153), or explicitly note that $b_0 \in \{\ell' - 2, \ell' - 1\}$ is a no-op round with $g(b_0) = 0$.
- **(2c) Missing $W_{b_0}$-range clamping on $[u_L, u_R)$ (L138):** L138 restricts $[u_L, u_R) \subseteq [b_1 q', (b_1 + o + 1)q' - 1)$ without explicitly clamping the shifted endpoints $u_L - b_1 q' + \Delta \ge 0$ and $u_R - b_1 q' + \Delta \le 3q'$, which is required when $\Delta \neq 0$ so that $W_{b_0}[\cdot]$ and the $(3q'+1) \times (3q'+1)$ matrix $M_a$ stay in bounds (`verify.py` L770–774 explicitly performs this clamping, and every shared edge $(j_1, i_1)$ automatically satisfies it since $j_0 - b_0 q' \ge 0$ and $i_0 - b_0 q' < 3q'$). Add the explicit bounds $u_L \ge b_1 q' + \max(0, -\Delta)$ and $u_R \le \min((b_1 + o + 1)q' - 1, (b_1 + 3)q' - \Delta)$.

### 3. [MODERATE] False intermediate inequality and boundary mismatch in §7 item 3 (`PROOF.md` L305, L310 vs Lemma 6.2 L217)
- **(3a) False chain inequality at L310:** L310 claims that for every $\gamma \in (0, 1]$ and $\alpha' \in (0, 1]$,
  $$\text{Terms 05–08} \;\le\; 1 - \gamma + 5.1 t_e + 12\delta \;\le\; 1 - 0.48\gamma \;<\; 1.$$
  When $\gamma > 5/6$ and $\alpha' \ge \gamma$, we have $t_e = \gamma/10$ and $\delta = \gamma^2/1000$, so
  $$1 - \gamma + 5.1 t_e + 12\delta \;=\; 1 - 0.49\gamma + 0.012\gamma^2 \;>\; 1 - 0.48\gamma.$$
  *Explicit rational counterexample:* at $\omega' = 54/25$ ($\gamma = 21/25 = 0.84$) and $\alpha' = 17/20$, $1 - \gamma + 5.1 t_e + 12\delta = \frac{186521}{312500} = 0.5968672 > 0.5968 = \frac{373}{625} = 1 - 0.48\gamma$ (and at $\gamma = \alpha' = 1$, $0.522 > 0.52$). Note $1 - 0.49\gamma + 0.012\gamma^2 \le 1 - 0.478\gamma < 1 - 0.47\gamma < 1$, so replacing `0.48` by `0.47` repairs L310 immediately (all actual Terms 05–08 remain strictly $< 1$).
- **(3b) Boundary $\omega' = 2, \alpha' = 1$ mismatch (L305 vs L217):** L305 states $\omega' \in [2, 3)$ and $\alpha' \in (0, 1]$, whereas Lemma 6.2 Case 3 (L217) sums $2^j \cdot O(k N_j^{\omega' - 1}) = O(N k N_j^{\omega' - 2})$ geometrically (which requires $\omega' > 2$; at $\omega' = 2$ it yields an extra $\log k$ factor) and invokes $0 < \alpha' < 1$. Because Theorem 1.1 (L29) specifies $\omega' > \omega \ge 2$ and $\alpha' < \alpha \le 1$, restricting L305 to $\omega' \in (2, 3)$ and $\alpha' \in (0, 1)$ makes Lemma 6.2 and §7 item 3 completely consistent.

### 4. [MODERATE] Unproved witness-reconstruction claim in Theorem 1.1 (`PROOF.md` L37)
- Theorem 1.1 (L37) claims: *"(and can reconstruct a witness partition in the same time)"*, yet witness reconstruction is never proved or discussed anywhere in §§2–7. Because vertices are inserted into $T$ via Boolean FFT sumsets (`BGL17` `Jump-Query` for $D_{\mathrm{upmid}} \cup D_{\mathrm{long}}$ and L254 periodic-run FFTs), witness reconstruction is not automatic from $T$ alone.
- *Repair:* Either drop the unproved parenthetical from Theorem 1.1, or add a concise proof: whenever a vertex $i$ is first added to $T$ at scale $q'$, record $\mathrm{scale}[i] := q'$ and the reversed-trie node pointer $v(q', i)$ into the global $O(m)$-size trie $\cT_{q'}$; in the YES case, trace backward from $n$ to $0$ by walking $m_u$ pointers up from $v(\mathrm{scale}[i], i)$ until the first marked ancestor with $j := i - \mathrm{depth}(u) \in T$ (at most $\mathrm{scale}[i] \le i - j$ steps per witness word, telescoping to $O(n)$ deterministic reconstruction time even in the $m^2$-windowed regime!).

---

## Minor Precision & Hygiene Items (Fix in the Same Pass)

1. **Missing side constraint $\varepsilon_2 \ge 2 t_e$ (`PROOF.md` L69, L186):** At $q' = 2M$, $T'_{\mathrm{up2}} = L \lceil 2 c_{\max}^2 |D_{q'}| / (q' q^{1-\varepsilon_2}) \rceil = \tilde{O}(q^{2+\varepsilon_2}/(q')^2)$ requires $q^{2+\varepsilon_2}/M^2 = \Omega(1)$, i.e., $\varepsilon_2 \ge 2 t_e$. This already holds strictly for all parameter sets in §7 (`WXXZ24`, Strassen+Coppersmith, `openai/math #379`, and §7(3) where $\varepsilon_2 = 2.6 t_e$); list $\varepsilon_2 \ge 2 t_e$ explicitly in §3 L69 (and assert it in `verify.py`).
2. **Lemma 4.1(2) deterministic $O(N p_{\max}/q')$ deduplication (`PROOF.md` L102, L110):** L102 states *deterministic* $O(N p_{\max}/q') = O(N)$ time, while L110 deduplicates via a hash table (randomized) or sorting $O(N/q')$ runs ($O((N/q')\log N)$, which can exceed $O(N p_{\max}/q')$ when $p_{\max} < \log N$). Emitting a kept run at $x_t$ iff $a' > x_t - g$ outputs every maximal run uniquely at its first grid point $t = \lceil a'/g \rceil$, achieving true deterministic $O(N p_{\max}/q')$ with zero deduplication.
3. **Undefined shorthand $S_v$ (`PROOF.md` L237) and Chernoff union bound (`PROOF.md` L194):** Explicitly define $S_v := \{w \in I_k : Y_k[w, v] = 1\}$ at L230/L237, and note at L194 that $\exp(-q^{r_e + t_e}/3) \le m^{-18}$ yields $\le m^{-15}$ *after* union-bounding over all $K \le O(m^2)$ active macro-blocks (matching L259).
4. **§7 Table normalization caption (`PROOF.md` L265):** Replace *"normalized by $n q$ for the 18 $n$-dependent terms, and by $m = q^3$ for the 7 $m$-dependent terms"* with *"reporting the $q$-exponent $\beta$ in $\tilde{O}(n q^\beta)$ (strictly $< 1$ to beat $n q$) for Terms 01–18, and in $\tilde{O}(q^\beta)$ (strictly $< 3$ to beat $m = q^3$) for Terms 19–25"* (matching L300/L304/L314 and clarifying why Terms 17–18 are negative).
5. **`verify.py` minor cleanup:** Fix docstring typos (`12-anchor` → `10-anchor` at L23; `120` → `140` at L29), check the repaired §7(3) intermediate chain bounds explicitly in `verify_all_exponents()`, and ensure `assert_zero_floats_in_self()` checks that `ast.Div` is never applied to raw ints producing floats (verified manually: all 12 `ast.Div` nodes currently operate on `Fraction`, zero floats).

---

## Verification Executed

- Re-ran `.venv/bin/python targets/backurs-indyk-2016-word-break/verify.py` → exit `0`, `PASS`.
- AST inspection of `verify.py`: zero float constants, zero `float` calls; all 12 `ast.Div` nodes operate on `Fraction`.
- Independent exact-`Fraction` audit script verified:
  - All 25 asymptotic exponent derivations from §§3–6 and all 50 rounded upper bounds in `PROOF.md` L269–294 (`WXXZ24` max $n q$-exp $= 499/500$, max $m$-exp $= 1850803/625000$; Strassen+Coppersmith max $n q$-exp $= 19997/20000$, max $m$-exp $= 3729/1250$; unrefereed `#379` max $n q$-exp $= 997/1000$, max $m$-exp $= 587/200$).
  - Exact counterexamples confirming Gaps 1, 2a, and 3a.
- Verified exact verbatim problem statement and model against primary arXiv sources `1611.00918v2` (`wordbreakupper.tex`), `2311.10204v2` (`final-theoretics.tex`), `2612.28350v1` (`main.tex`), and `2307.07970v2` (`result_table.tex`).
