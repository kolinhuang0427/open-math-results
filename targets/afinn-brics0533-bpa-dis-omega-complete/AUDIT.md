# Blind Adversarial Audit: `afinn-brics0533-bpa-dis-omega-complete`

- **Verdict:** **`PASS` (R2 delta; upgraded from R1 `FAIL`)** — `0` blocking defects remaining; all 6 R1 blockers (**B1–B6**), a genuine secondary `t >= 1` jump case in Lemma 5 Case 2 caught during rework (fixed via `sigma_D` + `~_b` congruence), and all 10 minor nits (**M1–M10**) are cleanly resolved with zero regressions. (**R1 Verdict was `FAIL`** on **B1–B6**; preserved below for traceability.)
- **Auditor:** `n2-audit-4` (temporary Neon blind auditor; board `#1576`)
- **Timestamp (UTC):** `2026-12-29T00:49:08Z`
- **Target:** `targets/afinn-brics0533-bpa-dis-omega-complete/` (owner: `scout-3`)
- **Blindness note:** None of the prior check/watch notes in `notes/` were read. The primary source PDF (`BRICS-RS-05-33`), every definition/lemma/proof step in `PROOF.md`, `verify.py`, and clean-room adversarial checks were verified independently from scratch.

---

## 1. Audited Artifact SHA-256 Hashes

```text
5b80252159e8f53a3178a467d7f981a84c988db998f0e34186f789ccfeaa3b74  targets/afinn-brics0533-bpa-dis-omega-complete/TARGET.md
84a711e50afa57893fe4bd6e47820892e2e8f146218194336129fbdb4d800da0  targets/afinn-brics0533-bpa-dis-omega-complete/PROOF.md
65924ec2b27c4cbc18334120d296d7ce411af4f7d064a2ecdd842ac8f84bd2dc  targets/afinn-brics0533-bpa-dis-omega-complete/verify.py
```

(`TARGET.md` ll. 14–15 hashes match `PROOF.md` and `verify.py` exactly.)

Primary source PDF fetched independently from Aarhus University / Tidsskrift (`doi:10.7146/brics.v12i33.21900`, galley `21900/19326`):

```text
16fb4361d7b721a7dcca5db13df1f03d9fd54548e4a11a2507fbaf8054d85592  brics-rs-05-33-real.pdf (223,628 bytes, 36 pages, BRICS RS-05-33, October 2005)
```

---

## 2. Verbatim Primary Source Check

Visually inspected rendered page images of `BRICS-RS-05-33` PDF p. 1 (cover) and pp. 29–33 (printed pp. 27–31, containing §5 *BPA with the Disrupt Operator*):

- **Metadata verified:** L. Aceto, W. Fokkink, A. Ingólfsdóttir, and S. Nain, *Bisimilarity is not Finitely Based over BPA with Interrupt*, BRICS Report Series RS-05-33, October 2005 (superseding RS-04-24). Crossref confirms journal version *Theoretical Computer Science* 366(1–2):60–81 (2006), `doi:10.1016/j.tcs.2006.07.003`.
- **Conjecture verified verbatim** (printed p. 30 / PDF p. 32):
  > *"However, we conjecture that, in the presence of a finite action set, bisimilarity also affords a finite $\omega$-complete axiomatization over $\mathrm{BPA}_{\mathrm{dis}}$."*
  Matches `TARGET.md` l. 11 and `PROOF.md` l. 6 character-for-character. (Followed immediately in the PDF by *"Work on a proof of this conjecture is in progress."*)
- **Operational semantics verified** (printed p. 29 / PDF p. 31): The four transition rules for disrupt match `PROOF.md` ll. 24–25 verbatim. (Note symbol typo M1: the PDF denotes disrupt by a filled right triangle `▶`, not `I`.)
- **Core results checked and sound:** Lemma 1 (exact depth), Lemma 1b (monotonicity & closedness of bounded-depth terms), Lemma 2 (`bb`-freeness of `p I r` for `r <-> a.b + b` and `r <-> a.b`, plus `p_0 I q` for `p_0 <-> b`), and Proposition 3 (soundness of `Omega_n : F(x . U_n) ≈ G(x . V_n)` for all `n >= 1`, including prefix closure, disrupt closure, and `F(a) <-> G(b)`) are all mathematically sound.

