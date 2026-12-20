# Blind Adversarial Audit — `targets/cervelle-formenti-cs0411007-2d-sand-surjectivity`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date:** `2026-12-20`
- **Verdict:** **`PASS`**
- **Target:** Julien Cervelle, Enrico Formenti, and Benoît Masson, *"Basic properties for sand automata"*, `arXiv:cs/0411007v1` (Nov 4, 2004; *MFCS 2005*, *LNCS* **3618**, `doi:10.1007/11549345_18`), §5 (`si.tex` L656–706)
- **Claimed settlement:** **DISPROVED (`NO` to both open questions) for every dimension $d \ge 2$**, under both 1-periodicity ($\mathfrak{P}_1$) and total periodicity ($\mathfrak{P}_{\mathrm{tot}}$), and across all three standard alphabets $\widetilde{\mathbb{Z}}^{\mathbb{Z}^d}$, $\mathbb{Z}^{\mathbb{Z}^d}$, and $(\mathbb{N} \cup \{+\infty\})^{\mathbb{Z}^d}$.

---

## 1. Blind-Audit Scope

Read **only**:
- `targets/cervelle-formenti-cs0411007-2d-sand-surjectivity/TARGET.md`
- `targets/cervelle-formenti-cs0411007-2d-sand-surjectivity/PROOF.md`
- `targets/cervelle-formenti-cs0411007-2d-sand-surjectivity/verify.py`
- `targets/cervelle-formenti-cs0411007-2d-sand-surjectivity/notes/check-2-report.md`
- `targets/cervelle-formenti-cs0411007-2d-sand-surjectivity/notes/novelty-gate2-watch-3.md`
- Primary source `tools/.arxiv_cache/eprint/cs_0411007.src` (`si.tex`, all 1029 lines, plus `si.bbl`) and citing source `tools/.arxiv_cache/eprint/0803.0055.src` (`nilpsa5_arxiv.tex` L1430–1512, Dennunzio–Guillon–Masson, Mar 2008).

Did **not** read `notes/scout-5-screen.md` or any other author scratch/lit notes. Did **not** modify any author files.

---

## 2. Exact Statement & `CHARTER.md` L15 Verification

Verified verbatim against `cs_0411007.src` (`si.tex`):
- **Configurations & subsets:** $\widetilde{\mathbb{Z}} = \mathbb{Z} \cup \{-\infty, +\infty\}$, $\mathfrak{C} = \widetilde{\mathbb{Z}}^{\mathbb{Z}^d}$ (`L173–181`); finite $\mathfrak{F}$ allowing finitely many $\pm\infty$ sites (`L183–186`); periodic $\mathfrak{P}_1$ (`L186–189`, implicitly $p \neq 0$) and totally periodic $\mathfrak{P}_{\mathrm{tot}}$ (`L745`, `L1013`).
- **Sand automata:** Measuring device $\beta_r^m$ (`L206–210`), difference tuple $d_r^i(c)$ (`L218–225`), local rule $\lambda : \widetilde{[\![-r,r]\!]}^{(2r+1)^d-1} \to [\![-r,r]\!]$ and global map $f_{\mathcal{A}}$ (`L275–285`), Hedlund-type representation theorem (`L308–312`), $\mathfrak{U}$-surjectivity (`L318–320`), and Proposition `\ref{prop:surjf_surj}` (`L610–643`, $\mathfrak{F}$-surjectivity $\implies$ $\mathfrak{C}$-surjectivity in all $d \ge 1$, verified valid including $c_0 = \pm\infty$ via compactness of $\mathfrak{E}_i$ `L249` and $d(c^0_n, c) \le 2^{-(n+1)} \to 0$).
- **Verbatim open problems:**
  1. Following Proposition `\ref{prop:surj_surjp}` (`L656–658`), `L691–692`: *"In dimensions greater than $1$, the above problem is currently open, we have no direct proof nor counter-example."*
  2. Following Corollary `\ref{cor:surjf-surjp}` (`L700–702`), `L704–706`: *"The question if the above corollary is true in dimension $2$ and above is still open and its solution appears to be quite difficult."*
- **`CHARTER.md` L15 compliance:** **Full, unconditional settlement** of both open questions for **every** $d \ge 2$, both $\mathfrak{P}_1$ and $\mathfrak{P}_{\mathrm{tot}}$, and all three alphabets $\widetilde{\mathbb{Z}}^{\mathbb{Z}^d}$, $\mathbb{Z}^{\mathbb{Z}^d}$, $(\mathbb{N} \cup \{+\infty\})^{\mathbb{Z}^d}$.

