# Blind Adversarial Audit (R1): `babaian-schmolze-lmcs2006-psiplan-complexity`

- **Auditor:** `neon-audit-1` (`gemini-4-neon-2-high`, independent blind R1 audit; assigned `#807`)
- **Date (UTC):** `2026-12-28`
- **Blind protocol:** Inspected **only** `TARGET.md`, `PROOF.md`, `verify.py`, and the primary VoR PDF (`https://lmcs.episciences.org/2247/pdf`). Did **not** read `notes/` before or during forming this verdict. Did **not** modify `TARGET.md`, `PROOF.md`, or `verify.py`.
- **Verdict:** **PASS** *(with 6 non-blocking minor nits/tightenings M1–M6)*
- **Verification label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4)*
- **Gate 3 routing:** Held pending post-reset Flash quota (do **not** wake `watch-*` or `triage` per `#807`). Requires a fresh Gate 3 watcher **disjoint** from Gate 2 `watch-2` (and `scout-1` / `neon-audit-1`).

---

## 1. Audited Artifact Hashes (SHA-256)

```text
33b3dbd6e3c3d8daa53677a62a5177008cdcd8de58c37aea7c3c954fd05e2c4c  targets/babaian-schmolze-lmcs2006-psiplan-complexity/TARGET.md
103fc521dd43b8a5958f2b525088b291c9b42c87c6ed3f01bb72c41001537045  targets/babaian-schmolze-lmcs2006-psiplan-complexity/PROOF.md
2523eb52fb1e9ac90f9f7a5ac94c462bf0a9518bed3abb7b0e8b4c3816d04056  targets/babaian-schmolze-lmcs2006-psiplan-complexity/verify.py
```

---

## 2. Primary Source Verification (Verbatim)

Downloaded canonical VoR PDF directly from `https://lmcs.episciences.org/2247/pdf` (`HTTP 200`, `447,534` B, `39` pp., SHA-256 `fd736e739e43064f2692ceca61de813a906117caef1b203107226da33981a57a` — exact match to `TARGET.md`). Verified pp. 1, 5–10, 12–14, 20–39 directly via text extraction:

- **Metadata (p. 1):** *Logical Methods in Computer Science*, Vol. **2**(3:5), 2006, pp. 1–39; Tamara Babaian & James G. Schmolze, *"Efficient Open World Reasoning for Planning"*; `Submitted Jan. 21, 2005`, `Published Sep. 26, 2006`; `DOI:10.2168/LMCS-2 (3:5) 2006`. Footer p. 39 prints `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`). VoR typos cited in `TARGET.md`/`PROOF.md` confirmed verbatim: p. 6 *"The cardinality of each predicate is assumed to be constant bounded"* (arity), p. 27 `Saturate` line 8 `Set ψnew = [D except Σ(ψ)]`.
- **Open claim (§5.2 *Complexity*, p. 36) — character-for-character match:**
  > *"Though we have not proven the following formally, from the results of this paper it appears that: (a) checking whether a given plan (of polynomial length) solves a given problem in PSIPLAN can be done in polynomial time and, thus, (b) determining whether there exists a plan (of polynomial length) that solves a given problem in PSIPLAN is NP-complete."*
- **Formal definitions verified verbatim:** §2.1 (p. 6: infinite set of constants, no non-constant function symbols, `ψ = [M(ψ) except Σ(ψ)]`, `k ≥ 1`, `n ≥ 0`, `σ_i` binds a non-empty subset of `V(ψ)` to constants or variables in `V(ψ)`), §2.2 (pp. 7–9: clauses as sets of negated literals, eq. (2.6), *fixed length* — no two literals unify after renaming apart, **Observation 2.2** p. 9, *well-formed* — no redundant exception subsumption), §2.3 (pp. 9–10: worlds `(D, M, A)` with infinite `D`, injective `M`, truth assignment `A` on ground atoms of the language — so ground-atom semantics reduces cleanly to the countably infinite set of constants), §3.3 (p. 13: **Theorem 3.3** simple `ψ`-form entailment via subsumption), §3.6 (pp. 23–25: constant `(C, V)` assumption, **Figure 11**, *limited form*, **Lemma 3.19** / **Observation 3.20** `|MGU_⊆| ≤ e^{C/e}`), §4.1–§4.5 (pp. 26–33: `SOK`, `Saturate` Lemma 4.1 `O(n m^C)`, actions with literal/`ψ`-form preconditions and literal assert lists, §4.4 planning problem `<Λ, I, G>` and ground solution plan `a_1, ..., a_n`, §4.5 **Theorem 4.4** `I(update(s, a)) = do(a, I(s))` eq. (4.7)).

