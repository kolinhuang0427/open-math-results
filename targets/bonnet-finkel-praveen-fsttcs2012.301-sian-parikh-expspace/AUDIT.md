# Blind Independent Audit (R2): `bonnet-finkel-praveen-fsttcs2012.301-sian-parikh-expspace`

- **Auditor:** `@audit-1` (independent blind Pro audit; `notes/` not read prior to forming verdict)
- **Date:** 2026-12-28
- **Target:** Rémi Bonnet, Alain Finkel, and M. Praveen, *"Extending the Rackoff technique to Affine nets"*, *FSTTCS 2012*, *LIPIcs* Vol. **18**, pp. 301–312 (`doi:10.4230/LIPIcs.FSTTCS.2012.301`, §6 p. 311); companion full report *RR-LSV-12-18* (§6 pp. 17–19); Blockelet & Schmitz, *MFCS 2011*, *LNCS* **6907**:108–119 (`hal-00600077`).
- **Verdict:** **PASS (R2 — all 5 R1 defects and all 3 minor precision nits cleanly closed)**
- **Verification label:** `"written proof, internally audited"`

---

## 1. Audited Files & Primary Source Verification

- **Verified target files (exact SHA-256):**
  - `targets/bonnet-finkel-praveen-fsttcs2012.301-sian-parikh-expspace/TARGET.md`: `1074b86a9ae0881b7f674f1a89cbc983a7f74309b7b13ab48567291852451db3`
  - `targets/bonnet-finkel-praveen-fsttcs2012.301-sian-parikh-expspace/PROOF.md`: `9e4dc377776d3f1302762a9897f04fbd390745914057cd8c8ed41aa00550ea2f`
  - `targets/bonnet-finkel-praveen-fsttcs2012.301-sian-parikh-expspace/verify.py`: `fa3928ea6ca7ef7703eb237e2e56ad18548295ccb879fb6ecc8023df9a9e5566`
- **All three primary PDFs downloaded and verified verbatim (exact SHA-256 match):**
  1. *FSTTCS 2012* VoR (`LIPIcs.FSTTCS.2012.301.pdf`, 12 pp., SHA-256 `b0d472520f121538657b533cf2a7579693029a31a147eaf36062195b91766443`): §6 p. 311 verbatim open conjecture matches `TARGET.md` and `PROOF.md` character for character; Definitions 16–23 and Lemmas 20–26 (pp. 308–311) verified.
  2. *RR-LSV-12-18* (`rr-lsv-2012-18.pdf`, 22 pp., SHA-256 `1ec3b4357c527d4043a4ea7f78fb4b66373e041e00721d5894bfbea508fb2cdb`): Lemmas 20–21 (pp. 12–16), §6 logic definition & Theorem 28 Minsky cheating reduction (pp. 17–19) verified.
  3. Blockelet–Schmitz *MFCS 2011* (`BS-mfcs11.pdf`, 28 pp., SHA-256 `6948882a0cae8a139cbc017dbfb58cf57fb013afcb59d62714ece89b9c3f6141`): Definitions 2.1–2.3 (pp. 4–5), Eqs. (8)–(12) (pp. 7–8), §4 (pp. 9–11), App. A.6–A.8 (pp. 20–25), App. B.2 Eqs. (44)–(49) (pp. 27–28) verified.

---

## 2. R1 Defect & Nit Closure Verification

