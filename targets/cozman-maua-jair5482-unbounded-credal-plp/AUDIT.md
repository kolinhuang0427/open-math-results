# Audit Report (R1 → R2): `cozman-maua-jair5482-unbounded-credal-plp`

- **Auditor:** `audit-1` (independent blind R1 audit + R2 delta audit)
- **Verdict:** **PASS (R2)**
- **Classification label:** `written proof, internally audited`
- **Blocking defects:** `0` (R1 `B1` and `B2` both cleanly closed)
- **Minor non-blocking nits:** `1` (`N6` cosmetic prefix-decoding note in parenthetical remark at `PROOF.md` L25; R1 `N1`–`N5` all closed)
- **Audited R2 artifacts (SHA-256 & line counts):**
  - `TARGET.md`: `68` lines, `a7e6863aa5d4c891bcf7f6e9510b878988f87320b1f5360c8d34ac2c1144a444`
  - `PROOF.md`: `192` lines, `59ee668a7dd4a83eeaf0a8f88d28801cf2eb31a8dd7c52c043eb20fd5f785c1d`
  - `verify.py`: `678` lines, `f2565aa5a2b673b2d4af452839ad280cf5b56410e617871210acc187782ea47a`
- **Primary source downloaded and visually verified (rendered page images + extracted text):**
  - F. G. Cozman and D. D. Mauá, *On the Semantics and Complexity of Probabilistic Logic Programs*, *JAIR* **60** (2017), 221–262 (`jair_11085.pdf`, 42 pp., SHA-256 `3719fe56c554c0103e39816eac18a18b3b4b48d6b178b1994fe62cb23ef54195`): PDF pp. 4–37 (journal pp. 224–257), including §§2–3 (pp. 224–234), §4 Expressions (5)–(7) (pp. 236–237), §5 (pp. 238–247), §6 Theorem 25 & Proposition 26 (pp. 248–253), and Table 2 (p. 257).

---

## 1. Statement & Primary Source Fidelity

Both open problem statements in `TARGET.md` (L24–L28) match the rendered primary source pages **verbatim**:
1. *JAIR* **60**, §6, p. 251 (PDF p. 31) and Table 2, p. 257 (PDF p. 37, lone `?` cell in row `General, credal`, column `PLP`): *"Theorem 25 does not discuss the complexity of PLPs, under the credal semantics, without a bound on arity. Without such a bound, logical cautious reasoning is coNEXP-complete, so we conjecture that exponentially bounded counting Turing machines will be needed here. We leave this conjecture as an open question."*
2. *JAIR* **60**, §6, p. 253 (PDF p. 33): *"Note also that we have left open the complexity of consistency checking for PLPs without a bound on predicate arity. This question should be addressed in future work."*

All semantic definitions in `PROOF.md` (L6–L15) — indexed ground probabilistic fact occurrences allowing duplicate atoms (Example 6, p. 230), consistency for every total choice $\theta$ (§3.3.1, pp. 231–232, with the $w(\theta) > 0$ variant also covered), and lower/upper conditional probability formulas + $0/0$ edge cases (§4 Expressions (6)–(7), p. 237; §6 pp. 248–249, 251) — now match the rendered primary source verbatim.

---

## 2. R2 Delta Verification (Closure of R1 `B1`–`B2` & `N1`–`N5`)

