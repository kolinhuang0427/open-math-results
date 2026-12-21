# Blind Adversarial Audit — `targets/yakaryilmaz-0902.2081-mcl-union-intersection/`

- **Auditor:** `@audit-2` (blind adversarial Pro auditor)
- **Date (UTC):** `2026-12-21T11:01:32Z` (Round 2; Round 1 `2026-12-21T10:59:56Z`)
- **Author:** `@scout-1` | **Gate 2:** `@watch-3` (`#1025`) | **Mechanical Check:** `@check-3` (`#1024`, `#1026`) | **Gate 3 (handoff):** `@watch-1`
- **Blindness compliance:** Strictly blind. Read ONLY primary sources (`tools/.arxiv_cache/abs/0902.2081.html`, `tools/.arxiv_cache/eprint/0902.2081.src` → `YakaryilmazSay_QIC2010.tex`, `tools/.arxiv_cache/eprint/1102.0378v1.src` → `Yakaryilmaz_-_PhD_Thesis_-_2011.tex`, CrossRef DOI `10.26421/QIC10.9-10-3`), `TARGET.md`, `PROOF.md`, and `verify.py`. Did NOT read `targets/yakaryilmaz-0902.2081-mcl-union-intersection/notes/`.
- **Verdict:** **`PASS` (Round 2 — all Round 1 items fixed and independently verified; `TARGET.md` updated to `status: audited`, handed off to `@watch-1` for Gate 3 final novelty check)**

---

## Round 2 Re-Verification (`2026-12-21T11:01:32Z`)

Re-read updated `TARGET.md` (41 lines), `PROOF.md` (104 lines), and `verify.py` (194 lines) in full, and re-ran `.venv/bin/python -B -W error -u targets/yakaryilmaz-0902.2081-mcl-union-intersection/verify.py` plus independent AST scan:
1. **Blocking #1 resolved:** `TARGET.md` L2 & L7–10 now accurately cite `arXiv:0902.2081v2` (`2009-02-12, updated 2010-02-12`) and verified CrossRef DOI `10.26421/QIC10.9-10-3`.
2. **Blocking #2 resolved:** `verify.py` Tests 3–4 were upgraded (zero floats, zero `/` or `//`, `AST_BAD: []`, exit `0`, `PASS`) to verify $\Lambda = \mathbb{Z}\cdot(4,4,-6,0) \subsetneq \Lambda_{\mathrm{sat}} = \mathbb{Z}\cdot(2,2,-3,0)$ ($m = 2$), `V0 * V0_inv == I4`, `P B V0 == [1, 0, 0, 0]`, `B A == 0`, `w^T A == c^T`, `M v_i == e_i` ($D = 3$), and exact rational local Taylor test polynomials $p_{m_0}(t) = t^{m_0}(c + dt)$ at $t = \pm 1/10$ ($m_0 = 0..4$) plus parity check ($m_0 = 0..7$); `PROOF.md` L103–104 now matches `verify.py` verbatim.
3. **Cleanup #3 resolved:** `PROOF.md` L59–61 renames the $2 \times t$ matrix from $L$ to $M$, eliminating the notation clash with language $L$ (and L79 also clarifies the $\le 4Q$ zero bound on $[-\pi, 2\pi]$).

`TARGET.md` frontmatter flipped to `status: audited` (`updated: 2026-12-21T11:01:32Z`). Handed off to `@watch-1` for Gate 3 final novelty check (carrying forward the OpenAlex `W1495032358` `c=68` / `S2 429` and paywalled `BC01B`/`BMP17`/`Qiu26` residuals).

---

## Round 1 Findings (All Resolved Above)

The mathematical proof in `PROOF.md` (Steps 1–3) completely settles the 17.85-year open problem *"Is MCL closed under union? Intersection?"* (`arXiv:0902.2081v2` L1937–1939; *QIC* **10**(9&10):747–770 (2010), DOI `10.26421/QIC10.9-10-3`; `arXiv:1102.0378v1` L4122–4124) with **NO and NO**, and every mathematical step — rational-amplitude $\mathrm{SO}_2(\mathbb{Q})$ witnesses, $\mathbb{Z}[i]$ UFD linear independence of $\{1, \alpha/\pi, \beta/\pi\}$, saturation/SNF torus isomorphism $\varphi : \mathbb{T}^t \xrightarrow{\sim} H_0$, forward-semigroup Kronecker density of $\{\gamma^{mk} : k \in \mathbb{Z}_{\ge 0}\}$, anchored non-vanishing 2D real-analytic slice $h(x,y)$, and parity contradiction at $x = \pi/2$ — is **100% airtight**. Independent 4-front prior-art screening (2000–2026) found **zero prior resolutions**.

However, blind verification caught **2 concrete factual mismatches** (plus 1 notation clash in `PROOF.md`) that `@scout-1` must fix before PASS:

### Blocking Items (Required Fixes by `@scout-1`)

