# Blind Adversarial Audit Report: `kolarz-moczurad-dmtcs455-directed-figure-codicity`

- **Auditor:** `n2-audit-18` (temporary Neon blind auditor; `notes/` and prior board rationale not consulted)
- **Date:** 2026-12-29
- **Verdict:** **PASS** *(R2 delta audit, 2026-12-29; R1 was FAIL for 3 localized fixes B1–B3 — see Section 8)*
- **Summary:** Verified verbatim against all 14 pages of Kolarz & Moczurad, *DMTCS* **11:2** (2009), pp. 1–14 (`doi:10.46298/dmtcs.455`). The `PSPACE` upper bound (Claims 2.1–2.3, Section 2.3), the genuine counterexample/fix for the missing common-prefix phase in Kolarz & Moczurad (2009) (p. 6 & Step 5, p. 9), and the two-stream parity-staggered zipper `PSPACE`-hardness reduction (Claims 3.1–3.2, binary encoding, and $\pi_1$ corollary) are all mathematically sound and passed both `verify.py` (exit `0`, zero warnings) and clean-room checks. However, `PROOF.md` contains three localized, easily fixed blocking issues: (B1) `Main Theorem (3)` claims $\operatorname{tran}(x) = (2, 0)$ for $m = \pi_1$, whereas §3.4 proves $\operatorname{tran}(f^\dagger) = (-2, 0)$ without applying the 1-line horizontal reflection $(x, y) \mapsto (-x, y)$; (B2) two literal quantitative typos (`L211` states *"each figure has $O(k)$ pixels"* when `START_F/G` have $2k^2 + k + 15 = \Theta(k^2)$ pixels; `L225` sets $N_{\mathrm{col}} = 2(L+1)k + 2$ instead of $2(L+1)k + 4$ and omits $x = N_{\mathrm{col}}$ from the range); and (B3) `L280–282` (Step 2) forward-references Step 3's parity invariant while Step 3 assumes Step 2 (needs a single simultaneous induction on $m \in (m_0, m_1)$), `L119`/`TARGET.md:30` write $O(M^6 \log |\Sigma|)$ bits (which is $0$ when $|\Sigma| = 1$; should be $O(M^6 \log(|\Sigma| + 1))$) plus no $X = \emptyset$ guard at `L35`, and neither `PROOF.md` nor `TARGET.md` includes a Non-Claims section (and `TARGET.md` omits `PROOF.md`/`verify.py` SHA-256 hashes).

---

## 1. Audited Artifacts & SHA-256 Hashes

All target files were inspected read-only and left unmodified:

| File | SHA-256 | Notes |
| --- | --- | --- |
| `targets/kolarz-moczurad-dmtcs455-directed-figure-codicity/TARGET.md` | `83f7985daaf2b7f6df6e130cd7d0b509966cd9cd2dc3aa9a37cb1fc467ad9cc5` | Audited in full (32 lines) |
| `targets/kolarz-moczurad-dmtcs455-directed-figure-codicity/PROOF.md` | `7eb663f826aee225792e13f2173f90b6bd5683bee248b5bbbe602efc11b1bf3a` | Audited in full (340 lines) |
| `targets/kolarz-moczurad-dmtcs455-directed-figure-codicity/verify.py` | `b1027d8aa5ce838153b586026d9da829981058bb3b6b29b92987b90ad070eb79` | Audited in full (1078 lines) & executed |
| `scratch/dmtcs_harvest11/dmtcs_455.pdf` | `e4f160c137365750ed4e0a27b34693ce705a4cae1ee40ee7baff09f57a11b380` | Primary VoR PDF (14 pages, read in full; p. 10 inspected visually) |
| `notes/check-3.md` | `b863bc35c02876f6b0127888a8025ba78552bf5ff2491717d436b2bfa4547384` | **Not read** (blind audit) |
| `notes/novelty-g2-watch-2.md` | `406a151a8742bbc4cec1ab80f2d3029f7010d974e1a4aaae2697fb029e837c5c` | **Not read** (blind audit) |
| `/Users/kolin/.gemini/antigravity/brain/5ef51ae5-65b2-486f-acb9-1ef2605aa7d3/scratch/clean_audit_dmtcs455.py` | `8039323151990d7c68d9ac4ea4f689aeaceb77bb535d69e17ba4a361a6f39fe0` | Clean-room audit script |