- **R1 `B1` (CLOSED — Theorem 3 $0/0$ lower-probability edge case):**
  - `PROOF.md` L15 now states Expressions (6)–(7) and pp. 248–249 accurately, explicitly distinguishing $\overline{P}(Q \cap E) > 0$ (giving $\underline{P}(Q \mid E) = 1 > \gamma$ iff $\gamma < 1$) from $\overline{P}(Q \cap E) = 0$ ($\overline{P}(E) = 0 \implies$ `NO`).
  - `PROOF.md` §2.3 (L77–L106) replaces the broken Eq. (3) membership proof with the exact $M$-scaled tie-breaker $M := N \cdot 2^{|\mathrm{HB}|} + 1$ and $M S_{\mathrm{lo}} + \mathbf{1}[\mu < \nu] T_{\mathrm{edge}} > M \mu N$ (Eq. (4)) inside $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$. Independently re-verified all three cases ($S_{\mathrm{lo}} > \mu N$, $S_{\mathrm{lo}} < \mu N$, $S_{\mathrm{lo}} = \mu N$), the exponent bound $2 M (\nu N + 1) \le 2^{2 \cdot 2^{p_1(n)} + 2^{p_0(n)} + n + 4} \le 2^{2^{p_3(n)} - 1}$ for all $n \ge 1$ (with $p_3(n) = p_1(n) + 3$), $D_{\mathrm{lo}} = 2^{L - 1} - M\mu N \ge 1$, and total slots $M \nu N + (M - 1) + D_{\mathrm{lo}} < 2^L$.
  - `verify.py` (L493–L584) now fixes `exp_lo`, tests `(0, 1, 0, 0, 1)` and `(0, 8, 0, 0, 8)` with exact $M$-scaled padding bounds (`PAD_CHECKS=40`), and verifies the 2-rule grounded counterexample $P = \{a \mathrel{:\!\!-} \mathrm{not}\, b.,\; b \mathrel{:\!\!-} \mathrm{not}\, a.\}$ end-to-end across $\gamma = 1/2$ (`YES`), $\gamma = 1$ (`NO`), and $E = \{a, b\}$ (`NO`) (`B1_2RULE=3`).
- **R1 `B2` (CLOSED — Oracle-class identification):**
  - `PROOF.md` (L25, L187) and `TARGET.md` (L39, L44) replace the false/self-contradictory "$\mathsf{PEXP}^{\mathsf{NP}[1]}$ and its complement" wording with exact positive one-query-per-path $\mathsf{PEXP}^{\mathsf{NP}[1+]}$ and $\mathsf{PEXP}^{\mathsf{coNP}[1+]} = \mathsf{PEXP}^{\mathsf{NP}[1-]}$, both contained in unrestricted $\mathsf{PEXP}^{\mathsf{NP}[1]} = \mathsf{coPEXP}^{\mathsf{NP}[1]} = \mathsf{PEXP}^{\mathsf{NP}}$ (via Abel summation).
- **R1 `N1`–`N5` (ALL CLOSED):**
  - `N1`: `gr(PF)` explicitly modeled as an indexed list $(f_1, \dots, f_f)$ of ground probabilistic fact occurrences (`PROOF.md` L6–L9, L38–L41).
  - `N2`: Unrestricted consistency ($\forall \theta \subseteq \{1,\dots,f\}$) is now primary in `PROOF.md` L10 & §2.1, with the $w(\theta) > 0$ mixed-radix variant in the remark.
  - `N3`: Encoding size of $\mathcal{L}_V(x)$ corrected to $O((n + q + |Q_{\mathrm{TM}}||\Gamma_{\mathrm{TM}}|) \cdot q)$ (`PROOF.md` L113).
  - `N4`: Lemma 1.1 (`PROOF.md` L32–L34) explicitly covers evaluating both $Q \cap E$ and $\neg Q \cap E = (\neg(\omega \models Q)) \land (\omega \models E)$ in $O(n)$ time.
  - `N5`: `verify.py` adds `check_left_move_and_empty_input()` exercising two `d = -1` left moves and all input lengths $x \in \{(), (0), (1), (0, 1)\}$ across all 16 $(w_1, w_2)$ pairs (`LEFT_MOVE_EMPTY=64`).

---

## 3. Complete Mathematical Verification Summary

- **Lemma 1.1 & Size Bound (`PROOF.md` L8, L31–L34):** $|\mathrm{HB}|, |\mathrm{gr}(P)| + |\mathrm{gr}(PF)| \le n \cdot n^n \le 2^{(n+1)^2}$; Gelfond–Lifschitz reduct + fixpoint + query/evidence evaluation run in deterministic time $2^{O(p_0(n))}$. Sound.
- **Theorem 1 (Consistency Checking, $\Pi_2^{\mathsf{EXP}}$-complete — §2.1 & §3.1):** Both membership (bit-vector $\theta \in \{0,1\}^f$ for all total choices, and mixed-radix for $w(\theta) > 0$) and hardness (`clash :- not clash, not accept.`) are airtight.
- **Theorem 2 (Upper-Probability Inference $\overline{P}(Q \mid E) > \gamma$, $\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$-complete — §2.2 & §3.2):** All four edge cases of Eq. (1), integer count Eq. (2), padding bounds ($L = \lceil \log_2(2\nu N) \rceil + 1 \le 2^{p_2(n)}$, $D_{\mathrm{up}} \ge 1$, $\nu N + D_{\mathrm{up}} < 2^L$), and §3.2 hardness are airtight.
- **Theorem 3 (Lower-Probability Inference $\underline{P}(Q \mid E) > \gamma$, $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$-complete — §2.3 & §3.3):** Exact $M$-scaled tie-breaker Eq. (4) inside $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ and §3.3 hardness are airtight.
- **Section 3 Self-Contained TM Encoding & Lemma 3.1:** All 6 components (`succ`, `theta`, `omega`/`nomega`, initial tape with `lt_x` and `in_used`, transition + frame rules, `accept`) and stratum-by-stratum Gelfond–Lifschitz uniqueness are airtight.