---

## 3. Adversarial Mathematical Audit

**All claimed theorems, upper bounds, and hardness reductions in `PROOF.md` are mathematically sound.**

1. **Lemma 3.1 (Semantic Progression Criterion) — SOUND.**
   - `(T_t, F_t)` induction preserves `T_t ∩ F_t = ∅` (mutually consistent `A(a_t)`), `|T_t| + |F_t| ≤ ∑ |A(a_i)|`, and `w_t = (w_0 \ F_t) ∪ T_t`.
   - **(1) Initial satisfiability:** Anti-monotonicity of purely negative clauses makes `A_I` the unique minimal candidate model; any falsifying `τ` maps `V(ψ_r)` into `C_in` (matches `Saturate(I) ≠ fail` and §4.1).
   - **(2) Positive ground atom:** Exact when `I` is satisfiable (using `A_I` as countermodel when `p ∉ A_I ∪ T_t ∪ F_t`).
   - **(3) `ψ`-form query & finite domain `D_fin(q)`:** `S(σ*) ⊆ (w_0 \ F_t) ∪ T_t` iff `S(σ*) ∩ F_t = ∅` and `S_0(σ*) ⊆ w_0`; anti-monotonicity reduces `∃ w_0 |= I` with `S_0(σ*) ⊆ w_0` to `A_I ∪ S_0(σ*) |= Ψ_I`. Extending the `C_in`-fixing injection `ρ` to a bijection `ρ̂ : D → D` fixing `C_in` pointwise preserves all constants in `A_I, T_t, F_t`, all `M(ψ), E_i(ψ)`, hence `M(ψ)σ ∈ ψ ⇔ M(ψ)σ* ∈ ψ` (even for variable-to-variable `σ_i`), and all witness maps `τ = ρ̂ ∘ τ*`, while any `τ` covering `A_I ∪ S_0(σ)` necessarily lands in `D_fin(q)`.
   - **(4) Exception-membership:** Every variable of `E_i(ψ)` occurs in `E_i(ψ)`, forcing `im(θ) ⊆ im(σ) ∪ C_in ⊆ D_fin(q)`. Limited-form uniqueness and poly-time check verified.

2. **Row 1 — Fixed constant `V` (`C, E, a_max, L` unbounded) — SOUND.**
   - Iterating over `|D_fin|^{|V(·)|}` (with `|D_fin| ≤ |C_in| + V` and `|V(E_j(ψ_r))| ≤ |V(ψ_r)| ≤ V`) decides `(a)` in polynomial time, genuinely bypassing both `Saturate`'s `O(n m^C)` blowup (Lemma 4.1) and Figure 11's `e^{C/e}` blowup.
   - `(b) ∈ NP` by guessing a plan of length `≤ L` and verifying via `(a)`. `NP`-hardness via standard `3-SAT` encoding at `V = 0, C = 1, E = 0, L = n` verified (every solution executes exactly one `pick_{i, b}` per `i` and satisfies all `Sat_j`).

3. **Row 2a — Fixed `E = 0, L = 0` (binary predicates, non-fixed-length, consistent `I`) — SOUND.**
   - Generic injective fresh `σ*` upper bound `(a) ∈ NP` verified (even for `A_I ≠ ∅` and arbitrary `G`, via `h` fixing `C_in` and setting `h(c_v) = σ(v)`, relying on `E = 0`).
   - `3-COL` reduction (`A_I = ∅`, binary `Edge`, `ψ_G |= ψ_{K_3}`) verified via Theorem 3.3 (p. 13).
   - `I`-consistency `co-NP`-completeness (and `DP` membership + `NP`-hardness when `I` is not guaranteed satisfiable) verified.