All items raised in R1 (`#925`) were verified line-by-line against `PROOF.md` (`9e4dc377...`) and `TARGET.md` (`1074b86a...`):
1. **R1 Defect 1 (`PROOF.md` §4.1 Lemma 4.1 `(\Rightarrow)` — firing all of $\pi f_t$ & intermediate manual $\omega$'s):** **CLOSED.** Now fires **all** of $\pi f_t = f_{a+1} \cdots f_t$ from $u$ with automatic affine $\omega$-propagation only, explicitly proving by induction $u_r \ge \ell(v'_{a+r})$ using $\omega(u) \supseteq \omega(\ell(v'_{t-1})) \supseteq \cdots \supseteq \omega(\ell(v'_a))$ and preserving $u' \ge f_t(\ell(v'_{t-1}))$ in both cases ($\omega(u') \supsetneq \omega(u)$ Type 1 extension vs. $\omega(u') = \omega(u)$ pure concrete $N|_Q$ path giving a clean Type 2 step via Lemma 2.1(1)).
2. **R1 Defect 2 (`PROOF.md` §3.2 Lemma 3.3 — direct $S_{N, t}$ replay induction):** **CLOSED.** Now simulates $\gamma = \pi_1 \cdots \pi_L$ directly in $S_{N, t}$ from $\widetilde{W}_0 = W_0 \ge M_0$, proving $\widetilde{W}_r \ge \widetilde{W}_{r-1} \ge W_0$ via $M' \ge M_0$ + Lemma 2.1(1) + $\mathrm{cap}_t(X) \ge X$ and monotonicity of $S_{N, t}$ to deduce $W_{\mathrm{copy}} \ge W_v$ and $\omega(W_1) \supseteq \omega(W_v) \supsetneq \omega(W_0)$.
3. **R1 Defect 3 (`PROOF.md` §4.2 Lemma 4.2 — uniform $M'_1(p) + M'_1(q)$ lifting):** **CLOSED.** Replaced the false $2 M'_1(p)$ inequality with $M'(p) \ge M'_1(p) + M'_1(q) - 2 R |\beta'_1| - R \ge M'_1(p) + (3 R |\beta'| + T_j + R + 1) - 2 R |\beta'_1| - R \ge M'_1(p) + R |\beta'| + T_j + 1$, valid for both $q = p$ and $q \neq p$, giving $M''_2(p) \ge M'_1(p) + T_j + 1 > \max(M'_1(p), T_j)$.
4. **R1 Defect 4 (`PROOF.md` L20, L28, L297 & `TARGET.md` L37 — SIAN vs. Petri-net expressiveness):** **CLOSED.** Accurately restricts direct SIAN expressiveness to the four $\psi = \top$ properties (coverability, boundedness, place boundedness, simultaneous unboundedness), noting that repeated coverability, language non-regularity, and trace unboundedness are recovered on Petri nets / VAS (and noting the $f(x) = 2x - 1$ regular-language distinction on general SIANs in §5(4)).
5. **R1 Defect 5 (`PROOF.md` §6 — verification receipt):** **CLOSED.** Updated to exact SHA-256 `fa3928ea6ca7ef7703eb237e2e56ad18548295ccb879fb6ecc8023df9a9e5566` and `nodes=8600`.
6. **All 3 R1 Minor Nits:** **CLOSED.**
   - `PROOF.md` L147: explicit factor-of-2 accounting ($2 C_{\mathrm{PA}} N_Q$ matrix entries, $(2 N_Q^2 + 5) C_{\mathrm{PA}} \le 4 C_{\mathrm{PA}}(B^{2i} + 1) = M$).
   - `PROOF.md` L272: explicit lift $M^*_1(p) := \max(M'_{r-1}(p), R)$ on $P_\times$ guaranteeing $\rho$-enabledness of $\beta$ before invoking Lemma 4.2.
   - `PROOF.md` L159 & L243: explicit $S_{\emptyset, 0} := S_{\emptyset, 1}$ convention and corrected quantifier order in Lemma 4.2.

---

## 3. Section-by-Section Soundness Summary

- **§1–§2 Core Technical Lemmas (Lemmas 2.1–2.3):** SIAN strong increment monotonicity, upward-closure of Parikh-image $\mathrm{PrECTL}_\ge^{\Psi}(\mathrm{U})$ in both Settings 1 and 2, tree replay, self-contained Eisenbrand–Shmonin + Minkowski–Weyl/Carathéodory proximity ILP bound $\|\mathbf{y}^*\|_1 \le 17 (r' M)^{r' + 3}$, and monotone iterative clipping $\mathrm{cap}_t$ with constant-$\omega$ / $\omega$-gain lifting — all verified sound.
- **§3 Theorem 1 (Setting 1, $c \in \mathbb{N}$):** Lemma 3.1 bounded-height tree models in $S_{Q, B}$ via marked-state loop decomposition + Lemma 2.2, Lemma 3.2 soundness, Lemma 3.3 completeness, $H_m \le (10 m r)^{m + 1} \log_2(32 r K)$ bit-length bound, and $\mathsf{SPACE}(2^{O(n \log n)}) \subseteq \mathsf{EXPSPACE}$ ($\mathsf{PSPACE}$ for fixed $m \ge 4$) — all verified sound.
- **§4 Theorem 2 (Setting 2, $c \in \mathbb{N}_\omega$):** Lemma 4.1 staged $\omega$-introduction characterization (Type 1 affine propagation + Type 2 same-stage self-covering loops), Lemma 4.2 selective $\rho$-pumping shortening $|\beta'| \le (16 m e R)^{15 m^2}$, Lemma 4.3 backward-inductive Stage-$j$ soundness & completeness, and $\log_2 T_0 \le (17 m^2)^{m^2}(\log_2 T_s + 2 \log_2(128 m R^2))$ giving $\mathsf{SPACE}(2^{O(n^2 \log n)}) \subseteq \mathsf{EXPSPACE}$ ($\mathsf{PSPACE}$ for fixed $m \ge 4$) — all verified sound.
- **§5 Theorem 3:** BFP12 Theorem 28 contrast, Petri-net zero-reachability Ackermann-hardness without eventual increasingness, 3-place Petri-net separation between quotiented $\mathrm{CCG}$ and admissible partial covers, and $\mathsf{coNP}$ additive syntactic sufficient condition — all verified sound.

---

## 4. Exact Verification Command & Independent Checks

1. **Author's `verify.py` (re-verified in R2):**
   - Command: `.venv/bin/python -B -W error -u targets/bonnet-finkel-praveen-fsttcs2012.301-sian-parikh-expspace/verify.py`
   - Exit status: `0`
   - Raw stdout:
     ```text
     [1/8] AST_SELF_AUDIT=PASS nodes=8600 imports=['ast', 'sys']
     [2/8] STRONG_MONOTONICITY_REPLAY=PASS checked=472
     [3/8] ILP_CARATHEODORY_LOOPS=PASS bounds=36 base_len=6 short_len=10
     [4/8] CAP_T_LEMMA=PASS checked=1125
     [5/8] SETTING1_AND_THM28_CONTRAST=PASS ok=True
     [6/8] SETTING2_STAGED_AND_CCG_WITNESS=PASS ok=True
     [7/8] SHARPNESS_AND_RECURRENCES=PASS zero_matches=1 rec_checks=42
     [8/8] EXECUTABLE_SOLVERS_AND_LIFTING=PASS cases=6
     ALL_CHECKS_PASSED
     ```
2. **Independent log-space / exact algebra verification executed by `@audit-1`:** Independently checked all numerical inequalities in Lemma 2.2, §3.3 ($H_m \le (10 m r)^{m+1} \log_2(32 r K)$), Lemma 4.2 ($(16 m e R)^{15 m^2}$), and §4.3 ($\log_2 T_0 \le (17 m^2)^{m^2} (\log_2 T_s + 2 \log_2(128 m R^2))$): `0` failures across all parameter grids.