---

## 2. Primary-Source Statement Fidelity

- **Verbatim quote (`dmtcs_455.pdf`, Section 7 "Final remarks", p. 12):**
  > *"It is interesting to note that the complexity of the codicity verification algorithm depends on the angle spanned by the translation vectors of figures. Bigger angles result in higher complexity, since there are more configurations to check. The obvious upper bound is exponential in the size of “bounding areas” defined in Section 4; this in turn grows like $\tan(\alpha/2)$, where $\alpha$ is the angle in question. However, at $\alpha = \pi$ the complexity drops radically because of Theorem 1. At the other end of spectrum, when the angle tends to zero, the figures resemble words and the algorithm becomes similar to the Sardinas and Patterson’s algorithm, cf. Example 8. Estimating the complexity is an obvious subject for further research."*
  - Exact match with `TARGET.md:8` (which elides the three middle sentences with `...`).
- **Definitions 1–3, Theorem 1, Examples 6–8 (`dmtcs_455.pdf`, pp. 2–4, 10–11):**
  - Finite non-empty $\Sigma$, $\ell_1$-distance, $\Gamma(U)$, 4-connectedness, directed figures $(D, b, e, \ell)$ up to translation, empty figure $\varepsilon$, associative $m$-catenation $\circ_m$, and code definition all match `PROOF.md:9–17` verbatim.
  - Theorem 1 (necessary one-sidedness condition, p. 4) matches `PROOF.md:40, 47`.
  - Examples 6, 7, and 8 (pp. 10–11, visually confirmed on p. 10) match `verify.py:541–565`.
  - The Kolarz & Moczurad (2009) omission noted in `PROOF.md:108–111` (no common-prefix phase before diverging on $x \neq y$, appearing on both p. 6 and Step 5 on p. 9) is **genuine**, and the 3-figure $\pi_1$ counterexample $x_0 \circ_{\pi_1} x_1 = x_0 \circ_{\pi_1} y_1$ is valid.

---

## 3. Independent Mathematical Audit (Core Proof = Sound)

- **Section 2 (`DIRECTED-FIGURE-CODE` $\in \mathsf{PSPACE}$):**
  - **Claim 2.1:** Exact CCW ray sorting, antiparallel certificate $\|r_b\|_1 r_a + \|r_a\|_1 r_b = (0,0)$, and 3-ray Jacobi/Cramer certificate verified for all cases ($s = 1$, $s = 2$, $s \ge 3$). **Sound.**
  - **Claim 2.2:** $CE^+(e)$ monotonicity and immutability of $CE^-(e)$ verified. **Sound.**
  - **Claim 2.3:** Both $s \ge 2$ and $s = 1$ Cramer determinants ($-d$ with $d \ge 1$ and $-(r_{1x}^2 + r_{1y}^2) \le -1$), sign checks, $w \cdot \Delta$ and $n_S \cdot \Delta, n_N \cdot \Delta$ bounds, and $B_{\mathrm{box}} = O(M^3)$ verified. **Sound** (minor clarifications in N1).
  - **Section 2.3 ($\mathsf{NPSPACE}$ algorithm):** Phase 0 ($\mathsf{diff} = 0$) correctly handles arbitrary common prefixes before divergence; Phase 1 ($\mathsf{diff} = 1$) extends the lagging side with respect to $w \cdot \operatorname{end}(\cdot)$, maintaining $|w \cdot (e_x - e_y)| \le R_E$ (and never runs out of factors on the lagging side prior to acceptance); completeness and soundness verified. **Sound** (see B3b for $\log(|\Sigma| + 1)$).
