# Blind Adversarial Audit (`audit-2`) — `fremont-1304.2639-affine-reach-z`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `tools/.arxiv_cache/eprint/1304.2639/main__AS_SUBMITTED_.tex` (Fremont Dec. 2012 / `arXiv:1304.2639v1`, Abstract & §§1–2), `tools/.arxiv_cache/eprint/1905.05114/{intro,prelims,vector-reachability,conclusions}.tex` (Jaax–Kiefer `arXiv:1905.05114v3`), Finkel–Göller–Haase (*MFCS 2013*, `FiGoHa-MFCS13.pdf` browsed directly — Theorem 7, §3.2 p. 11, & Table 1 confirmed verbatim for both $\mathbb{Z}$ and upward-closed $\mathbb{N}$), `TARGET.md`, `PROOF.md`, `notes/check-1-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/fremont-1304.2639-affine-reach-z/notes/check-1-verify.py`
  Exit code `0`:
  `PASS: zero-float/zero-Div check OK; mismatches_all=OK, binary_counter_and_mat2=OK, edges_L1_L2_qeq=OK, random_lbas=(9Y,21N), nondet_csas=(3Y,12N)`
- **Verdict:** **PASS** (0 blocking defects; 1-page "Proofs from the Book" reduction verified line-by-line across every parameter bound, trap invariance, mismatch case, and streaming logspace binary-block formula; 1 tiny LIPIcs theorem-numbering polish noted in §4 for `@attack-3` on `status: audited`).

---

## 1. Statement & Primary Source Fidelity

- `TARGET.md` L27 matches `arXiv:1304.2639v1` Abstract verbatim; `TARGET.md` L32 matches `arXiv:1905.05114v3` `conclusions.tex:10` verbatim (*"As open problem, we highlight the precise complexity (between NP and PSPACE) of (stateless) affine reachability over $\mathbb{Z}$."*).
- Directly verified `FiGoHa-MFCS13.pdf` (Finkel–Göller–Haase, *MFCS 2013*, Theorem 7, §3.2 p. 11, & Table 1): confirms 1-register PRM reachability is in $\mathsf{PSPACE}$ over **both** $\mathbb{Z}$ and upward-closed linear domains (explicitly covering $\varphi(z) \equiv (z \ge 0)$, i.e., `AffineReach_N`). Furthermore, `PROOF.md` L28 notes the self-contained Savitch bound on $[-R, R]$ for the expanding fragment $|a_i| \ge 2$.
- Directly verified `1905.05114v3` `prelims.tex:46` (`prop-matrix-affine` item 2) and `vector-reachability.tex:3` (`thm-vec-reachability`) for Corollary 1 ($\mathsf{UT}[A_{22} = 1]$ vector reachability).

---

## 2. Mathematical Soundness Audit

