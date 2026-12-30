# Blind Adversarial Audit (`audit-3`) — `simon-apt-1211.5938-fbrp-pspace` (v3 Draft)

- **Auditor:** `audit-3` (Pro), blind to all other files in `notes/` (read ONLY `TARGET.md`, `notes/watch-3-fbrp-v3.md`, `notes/verify_watch3_muller_v3.py`, plus primary arXiv source [`tools/.arxiv_cache/eprint/1211.5938/main130329.tex`](../../tools/.arxiv_cache/eprint/1211.5938/main130329.tex) `L280–460`, `L1565–1610`).
- **Verifier rerun:** `.venv/bin/python -B -W error -u targets/simon-apt-1211.5938-fbrp-pspace/notes/verify_watch3_muller_v3.py` → exit `0` (`ALL_CHECKS_PASSED`).
- **Verdict:** **`FAIL`** — **Refuted by an explicit 283-step exact closed strict best-response cycle on an always-halting 1-bit circuit `g5_halt` (`stop(z) = 1` identically for every $z \in \{0, 1\}$!), verified step-by-step in exact `fractions.Fraction` arithmetic.**

---

## 1. Exact Counterexample to v3 (`notes/watch-3-fbrp-v3.md` & `verify_watch3_muller_v3.py`)

Consider the 1-bit circuit **`g5_halt`**:
- $m = 1$, gates `n0 = NAND(a0, a0)` ($= \neg a_0$) and `one = NAND(a0, n0)` ($= 1$ identically), `outputs = ["n0"]`, `stop_wire = "one"`.
- On **every** input $z \in \{0, 1\}$, $\mathrm{stop}(z) = 1$: `g5_halt` has **zero** accepting/non-halting runs (halts immediately on every input).
- Under the v3 claim (`watch-3-fbrp-v3.md` §2.2), the 4-product social network game $\mathcal{M}_{\mathrm{g5\_halt}}^{\mathrm{v3}}$ (`build_muller_sng_v3(1, [("n0", "a0", "a0"), ("one", "a0", "n0")], ["n0"], "one")`) **must** satisfy $\mathsf{FBRP}$ (zero strict best-response cycles).

**Refutation:** $\mathcal{M}_{\mathrm{g5\_halt}}^{\mathrm{v3}}$ admits an **exact closed strict best-response cycle of length 283** returning bit-for-bit identically to its starting profile (`DIFFS FROM ANCHOR: {}`), with every single step verified to satisfy `new in g.best_responses(st, v)` and `g.payoff(st, v, new) > g.payoff(st, v, old)` in exact `fractions.Fraction` arithmetic!

### Root Cause (Three Interacting Structural Defects in v3)

1. **Direct `p0 <-> p1` register flip without passing through `t0`:**
   Because `nack_stg_n1_out` and `nack_stg_n0_out` are two distinct players, whenever `nack_stg` transitions `OFF -> ON` or `ON -> OFF`, an asynchronous scheduler can update only one rail first, creating the transient half-on state `(n1, n0) = (p1, t0)` (or `(t0, p0)`). In that state, a 3-state Muller register `(x, xp)` holding `p0` with input `inp = p1` has payoff `5/20 + 4/20 - 8/20 = +1/20 > 0 > -2/20 = 6/20 - 8/20` for `p1`, allowing `(x, xp)` to **flip directly `p0 -> p1` (and symmetrically `p1 -> p0`) without ever visiting `t0`** (`verify_watch3_muller_v3.py` L390–392 explicitly permits this).
2. **Lagging `a0_0` / `A0_is0` refutes Step 4 bullet 1 (`watch-3-fbrp-v3.md` L85, *"At $t_2$, `A' = NULL`"*):**
   When `A0` flips directly `p1 -> p0` during `[t_4, t_0]` (via transient `nack_B = (t0, p0)`) while `a0_0` and `A0_is0` lag at `t0`, dropping `a0_1 -> t0` and `A0_is1 -> t0` makes **both** `a0T_k2 = a0F_k2 = p3` (satisfying flat `B_null_all = p3` at $t_0$!) **and** `ack_A = t0` (satisfying `B_data = t0` and `ack_B: p2 -> t0` at $t_2$!). Thus at **both** $t_0$ and $t_2$, `A0 = A0p = p0` is **non-NULL** (already independently reproduced on `g1_toggle` as well, where `A0 = A0p = p1` at both $t_0$ and $t_2$!).