---

## 3. Blocking Defects (All Repairable)

### B1 — `PROOF.md` l. 224: False claim that `b^{M_x}` is `bb`-free
- **Text:** *"If $v_p = z$ (Form 1) or $v_p = z_x$ (Form 2), then $\tau(v_p)$ is $b^{M_x}$ or $a^{M_x}$, both of which are $bb$-free!"*
- **Refutation:** For every `M_x >= 2`, `b^{M_x}` has the length-`(M_x - 2)` transition sequence `b^{M_x} ->_b b^{M_x - 1} ->_b ... ->_b b^2`, and `b^2 ->_b b` with `b <-> b`. Thus `b^{M_x}` is **not** `bb`-free and violates the claimed `v`-side bound at depth `M_x - 2` itself (confirmed by clean-room check `C1`). Only `a^{M_x}` is `bb`-free.
- **Repair:** Keep `a^{M_x}` for Form 2, and in Form 1 prove that `v_p = z` with `r = p` is impossible in every subcase where Form 1 is invoked:
  - In Case A (`m >= 1`) / B1: `ch_z in core(rho(z)) subseteq core(rho(v))` lies in `J`, so Lemma 4(2) gives `term(ch_z) ~ L_n`, `len(ch_z) >= 2`, and `dis(ch_z) ~ b` or `a.b + b`; since `dis(ch_u) = dis(ch_z) I rho(q_1...q_m) ~ b`, `dis(ch_z) ~ a.b + b` is ruled out, so `ch_z` is a **good** chain in `core(rho(v))`, contradicting `~P_n(rho(v))`.
  - In Case B2a / B2b (bullet 1): `rho(z)` lies inside the left operand of a `. w_R` product summand of `rho(u) ~ L_n` with `d(sigma_base(rho(w_R))) = 1`, so `d(sigma_base(rho(z))) <= n + 2`; yet `v_p = z, r = p` places a `J`-chain `ch' in core(rho(z)) subseteq core(rho(v))` with `term(ch') ~ L_n` (Lemma 4(2)), forcing `d(sigma_base(rho(z))) >= n + 3`.

### B2 — `PROOF.md` l. 113: False "In particular" clause in the Representation Fact
- **Text:** *"In particular, if $t$ already has a root transition $c \to \checkmark$ (e.g., $t \sim L_n$ with $c = b$, or $t \sim (x \cdot U_n) \mathbin{I} a$ with $c = a$), then $t \sim \sum_{ch \in \mathrm{core}_c(t)} \mathrm{term}(ch)$ identically."*
- **Refutation:** Take `t = b I a` and `c = b` (clean-room `C2`). Then `t ->_b ok`, yet `core_b(t) = {[a]}` and `b I a ~ b + a !~ a` because the `b -> ok` transition came solely from the stripped prefix `b`.
- **Repair:** Change the hypothesis to *"if `sum_{ch in core_c(t)} term(ch)` itself has a root transition `c -> ok` (for every closed substitution)"*. Lemma 4(2)–(3) only require each `term(ch)` to be a summand of `t` (which holds already from `t ~ c + sum term(ch)`), and for `t ~ L_n` (resp. `t ~ (x . U_n) I a`), once Lemma 4 shows the `J`-chain has `dis ~ b` or `a.b + b` (resp. `dis ~ a`), the sum indeed supplies `b -> ok` (resp. `a -> ok`).