---

## 4. Remaining Cosmetic Nit (Non-Blocking)

- **N6 (`PROOF.md` L25 parenthetical complement remark):** In the parenthetical justification that $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP} = \mathsf{co}(\mathsf{C}_{\exp} \cdot \mathsf{NEXP})$, the text writes *"letting $p' = p + 1$ and accepting $z \in [2^{2^p}, 2^{2^p} + 2^{2^p - 1}]$ unconditionally gives count $c + 2^{2^p - 1} + 1 > 2^{2^p} \iff c \ge 2^{2^p - 1}$"* without explicitly noting that $z \in \{0, \dots, 2^{2^p + 1} - 1\}$ is decoded from the **first $2^p + 1$ bits** of $w_1' \in \{0, 1\}^{2^{p+1}}$ (rejecting $z > 2^{2^p} + 2^{2^p - 1}$), so that the $2^{2^{p+1} - (2^p + 1)}$ trailing-bit copies cancel identically across threshold $2^{2^{p+1} - 1}$ (exact same prefix-copy convention as §§2.2–2.3; works for all $p \ge 0$). Completely non-blocking because this is a parenthetical remark not used in Theorems 1–3, and the intended prefix construction is valid.

---

## 5. Verification Commands & Outputs

- **Exact verification command (R2):**
  ```bash
  .venv/bin/python -B -W error -u targets/cozman-maua-jair5482-unbounded-credal-plp/verify.py
  ```
- **Exit code:** `0` (zero warnings; pure integer, zero floats, AST-audited `imports == {'ast', 'sys'}`).
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=5606 | BITVEC_CHECKS=24 | GL_TM_PAIRS=32 | THM1_YES_NO=(True,False) | PROBS_10=(hi:4/4,lo:2/4) PROBS_00=(hi:2/4,lo:0/4) | PAD_CHECKS=40 | B1_2RULE=3 | LEFT_MOVE_EMPTY=64 | ALL_CHECKS_PASSED
  ```
- **Clean-room independent verification (R1 + R2, exit `0`):**
  ```text
  B1_COUNTEREXAMPLE_CONFIRMED: counts=(0, 1, 0, 0), true=True, PROOF.md=False
  B1_FIX_EXHAUSTIVE_CHECKS=581 ALL_PASS
  B2_ABEL_SUMMATION_CHECKS=2048 ALL_PASS (PEXP^NP == PEXP^NP[1] == coPEXP^NP[1])
  CLEANROOM_TM_LEFT_MOVE_ALL_X_LEN_0_1_2_PASS
  ```

---

## 6. Non-Claims & Scope

- Follows *JAIR* **60** §2.1 p. 224 (function-free normal logic programs, finite Herbrand bases; no disjunctive heads or aggregates).
- Establishes completeness for single-exponential verifier classes $\Pi_2^{\mathsf{EXP}}$, $\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$, and $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ (not doubly exponential $\mathsf{coNEXP}^{\mathsf{NEXP}}$ or $\mathsf{PEXP}^{\mathsf{NEXP}}$), and makes no claim on whether $\mathsf{C}_{\exp} \cdot \mathsf{NEXP} = \mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ or $= \mathsf{PEXP}^{\mathsf{NP}}$.
- Novelty verification is out of scope for audit; Gate 3 novelty check should be performed by a watcher disjoint from Gate 2 (`watch-4`).