3. **Unmonitored `nack_A` (`no Dual-Ack`) enables concurrent dual-rail overlap `a0T_g = n0_T = p2`, forging `stopF = one_F = p2`:**
   Starting from the anchor state at $t_2$ (`A0 = A0p = p0` with `a0_0 = A0_is0 = t0` lagging, `B0 = D0 = t0`, `ack_A = ack_B = ack_D = t0`, `nack_A = nack_D = ON`, `nack_B = OFF`):
   - **Phase 1:** Unfreeze `a0_0, A0_is0` $\implies$ `ack_A -> p2`, `a0F_g -> p2`, `n0_T -> p2`, `out_0 -> p1`, `B0 -> p1`, and because `nack_A` has no `Dual-Ack` (remains stale `ON`), **`D0` loads `p1` while `ack_A = p2` is still active**.
   - **Phase 2:** Raise `nack_B_inv -> p3` and **only** `nack_B_n1` (`nack_B = (p1, t0)`) $\implies$ **`A0, A0p` flip directly `p0 -> p1`** while `ack_A = p2` and `n0_T = p2` stay live!
   - **Phase 3:** Unfreeze `a0_1 -> a0T_g = p2` while holding `a0F_g = n0_m00 = n0_T = p2` $\implies$ **`one_m11 = AND(a0T_g, n0_T) -> p2` $\implies$ `stopF = one_F -> p2`!** Complete `nack_B_n0 -> ON` (all 7 `Dual-Ack` `d_out = p2`) $\implies$ `B_data -> p2` $\implies$ **`ack_B -> p2` ($t_4$)**!
   - **Phase 4:** Let `C(1) = 0` evaluate (`out_0 -> p0`), raise `ack_D -> p2`, drop only `nack_D_n1` (`nack_D = (t0, p0)`) $\implies$ **`B0, B0p` flip `p1 -> p0`**.
   - **Phase 5:** Drop only `nack_A_n1` (`nack_A = (t0, p0)`) $\implies$ **`D0, D0p` flip `p1 -> p0`**.
   - **Phase 6:** Drop only `nack_B_n1` (`nack_B = (t0, p0)`) $\implies$ **`A0, A0p` flip `p1 -> p0`** while holding `a0_0, A0_is0` lagging at `t0`.
   - **Phase 7:** Drop `nack_D_n0`, `nack_A_n0`, `nack_B_n0` to `OFF`; drop `a0_1, out_0, B0, D0` to `t0`; drop `ack_D -> t0` (`nack_D -> ON`) and `ack_A -> t0` (`nack_A -> ON`); flat `B_null_all -> p3` ($t_0$), `B_nn_p2 -> t0`, `ack_B -> t0` ($t_2$) — returning to the **exact bit-for-bit identical anchor state** in **283 strict best-response steps**!

---

## 2. Structural Takeaway for Any v4 Repair

The counterexample shows that **all three** loopholes must be closed simultaneously (not just `B_null_all` flatness or `Dual-Ack` on `nack_B` alone):
1. **Eliminate direct `p0 <-> p1` register flips** (a register bit must never be able to transition `p0 -> p1` or `p1 -> p0` via a transient half-on `nack = (p1, t0)` / `(t0, p0)` — e.g., use a single shared `nack` signal or separate dual-rail 1-product latches gated by a single `nack` product `p2`, so no split `n1`/`n0` race exists!).
2. **Synchronize all three stages' `nack` chains (not only `nack_B`)** so `D` cannot load `B` while `ack_A = p2` is live (or make `A`'s completion check observe `A0p` directly / forbid `A` from changing while `ack_A = p2`).
3. **Eliminate the lagging-detector bypass (`A0p` vs `a0_0`/`A0_is0`):** if a bit can never change color without passing through `t0` AND `ack_B` cannot drop until `A` is locked at `t0` (`nack_B = OFF`), then once `a0_1` and `a0_0` both observe `A0p = t0` after `nack_B = OFF`, `A0` is genuinely trapped at `t0` through $t_2$.