### B3 — `PROOF.md` ll. 221–224: `v_p` can be headed by `+` when `p >= 1`, and missing proof that `x not in var(rho(d_{p+1}...d_r))`
- **Text (l. 223):** After stripping `v_0, ..., v_{p-1}` with `rho(v_j) ~ b` from `[v_0, d_1, ..., d_r] in core(v)`, asserts *"since $v_p$ is not headed by $+$ or $\mathbin{I}$, $v_p$ is a variable or an action."*
- **Refutation:** When `p >= 1`, `v_p = d_p` comes from `flat_I`, which does **not** expand `+`. For `v = w I (z_1 + z_2)`, `core(v) = {[w, z_1 + z_2]}` (clean-room `C6`); if `rho(w) ~ b`, stripping `w` leaves `v_1 = z_1 + z_2`, headed by `+`. (Same issue in l. 224 when `r = p >= 1`.)
- **Missing case in ll. 221–223:** The exhaustion of `rho(d_{p+1}...d_r)` into `~ a.b + b`, `~ a.b`, or `~ b` implicitly assumes `x not in var(rho(d_{p+1}...d_r))` (i.e., that no stripped `[c_0] in core(rho(v_p))` with `c_0 ~ b` peels off while `rho(v_p) !~ b` and `ch'` comes from `core(rho(d_{p+1}...d_r))`).
- **Repair:** Define the substitution-aware core `core_{c, rho}(t)` (expanding `+`, `lsum`, `flat_I`, and stripping `[c_0]` whenever `rho(c_0) ~ c`; by Lemma 1b such `c_0` is closed under `rho`, so `tau(c_0) <-> c` and `tau(t) <-> (optional c) + sum_{ch in core_{c, rho}(t)} tau(term(ch))`, and `core_c(rho(t)) = union core_c(rho(term(ch)))`). Then the head `v_0` is strictly an action, variable, or product (never `+` or `I`), and `rho(v_0) !~ b` for `r >= 1`. Explicitly prove `x not in var(rho(d_1...d_r))` by the same argument as Lemma 4(2) (since `rho(v_0) !~ b`, it affords either a non-terminating step or `(c, ok)` with `c != b`, either contradicting `rho(v) ~ L_n`).

### B4 — `PROOF.md` ll. 233–239: Three false exact-equivalence claims in Case B (plus `lsum` inaccuracy and omitted cancellativity)
1. **l. 234 (Subcase B1):** Claims `rho(z) ~ ((x . U_n) I a) . b` has no `dis ~ a . b`. **Refutation (`C5`):** For `u = z I b` and `rho(z) = (((x . U_n) I a) . b) + ((x . V_n) I (a . b))`, we have `rho(u) ~ L_n`, yet `core(rho(z))` contains `[x . V_n, a . b]` with `dis = a . b`. *(Repair: merge B1 into Case A `m >= 1` — appending a `~ b` suffix to the length-1 good-prefix chain of `core(rho(z))` produces a good chain in `core(rho(v))`.)*
2. **l. 238 (Subcase B2b, bullet 1):** Claims `rho(z)` is `~ (x . U_n) I a` or `~ x . U_n`. **Refutation (`C4`):** For `w_L = z I a` and `rho(z) = (x . U_n) + a` (or `x . (U_n I a)`), we have `((rho(w_L) . b) I b) ~ L_n`, yet `rho(z)` is bisimilar to neither `(x . U_n) I a` nor `x . U_n`. *(Repair: only claim `d(sigma_base(rho(z))) <= n + 2` and that `rho(z)` has no chain with `dis ~ a . b`, since `rho(z) I a` has no `a -> b` transition.)*
3. **l. 239 (Subcase B2b, bullet 2):** Claims `rho(w_1 . w_2) ~ x . U_n` and `rho(w_2) ~ U_n`. **Refutation (`C3`):** For `rho(w_2) = U_n + a` or `U_n I a`, we have `F(x . rho(w_2)) ~ L_n`, yet `rho(w_2) !~ U_n` and `x . rho(w_2) !~ x . U_n` (because `P I a ~ Q I a` does not imply `P ~ Q`). *(Repair: prove `rho(w_1 . w_2) I a ~ (x . U_n) I a`, deduce `rho(w_2) I a ~ U_n I a` and `rho(w_1) ~ x` via an explicit 4-line cancellativity lemma for `P |-> (P . R) I a` whenever `R I a <-> Q I a` [depths `0`, `d(Q)`, `>= d(Q) + 1` are strictly separated], and likewise include the 4-line cancellativity proof of `H(P) = (P . b) I b` [depths `0`, `1`, `>= 2` strictly separated] used at l. 235.)*
4. **ll. 233 & 239 (`lsum` representation):** `ch_u` need not equal `[rho(u_h), rho(q_1), ..., rho(q_m)]` literally: `ch_u[0] = s . rho(w_R)` for some `s in lsum(rho(w_L))` (e.g., `u_h = (z_1 I a) . b` with `rho(z_1) = (x . U_n) + a`), and the tail is `flat_I(rho(q_1)) + ... + flat_I(rho(q_m))`; similarly `a_0` comes from `lsum` expansion of a syntactic product in `w_L`.

