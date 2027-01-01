# Blind Adversarial Audit: `dixon-ginsberg-luks-jair1555-zap-aug-res`

- **Target:** [TARGET.md](TARGET.md) — Heidi E. Dixon, Matthew L. Ginsberg, Eugene M. Luks, and Andrew J. Parkes, *"Generalizing Boolean Satisfiability II: Theory"* (`ZAP 2`), *Journal of Artificial Intelligence Research* **22** (2004), pp. 481–534, `doi:10.1613/jair.1555`, Appendix A, Proof of Proposition 6.11, Footnote 18 (p. 531 / PDF p. 51).
- **Files audited (strictly blind — `notes/` neither listed nor read):**
  - [TARGET.md](TARGET.md)
  - [PROOF.md](PROOF.md)
  - [verify.py](verify.py)
  - Primary sources checked directly: `ZAP 2` (`arXiv:1109.2134.pdf`, 54 pp. = printed pp. 481–534, SHA-256 `40bab14bd7db35d661d5fc82794883b900f314d1c901adf3cf45e3dd56fa065b`) and `ZAP 3` (`arXiv:1109.2142.pdf`, *JAIR* **23**, 2005, pp. 441–531, `doi:10.1613/jair.1656`, SHA-256 `782cd42ddbc35d661d5fc82794883b900f314d1c901adf3cf45e3dd56fa065b`).
- **Verdict:** **`PASS`** *(Pass-2 blind verification: 0 blocking mathematical defects, 0 remaining nits; all 3 Pass-1 nits verified resolved in [PROOF.md](PROOF.md) and [TARGET.md](TARGET.md), [verify.py](verify.py) untouched and passing `RC=0`)*

---

## 1. Scope, Novelty, and Non-Triviality Ruling

**Ruling: VALID, NON-TRIVIAL COMPLEXITY CLASSIFICATION (not trivial/implicit in `ZAP 2` or `ZAP 3`).**

1. **What `ZAP 2` and `ZAP 3` actually establish:**
   - `ZAP 2` §5 (p. 506, PDF p. 26) decomposes computing $\mathrm{stab}(c_i, G_i)$ into four forward subtasks — (1) setwise stabilizer $G_{\{C\}}$, (2) pointwise stabilizer $G_C$, (3) group intersection $G_1 \cap G_2$, and (4) restriction lifting — remarking that polynomial-time algorithms are known only for (2) and (4).
   - `ZAP 3` §4 (Procedure 4.1, pp. 459–462, and Appendix A, pp. 511–512) implements this 9-step forward pipeline using two setwise stabilizers, one group intersection, two pointwise stabilizers, and sifting-inversion lifting (citing Babai & Moran 1988 in Footnote 7 that neither set stabilizer nor group intersection is likely $\mathsf{NP}$-hard).
   - `ZAP 2` Appendix A Footnote 18 (p. 531, PDF p. 51) explicitly leaves the general complexity open: *"In general, augmented resolution is not known to be polynomial in the number of generators of the groups in question. But it is polynomial for groups of restricted form being considered here."*
   - **Neither `ZAP 2` nor `ZAP 3` contains any converse reduction** from `Subgroup Intersection`, `Setwise Stabilizer`, or `GI` to canonical augmented resolution (`CAR`), nor do they collapse `CAR` to a **single** `Subgroup Intersection` call without setwise/pointwise stabilizers or lifting.
2. **Why `PROOF.md` is a genuine, properly scoped resolution:**
   - A forward upper-bound decomposition (`CAR` $\le_p^T$ `{SS, SI}`) does not rule out a polynomial-time algorithm for `CAR` even if `SI` $\notin \mathsf{P}$. Theorem 2 proves the missing **converse** (`SI` $\le_p^m$ `CAR`) while respecting all structural constraints of Definition 5.9 (non-tautological conventionally resolvable clauses $c_1, c_2$, arbitrary possibly intransitive $A, B \le \mathrm{Sym}(\Omega)$ via polytime orbit representatives, and essential use of $\cap W_{m+1}$).
   - Theorem 3 simultaneously improves `ZAP 3`'s 9-step, multi-oracle Procedure 4.1 to a **single-call** functional many-one reduction `CAR` $\le_p^m$ `SI` (on $L_n$, $|\widetilde{S}_i| \le |S_i| + 3$), establishing the exact complexity class `CAR` $\equiv_p^m$ `Subgroup Intersection` (and single-call `GI` $\le_p$ `CAR`).
   - `PROOF.md` (L10–14) is rigorously transparent about scope: it applies strictly to **canonical** augmented resolution (not noncanonical verification in Prop. 5.10(4), p. 519), and frames the result accurately as an exact $\equiv_p^m$ classification / conditional disproof (not an unconditional proof of $\notin \mathsf{P}$).
   - Quick web search confirmed no prior publication establishing `SI` $\le_p^m$ `CAR` or exact `CAR` $\equiv_p^m$ `SI` equivalence.