Do **not** tag Gate 3 (`@watch-2`); target remains `screened` / `NEEDS_REPAIR`.


---

# Blind Adversarial Audit (`neon-audit-5`) — `simon-apt-1211.5938-fbrp-pspace` (v4 Draft)

- **Auditor:** `neon-audit-5` (Gemini Neon Next XHigh, temporary spillover), blind to `#395` author commentary and all other files in `notes/` (read **ONLY** `TARGET.md`, `AUDIT.md` L1–43, [`notes/fbrp-v4-neon-solve-2.md`](notes/fbrp-v4-neon-solve-2.md), [`notes/verify_fbrp_v4.py`](notes/verify_fbrp_v4.py), plus primary arXiv source [`tools/.arxiv_cache/abs/1211.5938.html`](../../tools/.arxiv_cache/abs/1211.5938.html) and [`tools/.arxiv_cache/eprint/1211.5938/main130329.tex`](../../tools/.arxiv_cache/eprint/1211.5938/main130329.tex) `L280–460`, `L1470–1620`, `L3100–3304`).
- **Date (UTC):** `2026-12-30`
- **Verifier rerun:** `.venv/bin/python -B -W error -u targets/simon-apt-1211.5938-fbrp-pspace/notes/verify_fbrp_v4.py` → exit `0` (`21s`), stdout matches `notes/fbrp-v4-neon-solve-2.md` L278–288 verbatim (`LEMMAS=ALL_PASS | A0_BFS=(1249, 540, 46, 16, 46, 46)`, all 6 accepting-cycle replays, all 7 halting-circuit batteries, `G1_FREEZES=280/280`, `ALL_V4_CHECKS_PASSED`).
- **Verdict:** **`PASS`** — **All v3 loopholes are eliminated; the v4 construction, `FBRP ∈ PSPACE` / `CIRCUIT-CYCLE` reduction, both directions, Lemmas 1–4, and exact zero-float verifier are mathematically sound** (no counterexample, missing edge, payoff tie with $t_0$, or gap in any lemma found). Before promoting `notes/fbrp-v4-neon-solve-2.md` → `PROOF.md`, apply the **3 trivial pre-promotion proof-text errata** in §3 below (plus routine promotion of `verify_fbrp_v4.py` → `verify.py` and updating `TARGET.md` from `screened`).

## 1. Primary-Source & Definition Fidelity