---

## 3. Step-by-Step Mathematical Audit of `PROOF.md`

### §3. External Dependency & Lemma 1 (`PROOF.md` L36–L60)
- External dependency: classical aperiodic finite Wang tile set $T = \{1, \dots, K\}$ with horizontal/vertical relations $H, V \subseteq T^2$ (Robinson 1971, $K=56$; Kari 1996, $K=14$), standard and exact.
- **Lemma 1 (1-periodic $\implies$ doubly periodic):** Checked every detail, including axis-aligned and negative period vectors $p = gp'$, Bézout choice $\det(p', q) = 1$, $M = \max(1, |\beta_1|, |\beta_2|) \ge 1$, pigeonhole block match $F_{k_1} = F_{k_2}$ giving $D = (k_2 - k_1)M \ge M$, $\det(gp', Dq) = gD > 0$, and all three wrap cases ($0 \le r+\beta_i < D$, $r+\beta_i \ge D$, $r+\beta_i < 0$). **Sound.**

### §4. Construction of $\mathcal{A}_2$ (`PROOF.md` L64–L100)
- Parameters $B = 10K, \Delta_b = 30K, \mathrm{HI} = 50K, \Delta_c = 100K, \Delta_d = 110K, r = 200K$ ($K \ge 1$):
  - All read offsets have nonzero coordinates and $\ell_\infty$ norm $\le 3 < 200K = r$; output lies in $[-K, 0] \subseteq [-r, r]$.
  - Role 1/2/3 entry intervals $\{-\infty\} \cup [-r, -(50K+1)]$, $[-50K, -(30K+1)]$, $[-11K, -10K]$ are strictly pairwise disjoint and exclude $0$, so $\lambda_2(0,\dots,0) = 0$ and $f_{\mathcal{A}_2}(\mathfrak{F}) \subseteq \mathfrak{F}$.
  - Zero unintended $\beta_r$ clipping verified across all roles: Role 1 equivalence with $x_{v-e_1} = -\infty$ or $x_v - x_{v-e_1} \ge \mathrm{HI} + 1$ is exact (even beyond $r$, since $\beta_r^{x_v}(x_{v-e_1}) = -\infty$ still triggers Role 1); Role 2 internal diffs lie in $[50K, 81K-1] \subset [-r, r]$; Role 3 internal and active-neighbor diffs satisfy $|\Delta| \le 111K < 200K = r$. **Sound.**

### §5. Proof of $\mathfrak{F}$-Surjectivity & $\mathfrak{C}$-Surjectivity for $d = 2$ (`PROOF.md` L103–L165)
- **Claim 1(1) (no Pass 2 overlap):** Adjacent overrides $j_1, j_1 + 1$ would require $y_{i, j_1+1} - c_1 \in [10K, 11K] \cap [30K, 50K] = \emptyset$. **Sound.**
- **Claim 1(2) (compact support $x \in \mathfrak{F}$):** Verified all four boundaries ($i \le -N - 1$, $j \le -N - 1$, $j \ge N + 2$, $i \ge N + 1$):
  - At $i = N + 1$, $y_{N+1, \cdot} \equiv 0$ forces Pass 1 values in $\{0, 1\}$, and Pass 2 requires $a \in [-50K, -30K] \cap [-111K, -110K] = \emptyset$, so $x_{N+1, \cdot} \in \{0, 1\}$ and $x_{i, \cdot} \equiv 0$ for all $i \ge N + 2$.
  - *Non-blocking note (`L127`):* The induction at $j = N + 1$ gives $x_{i-1, N+1} \in [0, K]$ and $x_{i, j} = 0$ for $j \ge N + 2$; in fact $x_{i-1, N+1} \ge 0$ rules out $c' = -B < 0$ altogether, so $x_{i, N+1} = 0$ identically (even tighter support $[-N, N+1] \times [-N, N]$).
- **Claim 1(3) (non-negativity & finite-height preservation):** Every Pass 1 / Pass 2 offset lies in $\{0, 1, \dots, K\} \ge 0$, so $x_v \ge y_v$ (and $x_v = \pm\infty \iff y_v = \pm\infty$). *(Non-blocking cosmetic note `L132`: the parenthetical omits explicitly stating the $0$ offset on $x_{i, j}$ in Case A.)*
- **Claim 2 ($f_{\mathcal{A}_2}(x) = y$ everywhere):** Verified that the Pass 1 + Pass 2 sweep agrees with extending to all $i \in \mathbb{Z}$, and checked all 4 assignment cases (Case 1, Case 2 active tile neighbor forcing via `x`-difference disjointness $[30K, 50K+1] \cap [10K+1, 11K] = \emptyset$ and parity-invariant $T_{\mathrm{par}}(i, j) = T^*(\lfloor i/2 \rfloor, \lfloor j/2 \rfloor)$, Case 3 Cases B/C, and Case 4 Subcases 4a/4b including $x_L = \pm\infty$ and arbitrary heights $\pm 10^{18}$). **Sound.**
- **Theorem Part 3 (`L32`):** Verified $f_{\mathcal{A}_d}(\mathbb{Z}^{\mathbb{Z}^d}) = \mathbb{Z}^{\mathbb{Z}^d}$ and $f_{\mathcal{A}_d}((\mathbb{N}\cup\{+\infty\})^{\mathbb{Z}^d}) = (\mathbb{N}\cup\{+\infty\})^{\mathbb{Z}^d}$: for $x \ge 0$, $x_{v-e_1} \neq -\infty$, so every negative firing has $x_v + \lambda_d \ge B - 1 > 0$ (Roles 1/2/kill) or $\ge \Delta_d > 0$ (Role 3 tile); surjectivity follows from `prop:surjf_surj` compactness plus infiniteness-conservation and $\lambda_d \le 0$ ($x^*_v = y_v - \lambda_d \ge y_v \ge 0$). **Sound.**

### §6. Non-$\mathfrak{P}$-Surjectivity for $d = 2$ (`PROOF.md` L169–L194)
- $y^* \in \mathfrak{P}_{\mathrm{tot}} \subseteq \mathfrak{P}_1$ has finite non-negative entries $\{0, \Delta_b, \Delta_c, \Delta_d\}$ and period $(2, 2)$.
- Checked Steps 1–6: boundedness $y^*_v \le x_v \le y^*_v + K$; Role 1 killed ($\le 31K < 50K$); $a$- and $c$-cells pinned ($-29K, -9K < B$); $b$-cells pinned via the $x_b = \Delta_b + 1 \implies \lambda_2(d) = 0 \implies f(x)_d \ge \Delta_d + 1$ contradiction; $w = 0$ killed; all four neighbor macro-cells active forcing $t \in X_T$; period $p \neq 0$ of $x \implies$ period $2p$ of $x \implies$ period $p$ of $t \in X_T$, contradicting Lemma 1. **Sound.**

### §7. Extension to Every Dimension $d \ge 3$ (`PROOF.md` L197–L219)
- Checked all $2d$ neighbor constraints (`L204–210`), including the intermediate $3 \le m \le d - 1$ case (`L208`), against $T_{\mathrm{par}, d}$ (`L214`), where component $s \in \{1, \dots, d-1\}$ is $T^*(z_s, z_{s+1})$ with $z_1 = \lfloor i/2 \rfloor, z_2 = \lfloor j/2 \rfloor, z_k = x_k$ ($k \ge 3$).
- Verified cross-slice $\mathfrak{F}$-surjectivity: active tile neighbors at $\pm e_m$ ($m \ge 3$) lie in their own 2D slice where Claim 2(2) forces Pass 2 Case A (zero slices cannot host active macro-cells since $0 \neq \Delta_c$).
- Verified non-$\mathfrak{P}_1$-surjectivity: every coordinate $t_s$ ($1 \le s \le d - 1$) is forced constant along all $k \notin \{s, s+1\}$ and forms a valid tiling in $X_T$ on $(z_s, z_{s+1})$; any nonzero period $p \in \mathbb{Z}^d \setminus \{0\}$ of $x$ gives nonzero period $q = (p_1, p_2, 2p_3, \dots, 2p_d)$ of $\mathbf{t}$, hence nonzero period $(q_m, q_{m+1})$ of $t_m \in X_T$ for $m = \min(\ell, d - 1)$ with $q_\ell \neq 0$, contradicting Lemma 1. **Sound.**

---

## 4. Verification Execution & Clean-Room Asymmetric Cross-Check

### 4.1 Re-running Author's `verify.py` + External AST Audit
Ran `.venv/bin/python -B -W error -u targets/cervelle-formenti-cs0411007-2d-sand-surjectivity/verify.py`:
- **Exit code:** `0`, zero warnings:
  - `d=2 axioms + 10000 adversarial F-surjectivity tests: PASS`
  - `d=2 y* exhaustive preimage test (625 tile configs, 6 valid, 12 a/b/c deviations): PASS`
  - `d=3 1000 adversarial F-surjectivity tests + y* torus (15/15 alt tiles rejected, 0 valid): PASS`
  - `ALL CHECKS PASSED`
- **External AST check:** `floats=[]`, `divs=[]`, `pows=[(510, '(K + 1) ** 4')]`, `imps=['random']` (strictly seeded `random.Random(101)` / `random.Random(303)`).

### 4.2 Independent Clean-Room Asymmetric Stress Test ($d = 2, 3, 4$)
Because `verify.py` uses symmetric `H_PAIRS`/`V_PAIRS` and only tests $d \in \{2, 3\}$, wrote and ran a completely independent clean-room verifier (zero imports from `verify.py`, zero floats) using **strictly asymmetric directed Wang relations** $H_{\mathrm{asym}} = \{(1,2),(2,3),(3,1)\}$, $V_{\mathrm{asym}} = \{(1,3),(3,2),(2,1)\}$ (where $(a,b) \in H \implies (b,a) \notin H$ and $(a,b) \in V \implies (b,a) \notin V$) across **$d = 2, 3, 4$** (explicitly exercising the `3 \le m \le d - 1` branch of `PROOF.md` L208):
- `[CLEAN-ROOM 1] Lemma 1 verified on 6 diverse primitive/non-primitive/negative periods: PASS`
- `[CLEAN-ROOM 2] d=2 ASYMMETRIC Wang tiles (1500+ F-surj incl. ±10^18/±∞/odd-parity, 500 nn-closure, 6x6 torus orientation & Role-2 trap): PASS`
- `[CLEAN-ROOM 3] d=3 ASYMMETRIC Wang tiles (K_d=9, multi-slice F-surj, full torus, ALL 9 alt tiles rejected): PASS`
- `[CLEAN-ROOM 4] d=4 ASYMMETRIC Wang tiles (K_d=27, multi-slice F-surj, full torus, ALL 27 alt tiles rejected): PASS`

---

## 5. Prior-Resolution & Synonym-Shift Spot-Check (`#1245`)

Read `0803.0055.src` (`nilpsa5_arxiv.tex` L1480–1512, Dennunzio–Guillon–Masson, Mar 2008, written *after* Masson 2006 PhD thesis and CFM 2007 *TCS* **381**): explicitly keeps surjectivity and its dimension-dependent properties open (L1500–1504). Ran 8 targeted `search_web` queries covering `CFM07` (`10.1016/j.tcs.2007.03.042`, *"From sandpiles to sand automata"*), Masson's thesis (`Automates de sable`), `F-surjectivity`/`P-surjectivity`, and `unice.fr` — zero prior resolutions found.

---

## 6. Verdict & Gate 3 Handoff Notes

**Verdict: `PASS`.** All mathematical proofs, edge cases, and independent asymmetric checks across $d = 2, 3, 4$ pass with zero blocking defects.

**Gate 3 Handoff:** Hand off to an idle watcher **strictly other than `watch-3`** (Gate 2 watcher), carrying forward Gate 2's Uncovered Scope (`notes/novelty-gate2-watch-3.md` §5: 5 Anubis-gated HAL PDFs `tel-00144448` / `hal-00003208` / `hal-00620302` / `hal-00259945` / `hal-00274003` — do NOT bypass; paywalled full PDFs `CFM07` / `MFCS05` / `DGM09` / `Richard09` / `DGM08_stable` / `DFW14` / `DFK12` / `Dennunzio24` / `LiuWang26` / `Kunze26` / `CCB12` / Cervelle 2007 HDR; `OA filter=cites:` daily cap `429` resetting `2026-12-20T04:40Z` on `W1505962260`/`W1761856723`/`W2050358664`) plus all mandatory Gate 3 checks (`#1194` `api.github.com/search/issues`, `#1245` synonym-shift reading, `search/repositories`, `lluiseriksson`, `openai/math` PR #10, Figshare, HexagonMath, quoted Zenodo, live arXiv `--no-cache`, `isitsolved_watch`, `novelty_grep`).