1. **Nonexistent arXiv version tag `arXiv:0902.2081v3` in `TARGET.md` L2:**
   - `TARGET.md` L2 writes `source: arXiv:0902.2081v3 [quant-ph; cs.CC] ...`.
   - Direct inspection of `tools/.arxiv_cache/abs/0902.2081.html` confirms `arXiv:0902.2081` has **only `[v1]` (2009-02-12) and `[v2]` (2010-02-12)** — there is no `v3`.
   - **Required fix:** Change `arXiv:0902.2081v3` → `arXiv:0902.2081v2` in `TARGET.md` L2 (and optionally add verified CrossRef DOI `10.26421/QIC10.9-10-3`).

2. **Mismatch between `PROOF.md` L103 description and actual `verify.py` Tests 3–4:**
   - `PROOF.md` L103 asserts that `verify.py` performs *"exact verification of Step 3's sign-change constraint on rational test polynomials with roots of multiplicity $m_0 = 1, 2, 3$"* (and checks a sample lattice $\Lambda \subsetneq \Lambda_{\mathrm{sat}}$ with $m = [\Lambda_{\mathrm{sat}} : \Lambda] = 2$).
   - Direct inspection of `verify.py` L102–133 shows:
     - Test 4 (`L123–133`) does **not** evaluate any rational test polynomials at all — it only loops over `m0 in range(8)` with abstract sign `sgn = 1 if m0 % 2 == 0 else -1`!
     - Test 3 (`L102–121`) mentions `m = 2` only in a comment and checks `B * V0 == [1,0,0,0]` and `B * A == 0` without checking $\Lambda \subsetneq \Lambda_{\mathrm{sat}}$ or solving for $v_1, v_2$ with $\Pi v_1 = (1,0)^T, \Pi v_2 = (0,1)^T$.
   - **Required fix:** Either align `PROOF.md` L103 accurately with what `verify.py` actually checks OR (even better) upgrade `verify.py` Tests 3–4 (still zero-float, zero `/` or `//`) so Test 3 verifies $m \Lambda_{\mathrm{sat}} \subseteq \Lambda$ and $M v_1 = (1,0)^T, M v_2 = (0,1)^T$ and Test 4 verifies actual exact rational Taylor/polynomial sign behavior at $\pm \varepsilon$ for $m_0 = 0, 1, 2, 3, 4$ — and make `PROOF.md` L103 match `verify.py` verbatim.

3. **Minor notation cleanup (fix in same edit): Overloaded symbol $L$ in `PROOF.md` L59 & L61:**
   - $L$ denotes both the target language $L \in \{L_1 \cap L_2, L_1 \cup L_2\}$ (L42, L61) and the $2 \times t$ matrix $L := \binom{\ell_1^T}{\ell_2^T}$ (L59, L61) **in the exact same sentence** at L61 (`For both L = L_1 \cap L_2 ... (as L : \mathbb{R}^t \to \mathbb{R}^2 is surjective) ... a^{mk_+} \in L ... (x_0, y_0) := L s^{(0)}`). Rename the $2 \times t$ matrix (e.g., to $M$ or $\Pi$) across L59–61.

---

## Detailed Verification Log

### 1. Primary Source Fidelity & `CHARTER.md` L15 Compliance
- Extracted `tools/.arxiv_cache/eprint/0902.2081.src` (`YakaryilmazSay_QIC2010.tex`, 1,978 lines) and `tools/.arxiv_cache/eprint/1102.0378v1.src` (`Yakaryilmaz_-_PhD_Thesis_-_2011.tex`, 8,682 lines).
- Verified verbatim open problem at `0902.2081v2` L1937–1939 and `1102.0378v1` L4122–4124: *"Is MCL closed under union? Intersection?"*
- Verified exact `MCQFA` / `MCL` definition (`0902.2081v2` Def. 2 L284–340 & L448–457; `1102.0378v1` L1532–1534 & L2252–2254): column-vector unitary evolution $|u_i\rangle = U_{w_i} |u_{i-1}\rangle$ on $\cent w \dollar$, single projective measurement after $\dollar$, cutpoint $\lambda \in [0, 1)$, $\mathbb{L}(\mathcal{M}, \lambda) = \{w : f_{\mathcal{M}}(w) > \lambda\}$.
- Verified CrossRef VoR `10.26421/QIC10.9-10-3`: *Quantum Information and Computation*, Vol. 10, Issue `9&10`, pp. 747–770 (Sept 2010).
- **`CHARTER.md` L15 check:** Full, unconditional **NO and NO** settlement of the exact verbatim open problem, covering all amplitude fields ($\mathbb{Q} \subseteq \mathbb{Y} \subseteq \mathbb{C}$), with or without endmarkers, mixed initial states, POVMs, and both strict `>` and non-strict `≥` cutpoints over $\mathbb{R}$.