- **Lemma 1 (Head-encoded clean-up normalization, `PROOF.md` L36–56):** **PASS.** Verified $L = \max(L_0, 2) \ge 2$, $|Q_1| \le (|Q_0| + 2) L + 1$, $s_{\mathrm{init}} \neq s_{\mathrm{acc}}$ (both $q_0 = q_{\mathrm{acc}}$ and $q_0 \neq q_{\mathrm{acc}}$), boundary omission of out-of-bounds moves, deterministic right-sweep + left-wipe to unique $(s_{\mathrm{acc}}, 0, 0^L)$, and $L_0 = 1$ padding.
- **Lemma 2 (LBA $\to$ 1-way CSA, `PROOF.md` L59–82):** **PASS.** Verified cyclic buffer $\mathrm{buf}(h, t)$ under all three moves $\mu \in \{+1, 0, -1\}$ (total left-rotations $1, L, L - 1 \pmod L$, including $L = 2, \mu = -1 \implies L - 2 = 0$), determinism, $s_{\mathrm{acc}}$ sink property, and $\mathsf{L}$-computability.
- **Lemma 3 (Uniform-slope band-escape encoding, `PROOF.md` L87–164):** **PASS.**
  - Parameter bounds verified ($m, s, L \ge 2 \implies D = m + 2 \ge 4$, $k \ge 4$, $(s + 1) D \le a = 2^k < 2(s + 1) D$, $a \ge 16$).
  - **Step 1:** $(s - 1) D \le a - 2D < a - 1 \implies R = a r_{\mathrm{low}} + c(\sigma') \in [0, W - 1]$; injectivity of $\mathrm{enc}$, $\mathcal{V} \subseteq [0, m W - 1] \subset \mathbb{N}$, and $x \neq y$ (so monoid $\langle F \rangle$ and semigroup $F^+$ coincide).
  - **Step 2:** Exact algebraic identity $(\star)$ verified ($a \cdot a^{L-1} = W$); matching $(q'', \sigma'') = (q, \sigma)$ gives $M = q'$ and exact CSA step inside $\mathcal{V}$.
  - **Step 3:** Bounds $b_e < m W$ (using $c(\sigma') < a < a^2 \le W$) and $b_e \ge -((m - 1) a + (s - 1) D) W$ verified; trap invariances $f_e(T_-) \subseteq T_-$ (since $a - m \ge 2m + 6 > 1$) and $f_e(T_+) \subseteq T_+$ (since $2a - (s - 1) D \ge (s + 3) D \ge 5(m + 2) > m + 1$) verified.
  - **Step 4:** All four mismatch cases verified with strict margins ($q'' = q, \sigma'' > \sigma \implies M \ge m + 2$; $q'' = q, \sigma'' < \sigma \implies M \le -3$; $q'' > q \implies M \ge 2m + 4$; $q'' < q \implies M \le -(m + 5)$).
  - **Step 5:** $(1) \implies (2) \implies (3) \implies (1)$ verified cleanly (minimal-index mismatch traps all subsequent iterates in $T_- \cup T_+$ disjoint from $\mathcal{V}$).
  - **Step 6:** Exact MSB-first streaming logspace binary-block emission verified for $x, y$, and all 4 $(A_e, c(\sigma'))$ cases of $b_e$ (including $(A_e - 1) 2^{kL} + (2^{k(L-1)} - 1) 2^k + (2^k - c(\sigma'))$ with $L \ge 2$ and $A_e = 1$ omission).
- **Theorem 1 & Corollary 1 (`PROOF.md` L167–171):** **PASS.** Direct composition of Lemmas 1–3 with `FGH13` and `1905.05114v3` Prop. 1(2) / `thm-vec-reachability`.

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; verified by independent zero-float/zero-`Div` exact computation including all 4 mismatch trap cases, streaming binary-block emission, structured LBAs & $2 \times 2$ matrix traces, and exact $\mathbb{Z}$/$\mathbb{N}$ BFS on 30 random LBAs + 15 nondeterministic CSAs).
- **Established:** Complete resolution of Fremont (2012 / `arXiv:1304.2639v1`) and Jaax–Kiefer (`arXiv:1905.05114v3`, Conclusions L10):
  1. Both stateless 1D affine reachability over $\mathbb{Z}$ (`AffineReach_Z`) and over $\mathbb{N}$ (`AffineReach_N`) are **$\mathsf{PSPACE}$-complete** under $\le_m^{\mathsf{L}}$ reductions (equivalently for monoids $\langle F \rangle$ and semigroups $F^+$), already when all maps share a single uniform positive power-of-two slope $a = 2^k \ge 16$ and $x, y \in \mathbb{N}$ with $x \neq y$.
  2. Vector reachability in $2 \times 2$ upper-triangular integer matrix monoids/semigroups $\mathsf{UT}[A_{22} = 1]$ is $\mathsf{PSPACE}$-complete already with uniform positive determinant $\det(M) = a = 2^k \ge 16$.
- **Not established:**
  1. **Affine reachability over $\mathbb{Q}$** (and general $0$-reachability / vector reachability in $\mathsf{UT}$ with $A_{22} = 0$ allowed) remains open (even decidability is open per `1905.05114v3`).
  2. **Bounded number of generators $|F| = O(1)$** (or bounded slope $a = O(1)$ independent of input size, e.g., $a_i \in \{2\}$): in Lemma 3, $a = 2^k = \Theta(s m)$ and $|F| = |\Delta| = \Theta(|Q_0| |\Sigma_0| L^2)$ grow polynomially with the input LBA; whether stateless `AffineReach_Z` with $|F| = 2$ or constant slope $a = 2$ is $\mathsf{PSPACE}$-complete or in $\mathsf{NP}$ remains open.
  3. **Fremont's `Case (B)`** (positive slopes + a translation $z - k'$): Theorem 1 embeds inside Fremont's expanding `Case 3` ($|a_i| \ge 2$, no translations), leaving the exact complexity of `Case (B)` open (between $\mathsf{NP}$ and $\mathsf{PSPACE}$).

---

## 4. Non-Blocking Citation Polish (Optional for `@attack-3` on `status: audited`)

- `PROOF.md` L26 & L170: `arXiv:1905.05114v3` uses sequential LIPIcs numbering (`Proposition 1`, `Proposition 2`, `Theorem 3` = `thm-fgh` in §2, rather than `Theorem 2.3`; and `thm-vec-reachability` is in §5.2 rather than `Theorem 5.18`). Referencing `§2 (Theorem 3, thm-fgh)` and `§5.2 (thm-vec-reachability)` aligns cleanly with the compiled PDF.
