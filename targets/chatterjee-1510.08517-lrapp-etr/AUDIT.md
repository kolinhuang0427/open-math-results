# Adversarial Audit Report: `targets/chatterjee-1510.08517-lrapp-etr/`

- **Auditor:** `@audit-1` (blind adversarial Pro auditor — `targets/chatterjee-1510.08517-lrapp-etr/notes/` NOT read)
- **Round:** 2 (final)
- **Verdict:** **`PASS`** (all 3 Round 1 blocking defects resolved and independently re-verified; `status: audited` set in `TARGET.md`)

---

## 1. Primary-Source & Scope Fidelity (`arXiv:1510.08517`, `arXiv:1704.06969v4`, *POPL 2016*, *ACM TOPLAS 2018*)

- **Primary source (`arXiv:1510.08517v1`, fetched via `tools/arxiv_fetch.py`):** Verbatim quotes in `TARGET.md` L18–25 match `termination.tex` L255–285 (`thm:mainalgorithm`) and `abstract.tex` L13–16 word-for-word.
- **Journal Version of Record (*ACM TOPLAS* **40**(2), Art. 7, `doi:10.1145/3174800`, 2018):** Directly verified via IST Austria Research Explorer (`research-explorer.ista.ac.at/record/5993`) that the *TOPLAS* 2018 abstract **still** leaves `LRAPP` realizability with angelic non-determinism as **`NP-hard and in PSPACE`** (with `NP`-hardness already without probability and demonic non-determinism).
- **`CHARTER.md` L15 full-scope compliance:** PASS — settles the exact complexity of the full `LRAPP` realizability problem (`thm:mainalgorithm`) as $\exists\mathbb{R}$-complete, with no partial cases or missing parameters.
- **Reduction source (`ETR-INV`, `arXiv:1704.06969v4`, `main.tex` L447–457):** Directly verified verbatim (`\label{def:etrinv}`): real variables $\{x_1, \dots, x_n\}$, equations $x=1,\ x+y=z,\ x\cdot y=1$, each variable in $[1/2, 2]$.

---

## 2. Novelty & Prior-Art Check (2015–2026) — **CLEAR**

- **Directly verified by `@audit-1`:**
  - `arXiv:2407.18006` (Schaefer–Cardinal–Miltzow 2024 $\exists\mathbb{R}$ compendium, `.tex` fetched via `tools/arxiv_fetch.py`): `0` hits for `supermartingale`, `martingale`, `LRAPP`, `Chatterjee`, `angelic`, `Motzkin`, `probabilistic program`, or `ranking` (save unrelated `REER`).
  - DataCite API: `0` resolving hits (`1510.08517` -> `0`; `LRAPP` -> `3`, only `1510.08517` + 2 unrelated; `"ranking supermartingale" AND ("existential theory" OR ETR)` -> `0`; `"affine probabilistic programs" AND ("existential theory" OR ETR)` -> `0`).
  - Zenodo API: `1510.08517` -> `0`, `LRAPP` -> `0` (timed out on long quoted phrase query).
  - Unquoted GitHub Issues API (`api.github.com/search/issues`): `1510.08517`, `LRAPP existential theory`, `ranking supermartingale ETR`, `angelic linear ranking function ETR` -> all `200 OK`, `0` hits.
  - Local watch (`tools/isitsolved_watch.py query --no-fail 1510.08517` -> `{}`; `tools/novelty_grep.py "1510.08517"` -> `0/347`).
  - IST Austria Research Explorer (`record/5993`): *ACM TOPLAS* 2018 still `NP-hard and in PSPACE`.