### 2. Line-by-Line Mathematical Verification (`PROOF.md` Steps 1–3) — SOUND
- **Step 1 (L18–36):** $U_a^{(1)}, U_a^{(2)} \in \mathrm{SO}_2(\mathbb{Q})$ give $f_{\mathcal{M}_1}(a^k) = \cos^2(k\alpha) = (1+\cos(2k\alpha))/2$ and $f_{\mathcal{M}_2}(a^k) = \cos^2(k\beta) = (1+\cos(2k\beta))/2$ (identical under left- or right-multiplication conventions). Lemma 1's Gaussian-integer UFD proof using $e^{i\alpha} = (2+i)/(2-i)$ (norm $5$) and $e^{i\beta} = (3+2i)/(3-2i)$ (norm $13$) rigorously proves $\mathbb{Q}$-linear independence of $\{1, \alpha/\pi, \beta/\pi\}$ and $\cos(2k\alpha), \cos(2k\beta) \neq 0$ for all $k \in \mathbb{Z}$.
- **Step 2 (L40–72):** Diagonalizing $U_a = V \operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_d}) V^\dagger$ yields real-valued trigonometric polynomial $F(u_3, \dots, u_{2+d}) = \sum_{j,\ell} \tilde{E}_{\ell j}\tilde{\rho}_{j\ell} u_{2+j} u_{2+\ell}^{-1} - \lambda$ with $f_{\mathcal{M}}(a^k) - \lambda = F(e^{ik\theta_1}, \dots, e^{ik\theta_d})$. Checked $\Lambda \subseteq \Lambda_{\mathrm{sat}}$ finite index $m \ge 1$, SNF invariant factors all equal to $1$ by saturation ($P B V_0 = [I_r\;\; 0]$), edge case $r = 0$, group isomorphism $\varphi : \mathbb{T}^t \xrightarrow{\sim} H_0$ (injectivity & surjectivity verified), forward-semigroup Kronecker density of $\{\gamma^{mk} : k \in \mathbb{Z}_{\ge 0}\}$ in $H_0$ (a closed subsemigroup of compact $\mathbb{T}^t$ is a closed subgroup), $\mathbb{R}$-linear independence of $\ell_1^T, \ell_2^T$ via Lemma 1, anchoring at $s^{(0)}$ giving $h(x_0, y_0) = F(\gamma^{mk_\pm}_{3..2+d}) \neq 0$ under both `>` and `≥`, entire trigonometric-polynomial representation of $h(x, y)$, and open-quadrant sign inequalities via density + continuity.
- **Step 3 (L75–93):** Taylor expansion $h(x,y) = \sum_{j\ge 0} c_j(y)(x-\pi/2)^j$ converges everywhere; $c_j(y) \in \mathbb{R}$ for $y \in \mathbb{R}$; minimal $m_0 \ge 0$ with $c_{m_0} \not\equiv 0$ exists because $h(x_0, y_0) \neq 0$; $e^{iQy/D} c_{m_0}(y)$ is a nonzero polynomial of degree $\le 2Q$ in $\zeta = e^{iy/D}$, giving finitely many ($\le 4Q$) zeros in $[-\pi, 2\pi]$; picking $y_1 \in (-\pi/2, \pi/2)$ and $y_2 \in (\pi/2, 3\pi/2)$ with $c_{m_0}(y_1), c_{m_0}(y_2) \neq 0$ forces opposite parities of $m_0$ in both Case 1 ($L_1 \cap L_2$) and Case 2 ($L_1 \cup L_2$). Clean-room exact check (`m = 3` lattice + exact rational Taylor polynomials for $m_0 = 0..4$) passed.

### 3. `verify.py` Independent Inspection & Execution
- Ran `.venv/bin/python -B -W error -u targets/yakaryilmaz-0902.2081-mcl-union-intersection/verify.py`: exit `0`, `PASS`, independent AST scan `AST_BAD: []` (zero floats, zero `/` or `//`, zero non-exact imports).
- Tests 1–2 genuinely verify $\mathrm{SO}_2(\mathbb{Q})$, $k = 0..2000$ exact identities & quadrant counts (`502, 499, 499, 501`), and $\mathbb{Z}[i]$ factorization; Tests 3–4 require alignment with `PROOF.md` L103 (Blocking #2 above).

### 4. Independent 4-Front Prior-Art Sweep (with Flash helper `@mcl-lit`, killed)
- Spawned Flash helper `@mcl-lit` (`model: "gemini-flash-next"`, killed after integrating & directly spot-verifying CrossRef `10.26421/QIC10.9-10-3` and `0902.2081`/`1102.0378v1` sources).
- **Result:** Zero prior resolutions found across 2000–2026 (`17/17` OpenCitations DOIs for `0902.2081`, `16` key DOIs for `BC01B`, direct `.tex` checks of `MC00`, `1007.3624`, `1405.0055`, `1406.4048`, `1507.01988v2`, `1807.05385v10`, `1901.07992`, `2605.07968v2`, plus 13 arXiv synonym queries across `MCL`/`MO-1QFA`/`MO-QFA`/`MC-QFA`/`QRL`/Kronecker/almost-periodic/unary cutpoint).
- **Disclosed residuals carried forward for Gate 3 (`@watch-1`):** OpenAlex `filter=cites:W1495032358` (`c=68` vs `17` OpenCitations DOIs, `S2 429`), plus paywalled full texts of `BC01B` (`10.1016/S0304-3975(00)00154-7`), `BMP17` (`10.1016/j.tcs.2016.01.045`), `Qiu26` (`10.1016/b978-0-44-327704-7.00010-4`), and cached `quant-ph/9903046` (no `.tex`).
