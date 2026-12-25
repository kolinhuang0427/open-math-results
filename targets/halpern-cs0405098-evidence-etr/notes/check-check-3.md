# Gate 1 Independent Check Report — `check-3` (`halpern-cs0405098-evidence-etr`)

- **Verdict:** **`PASS`** (strict `CHARTER.md` L15 compliant: exact complexity class **$\exists\mathbb{R}$-complete** settled for $\mathcal{L}^{\mathrm{ev}}_{\mathrm{lin}}(\Phi_h, \Phi_o)$, full quantifier-free $\mathcal{L}^{\mathrm{ev}}(\Phi_h, \Phi_o)$, and the existential-domain variant `t:complexity2-alt`; Section 5 unnormalized-likelihood variant properly disclaimed).

## 1. Primary-Source Statement & Citation Match

- **Fetched independently:** `tools/arxiv_fetch.py {abs,eprint} cs/0405098` → `cs/0405098v3` (`v1`: 26 May 2004, `v3`: 3 Aug 2006; `jref`: *JAIR* 26, pp. 1–34, 2006).
- **SHA-256 verified:** `cs_0405098.src` (`77958` bytes) = `7c566296ee4cab52f503f88b815516c2cf511633ceb43de07fb34293c3354c9c`; `evidencecorr.tex` (`127472` bytes) = `4b48a2479397105af949c6876a7f3506d04aada5d404b9a85b527b8a53ae0184` (exact match with `TARGET.md` L16–17).
- **CrossRef `10.1613/jair.1838`:** *A Logic for Reasoning about Evidence*, *JAIR* **26**:1–34, `2006-05-25` — exact match.
- **Verbatim source check (`evidencecorr.tex`):** `L3475–3524` (omitting `%`-only lines, noted at `TARGET.md` L57) matches `TARGET.md` L22–54 **verbatim**. Verified `L1059–1085` (`eq:evdef`), `L1410–1429` (`eq:update`), `L2354–2376`, `L3444–3464`, `L3526–3546` (`t:complexity2`, `t:complexity2-alt`), `L4537–4564` (`t:characterization`, noting `PROOF.md` L38 correctly uses `z_{i,j} w_i` rather than the paper's `/x^*_i` typo at `L4562`), `L4835–4850` (noting `PROOF.md` L31 fixes `v_{n_h} -> v_{n_o}` at `L4842`), `L5005–5013` (`l:smallsets`), and `L5245–5328`.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Part 1 ($\exists\mathbb{R}$ membership):** Small-sets lemma + polynomial-size existential RCF encoding (`phi_hyp`, `phi_obs`, `phi_prior`, `phi_post`, `phi_wprob`, `phi_wf`, `phi_wup` with nonzero-denominator guard, and `hat{phi}`) validly characterizes satisfiability of $\mathcal{L}^{\mathrm{ev}}$ and `t:complexity2-alt`.
- **Step 2.1 (ETR → $(\mathcal{L}, \mathcal{M})$):** Negation pushdown (`L51`), degree-2 Tseitin-style encoding (`L53–58`), and AST/binary-constant flattening (`L60–64`) are sound over $\mathbb{R}$ and polynomial-time.
- **Step 2.2 (Projective homogenization):** $v_0 = 1/(1 + \sum |y_i|) > 0$, $v_i = p_i - q_i$, $v_0 + \sum (p_i + q_i) = 1$, exact equivalence and automatic bounds $v_0 \in (0, 1]$, $p_i, q_i \in [0, 1]$, $v_i \in [-1, 1]$.
- **Step 2.3–2.4 ($S = 9/32$ anchor-normalized Dempster gadget):** Checked every integer coefficient in `(1)–(6)` (all magnitude $O(M) = O(|B|)$, pure conjunction of equalities + one strict inequality $16M\Pr^0(h_0) > 1$, atomic basic terms only, $|\Phi_o| = 2$). Both soundness (including extra hypotheses outside $H$ forced to $0$ by `(1)` for `t:complexity2-alt`, and exact cancellation $32M\alpha = 2$) and completeness ($S_a, S_w \in [1/32, 3/32]$, $S_{aw} \in (0, 36/4096]$, $a_{h_{da}} \in [1/32, 3/32]$, $T \in [27/4096, 71/4096]$, $w_1(h_s) \in [57/1408, 101/1408] \subset (1/32, 1/8)$, $w_1(h_{dw}) > 17/64$, all $\mu, \mu_h, w_{\mathcal{E}}, \mu_{o_1} > 0$, $S = 9/32$, sums $= 1$) are airtight.
- **Paper's irrational example (`L3512–3517`):** Verified $4x^2 + x - 1 = 0$, $x = (\sqrt{17} - 1)/8 > 0$, $16 < 17 < 25$.

## 3. Clean-Room Independent Verification (Written Before Reading `verify.py`)

- **Script:** `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_halpern.py`
- **Command:** `.venv/bin/python -B -W error -u .../clean_check_halpern.py` → **exit `0`**, `CLEAN_ROOM_HALPERN_PASS`:
  - Exhaustive corner checks of analytic bounds ($S_a, S_w \in \{1/32, 3/32\}$, $S_{aw} \in \{0, 36/4096\}$).
  - End-to-end world construction + `WF1`/`WF2`/strict positivity/$S = 9/32$/all constraints `(1)–(6)`/soundness recovery on `empty_0x0`, `linear_2x1`, `unit_circle_345`, `const_mul_y0`, `large_neg`, plus rejection of `bad_mul`, `bad_lin`.
  - **Exact irrational ETR test over $\mathbb{Q}(\sqrt{2})$:** `irrational_sqrt2` ($x^2 = 2$, `all_pos=True, phi_sat=True`) and rejection of `bad_irrational_sqrt2` ($x = 1 + \sqrt{2}$).

## 4. Author `verify.py` Audit & Run

- **Run:** `.venv/bin/python -B -W error -u targets/halpern-cs0405098-evidence-etr/verify.py` → **exit `0`**, `PASS (7 forward + 3 reject cases verified)`.
- **External AST audit:** `IMPORTS: []`, `AST_BAD: []` (zero imports, zero float/complex constants, zero `Div`/`FloorDiv`/`Pow`, zero unsafe builtins). Zero cheating/tautologies.

## 5. Optional Non-Blocking Nits

- `PROOF.md` L39: note introducing one fresh variable per distinct basic term before substituting into polynomial products in $\mathcal{L}^{\mathrm{ev}}$ (prevents exponential expansion) and negating `b_r` for negative integer constants $k < 0$.
- `PROOF.md` L52/L59: note distinct fresh `w_F` per subformula occurrence (formula tree) and quantify over `eqs_F` in the structural induction.
- `PROOF.md` L157: note `x_1 = 1, x_2 = |H|-1` plays the role of `w_1, w_2` from L35.
- `verify.py` L349: stale comment `/1` (corrected on L350 as `* x_i`).
