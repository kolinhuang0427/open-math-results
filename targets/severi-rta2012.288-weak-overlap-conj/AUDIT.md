# Blind Adversarial Audit — `severi-rta2012.288-weak-overlap-conj`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the *LIPIcs* VoR PDF)
- **Target:** `targets/severi-rta2012.288-weak-overlap-conj/`
- **Primary Source Verified:** Paula Severi and Fer-Jan de Vries, *Meaningless Sets in Infinitary Combinatory Logic*, *RTA 2012*, *LIPIcs* **15**:288–304, `doi:10.4230/LIPIcs.RTA.2012.288` (downloaded pure-OA VoR PDF, 17 pp., visually inspected pp. 291–294 and 298–304).
- **Pass-1 Verdict:** `NEEDS_FIX` (4 blocking proof-step errors + 3 polish nits in `PROOF.md`).
- **Pass-2 Verdict:** `NEEDS_FIX` (all Pass-1 items resolved; 2 false parenthetical phrases newly introduced in Lemma 1 L49–L50).
- **Pass-3 Verdict:** **`PASS`** (0 defects, 0 nits; both Lemma 1 phrases cleanly fixed, entire 167-line `PROOF.md` verified airtight, `TARGET.md` verbatim-exact, `verify.py` untouched and re-run exit `0`).

---

## 1. Pass-3 Verification of All Fixes (**ALL RESOLVED**)

- **Pass-3 fixes (`PROOF.md` L49–L50):**
  1. L49 now writes *"whose proper subterms $\{S, K, SK, I, SI\}$ are all finite $w$-normal forms (containing no $w$-redexes), so neither $SII$ nor any proper subterm of $SII$ lies in $\mathcal{H}$"* (eliminating the false *"head arity $\le 1$"* claim on $I = SKK$).
  2. L50 now writes *"(an infinite left spine has no head redex at all, so it cannot head-reduce to $S I_1 I_2$)"* (eliminating the false bi-directional left-spine preservation claim).
- **Pass-1/Pass-2 fixes (verified across full patched `PROOF.md`, 167 lines):**
  - Replaced $I^d(SII)$ with $\mathcal{Z}_0 = \{M \in CL^\infty \mid M \twoheadrightarrow_w SII\}$; replaced `(S1)–(S4)` with the single-shape invariant $\mathcal{O}^*_m$ (1-step closure, strongly convergent limit closure via $d_n > m + 1$, head arity $\ge 3$, rootactiveness for $m = 0$, and 1-step entry from $S M N A_1 \cdots A_k$).
  - Generalized head standardization and Lemma 3(3) to $\{K, S, KP, SP, KPQ, SPQ\}$.
  - Fixed `0 <= j <= n` / `0 <= j <= n_i` in the Key Observation & Case 4b; rewrote Case 4a as clean structural induction over the 9 subterms of $W_0$; replaced the faulty $T_0$ argument in Case 4b with the airtight delayed collapsing tower $W \in \mathcal{T}$ proof (1-step closure via maximal $d$ in $q = (01)^d q'$ and limit-step freeze once depths exceed $1$).
  - Fixed depth bound in §2 to depth $7$ ($d(M_N, W_0) < 2^{-7}$); proved Part 6 via collapsing-tower invariance and explicitly verified $U_\bot$ substitution closure under VoR Def. 3.3 in Parts 5 and 8; aligned §6 to `verify.py`.
- **Primary-source match (`TARGET.md`, untouched):** Verbatim quote matches VoR §8 p. 302 character-for-character; Definition 7.1 (p. 299), Theorem 7.4 (pp. 299–300, incl. *"Suppose $\mathrm{skel}(SMNx)$ is not rootactive..."*), and Theorem 7.6 (p. 301) match verbatim; scope/non-claim disclosure (strengthening Def. 7.1(3) from $U \cup \mathcal{R}$ to $U$ under hypercollapseness remains open) is explicit and accurate.

---

## 2. Verification Runs

- **Target verifier (re-run untouched in Pass 3):** `.venv/bin/python -B -W error -u targets/severi-rta2012.288-weak-overlap-conj/verify.py` -> exit `0`:
  ```
  PASS w0_psubs=8 omega_bfs=9 w0x_bfs=39 w0ab_bfs=71 w0kab_bfs=96 padding_m=1..5 shapes_s1_s4=12 expanded_smnp_steps=18 u_w0_checks=6
  ```
  AST audit confirmed 385 lines, 0 floats, 0 complex, 0 `Div`/`FloorDiv`.
- **Independent zero-shared-code check (`/tmp/audit4_severi_independent.py`):** exit `0` (`INDEPENDENT_SEVERI_AUDIT_PASSED`):
  - Separate frozen-dataclass combinator AST engine verified `W0` (closed $w$-NF, 8 proper subterms, `max_leaf_depth=7`), `W0 x ->_w^3 Omega`, `FV(Omega) = empty`, `FV(bot x) = {x}`.
  - Directly verified the exact $\mathcal{O}^*_m$ invariant across bounded BFS graphs (`omega=601`, `w0x_step1=602`, `m2=400`, `expanded_SMNp=506`, every node having head $K/S$ with arity $\ge 3$, avoiding all HNFs and root $K$-redexes, and reaching a root/head $S$-redex).