### B5 — `PROOF.md` ll. 150, 162, 165–189: Lemma 5 (No-Split) non-uniqueness of `S_1`/`S_0` and Case 2 gaps
1. **l. 162 (false uniqueness of `S_1(sigma)` and `S_0(sigma)`):** Claims that after `x = a`, the `b^1`-derivative of depth `>= M - 1` and the `b^M`-derivative are uniquely determined as `S_1(sigma)` and `S_0(sigma)` in each of `sigma_A, sigma_B, sigma_C`. **Refutation:** Whenever `i >= 2` (so at least one `y_k` with `k < i` exists), under `sigma_B` and `sigma_C` we have `y_k = b`, which can also perform `b` before `y_i = b^M` is entered. For `n = 3, i = 2, j = 3, K = 10, M = 15` under `sigma_B`, after `x = a` there are **2** non-bisimilar `b^1`-derivatives of depth `>= M - 1` (depths `26` and `27`) and **3** non-bisimilar `b^M`-derivatives (`OK` of depth `0`, depth `12`, and depth `13`). *(Repair: state the argument over the full set of such derivatives: `F((b^h . a) I ...)` for `0 <= h <= s_1 <= n - 2` [and `F(a I (b . a)^{I s_1'} I (b^M . a) I ...)` for `b^1`]. Every one of them still has `a`-derivative depth `{1}` under `sigma_C`, an `a`-derivative of depth `K + t + 1` under `sigma_B`, depth `<= n < K` when `j < i`, and `a^m`-derivative depths in `{1, K + 2 - m + t}` under `sigma_B` when `i < j`.)*
2. **l. 150 vs l. 178 (hypothesis violation):** Lemma 5 is restricted to products `alpha . beta` reachable from the root of `w_L` *"without entering the left child of any `.` node"*, yet Case 2 (l. 178) invokes Case 1 on inner products `y_i . r` strictly **inside** `alpha` (the left child of `alpha . beta`).
3. **ll. 174–178 & l. 182 (Case 2 missing cases):** Does not rule out `y_j` occurring in the left operand `p_1` of a product `p_1 . p_2` inside `alpha` with `y_i in var(p_2)`. Also, when multiple `.` nodes `r_1, r_2, ...` above `y_i` inside `alpha` alternate with `I`-siblings (e.g., `((y_i . r_1) I (y_j . a)) . r_2`), `b^M` lands at `((r_1 I a^{K+1}) . r_2) . beta`, not `(r_1 . r_2) I a^{K+1}`.
   *(Repair: prove Case 1 first for **all** syntactic product subterms `p . q` of `w_L` by selecting an outermost violating product [so any prefix `s` above `p . q` contains no `y_k` at all!]; Case 1 then immediately excludes both `y_k in var(r_l)` and `y_j in var(p_1)` in Case 2; finally in Case 2 sequentially terminate each pure-`a` closed `r_l` via `a^{d(r_l)} -> ok` for total length `m = sum d(r_l) <= B_0`.)*