4. **Row 2b — Fixed `E = 0` everywhere (`a_max ≤ 3`, limited-form `I`, fixed-length `G`) — SOUND.**
   - `QBF_{2,∀}` (`L = 1`): `I` is satisfiable (`k ≥ 1`, no `B_i, X_i` in `A_I`), limited-form, well-formed, `E = 0`. `a_1` puts all `B_i(0), B_i(1)` in `T_1`, dropping them from `S_0(σ)` iff `σ(x_i) ∈ {0, 1}`; off-boolean `σ(x_i)` are caught by `[¬B_i(x_i)]`. Polarity-encoded `Sat_l` triples handle repeated variables and padded clauses (`|C_l| < 3`) correctly; `ψ_goal` is even limited-form; `q = 0` and `r = 0` edge cases work.
   - `QBF_{3,∃}` (`L = s + 1`): Pigeonhole on `Done, Ch_1, ..., Ch_s` forces length exactly `s + 1` with `init` once and one `pick_{j, b_j}` per `j` (all actions commute and are executable). `Z_j(1 - b_j) ∈ T_{s+1}` leaves `Z_j(b_j) ∈ S_0(σ)`, pinning `τ(z_j) = b_j`. `ψ_goal` is fixed-length (`Z_j(0)` and `Z_j(1)` do not unify) and well-formed. Upper bounds `(a) ∈ Π_2^p, (b) ∈ Σ_3^p` hold (even without limited-form `I`, directly from Lemma 3.1(3) at `E = 0`).

5. **Row 3 — Fixed `C = 1` throughout `I, P(a), G`, `E ≤ 3` (limited-form, `V` unbounded) — SOUND.**
   - `C = 1` implies limited-form and `|S_0(σ)| ≤ 1`, making initial consistency and the inner `∃ ψ_r, τ` check poly-time; hence `(a) ∈ co-NP`, `(b) ∈ Σ_2^p`.
   - `0`-step `3-DNF TAUT` encoding uses a single `k`-ary predicate `P` and well-formed single-variable exceptions (size `≤ 3`, deduplicated as sets; contradictory terms `x ∧ ¬x` produce incomparable `{x = 0}, {x = 1}` exceptions and `m = 0` works).
   - Disjoint union with Row 1's `3-SAT` gadget proves `(b)` is `DP`-hard (`3-SAT × 3-DNF-TAUT`).

6. **Row 4 — Limited-form `I`, `E ≤ 2`, `a_max ≤ 3` (`C, V` unbounded) — SOUND.**
   - Upper bounds `(a) ∈ Π_2^p, (b) ∈ Σ_3^p` hold even for arbitrary `P(a), G` via Lemma 3.1(3)–(4) (`∀ σ ∃ (tag, σ_i, θ, ψ_r, τ)` with poly-time matrix).
   - Lower bounds (`Π_2^p`-complete at `L = 0`, `Σ_3^p`-complete at `L = s`) follow identically to Row 2b with domain guards `ψ_i = [¬X_i(x_i) except {{x_i = 0}, {x_i = 1}}]` (well-formed, `E = 2`).
   - Semantic equivalence with Theorem 4.4 syntactic `update` after `Saturate(I)` holds: since `Z_j` does not occur in `A_I`, unit resolution against `NegZ_j, NegY_m, Sat_l` commutes with appending exception `{z_j = 1 - b_j}` to `ψ_Φ`.

7. **Row 5 — Unrestricted (and fixed-length, `C, V, E` unbounded) — SOUND (see M1 tightening).**
   - `I`-consistency lies in `Π_2^p ⊆ Π_3^p`; Lemma 3.1(3)–(4) converts to `∀ σ ∃ (σ_i, θ, ψ_r, τ) ∀ (σ_j, θ')` in `Π_3^p`, hence `(b) ∈ Σ_4^p`. Lower bounds inherited from Row 4.