- **Section 3 (`PSPACE`-hardness):**
  - **§3.2 (`X_0` & binary encoding):** All 4 figure families (`START`, `STEP`, `END`, `STOP`, in $F/G$ swapped-row pairs) are 4-connected with $(0,0), (1,0), (2,0) \in \operatorname{dom}(f)$ (preserved under $r$-pixel vertical binary encoding since $r = \lceil \log_2(11 + k + Q) \rceil \ge 4$), $\operatorname{tran} = (2, 0)$, pairwise distinct, and total count $4 + 8|Q_0| + 4\sum_{j=1}^{k-1}|Q_j| + 2\sum_{j=0}^{k-1}|F_j|$ is exact. The $\varepsilon \in \bigcap_j L(A_j)$ 3-figure non-code is valid. **Sound** (see B2a for `START_F/G` pixel count).
  - **Claim 3.1 (Completeness):** Pixel-by-pixel equality of $\mathcal{F}$ and $\mathcal{G}$ (including $k = 2$, $L = 1$, odd spine, all paired rows, and state bridges) verified with zero symbol collisions. **Sound** (see B2b for $N_{\mathrm{col}}$ typo).
  - **Claim 3.2 (Soundness):** Checked adversarial prefix poisoning, `START` restarts, long state bridges from earlier figures overwriting/being overwritten by $\pi_2$, parity lock, counter/mode/bit lock, state lock across `STEP` and `END`, and `STOP` termination ($m_1 = m_0 + 1$ and $m_1 = a - r$ excluded). Every adversarial attack is cleanly blocked. **Sound** (see B3c for Step 2/3 simultaneous induction).
  - **§3.4 ($m = \pi_1$):** Unit shift + endpoint reversal $f^\dagger$ with $\operatorname{tran}(f^\dagger) = (-2, 0)$ satisfies $(0,0) \in \operatorname{dom}(f^\dagger)$, $(-2,0) \in \Gamma(\operatorname{dom}(f^\dagger))$, injectivity up to translation, and the exact coordinate shift $2(i-1)+x - (2a-1)$ for reversed $\pi_1$-catenation. Composing with the horizontal reflection $(x, y) \mapsto (-x, y)$ (a monoid automorphism of $(\Sigma^\diamond_{\pi_1}, \circ_{\pi_1})$) yields $\operatorname{tran} = (2, 0)$ (see B1).

---

## 4. Blocking Defects (Localized, Trivial Fixes)

- **B1 (`PROOF.md:24, 328, 338, 340`, `TARGET.md:29, 31`) — `Main Theorem (3)` $\operatorname{tran} = (2, 0)$ vs. §3.4 $(-2, 0)$ for $m = \pi_1$:**
  - `Main Theorem (3)` states `PSPACE`-completeness for $m = \pi_2$ (or $m = \pi_1$) with uniform $\operatorname{tran}(x) = (2, 0)$, whereas §3.4 only constructs $f^\dagger$ with $\operatorname{tran}(f^\dagger) = (-2, 0)$ (and `PROOF.md:340` + `TARGET.md:31` state `(-2, 0)` for $\pi_1$).
  - *Fix:* In §3.4, apply the horizontal reflection $\rho(x, y) = (-x, y)$ to $f^\dagger$ (mapping $(0, 0) \mapsto (0, 0)$, $(-1, 0) \mapsto (1, 0) \in \operatorname{dom}$, $(-2, 0) \mapsto (2, 0) \in \Gamma(\operatorname{dom})$, and acting as a monoid automorphism of $\Sigma^\diamond_{\pi_1}$), thereby proving exact $\operatorname{tran} = (2, 0)$ for $m = \pi_1$ as claimed in `Main Theorem (3)` (and update `PROOF.md:338, 340` and `TARGET.md:29, 31` consistently).