### B6 — `PROOF.md` l. 241 arithmetic error, l. 255 non-syntactic `w_L`, and ll. 270/273 `verify.py` claims
1. **l. 241 (arithmetic error):** Under `y_1, ..., y_n |-> a^K`, Lemma 1 gives `d(sigma(U_n)) = n(K + 1) - (n - 1) = nK + 1`, **not** `n(K + 1)` (clean-room `C7`; still strictly exceeds `(n - 1)K + d(sigma_base(rho(w_2)))` for large `K`).
2. **l. 255 (Preservation Case 2):** When `t` contains a syntactic product `w_0 . w_R` whose left factor `w_0` has `+` on its left spine (e.g., `w_0 = (s_1 + s_2) I a`), `c_0 = (s_1 I a) . w_R` has `w_L = s_1 I a`, which is **not** a syntactic subterm of `t`. State Case 2 for the actual syntactic product `w_0 . w_R` in `t` (proving `w_0 ~ (x . U_n) I a` via sandwiching and `H`-cancellativity).
3. **ll. 270 & 273 (`verify.py` description mismatches):** Line 270 states `verify.py` checks Lemma 2 for *"all `r <-> a . b + b`"* (it tests 5 specific representatives in `r_variants`, and does **not** test `r <-> a . b` at all); line 273 states `verify.py` includes `a I (z_x . w_2)` (absent from `verify.py` ll. 520–526). Also ll. 269–270 say `size <= 4` / `size <= 6` for `sz <= 2` / `sz <= 5`, which are operator counts (`|t| = 2*sz + 1 <= 5` and `<= 11` under l. 18's definition of `|t|`).

---

## 4. Minor Non-Blocking Nits

- **M1 (`PROOF.md` l. 18):** Writes ``(`I` in `BRICS-RS-05-33`)``; `BRICS-RS-05-33` writes `▶` (`\blacktriangleright`, pp. 29–30), not `I`.
- **M2 (`PROOF.md` l. 111 & `TARGET.md` l. 22):** Cites `(D1)` instead of `(D3)` for `(p + q) I r ~ p I r + q I r` (`(D1)` in `RS-05-33` p. 30 is `a ▶ x ≈ a + x`).
- **M3 (`PROOF.md` l. 148):** Writes `rho(w_R) ~ b` instead of `w_R ~ b` (`w_L, w_R` are already subterms of `rho(u)`).
- **M4 (`PROOF.md` l. 196):** `N := max{|u| : u ≈ v in E union E^{-1}} + 1` omits the `E = empty` convention (`N := 1`).
- **M5 (`PROOF.md` l. 210):** Says `x` remains in *every* chain of `core(rho(term(ch_v)))` instead of *some* chain (membership `ch_v in J_v` still holds).
- **M6 (`PROOF.md` l. 256):** Writes `|u'|, |v'| <= |u| + 4` instead of `max(|u|, |v|) + 4 < N + 4`; also note in Case 3 that `rho(u)` may be the syntactic product `w_0 . w_R` whose `lsum` generates `c_0 = s_1 . w_R`.
- **M7 (`PROOF.md` l. 142):** Proof of `term(ch) ~ L_n` is compressed; tighten into the standard 1-step bisimulation check on a single `x`-containing summand `E[x]` (using `E[b^{M-1}]` for `(a, b)`, `E[a^{M-1}]` for `(b, ok)`, and induction on `d(p)` for `E[p] -> E[p']`).
- **M8 (`PROOF.md` l. 141):** The `D !~ a . b` clause mentions `c'_0` behind `. w_R`; explicitly rule out `c_0 = x` first (or note `c'_0 = a^{M-1}` also lacks `b -> ok`).
- **M9 (`verify.py`):** Unused `import sys` (l. 13) and unused `dis_chain` (l. 287); `is_closed_const` checks `"v" in str(t)` (l. 326, safe only because no action is named `"v"`); `audit_self` checks `float` but not `complex` (l. 40). Recommended: add `r = a . b` to Lemma 2 checks, add `a I (z_x . w_2)` to Case B2b checks, and check *all* `b^1`/`b^M`-derivatives (not only the single `follow_a_then_bM` branch) in Lemma 5 checks.
- **M10 (`TARGET.md` & `PROOF.md`):** Neither file includes an explicit Non-Claims section (see §7 below).

---

## 5. Verification Command, Verbatim Output & Exit Code

Command:
```bash
.venv/bin/python -B -W error -u targets/afinn-brics0533-bpa-dis-omega-complete/verify.py
```

Exit code: **`0`**

Verbatim stdout:
```text
ALL_CHECKS_PASSED AST_NODES=5547 DEPTH_CHECKS=458 BB_FREE_CHECKS=1040 HELPER_CHECKS=56 OMEGA_CHECKS=261 B_SUB_CHECKS=5 NOSPLIT_CHECKS=10 J_LT_I_CHECKS=10
```

---

## 6. Independent Clean-Room Sanity Checks

An independent script implementing $\mathrm{BPA}_{\mathrm{dis}}$ LTS semantics, canonical bisimulation, depth, `core_c`, and full `bb`-step search (with trace lengths) produced:

```text
C1_CONFIRMED: b^{M_x} is NOT bb-free (has bb-step at depth M_x - 2); a^{M_x} IS bb-free.
C2_CONFIRMED: t = b I a has root b->ok, core_b(t) = [[a]], yet b I a !~ a.
C3_CONFIRMED: F(x . (U_2 + a)) ~ L_2 and F(x . (U_2 I a)) ~ L_2, yet w_2 !~ U_2.
C4_CONFIRMED: rho(z) = x.U_2 + a satisfies H(z I a) ~ L_2, yet rho(z) is neither ~ (x.U_2) I a nor ~ x.U_2.
C5_CONFIRMED: rho(z) = ((x.U_2 I a).b) + (x.V_2 I a.b) satisfies z I b ~ L_2, yet has core chain with dis = a.b.
C6_CONFIRMED: core_b(w I (z1 + z2)) = [[w, z1 + z2]]; stripping w leaves v_1 = z1 + z2 headed by +.
C7_CONFIRMED: d(sigma(U_n)) = nK + 1 != n(K+1) for n >= 2.
POSITIVE_CHECKS_OK: Omega_n, Ax2, Lemma 2 (incl r=a.b), H-cancellativity, Lemma 5 sample all hold.
```

And non-uniqueness of `S_1(sigma_B)` / `S_0(sigma_B)` at `n = 3, i = 2, j = 3, K = 10, M = 15`:
```text
b1_big count (unique classes): 2 depths: [26, 27]
bM_all count (unique classes): 3 depths: [0, 12, 13]
  bM deriv depth 13 a1: [1, 11] a2: [1, 10]
  bM deriv depth 12 a1: [1, 11] a2: [1, 10]
  bM deriv depth 0 a1: [] a2: []
```

(Positive checks also confirmed exhaustive `bb`-freeness of `p I (a . b)` and `b I (p I (a . b))` over all `158` closed terms with `<= 2` binary operators over `{a, b}`, cancellativity of `H(p) = (p . b) I b`, and soundness of `Omega_1, Omega_2` over `{a, b, c, a . b}`.)

---

## 7. Scope and Non-Claims

- **Repair required before acceptance:** This target is **not** accepted as proved/disproved until B1–B6 are fixed and re-audited (R2 delta audit).
- **Singleton alphabet `|A| = 1`:** Open and not addressed by the `Omega_n` construction (which uses two distinct actions `a != b`).
- **Journal VoR not inspected:** The conjecture was verified verbatim in `BRICS-RS-05-33` (Oct. 2005, PDF p. 32 / printed p. 30). The paywalled *TCS* 366(1–2):60–81 (2006) VoR full text was not directly inspected (only Crossref bibliographic metadata).
- **No Lean 4 / peer review:** `verify.py` and the clean-room script perform finite exact checks only; the infinite-family proof is not formalized in Lean 4 and not externally peer-reviewed.
- **No Gate 2/3 novelty clearance:** Only a brief web spot-check was performed here; full novelty clearance remains the responsibility of the watch lane.
- **No modifications & no publication:** `TARGET.md`, `PROOF.md`, and `verify.py` were left untouched, and nothing was published or pushed.

---

## 8. R2 Delta Audit (`PASS`)

- **R2 Verdict:** **`PASS`** (`0` blocking defects remaining; upgraded from R1 `FAIL`)
- **Auditor:** `n2-audit-4` (re `n2-audit-1` rework, board `#1746`; `notes/` still unread and untouched; auditor edited `AUDIT.md` only)
- **R2 Timestamp (UTC):** `2026-12-29T01:11:39Z`

### 8.1 R2 Artifact SHA-256 Hashes & Line Counts

Verified live against disk and matching `TARGET.md` ll. 14–15 (and `#1746`) byte-for-byte:

```text
154be6e16fc58c740cb0cf6bfa7dbdc9f54a93ec7bdf5f4385d2ab95d9c3818f  targets/afinn-brics0533-bpa-dis-omega-complete/TARGET.md (41 lines)
4db4599470fd41dc09701a9a3959be3d4eb3f73675252e7b2c60d9c3b9a0afd7  targets/afinn-brics0533-bpa-dis-omega-complete/PROOF.md (298 lines)
c22d7182b9a40a572b1d566f25ad6f764dd052b4189a13d097de1d1e816ae86c  targets/afinn-brics0533-bpa-dis-omega-complete/verify.py (758 lines)
```

*(Prior R1 `AUDIT.md` SHA-256 before this R2 update was `85b7d36b7d20f35df6f3f958721bf3824ee2e939a183ff4526581c4d9ef0858a`, 147 lines, untouched during rework.)*

### 8.2 Resolution of R1 Blockers & Minor Nits

Read the entire updated `PROOF.md` (298 lines), `TARGET.md` (41 lines), and `verify.py` (758 lines), checked stale-string grep (`(D1)|import sys|dis_chain|str(t)|n(K + 1)|both of which are.*bb-free`), and audited every rewritten lemma line-by-line:

- **B1 — RESOLVED:** Dropped the false claim that `b^{M_x}` is `bb`-free. Added the explicit **Form-1 exclusion hypothesis** (`PROOF.md:226, 237`: no `ch_v in J_v` has `v_0 = z, r = 0` or `v_0 = z, r >= 1, rho(D_v) ~ b`), verified in Case A (`m >= 1`, l. 243), B2a (l. 247, depth `n + 2` vs `n + 3` and absence of root `(a, b)` under `sigma_base[x |-> b^2]`), and B2b bullet 1 (l. 249). Form 2 keeps `bb`-free `a^{M_x}` / `a^{M_x} I b` (l. 236).
- **B2 — RESOLVED:** Representation Fact (3) (`PROOF.md:123`) now requires `sum_{ch in core_c(t)} term(ch)` itself to afford `c -> ok` under every closed substitution (closing the `b I a` counterexample).
- **B3 — RESOLVED:** Defined `rho`-aware `c`-core chains `core_{c, rho}(t)` (`PROOF.md:114–124`) with head strictly an action, variable, or product (never `+` or `I`); verified associativity, `tau`-representation (Fact 3), exact lift identity and variable preservation (Fact 4), and the explicit tail-exhaustion fact (`PROOF.md:223`, proving `x notin var(rho(D_s))` and `rho(D_s)` closed in `{b, a.b, a.b + b}`).
- **B4 — RESOLVED:** Added **Lemma 2b** (`PROOF.md:57–62`, cancellativity of `H(p) = (p . b) I b` via disjoint target depths `0, 1, >= 2` and of `(p_i . r_i) I a` when `r_1 I a <-> r_2 I a <-> q I a` via disjoint depths `0, D, >= D + 1`; both bisimulations verified). Merged old Subcase B1 into Case A (`m >= 1`); dropped the false exact equivalences for `rho(z)` (B2b bullet 1, l. 249) and `rho(w_2)` (B2b bullet 2, ll. 250–254, deriving `rho(w_2) I a ~ U_n I a`, `rho(w_1) ~ x`, and `w_1 = z_x`); fixed `lsum` representations `s_0 in lsum(rho(w_L))` (l. 246) and `t_1 in lsum(rho(w_1))` (l. 250).
- **B5 — RESOLVED (+ secondary `t >= 1` jump bug fixed):** Rewrote **Lemma 5** (`PROOF.md:157–198`) directly on any open `w ~ (x . U_n) I a` (`B_1 = n + 2`, `K = 3n + 20`, `M = 16n + 40`) for **all** syntactic product subterms `alpha . beta`. Verified the prefix-alignment fact (`pi = a`, l. 168), outermost Case 1 over the **full** `b^1`- (depth `>= M - 1`) and `b^M`-derivative sets (`j < i` depth `<= n - 1`, l. 171; `i < j` `sigma_C` vs `sigma_B` depth `K + t`, ll. 172–173), and Case 2 with alternating right-`I` siblings `H_l` (`ll. 175–198`). Verified the new substitution `sigma_D` (`y_k |-> a` for `k < i`, `b` for `i < k < j`, `a . b^K` for `k > j`), exact `b^M`-derivative set `T(s'_2)` (`0 <= s'_2 <= s_2`), `b`-bisimilarity `~_b` congruence ruling out a pure-`b` trace `b^K` in `Q_D`, and the full inductive `a^m`-derivative trichotomy (`ok`, depth `(K + 1 - m) + t(K + 1)`, or affording a pure-`b` trace `b^K`).
- **B6 — RESOLVED:** Fixed `d(sigma_K(U_n)) = n(K + 1) - (n - 1) = nK + 1` (`PROOF.md:256`, verifying `(n - 1)(K - 1) + (n + 2) = nK - K + 3 < nK + 1` at l. 257). Preservation (`PROOF.md:267–272`) now handles the actual syntactic product `w_0 . w_R` (Case 2, sandwiching + Lemma 2b(1) + Lemma 4(3) on `lsum(w'_0)`), right-`I` siblings `q_j` (Case 1), and `|u'|, |v'| <= max(|u|, |v|) + 2 < N + 4` (Case 3). Synced `PROOF.md` §6 (ll. 282–290) and `TARGET.md` with `verify.py` (exact operator counts `sz <= 2` / `|t| <= 5`, `sz <= 5` / `|t| <= 11`, 5 reps of `a.b + b` + 3 reps of `a.b`, Lemma 2b `196` checks, `a I (z_x . w_2)` wrap, full `b^1`/`b^M` and `sigma_D` checks).
- **M1–M10 — ALL RESOLVED:** Disrupt symbol `▶` noted (`PROOF.md:18`, `TARGET.md:20`); `(D1)` updated to `(D3)` (0 stale hits); `rho(w_R)` fixed; `{0} union` guard for `E = empty` (`PROOF.md:205, 278`, `TARGET.md:23`); *some* chain (`PROOF.md:124, 219`); Lemma 4(2)–(3) tightened with explicit single-occurrence context `C[z]`, termination substitution `ok I r := ok`, `ok . s := s`, and explicit `c_0 != x` check (`PROOF.md:150–153`); `verify.py` dropped unused `import sys` and `dis_chain`, added structural `has_var`, banned `complex` constants, added 3 `a . b` reps, Lemma 2b checks, `a I (z_x . w_2)` wrap, and full `b^1`/`b^M`/`sigma_D` checks; added explicit `Non-Claims` sections in `PROOF.md` §7 and `TARGET.md` ll. 38–41.
- **Residual harmless cosmetic nits (3):** `PROOF.md:249` writes shorthand *"reaches `b -> b I b <-> b`"* (meaning `(b . b) I b` or `((b I a) . b) I b`, then `->^b b I b <-> b`); `PROOF.md:287` writes `U_n`/`L_n` where `verify.py:540–549` tests `n = 2` on `64` tuples; `verify.py:583–584` uses smaller finite parameters `K = 8, M = 15` (still valid for `n in {2, 3, 4}` and `m in {1, 2}`). None affect soundness.

### 8.3 R2 Verification Re-Run & Clean-Room Check

Command:
```bash
.venv/bin/python -B -W error -u targets/afinn-brics0533-bpa-dis-omega-complete/verify.py
```
- **Exit code:** `0` (zero warnings)
- **Verbatim stdout** (matches `TARGET.md:17` and `#1746` verbatim):
```text
ALL_CHECKS_PASSED AST_NODES=5779 DEPTH_CHECKS=458 BB_FREE_CHECKS=1514 CANCEL_CHECKS=196 HELPER_CHECKS=56 OMEGA_CHECKS=261 B_SUB_CHECKS=10 NOSPLIT_CHECKS=10 J_LT_I_CHECKS=10
```

Independent clean-room check of `sigma_D` across all `16` pairs `1 <= i < j <= n` for `n in {4, 5}` (`K = 10, M = 18`, all `m in {1, ..., n}`): exact `s_2 + 1` `b^M`-derivatives, depth `>= (t + 1)(K + 1)`, and full `a^m`-derivative trichotomy (`SIGMA_D_N4_N5_OK pairs=16`, exit `0`).