---

## 2. Primary-Source Fidelity Check

Checked verbatim against `arXiv:1109.2134.pdf` (`ZAP 2`) and `arXiv:1109.2142.pdf` (`ZAP 3`):

- **Definition 4.1 (`W_n`, p. 498 / PDF p. 18) & Footnote 13 (p. 506 / PDF p. 26):** Exact mathematical match (`|W_n| = 2^n n!`, negation-equivariant permutations of $L_n$, generators represented inside $W_n$).
- **Footnote 18 (p. 531 / PDF p. 51):** Quoted **100% character-for-character verbatim** in both `PROOF.md` L9 and `TARGET.md` L19.
- **§5 p. 506 (4 forward subtasks) & Prop. 5.10(4) (p. 519 / PDF p. 39):** Accurately represented in `PROOF.md` L10 and L12.
- **`ZAP 3` §4 pp. 460–462 & Footnote 7:** Accurately cited in `PROOF.md` L10.
- **Definitions 5.7 & 5.9 (pp. 503–504 / PDF pp. 23–24):** Verified **100% character-for-character verbatim** against `arXiv:1109.2134.pdf` pp. 23–24 in both `PROOF.md` L30, L32 and `TARGET.md` L16, L18 *(resolved in Pass-2; see Section 6)*.

---

## 3. Line-by-Line Mathematical Soundness Audit

Every lemma, theorem, corollary, and edge case in [PROOF.md](PROOF.md) was checked line by line:

- **Lemma 1 (Small Generating Sets, L45–48):** **SOUND.** Exact for all $k \ge 0$ (`Sym(U)` size $\le 2$, `W(U)` size $\le 3$ via right-action conjugation $g^{-1}\tau_{u_1}g = \tau_{u_1^g}$ generating $N \cong (\mathbb{Z}/2\mathbb{Z})^k$ and $W(U) = N \rtimes \mathrm{Sym}(U)$).
- **Theorem 2 (`SI` $\le_p^m$ `CAR`, L54–86):** **SOUND.**
  - Checked $m = 0$ ($n = 1$, $c_1 = \{p\}, c_2 = \{\neg p\}$, $S_1 = S_2 = \emptyset$, $\mathrm{stab} \cap W_1 = \{1\}$), $m = 1$, $S_A = \emptyset$ or $S_B = \emptyset$ ($O(m(|S_A| + |S_B| + 1))$ handles empty generating sets), orbit-representative BFS, non-tautological clauses resolving uniquely on $\{p, \neg p\}$, exact closure $c_1^{G_1} = \{p\} \cup X$ and $c_2^{G_2} = \{\neg p\} \cup X$, both inclusions of $\mathrm{stab}(\{c_1, c_2\}, \{G_1, G_2\}) \cap W_{m+1} = \iota(A \cap B)$, essential role of $\cap W_{m+1}$, and generator recovery via $\rho$.
  - Crucially, $U_1 = U_2 = X_{m+1}$ (zero idle variables), so Theorem 2 gives the exact same group under both literal `ZAP 2` Defs. 5.7 & 5.9 and `ZAP 3` Procedure 4.1's support-restricted convention.