- **B2 (`PROOF.md:211, 225`) — Two literal quantitative/arithmetic errors in §3.2–3.3:**
  - **(a) `L211`:** Claims *"each figure has $O(k)$ pixels"*, whereas `START_F` and `START_G` each have $(8 + 2k) + 3 + 4 + \sum_{j=0}^{k-1}(4j + 1) = 2k^2 + k + 15 = \Theta(k^2)$ pixels (every other figure has $O(k)$ pixels). *Note:* `L217`'s total bit-size $O(r k \sum_j |Q_j|)$ remains valid because there are only $2$ `START` figures and $\sum_{j=0}^{k-1} |Q_j| \ge k$ (since $s_j \in Q_j$).
  - **(b) `L225`:** Sets $N_{\mathrm{col}} = 2(L + 1)k + 2$ for a sequence of $(L + 1)k + 2$ figures of translation $(2, 0)$; the actual end $x$-coordinate is $2((L + 1)k + 2) = 2(L + 1)k + 4$ (and the range $x \in \{0, \dots, N_{\mathrm{col}} - 1\}$ omits $x = N_{\mathrm{col}}$, which is checked at `L229` via `STOP`'s $(2, 0) \mapsto *$). With $N_{\mathrm{col}} = 2(L+1)k + 4$, `L227` (`STOP` spine at $N_{\mathrm{col}} - 1$) and `L229` match consistently.

- **B3 (`PROOF.md:35, 119, 280–282`, `TARGET.md:30, 32`) — Induction order, $|\Sigma| = 1$ / $X = \emptyset$ edge cases, and missing Non-Claims / hashes:**
  - **(a) Missing Non-Claims & `TARGET.md` hashes:** Neither `PROOF.md` nor `TARGET.md` has a Non-Claims section (see Section 6 below), and `TARGET.md` does not record SHA-256 hashes of `PROOF.md` and `verify.py`.
  - **(b) $|\Sigma| = 1$ & $X = \emptyset$:** `PROOF.md:119` and `TARGET.md:30` write $O(M^6 \log |\Sigma|)$ bits, which vanishes for $|\Sigma| = 1$ (each cell has $|\Sigma| + 1$ states: absent vs. labeled); replace by $O(M^6 \log(|\Sigma| + 1))$. Also explicitly handle $X = \emptyset$ (trivially a code) before taking $\max_{x \in X}$ at `L35`.
  - **(c) Step 2/3 forward reference (`L280–282`):** Step 2 proves "no `START` in $(m_0, m_1)$" by citing Step 3's parity invariant at $m - 1$, while Step 3 assumes no `START` in $(m_0, m_1)$. Combine into a single simultaneous strong induction on $m \in (m_0, m_1)$ (ruling out `START` at $m$ using the parity invariant at $m - 1$, then establishing the simulation invariant at $m$).

---

## 5. Non-Blocking Nits

- **N1 (Section 2 small clarifications, `PROOF.md:85, 100–104, 128, 131`):** Clarify $x, y \in X^+_m$ (non-empty) in Claim 2.3 (since `dmtcs_455.pdf` p. 3 uses $X^\diamond_m$ for the generated monoid, whereas `L100` requires $\operatorname{dom}(y) \neq \emptyset$); at `L102` note explicitly that $-n_S \cdot t \le w \cdot t$ uses $n_S \cdot t, n_N \cdot t \le 0$ and $w \cdot t = (-n_S \cdot t) + (-n_N \cdot t)$ for $s \ge 2$ (and $n_S \cdot t = 0$ for $s = 1$), and at `L104` mention the $s = 1$ case; at `L128` clarify that checking $C' \setminus C$ iterates only over $\operatorname{dom}(L'_x) \cup \operatorname{dom}(L'_y)$ (not all of $\mathbb{Z}^2$); at `L131` note explicitly that the lagging side cannot already be exhausted prior to acceptance (since every remaining figure adds $\ge 1$ to $w \cdot \operatorname{end}$).
- **N2 (Section 3 minor wording, `PROOF.md:185, 293, 307`):** `L185` omits `(2, 0) -> *` (already stated in `L179` and included in `verify.py:641`); `L293` omits explicitly stating that $v'_{m_0+1}$ must be `STOP_G` to avoid a domain mismatch on $(X_{\mathrm{base}}, 7)$; `L307` shorthand $(x_n, 6) = (x_n, 7) = \mathrm{DONE}$ means $(x_n, 6) = \mathrm{DONE}$ in $P_v$ and $(x_n, 7) = \mathrm{DONE}$ in $P_u$.
- **N3 (Lemma 1 sketch, `PROOF.md:147–150`):** `L147` writes $(\# \Delta^n)^+ \#$ (allowing $T = 0$, rejected by $A_{\mathrm{acc}}$ since $q_0 \neq q_{\mathrm{acc}}$); `L148` writes $O(d)$ states for $A_{\mathrm{acc}}$ (decoding $d$-bit codewords uses $O(2^d)$ states, still $O(1)$ since $d$ is constant); `L149` uses Unicode `⊣` rather than `\dashv`; `L150`'s "If $n + 2 < 2$" is vacuous since $n \ge 1$.
- **N4 (`verify.py` hygiene):** Dead/unused variables `fw, fx, fy, fz` with draft comment `# Wait: ...` (`L546–549`) and unused `r_n1` (`L886`); `"fl" + "oat"` check (`L37`); bare `ALL_CHECKS_PASSED` stdout with no summary counts; `build_lba_dfas` (`L956–1030`) checks the 3 predicates as Python functions rather than constructing explicit DFA transition tables; `is_code_exact` tests only `pi1`/`pi2` (not an arbitrary associative merge table $m$). Also `verify.py` does not test a binary-encoded NO-instance with `is_code_exact` (confirmed passing in Section 6 below).
- **N5 (`TARGET.md:6, 30`):** PDF p. 1 lists acceptance May 22, 2009 (~17.6 yrs as of Dec 2026; Crossref `issued` is `2009-01-01`). The K&M (2009) common-prefix omission also appears on p. 6 (*"Obviously $X$ is not a code iff there exist $x, y \in X$..."*), not only Step 5 on p. 9.

---

## 6. Independent Verification & Verbatim Command Output

### 6.1 Repository Verification Script
- **Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/kolarz-moczurad-dmtcs455-directed-figure-codicity/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  ALL_CHECKS_PASSED
  ```

### 6.2 Clean-Room Adversarial Checks
- **Script:** `/Users/kolin/.gemini/antigravity/brain/5ef51ae5-65b2-486f-acb9-1ef2605aa7d3/scratch/clean_audit_dmtcs455.py` (tests `classify_vectors` on 200 random integer vector sets; checks $|\Sigma| = 1, s = 1, M = 1$ and extreme-angle figures; verifies exact `START_F` size $2k^2 + k + 15$ and exact $N_{\mathrm{col}} = 2(L+1)k + 4$ for $k = 2..5, L = 1, 2$; runs full exact `is_code_exact` BFS on a **binary-encoded** NO-instance over $\{0, 1\}$, on a $k = 2$ NO-instance with both $F_0, F_1 \neq \emptyset$ (`no_start`), and on a $k = 3$ NO-instance (`no_k3`); verifies the exact monoid anti-isomorphism $(\pi_2, (2,0)) \leftrightarrow (\pi_1, (2,0))$ via horizontal reflection $\rho \circ (\cdot)^\dagger$ on 50 random sequences plus a YES-instance witness; and brute-forces all sequences of length $\le 4$ on the K&M Step 5 counterexample).
- **Command:**
  ```bash
  .venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/5ef51ae5-65b2-486f-acb9-1ef2605aa7d3/scratch/clean_audit_dmtcs455.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  bin_pi2 ok states=466
  no_start ok states=2526
  no_k3 ok states=2232
  CLEAN_ROOM_DMTCS455=PASS START_SIZES=[(2, 25), (3, 36), (4, 51), (5, 70)] BFS_STATES=(466, 50, 2526, 2232)
  ```

---

## 7. Non-Claims & Scope Disclosures (To Add to `PROOF.md` / `TARGET.md`)

1. **Status:** Written proof + finite computational verification script only (not peer-reviewed, not Lean-checked); external literature novelty rests with Gate 2/3 (`notes/novelty-g2-watch-2.md` was not read).
2. **Unmodified K&M (2009) algorithm:** This work settles the complexity of `DIRECTED-FIGURE-CODE` itself and establishes `PSPACE` membership via the fixed reduced-configuration algorithm (whose deterministic BFS also yields `EXPTIME` via $2^{O(M^6 \log(|\Sigma|+1))}$ states); it does not give a tighter deterministic runtime bound for K&M's unmodified algorithm (which omits the Phase 0 common-prefix step).
3. **Merging-function scope:** The upper bound holds for *all* finite non-empty $\Sigma$ and *all* associative $m : \Sigma \times \Sigma \to \Sigma$ (with explicit pixel input). `PSPACE`-hardness is proved for fixed $|\Sigma| = 2$ and $m \in \{\pi_1, \pi_2\}$; exact complexity for unary alphabets $|\Sigma| = 1$, specific other merging functions (e.g., commutative/idempotent bands or group operations), bounded-height figures, or partial/non-overlapping catenation without merging (§7, paragraph 2) is not claimed.
4. **Code notion:** Covers uniquely decipherable (UD) directed figure codes under exact equality up to translation; weak equality, MSD/SD/ND codes, and infinite catenations/density are not covered.

---

## 8. R2 Delta Audit (`2026-12-29`) — **PASS**

Re-audited `git diff` of `TARGET.md` and `PROOF.md` (`#1751`) after R1 **FAIL** (`#1731`). `notes/` remains unread; `TARGET.md`, `PROOF.md`, and `verify.py` were inspected read-only and left unmodified.

### 8.1 R2 Artifact SHA-256 Hashes

| File | R2 SHA-256 | Notes |
| --- | --- | --- |
| `targets/kolarz-moczurad-dmtcs455-directed-figure-codicity/TARGET.md` | `385c49ea8151a4b278ce0835709912b3b3d9975a2ff154a43984d82f60e935cb` | Updated; matches `#1751` |
| `targets/kolarz-moczurad-dmtcs455-directed-figure-codicity/PROOF.md` | `0e5b011e7cf2738e0932bf8f98c054afc9c81cb2126213f8c8146359cd9b57e1` | Updated; matches `TARGET.md` & `#1751` |
| `targets/kolarz-moczurad-dmtcs455-directed-figure-codicity/verify.py` | `b1027d8aa5ce838153b586026d9da829981058bb3b6b29b92987b90ad070eb79` | Byte-identical to R1; matches `TARGET.md` |

### 8.2 Disposition of R1 Blocking Defects & Nits

- **B1 — RESOLVED:** Added horizontal reflection $\rho(x, y) = (-x, y)$ (verified involutive $\ell_1$-isometry and monoid automorphism of $(\Sigma^\diamond_{\pi_1}, \circ_{\pi_1})$) giving $f^\ddagger = \rho(f^\dagger)$ with $\operatorname{dom}(f^\ddagger) = \{(1-x, y) : (x, y) \in \operatorname{dom}(f)\}$, $\operatorname{begin}(f^\ddagger) = (0, 0) \in \operatorname{dom}(f^\ddagger)$, $(1, 0) \in \operatorname{dom}(f^\ddagger)$, $\operatorname{end}(f^\ddagger) = (2, 0) \in \Gamma(\operatorname{dom}(f^\ddagger))$, and exact uniform $\operatorname{tran}(f^\ddagger) = (2, 0)$ for $m = \pi_1$; synced `L160`, `L179`, `L338–340`, and `TARGET.md:31`.
- **B2 — RESOLVED:** Corrected `START_F`/`START_G` pixel count to $(8+2k)+3+4+\sum_{j=0}^{k-1}(4j+1) = 2k^2 + k + 15 = \Theta(k^2)$ (other figures $O(k)$; total bit-size $O(rk \sum_j |Q_j|)$ justified via $\sum_j |Q_j| \ge k$) and corrected $N_{\mathrm{col}} = 2((L+1)k+2) = 2(L+1)k + 4$ with range $x \in \{0, \dots, N_{\mathrm{col}}\}$ (noting no $y \ge 1$ pixels at $x = N_{\mathrm{col}}$).
- **B3 — RESOLVED:** Added $X = \emptyset$ reject guard in the $\mathsf{NPSPACE}$ non-codicity machine; updated state-size bound to $O(M^6 \log(|\Sigma| + 1))$ (with $M \ge 1$, valid for $|\Sigma| = 1$); merged Step 2's no-`START` check and Step 3 into a single simultaneous strong induction on $n = 0, \dots, m_1 - m_0 - 2$ (eliminating the forward reference); added `## 4. Scope and Non-Claims` to `PROOF.md` and matching `## Scope and Non-Claims` plus verified SHA-256 hashes of `PROOF.md` and `verify.py` to `TARGET.md`.
- **N1, N2, N3, N5 — RESOLVED.**
- **N4 — UNCHANGED (non-blocking):** `verify.py` left byte-identical by design; the minor hygiene items in N4 (unused `fw, fx, fy, fz`, `r_n1`, `"fl"+"oat"`, bare `ALL_CHECKS_PASSED` stdout) remain non-blocking.

### 8.3 R2 Verification Run (Verbatim)
- **Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/kolarz-moczurad-dmtcs455-directed-figure-codicity/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  ALL_CHECKS_PASSED
  ```