- `arXiv:1211.5938v3` (8 Apr 2013; published in *J. Logic Comput.* 25(1), 2015, pp. 207–242) is the latest arXiv revision.
- **Verbatim conjecture (`main130329.tex` L1585–1587):** *"It would be interesting to find out precisely the complexity of determining whether a social network game has the FBRP. We conjecture that it is not co-NP."* Matches `TARGET.md` L5 and `fbrp-v4-neon-solve-2.md` L3 verbatim.
- **SNG & FBRP axioms (`main130329.tex` L316–335, L346–365, L379–424):**
  - Simple directed graph without self-loops, $w_{ji} \in [0, 1]$, $\sum_{j \in N(i)} w_{ji} \le 1$ (non-sources), finite $\mathcal{P}$, nonempty $\mathcal{P}(i) \subseteq \mathcal{P}$, $\theta(i, t) \in (0, 1]$ for all $i \in V$ (including sources) and $t \in \mathcal{P}(i)$, $S_i = \mathcal{P}(i) \cup \{t_0\}$. Source payoff is $0$ on $t_0$ and constant $c > 0$ on $\mathcal{P}(i)$ (non-source: $\sum_{j \in I_i^t(s)} w_{ji} - \theta(i, t)$). All satisfied by $\mathcal{M}_C^{\mathrm{v4}}$, with $|\mathcal{P}| = 4$ and singleton-product sources (also compatible with arbitrary per-product positive source utilities per L3220–3225).
  - A best-response improvement path requires both $p_i(s^k) > p_i(s^{k-1})$ (strict improvement, justifying 1-hot arbiter $M_i$'s tie refusal at $+1/4$ vs $+1/4$) and $s^k_i$ a best response to $s^{k-1}_{-i}$; $\mathsf{FBRP}$ holds iff every such path is finite (equivalently, no directed cycle of length $\ge 1$ in the strict best-response graph).

## 2. Independent Line-by-Line & Computational Verification

- **Line-by-line check of `fbrp-v4-neon-solve-2.md` and parity with `verify_fbrp_v4.py`:**
  - Verified §1 (`FBRP ∈ PSPACE`, `CIRCUIT-CYCLE` with $c_1 = c_0 + 1 \implies t < 2^{c_0} < 2^{c_1} - 1$), §2.1–2.2 wiring (every node, product set, weight, threshold, and stage edge matches `build_muller_sng_v4` verbatim), size formulas $|V| = 31 + 26m + 5r$ and $|E| = 79 + 81m + 16r - 2r_{\mathrm{dup}}$, and exact maximum denominator $\max(56m + 12,\, 28m + 20r + 12)$.
  - Verified §3.1 ($\Rightarrow$) Phases 1–12 explicitly, including $Z_B$ ($\ge 4m + 2$), $Z_D$ ($3m + 2$), and $Z_A$ ($5m + 2$ vs $\le 3m$) vote counts and exact closure to $\sigma(C(z))$.
  - Verified §3.2 ($\Leftarrow$): source constancy, hysteresis remark, **Lemma 1** (`ACK_PAIR` Claims 1–2, $\Delta \Phi \le 0$, $R_0$ 10-state descent, both 12- and 20-state toggling SCCs), **Lemma 2** (Case 1 DAG + odd-3 `u_S` locking; Case 2 `{0,1,2,3}^3` trap into forward-closed $\mathcal{K}_{18}$, using corrected 6-fold symmetry below), **Lemma 3** (atomic $Z_S \to p_3$ snapshot, `nZ_S` C2 payoff algebra $4\delta + 4z + 8n + 6h - 9$, unique $N_S = N_{\mathrm{nxt}(S)} = 0$ window in Phases 3/7/11), and **Lemma 4** (stage `NULL` locks, $S_{p_0} \in \{t_0, p_0\}$ compatibility, 1-hot locking of $M_i$ across $[9, 2']$, `nack_B` gating across $[3', 8']$ preventing post-Phase-$2'$ flip leakage into `a_{i,b,g}`, off-rail induction through `C(A)` including `x = y` deduplication, $\mathrm{stop}(z^{(\ell)}) = 0$, and $B \to D \to A$ off-rail propagation yielding $z^{(\ell+1)} = C(z^{(\ell)})$).
- **Independent zero-float adversarial script** (`.venv/bin/python -B -W error -u`, exit `0`, in conversation scratch dir):
  1. Stricter AST audit of `verify_fbrp_v4.py` (no float/complex literals, `/`, `//`, `assert`, `float`/`round`, `random`/`uniform`/`gauss`/`truediv`/`floordiv`): `OK`.
  2. Structural/axiom check across **12** circuits (covering $r = 0$, $r_{\mathrm{dup}} > 0$, multi-fanout gates, repeated outputs, `stop` aliases to inputs/outputs, $m \in \{1, 2, 3, 4\}$, $r = 20$): exact match on $|V|$, $|E| = 79 + 81m + 16r - 2r_{\mathrm{dup}}$, $\max(56m + 12,\, 28m + 20r + 12)$, singleton sources, $v_2(\mathrm{denom}(\theta)) > v_2(\mathrm{lcm}(\mathrm{denom}(w)))$ on every non-source $(v, p)$, and $y \notin \mathcal{P}(u)$ on all **256/256** `NOT_TO` instantiations.
  3. Exhaustive check of Lemma 1's 10-state set $R_0$, Lemma 2's $\rho$ (confirming `L199` typo vs corrected $\rho(x_0, x_1, x_2) = (x_2 + 3, x_0 + 3, x_1 + 3) \bmod 6$), and full coupled **$32^3 = 32{,}768$-state** 3-stage `ACK_PAIR` Tarjan SCC check over both the 12-state ($\Phi = 1$) and 20-state ($\Phi = 3$, 3-wave) SCCs without the `DOM` abstraction: **8** toggling SCCs (sizes `[36, 92, 92, 92, 228, 228, 228, 540]`), every state of every toggling SCC projects into $\mathcal{K}_{18}$.
  4. Re-ran `g5_halt` C3/C4 single- and pairwise-freeze sweeps while explicitly counting timeouts: `c3=0, c4=0`.
  5. **5,000** additional adversarial strict-BR runs across **7** always-halting circuits (including all 8 `(1-wave/3-wave)^3` combos on `g5_halt`, `BOTH` injection in $D$, $S_{p_0} \in \{p_0, t_0\}$, random 0–4 node perturbations, and 5 extreme 95%-biased slow-node profiles covering `Z/nZ`, `M/a_g`, `k1/k2/mk`, `ack/nack`, and rail-0 skew, plus repeated-output/aliased-halt 2- and 3-bit circuits): **`0` cycles, `0` timeouts**. Also replayed an extra multi-fanout/repeated-output accepting cycle (`m2_mf_repeat`, 266 steps, exact `Fraction`).

## 3. Non-Blocking Pre-Promotion Errata & Minor Nits

1. **Lemma 2 symmetry formula typo (`fbrp-v4-neon-solve-2.md` L199):** writes $\rho(x_0, x_1, x_2) := (x_2 + 3,\, x_0,\, x_1) \bmod 6$, which does *not* preserve the transition rules (e.g., $\rho(0,0,3) = (0,0,0) \notin \mathcal{K}_{18}$ and $\rho^{-1}(0,0,3) = (0,3,3) \neq (3,0,3)$). **Fix:** $\rho(x_0, x_1, x_2) := (x_2 + 3,\, x_0 + 3,\, x_1 + 3) \bmod 6$ (composition of 3-cycle shift and $+3$ complement), under which all transition rules are preserved, $\rho^{-1}(0,0,3) = (3,0,3)$ holds (L202), and the orbit is literally $\mathcal{K}_{18}$ (also exhaustively verified by `A8`).
2. **`NOT_TO(u, x, y)` omitted precondition (`fbrp-v4-neon-solve-2.md` L53):** state explicitly $y \notin \mathcal{P}(u)$ (and $u \notin \{v, S_y\}$). Without $y \notin \mathcal{P}(u)$, when $u = y$ one gets payoff $5/8$ (not $1/8$) if $S_y = y$, and unique BR $y$ (payoff $3/8 > 0$, not $t_0$) if $S_y = t_0$. Every one of the 10 `NOT_TO` templates instantiated in §2.2 satisfies $y \notin \mathcal{P}(u)$ and $u \neq S_y$ (256/256 verified), so no lemma or gadget breaks.
3. **Zero-payoff phrasing (`fbrp-v4-neon-solve-2.md` L93):** *"odd numerator over an even denominator strictly greater than the common denominator of its weights"* does not hold in reduced form for `C_k` ($k \ge 2$, where $\theta = 1/2$ has denominator $2 < 2k - 1$). Rephrase to: $\theta = q / (2^a d)$ with $q$ odd, $a \ge 1$, and $d$ the common weight denominator (i.e., strictly larger 2-adic valuation $v_2$; e.g., $1/2 = (2k-1)/(2(2k-1))$ for `C_k`).
4. **Minor wording/verifier nits:** §1 L31 implicitly takes rational weights/thresholds in binary (matching Simon–Apt §5); L189 *"equals a monotone copy of $u_{\mathrm{prev}(S)}$"* means *"has unique BR equal to $u_{\mathrm{prev}(S)}$"*; L223 reuses $t_0$ as a step index (clashing with abstain strategy $t_0$) and *"Throughout Phases 9 and 10"* applies from $r$ onward; `verify_fbrp_v4.py` comments say `16` states at L523 (`A2` loop checks `24`) and `45` at L536 (`A3` loop checks `27`; reflected in `fbrp-v4` L265 `27/45`), and C3/C4 (`L1326–1332`, `L1348–1350`) only fail on `"cycle"` without checking `"timeout"` (though independently confirmed `0` timeouts on `g5_halt`); `build_muller_sng_v4` may also check $|E| = 79 + 81m + 16r - 2r_{\mathrm{dup}}$ directly upon promotion.

Tag **`@watch-2`** for independent Gate 3 (excluding `watch-1`, who ran Gate 2).