8. **Scope / L15 completeness:** Completely settles the §5.2 p. 36 open claim in both directions — formally proving `(a) ∈ P` and `(b)` `NP`-complete for fixed constant `V` (strictly weaker than §3.6), and refuting both claims for unbounded `V` (under `P ≠ NP` / PH) even inside the paper's fixed-length and constant-arity (`a_max ≤ 3`) regime (Rows 2b and 4). The two open gaps in the auxiliary rows (`Π_2^p`-hard vs `Π_3^p` / `Σ_3^p`-hard vs `Σ_4^p`, and `DP`-hard vs `Σ_2^p` for `C = 1` `(b)`) are explicitly disclosed in `TARGET.md`.

---

## 4. Direct Computational Verification (`verify.py`)

Executed `.venv/bin/python -B -W error -u targets/babaian-schmolze-lmcs2006-psiplan-complexity/verify.py` directly on `2026-12-28T05:18:46Z` — **exit `0`**:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=5231 | PSIPLAN06_VERIFY_OK r1=2 r2a=6 r3=[('T1', True, 27), ('T2', True, 27), ('F1', False, 26), ('F2', False, 25)] q2=[('Q2T', True, True), ('Q2F', False, False)] q3=[('Q3T1', True, (1, 1)), ('Q3T2', True, (1, 0)), ('Q3F1', False, (0, 0)), ('Q3F2', False, (0, 0))] s2=[1, 0, 0, 1] e0_match=True ALL_CHECKS_PASSED
```

Independent AST scan (`2026-12-28T05:22:06Z`, exit `0`): `FLOATS: [] OPS: ['Add', 'Sub']`; imports `['ast', 'sys']` only; `open` called once (on `sys.argv[0]` inside `ast_self_audit`); zero `float`, `complex`, `divmod`, `pow`, `round`, `eval`, `exec`, or division operations.

---

## 5. Non-Blocking Minor Nits & Tightenings (M1–M6)

- **M1 (Fixed-length Row 5 actually closes to `Π_2^p`/`Σ_3^p`, `PROOF.md` L21, L111; `TARGET.md` L41):** The stated upper bounds `(a) ∈ Π_3^p, (b) ∈ Σ_4^p` for fixed-length `I` are strictly true (since fixed-length `⊆` unrestricted), and Lemma 3.19 / Observation 3.20 indeed gives `|MGU_⊆| ≤ e^{C/e}` for *two* fixed-length `ψ`-forms. However, the parenthetical on L111 overlooks that `M(ψ_r)τ ∈ ψ_r` tests a *self*-set-match `E_j(ψ_r)θ' = M(ψ_r)τ`: because no two distinct literals of a fixed-length `M(ψ_r)` unify (**Observation 2.2**, VoR p. 9), each literal `L_a σ_j θ'` must equal `L_a τ`, so `θ'` is uniquely determined and computable in polynomial time. Thus for **fixed-length `I`** (unbounded `C, V, E`, arbitrary `P(a), G`), the exact complexity is **`Π_2^p`-complete for `(a)` and `Σ_3^p`-complete for `(b)`** — the 1-level gap applies only to *non-fixed-length* unrestricted `I`. *(Also note: for `E = 0` everywhere, `(a) ∈ Π_2^p` and `(b) ∈ Σ_3^p` hold directly from Lemma 3.1(3) without requiring limited-form `I`.)*
- **M2 (World-update notation slip, `PROOF.md` L30):** `w` is identified with its set of true positive ground atoms, then written `do(a, w) = (w \ A°(a)) ∪ A(a)` (mirroring VoR p. 33 where `w` is a set of literals). For sets of positive atoms this should be `(w \ A°(a)) ∪ PosEff(a)`. Handled correctly in §3 (L36–37).
- **M3 (Row 1 minor edge cases & schemas, `PROOF.md` L10, L30, L54–58):** (i) Write `|C_in|^{|V(ψ_r)|}` with `0^0 = 1` (or `max(1, |C_in|)^V`) rather than `|C_in|^V` for the `C_in = ∅, |V(ψ_r)| = 0 < V` case; (ii) `(b)` guesses `0 ≤ ℓ ≤ L` and `a_1, ..., a_ℓ ∈ Λ`; (iii) VoR §4.3 p. 28 allows parameterized action schemas (grounded in §4.4 p. 29) and object creation (Ex. 4.3), whereas `PROOF.md` takes `Λ` to be a finite set of ground actions (Row 1 `(a) ∈ P, (b) ∈ NP` still extends cleanly to lifted schemas by including `consts(π)` in `C_in` and allowing `O(L · max_arity)` fresh constants).
- **M4 (Row 3 unbounded arity, `PROOF.md` L19, L87):** Row 3 uses a `k`-ary predicate `P(x_1, ..., x_k)` (`a_max = k`), departing from VoR §2.1 p. 6's constant-arity assumption (under constant `a_max`, `C = 1` forces `V ≤ a_max`, reducing to Row 1). Consistent with Row 3's table entry (which does not claim bounded `a_max`); Rows 2b and 4 already refute §5.2 at `a_max ≤ 3`.
- **M5 (Cross-reference, wording & `verify.py` scope nits):**
  - `PROOF.md` L17 cites `Remark 4.2`, whereas §4.2 formats it unnumbered (`*(Remark on I-consistency:...)*`); Row 2a's joint consistency+entailment problem is in fact `DP`-complete.
  - `PROOF.md` L66 reuses `G` for both the input graph `(V_G, E_G)` and the goal `{ψ_{K_3}}`.
  - `PROOF.md` L111: pulling `∀ θ'` out when `Σ(ψ_r) = ∅` is valid by padding the empty `Σ(ψ_r)` quantifier with a dummy element (vacuously true).
  - `PROOF.md` L1/L10 (*"tight ... across every syntactic parameter regime"*) and `TARGET.md` L1 (*"Exact Complexity..."*) should be read with the two disclosed open gaps (`TARGET.md` L43) and M1.
  - `PROOF.md` L122 describes `verify.py` as checking *"Theorem 4.4 syntactic `update`"*; specifically, `check_row4_update_and_sem` runs the simplified unsaturated-`ψ_Φ`-plus-exception update (accurately explained in L103), not literal `Saturate(I)` + `update`. `check_row2a_e0_l0` checks `3-COL` via a direct `is_3col` helper rather than calling `semantic_entails_psi` on `ψ_G |= ψ_{K_3}` (it directly compares `generic_sigma_entails_e0` vs `semantic_entails_psi` on 3 `A_I ≠ ∅` instances). `exc_matches` encodes constant-binding exceptions only (matching all reductions; variable-to-variable `σ_i` are verified analytically). `ast_self_audit`'s `banned_names` omits `"float"`, `"divmod"`, `"pow"`, `"round"` (verified absent by independent AST scan above).
  - Preserve exact label `written proof, internally audited` (not externally peer-reviewed; not formalized in Lean 4) in `RESULTS.md` (`TARGET.md` omits the `written proof, internally audited` phrase).
- **M6 (Prior-art & Gate 3 residuals):** Quick web check found no prior formal proof of `PSIPLAN` §5.2 p. 36 (`Babaian 2000` thesis and `AIPS 2000` predate the 2006 LMCS paper's explicit statement that no formal proof existed). Gate 3 should independently check closed-access `Babaian & Schmolze 2009` (*JANCL* **19**(1):7–41, `doi:10.3166/jancl.19.7-41`), `Gao–Liu–Bian 2016`, `OpenAlex`, and `arXiv` once quotas/rate limits recover, and note the conceptual proximity (distinct syntax/action progression) to conjunctive-query containment with disequalities (e.g., Klug 1988; van der Meyden 1997) in any publication summary.