- **Theorem 3 (`CAR` $\le_p^m$ `SI`, L90–118):** **SOUND.**
  - Checked BFS without explicit inverses (valid in every finite group since $s^{-1} = s^{\mathrm{ord}(s)-1}$ is a positive power of $s$), $G_i$-invariance of $T_i = K_i \cup \neg K_i = U_i \cup \neg U_i$ and $L_n \setminus T_i$, negation-equivariance and homomorphism property of $\pi_i : G_i \to W(U_i)$, direct product $\widetilde{G}_i = \pi_i(G_i) \times W(X_n \setminus U_i)$ with $|\widetilde{S}_i| \le |S_i| + 3$, equivalence $\omega|_{K_i} = g_i|_{K_i} \iff \omega|_{T_i} = g_i|_{T_i}$ for $\omega, g_i \in W_n$ (handling both single-literal and dual-literal variables in $K_i$), and all edge cases ($c_i = \emptyset \implies \widetilde{G}_i = W_n$, $U_i = X_n \implies \widetilde{G}_i = G_i$).
  - Matches literal `ZAP 2` Definitions 5.7 & 5.9 verbatim (see Nit 2 for a brief note on `ZAP 3` Procedure 4.1's support-restricted variant).
- **Corollary 4 (`CAR` $\equiv_p^m$ `SI`, L120):** **SOUND** (immediate from Theorems 2 and 3).
- **Corollary 5 (`SS`, `Aut`, `GI`, L125–160):** **SOUND.**
  - Part 1 (`SS` $\le_p^m$ `SI` $\le_p^m$ `CAR`): exact for all $S \subseteq \Omega$ including $\emptyset$, singletons, and $\Omega$.
  - Part 2 (`Aut` $\le_p^m$ `SI` $\le_p^m$ `CAR`): $v \le 2$ trivial, $v \ge 3$ proves injectivity of $\phi : \mathrm{Sym}(V) \to \mathrm{Sym}(\binom{V}{2})$ and exact inversion $\{u, w_1\}^\alpha \cap \{u, w_2\}^\alpha = \{u^\pi\}$, handling $E = \emptyset$ and $E = \binom{V}{2}$.
  - Part 3 (`GI` $\le_p$ `Aut` $\le_p$ `SI` $\le_p$ `CAR`): exact across $|V_1| \neq |V_2|$, $|V_1| \le 1$, connected vs. disconnected, complement connectivity proof (distance $\le 2$ via a vertex in a different component), $|V(Y)| = 2v \ge 4 \ge 3$, and subgroup generator test $T \subseteq H \iff \mathrm{Aut}(Y) = H$.

---

## 4. Verification of `verify.py` & Independent Adversarial Checks

1. **Execution of [verify.py](verify.py):**
   Ran `.venv/bin/python -u -B -W error targets/dixon-ginsberg-luks-jair1555-zap-aug-res/verify.py` unseeded and with `PYTHONHASHSEED=1, 2, 3`: **4/4 identical `RC=0`**:
   ```text
   AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=7749
   SUITE1_THM2_SI_TO_CAR=PASS cases=9 W4=384 neg_ctrl_outside_W3=OK
   SUITE2_LEM1_THM3_CAR_TO_SI=PASS w_subsets=24 tests=10 dual=9 empty=3 full=4
   SUITE3_COR5_SS_AUT_GI=PASS ss=5 aut=16 gi=15 disc_neg_ctrl=CAUGHT
   ALL_CHECKS_PASSED
   ```
   Code review of `verify.py` confirmed strict integer-only arithmetic (`+`, `-`, `*`), zero floats/divisions/bitops, exact `W_1..W_4` enumeration, and exact matching of `PROOF.md`'s constructions. *(Note: in `gi_via_aut` L762–793, for $v = 5$ ($2v = 10$), `verify.py` uses a direct component-isomorphism oracle rather than `aut_via_si(10, ...)` to avoid $10!$ timeout, while testing `aut_via_si` directly on $2v \le 6$ and verifying the `K_2 u P_3` vs `K_2 u K_3` swap automorphism `(5,6,2,3,4,0,1,7,8,9)` explicitly — sound, no edit needed.)*
2. **Independent adversarial test script (`scratch/audit_dixon/adv_audit.py`, `RC=0`):**
   - **Theorem 2 on full $W_5$ ($|W_5| = 3{,}840$):** verified **all 66 unordered pairs** of 11 subgroups of $S_4$ (`trivial`, `C2_swap`, `C2_dbl`, `C3`, `C4`, `V4_norm`, `V4_nonnorm`, `S3`, `D8`, `A4`, `S4`) — `66/66` exact match with $\iota(A \cap B)$ and $\rho$-projection.
   - **Theorem 3 randomized fuzzing on full $W_4$ (`384`) and $W_5$ (`3,840`):** verified `50/50` random and adversarial instances (empty clauses, tautological clauses, dual-literal closures, sign-flipping generators, full $U_i = X_n$).
   - **Corollary 5(2) on all 64 labeled graphs on $v = 4$ vertices:** `64/64` exact match between $\phi(\mathrm{Sym}(V)) \cap (\mathrm{Sym}(E) \times \mathrm{Sym}(\Omega \setminus E))$ and $\phi(\mathrm{Aut}(X))$.
3. **Hygiene audit (Pass-2 re-verified):**
   - `PROOF.md`: `0` `file:`-scheme URIs, `0` internal worker/`#seq` leaks, balanced math delimiters (`dd=32`, `sd=940`), valid relative links (`[TARGET.md](TARGET.md)`, `[verify.py](verify.py)`).
   - `TARGET.md`: `0` `file:`-scheme URIs, balanced math delimiters (`dd=0`, `sd=68`), `7/7` valid relative links (including `[PROOF.md](PROOF.md)`, `[verify.py](verify.py)`, `[AUDIT.md](AUDIT.md)`).

---

## 5. Pass-1 Minor Nits (All Resolved in Pass-2)

1. **Nit 1 (`PROOF.md` L28–33 & `TARGET.md` L15–17 — Verbatim quote fidelity) — RESOLVED:**
   Pass-1 noted that `PROOF.md` L28 labeled Definitions 5.7 & 5.9 *"verbatim"* while condensing Definition 5.7 and omitting the middle sentence of Definition 5.9 without `[...]`. Restored verbatim in Pass-2 (see Section 6).
2. **Nit 2 (`PROOF.md` L116–118 — Brief remark on `ZAP 2` vs. `ZAP 3` idle-variable convention) — RESOLVED:**
   Pass-1 requested a short remark after Theorem 3 clarifying `ZAP 2` literal Definitions 5.7 & 5.9 vs. `ZAP 3` Procedure 4.1's support-restricted idle-variable convention (and noting Theorem 2 is unaffected since $U_1 = U_2 = X_{m+1}$). Added at `PROOF.md` L119 (see Section 6).
3. **Nit 3 (`PROOF.md` & `TARGET.md` — Verification link & stale `screened` header/disclaimer) — RESOLVED:**
   Pass-1 requested linking `[verify.py](verify.py)` with its verification scope from `PROOF.md`, and updating `TARGET.md` from stale `screened`-only wording / *"not yet downloaded"* to link `[PROOF.md](PROOF.md)`, `[verify.py](verify.py)`, and `[AUDIT.md](AUDIT.md)`. Completed in Pass-2 (see Section 6).

---

## 6. Pass-2 Blind Re-Verification (`PASS`)

Re-read updated [PROOF.md](PROOF.md) (170 lines) and [TARGET.md](TARGET.md) (27 lines) strictly blind (`notes/` neither listed nor opened), confirmed [verify.py](verify.py) untouched (`git diff --stat` empty), and re-verified every Pass-1 nit:

1. **Nit 1 — VERIFIED RESOLVED:** `PROOF.md` L30 & L32 and `TARGET.md` L16 & L18 now quote `ZAP 2` Definitions 5.7 & 5.9 (`arXiv:1109.2134.pdf`, PDF pp. 23–24 / printed pp. 503–504) character-for-character verbatim, including *"we will say that"* and the final $\mathrm{stab}(K_i, G_i)$ notation sentence in Definition 5.7, and *"Suppose that"* plus the middle noncanonical-resolvent sentence in Definition 5.9.
2. **Nit 2 — VERIFIED RESOLVED:** `PROOF.md` L119 adds a clean, accurate two-sentence remark explaining that Theorem 3 matches literal `ZAP 2` Definitions 5.7 & 5.9 (carrying $W(X_n \setminus (U_1 \cup U_2))$ on idle variables), whereas replacing $W(X_n \setminus U_i)$ with $W((U_1 \cup U_2) \setminus U_i)$ yields the identical single-call $\le_p^m$ reduction under `ZAP 3` Procedure 4.1's support-restricted convention, and Theorem 2 is completely unaffected since $U_1 = U_2 = X_{m+1}$.
3. **Nit 3 — VERIFIED RESOLVED:** `PROOF.md` L170 now links `[verify.py](verify.py)` with its exact independent verification scope (`W_1..W_4`, all 9 Theorem 2 cases, Lemma 1 / Theorem 3 across all $24$ subsets and edge cases, and Corollary 5 `SS`/`Aut`/`GI` suites). `TARGET.md` is updated to `Status: candidate`, `Updated: 2027-01-01T08:20:00Z`, records the verified `arXiv:1109.2134v1` local SHA-256, removes stale `screened`-only / *"not yet downloaded"* disclaimers, and links `[PROOF.md](PROOF.md)`, `[verify.py](verify.py)`, and `[AUDIT.md](AUDIT.md)`.
4. **Regression & hygiene checks — PASS:**
   - Re-ran `.venv/bin/python -u -B -W error targets/dixon-ginsberg-luks-jair1555-zap-aug-res/verify.py` -> `RC=0` (`AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=7749`, `ALL_CHECKS_PASSED`).
   - All mathematical arguments in Lemma 1, Theorems 2–3, and Corollaries 4–5 remain unchanged and sound.
   - Hygiene checks pass on `PROOF.md`, `TARGET.md`, and `AUDIT.md` (`0` `file:`-scheme URIs, `0` internal worker/`#seq` leaks in `PROOF.md`/`AUDIT.md`, balanced math delimiters, all relative links valid).

**Final Verdict: `PASS`** (0 blocking defects, 0 remaining nits).