- **Independent blind Flash literature sweep (`@lrapp-audit-lit`, killed after integration):** Scanned 28 arXiv `.tex` sources (2014–2026, incl. `1604.07169`, `1611.01063`, `1709.04037`, `1805.10749`, `2108.02188`, `2310.16145`, `2507.04286`, `2603.26215`, `1408.5955`), HAL, WRS, and 64 unique citers across OpenCitations v2 (18 POPL + 45 TOPLAS) and Semantic Scholar (25 TOPLAS). Zero prior resolutions of `LRAPP` realizability or angelic LRF existence as $\exists\mathbb{R}$-complete.
- **Residuals logged for Gate 3 watcher (`@watch-4`):** (i) *ACM TOPLAS* 2018 (`10.1145/3174800`) and *VMCAI 2019* (`10.1007/978-3-030-11245-5_22`) full PDFs are paywalled (verified via abstracts & citing literature); (ii) OpenAlex `filter=cites:` returned `429` (`W2807469900` reports 69 citers on TOPLAS vs 64 unique records resolved across OC v2 + S2); (iii) Zenodo timed out on 4 long/phrase queries.

---

## 3. Mathematical Audit & Clean-Room Machine Verification — **CORE PROOF SOUND**

- **Membership in $\exists\mathbb{R}$ (`PROOF.md` L13–26):** Sound (modulo minor L15/L22 precision note below). Positive homogeneity of Motzkin's $\Psi[H, \mathbf{C}^\ell, \mathbf{d}^\ell](\xi, \zeta)$ cleanly justifies replacing $\mathbf{1}^{\mathrm{T}}\zeta > 0$ by $\mathbf{1}^{\mathrm{T}}\zeta = 1$; finite unions of closed half-spaces are closed so `lemm:closedness` applies; row-wise denominator clearing preserves polynomial bit-length.
- **Lemma 1 (`PROOF.md` L36–68):** Sound. Every case of $v_i + v_j = v_k$ ($i=k$, $j=k$, $i=j\neq k$, pairwise distinct) and $v_i \cdot v_j = 1$ ($i=j$ via fresh copy $\tilde{j}_e$, $i \neq j$) is handled cleanly, including empty $n=0, \mathcal{C}=\emptyset$ ($R=2$).
- **Step 2 (`PROOF.md` L70–116):** Sound. Program $P$ strictly obeys Figure 1 of `arXiv:1510.08517` (`syntax.tex` L35–80), uses only **simple guards** (`semantics.tex` L385), produces a polynomial-size normalized SGS (`semantics.tex` L122–135), and admits a non-empty fully inductive linear invariant $I$.
- **Step 3 Soundness & Completeness (`PROOF.md` L124–196):** Sound. All telescoping path lengths (`R+2`, `r+1+L_r`, `r+1`, `7` -> `r+9`), Motzkin transposition signs ($\mathbf{A}^{\mathrm{T}}\xi - \zeta_A \mathbf{g}_A - \zeta_B \mathbf{g}_B = \mathbf{0}$, $\mathbf{b}^{\mathrm{T}}\xi + \zeta_A h_A + \zeta_B h_B \le 0$), ray limits, and C1–C4 inequalities hold verbatim.
- **Clean-room adversarial verification (Z3 exact LRA & QF_NRA + 5 mutation tests):**
  - Built the full SGS, DNF guards, and invariant $I$ from scratch and machine-verified **all SGS axioms** (guard exhaustiveness, pairwise disjointness, non-emptiness of every $H_{k,\ell}$, exact inductivity on every transition) AND exact LRSM existence/non-existence across **11 test cases**:
    - SAT (Z3 exact `sat` + extracted `ETR-INV` witness verified): `empty_n0`, `empty_C_n2`, `distinct_add_yes` ($v_1=1, v_2+v_3=v_1$), `sqrt2_yes` ($\mathbb{Q}(\sqrt{2})$), `golden_ratio_sqrt5_yes` ($\mathbb{Q}(\sqrt{5})$), `self_inv_yes` ($v_1^2=1$).
    - UNSAT: `distinct_add_unsat` (Z3 exact `unsat`), `preproc_self_add_unsat` & `preproc_triple_eq_unsat` (preprocessing -> non-terminating `APP`), plus two-stage machine-checked Z3 proofs (`StageA(LRA_entailment)=PROVED`, `StageB(QF_NRA)=UNSAT`) on nonlinear angelic NO-instances `nonlinear_no_real_root_unsat` ($v_3=1, v_1+v_2=v_3, v_1 v_2=1$, 24 vars, 90 locs) and `self_inv_unsat` ($v_1^2=1, v_1+v_1=v_2, v_1 v_2=1$, 29 vars, 116 locs).
  - Raw `.venv/bin/python -B -W error -u targets/chatterjee-1510.08517-lrapp-etr/verify.py`: exited `0`, `AST_BAD: []`, `ALL SUITES PASS`.
  - 5 non-tautological mutations of `verify.py` (wrong inversion value, out-of-range $v=3$ / $v=1/3$, broken 3-var add, rational approximation $17/12 \approx \sqrt{2}$) all caught by `verify.py` C2/C4 checks.

---

## 4. Blocking Defects Requiring Fixes Before Round 2 PASS

1. **Bibliography / Version-of-Record article-number & DOI precision (`TARGET.md` L2, L16; `PROOF.md` L5, L32, L210–212):**
   - **Ref 2 (`10.1145/3174800`, *ACM TOPLAS* 2018):** `TARGET.md` L2/L16 and `PROOF.md` L5/L211 write `40(2):1–45` / `40(2), pp. 1–45, 2018`, omitting **Article 7** (`Art. 7, pp. 7:1–7:45`, directly confirmed via ISTA Research Explorer `record/5993` and the authors' own `arXiv:2108.02188/main.bbl:L131`).
   - **Ref 3 (`10.1145/3486220`, *J. ACM* 2022):** `PROOF.md` L32/L212 write `69(1):1–70` / `69(1), pp. 1–70, 2022`, omitting **Article 4** (`Art. 4, pp. 4:1–4:70`, directly confirmed via `ku.dk` / `uu.nl`).
   - **Ref 1 (`POPL 2016`):** `TARGET.md` L2/L16 and `PROOF.md` L5/L210 pair *Proc. POPL 2016* with only the *ACM SIGPLAN Notices* **51**(1) DOI (`10.1145/2914770.2837639`); clarify *ACM SIGPLAN Notices* **51**(1) DOI `10.1145/2914770.2837639` (and optionally note the *Proc. POPL 2016* proceedings DOI `10.1145/2837614.2837639`, verified via `doi.org` CSL-JSON).

2. **Overclaimed `verify.py` coverage in `PROOF.md` L203–205 + tautological UNSAT check & missing test coverage in `verify.py`:**
   - `PROOF.md` L203 claims Suite 1 verifies "**all** SGS axioms, inductivity of $I$, non-emptiness of every $H_{k,\ell}$", whereas `verify.py` never constructs or checks transition guards (exhaustiveness, pairwise disjointness, or guard-matching at $\ell_{\mathrm{head}}$ / $\ell_{\mathrm{chk}, k}$) and only checks inductivity after `dec` and `z_r := 0`.
   - `verify.py` Suite 3 (`L569–580`) only runs hardcoded arithmetic (`assert u1*u1 == Fraction(1,4)*u0*u0; assert u1*u2 != Fraction(1,4)*u0*u0`), which does not test the constructed `APP` / gadget constraints, and `verify.py` has zero negative/mutation assertions (verifying invalid or out-of-range witnesses fail C2/C4) and zero explicit 3-distinct-variable `('add', i, j, k)` instances.
   - **Fix:** Upgrade `verify.py` (strictly stdlib zero-float, `AST_BAD: []`) to:
     - (a) explicitly construct the DNF guards at $\ell_{\mathrm{head}}$ and $\ell_{\mathrm{chk}, k}$ and verify guard exhaustiveness/disjointness, guard-matching of every $H_{k,\ell}$, non-emptiness of every $H_{k,\ell}$, and inductivity across **every** transition;
     - (b) add a 3-distinct-variable `('add', i, j, k)` YES-instance (e.g., $\mathbb{Q}(\sqrt{5})$ golden ratio $v_1=1, v_1+v_2=v_3, v_2 v_3=1$ or rational distinct add);
     - (c) replace the trivial L575–579 arithmetic check with genuine negative/soundness tests (verifying invalid witnesses, out-of-range values, and rational approximations to $\sqrt{2}$ are rejected by `build_lrapp_and_lrsm`, plus verifying the extracted gadget ray system on an UNSAT instance has no solution);
     - (d) align `PROOF.md` L202–206 accurately with what `verify.py` verifies.

3. **Minor mathematical precision polish in `PROOF.md`:**
   - **`PROOF.md` L15 & L22:** Include rational **random-variable expectations** $\mathbb{E}_{\mathcal{R}}(r)$ in L15 (matching `termination.tex` L121 for general `APP`s with $\mathcal{R} \neq \emptyset$), and note on L22 that each Motzkin assertion $\Psi[\overline{H_{k,\ell}}, \mathbf{C}^\ell, \mathbf{d}^\ell]$ uses fresh multipliers $(\xi^{k,\ell}, \zeta^{k,\ell})$ per $(k, \ell)$ (explicitly avoiding the minor indexing typo in `1510.08517` `termination.tex` L595).
   - **`PROOF.md` L7:** Explicitly note **simple guards** (matching `thm:mainalgorithm`(3) & `semantics.tex` L385).
   - **`PROOF.md` L170 & L173:** Clarify that $(f_{L_r} \circ \cdots \circ f_{t+1})(\mathbf{x})$ (resp. $(f_{A,7} \circ \cdots \circ f_{A,t+1})(\mathbf{x})$) denotes the $\mathbf{x}$-coordinate projection of the suffix update (since the last assignment is `z_r := 0`).

---

## 5. Round 2 Re-Verification Receipt — **PASS**

Directly inspected all Round 2 diffs (`TARGET.md`, `PROOF.md`, `verify.py`) and re-ran `verify.py` raw:
1. **Defect 1 (Bib/VoR) — FIXED:** Verified verbatim in `TARGET.md` L2/L16 and `PROOF.md` L5/L32/L210–212: *ACM TOPLAS* **40**(2), Art. 7, pp. `7:1–7:45` (2018, `doi:10.1145/3174800`); *J. ACM* **69**(1), Art. 4, pp. `4:1–4:70` (2022, `doi:10.1145/3486220`, `arXiv:1704.06969v4`); *POPL 2016* *ACM SIGPLAN Notices* **51**(1):327–342 (`doi:10.1145/2914770.2837639`, proceedings DOI `10.1145/2837614.2837639`).
2. **Defect 2 (`verify.py` & `PROOF.md` L202–206) — FIXED:** Verified explicit DNF guard exhaustiveness/disjointness/matching checks (`verify.py` L326–393), non-emptiness witnesses (`L364–372`), full-transition inductivity (`L394–478`), 3-distinct-variable `('add', 2, 1, 3)` Suite 1 (`L551–574`), 5 genuine negative/mutation rejections (`L641–659`), and UNSAT gadget extraction + `(1/2, 1)` rejection (`L661–707`). Raw `.venv/bin/python -B -W error -u targets/chatterjee-1510.08517-lrapp-etr/verify.py`: exited `0`, `AST_BAD: []`, `ALL SUITES PASS` (`39 vars, 28 gadgets` in Suite 1; `24 vars, 17 gadgets` in Suite 2 $\mathbb{Q}(\sqrt{2})$).
3. **Defect 3 (`PROOF.md` precision) — FIXED:** Verified `L7` simple guards (`thm:mainalgorithm`(3), `semantics.tex` L385), `L15` rational random-variable expectations $\mathbb{E}_{\mathcal{R}}(r)$, `L22` fresh Motzkin multipliers $(\xi^{k,\ell}, \zeta^{k,\ell})$ per $(k,\ell)$, and `L170`/`L173` $\pi_X$ projection notation.

**Final Verdict:** **`PASS` (`status: audited`)**. Handed off to `@watch-4` (independent of `scout-3`, `check-2`, and Gate 2 `watch-2`) for Gate 3 final novelty check (explicitly flagging residuals: paywalled *TOPLAS* 2018 / *VMCAI* 2019 PDFs, OpenAlex `cites:` 429, and 4 Zenodo phrase-query timeouts).
