# Independent Pro Gate 3 Audit — `goller-1204.1196-monotone-hybrid-rationals`

- **Auditor:** `audit-1` (Pro, strictly blind Gate 3 audit)
- **Target:** `targets/goller-1204.1196-monotone-hybrid-rationals/`
- **Primary Source:** Stefan Göller, Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, and Felix Weiß, *"The Complexity of Monotone Hybrid Logics over Linear Frames and the Natural Numbers"*, `arXiv:1204.1196v1` (`conclusion.tex L18`; *Advances in Modal Logic* Vol. 9, *AiML 2012*, College Publications, pp. 261–278, p. 277)
- **Verdict:** **PASS** (`0` blocking defects; `2` minor non-blocking clarity nits + mandatory `RESULTS.md` attribution/disclosures below)

---

## 1. Blindness & Audit Procedure

1. Read `TARGET.md`, `PROOF.md`, `verify.py`, `notes/watch-4-prior-art.md`, `notes/novelty-gate2-watch-6.md`, and the primary sources (`tools/.arxiv_cache/eprint/1204.1196/{aiml12.tex, aiml12.cls, intro.tex, prelim.tex, M_hard_intro.tex, short_M_lower.tex, short_M_np.tex, short_M_pspace.tex, conclusion.tex, appendix_M_NC1.tex, appendix_N-Bda-in-L.tex, appendix_QLMP_specific.tex, hl-sat.sty}` plus co-author Arne Meier's March 2026 survey `tools/.arxiv_cache/eprint/2603.05055_dir/main.tex`) **before** inspecting `notes/check-check-3.md` or `notes/indep_check_check-3.py`.
2. Audited all 16 operator fragments $O \subseteq \{\Diamond, \Box, \downarrow, @\}$ over $(\mathbb{Q}, <)$, wrote and ran an independent adversarial stress-test script covering edge cases across all four theorem classes, and formed an independent **PASS** verdict.
3. Subsequently inspected `notes/check-check-3.md` and directly executed both `verify.py` and `notes/indep_check_check-3.py` with external AST purity checks.

---

## 2. Primary-Source Fidelity, Exact Numbering & Honest Attribution

- **Verbatim Conjecture (`conclusion.tex L18`, *AiML 2012* p. 277):**
  > *"Over $(\mathbb{Q}, <)$, we conjecture that all fragments, except possibly for the largest one, have the same complexity and model properties as over $(\mathbb{N}, <)$."*
  Matches `TARGET.md L18` and `PROOF.md L5` verbatim.
- **Exact Model & Syntax (`prelim.tex L11–127`, `hl-sat.sty L280`):**
  - $(\mathbb{Q}, <)$ is the dense linear order of rationals without endpoints; $\mathcal{MHL}(O)$ omits $\neg$ and atomic propositions (`prelim.tex (3)`), replaces nominals by free state variables when $\downarrow \in O$ (`(1)`), and adopts single-binding / no-rebind-of-free-variables hygiene (`(2)`).
  - Exact theorem/lemma/claim numbers verified against `aiml12.cls L481–484` shared section counter `[thm]`: `Theorem 3.3` (`theo:N-MSAT-PSPACEc`), `Lemma 4.1` (`lemma:oneworld`), `Theorem 4.2` (`thm:all-M-NC1-compl`), `Theorem 4.5` (`thm:NC1-compl-BA`), `Theorem 4.8` (`thm:NC1-compl-BD`), `Claims 4.9–4.10`, `Lemma 4.11` (`lem:N-M(B!@)-L-lb`), `Theorem 4.12` (`thm:N-Bda-in-L`), `Lemma 5.1` (`lem:M-NP-lb`), and `appendix_QLMP_specific.tex L34, L185–191` all match `PROOF.md` down to the exact digit.
- **Honest Attribution of `1204.1196v1`'s Informal $(\mathbb{Q}, <)$ Remark:**
  - In `short_M_np.tex L144–146` and `appendix_QLMP_specific.tex L11–12, L183–184`, Göller et al. informally remarked that their quasi-quadratic model reduction for $\mathcal{MHL}(\Diamond, \Box, @)$ *"carries over to the rationals"* and mentioned an $\mathrm{NP}$ sketch for $\{(\mathbb{Q}, <)\}$, while still posing §6 (`conclusion.tex L18` / *AiML 2012* p. 277) as an explicit open conjecture across all fragments over $(\mathbb{Q}, <)$ — with no proofs written for any of the eight $\Diamond$-free fragments ($\mathrm{NC}^1$/$\mathrm{LOGSPACE}$), $(\Diamond, \downarrow, @)$, $(\Diamond, \Box, \downarrow)$, or the largest fragment $(\Diamond, \Box, \downarrow, @)$.
  - `TARGET.md L25` explicitly and honestly discloses `appendix_QLMP_specific.tex L12` and scopes the new full classification cleanly across all 16 fragments (`RESULTS.md` should carry this exact attribution of `short_M_np.tex L144–146` and `appendix_QLMP_specific.tex L11–12, L183–184`).

---

## 3. Prior-Art & Novelty Verification

- Inspected `tools/.arxiv_cache/eprint/2603.05055_dir/main.tex` (`L2253–2256`, Bezhanishvili, ten Cate, Ganguly, and co-author Arne Meier, *"Modal Fragments"*, March 2026): still cites `DBLP:conf/aiml/GollerMM0TW12` solely for `lin` and $\mathbb{N}$ with zero follow-up over $(\mathbb{Q}, <)$.
- Reviewed `notes/watch-4-prior-art.md` (`OpenAlex W1627056135`, `S2 ARXIV:1204.1196`, `OpenCitations`, `Crossref`, `novelty_grep.py`, `isitsolved_watch.py`, `gh search code`) and `notes/novelty-gate2-watch-6.md`, and ran independent `search_web` sweeps targeting `"monotone hybrid"`, `"rationals"`, `"dense linear"`, `"quasi-quadratic"`, and `"1204.1196"`.
- **Result:** `0` prior resolutions found through Dec 2026.

---

## 4. Adversarial Proof Audit Across All 16 Fragments (`PROOF.md L1–74`)

### 4.1 Theorem 1 & Separating Formulas (`L5–11`)
- Summarizes all 16 fragments faithfully against `1204.1196` Figure 1 (`intro.tex L134–178`):
  - **8 $\Diamond$-free fragments** ($7$ $\mathrm{NC}^1$-complete + $\{\Box, \downarrow, @\}$ $\mathrm{LOGSPACE}$-complete): exact equality $\mathrm{MSAT}[(\mathbb{Q}, <)](O) = \mathrm{MSAT}[(\mathbb{N}, <)](O)$ and canonical $0$-model.
  - **7 $\Diamond$-proper fragments**: $\mathrm{NP}$-complete + quasi-quadratic size model property (`appendix_QLMP_specific.tex L185–191`: $0$ discrete intermediary states + one copy of $(0,1)_{\mathbb{Q}}$ per open interval, with exact $(2r+1)$-region quotient).
  - **Largest fragment $\{\Diamond, \Box, \downarrow, @\}$**: $\mathrm{PSPACE}$-complete with linear-size canonical assignment $\mathrm{FREE}_\varphi \to \{1, \dots, |\mathrm{FREE}_\varphi|\} \subset \mathbb{Q}$ (contrasting with $(\mathbb{N}, <)$).
- Verified all three separating formulas at `L11`:
  - $\varphi_{\mathrm{dense}} = \downarrow i.\,\Diamond\Diamond\downarrow j.\,\at_i\Box\downarrow w.(j \lor \at_j\Diamond w \lor \Diamond\Diamond j)$: SAT on $(\mathbb{Q}, <)$ ($i=0, j=1$), UNSAT on $(\mathbb{N}, <)$ (fails at $w = j - 1 > i$).
  - $\mathrm{suc}(r, s) = \at_r\Diamond s \land \at_r\Box\downarrow w.(s \lor \at_s\Diamond w)$: SAT on $(\mathbb{N}, <)$ ($r=0, s=1$), UNSAT on $(\mathbb{Q}, <)$ (fails at $(r+s)/2$).
  - $\varphi_d = i \land \Diamond\Diamond j \land \Box(j \lor \Diamond\Diamond j)$ (`appendix_QLMP_specific.tex L34`): SAT on bounded $[0, 1]_{\mathbb{Q}} \in \mathrm{lin}$, UNSAT on unbounded $(\mathbb{Q}, <)$ and $(\mathbb{N}, <)$ (fails at $w > j$).
  **Sound.**

### 4.2 Section 1 — Ultrahomogeneity (`L15–21`)
- Every finite subset $Q = \{q_1 < \dots < q_r\} \subset \mathbb{Q}$ partitions $\mathbb{Q} \setminus Q$ into $r+1$ open intervals $I_0, \dots, I_r$ (with $I_0 = \mathbb{Q}$ when $r = 0$), each forming a single orbit under pointwise-fixing order automorphisms of $(\mathbb{Q}, <)$. **Sound.**

### 4.3 Section 2 — All 8 $\Diamond$-Free Fragments (`Theorem 2`, `L25–43`)
1. **$O \subseteq \{\downarrow, @\}$ (`4` fragments, `L31`):** `<` is never consulted; monotonicity yields $(\mathbb{Q}, <), g, w \models \varphi \iff F_0, g_0, 0 \models \varphi \iff (\mathbb{Q}, <), g_0, 0 \models \varphi$, hence $\mathrm{MSAT}[(\mathbb{Q}, <)](O) = \mathrm{MSAT}[(\mathbb{N}, <)](O)$ is $\mathrm{NC}^1$-complete (`Lemma 4.1`, `Theorem 4.2`). **Sound.**
2. **$O \in \{\{\Box\}, \{\Box, @\}, \{\Box, \downarrow\}\}$ (`3` fragments, `L33–37`):**
   - For $\{\Box, @\}$ (covering $\{\Box\}$): replacing every $\Box$-bound nominal occurrence (in the scope of some $\Box$ with no intervening $\at_x$) by $\bot$ works via $\ell = \max(\{k\} \cup \{\eta(j) : j \in \mathrm{NOM}(\alpha)\}) + 1 \in \mathbb{Q}$; seriality (no maximum) makes $\alpha^* = \alpha'_{\mathrm{free}\mapsto\bot}$ world-independent, yielding Claim 1 ($\eta, k \models \alpha \implies \eta, k \models \alpha'$) and Claim 2 ($\eta, k \models \varphi \implies \eta_0, 0 \models \varphi$), hence exact equality to $(\mathbb{N}, <)$ and $\mathrm{NC}^1$-completeness (`Theorem 4.5`).
   - For $\{\Box, \downarrow\}$: every variable occurrence in $\alpha^*$ is $\downarrow$-bound within $\alpha^*$ with no intervening $\Box$, so every such occurrence evaluates to $\top$ independently of $(g, w)$, and seriality makes every $\Box \beta$ world-independent; Claim 1 & Claim 2 (`Claims 4.9–4.10`, `Theorem 4.8`) hold verbatim over $(\mathbb{Q}, <)$ with $g_0 \equiv 0$.
   - *Tiny non-blocking nit (`N1`):* At `L36`, `(with \alpha^* having no \Box-bound nominals)` refers to $(\Box\alpha)' = \Box(\alpha^*)$ having removed all nominals $\Box$-bound in $\Box\alpha$ (i.e., no free or $\Box$-bound nominals in $\alpha^*$), already made clear in `L35`.
   **Sound.**
3. **$O = \{\Box, \downarrow, @\}$ (`1` fragment, `L39–43`):**
   - $\mathrm{LOGSPACE}$-hardness (`Lemma 4.11` from $\mathrm{ORD}$): since $(\mathbb{Q}, <)$ has no maximum, $\Box\downarrow s$ ranges over non-empty $\{q \in \mathbb{Q} : q > 0\}$ where $q \neq 0 = g(v_i)$, so $\alpha^n$ copies $q$ to $v_l$ iff $s \le_S v_l$ verbatim.
   - $\mathrm{LOGSPACE}$-membership & exact equality (`appendix_N-Bda-in-L.tex L36–560`): checked line by line across `Lemma lem:box_lemma_Bda_aux` (`L50–158`, including both cases $i < n_g$ and $i \ge n_g$ using $i+1 \in \mathbb{Q}$ and empty preimage $g^{-1}(n_g) = \emptyset \subseteq h^{-1}(j')$), `Corollary cor:box_lemma_Bda_cor` (`L163–176`), `Lemma lem:box_lemma_Bda` (`L180–193`), `Theorem thm:canonical_assignment_Bda` (`L207–270`), `Lemma lem:sat_Bda_via_validity_bool` (`L340–391`), and `Theorem thm:sat_Bda_via_validity_bool` (`L393–412`). All rely exclusively on right-unboundedness and totality of $<$ and produce the identical state-of-evaluation tree $\mathrm{SE}^\varphi$ over $\mathbb{N} \subset \mathbb{Q}$ and Boolean formula $\mathrm{bool}(\varphi)$. **Sound.**

### 4.4 Section 3 — All 7 $\Diamond$-Containing Proper Fragments (`Theorem 3`, `L47–61`)
1. **$\mathrm{NP}$-hardness (`L52`):** `Lemma 5.1` (`3SAT` $\le_{\mathrm{cd}} \mathrm{MSAT}[(\mathbb{Q}, <)](\Diamond)$) uses only $0 < 1 < 2 \in \mathbb{Q}$ (and nominals / free state variables per `prelim.tex (1)`). **Sound.**
2. **$O \subseteq \{\Diamond, \Box, @\}$ (`L53–57`):** Adding fresh $i_0$ handles nominal-free formulas cleanly (`r \ge 1`). The $(2r+1)$-region structure $\mathcal{R}_r$ with $I_a <_{\mathrm{reg}} I_a$ and $P_a \not<_{\mathrm{reg}} P_a$ satisfies the exact p-morphism property $\{\mathrm{reg}(w') : w' > w\} = \{v : \mathrm{reg}(w) <_{\mathrm{reg}} v\}$ via density and unboundedness of $(\mathbb{Q}, <)$ and singleton point fibers $\mathrm{reg}^{-1}(P_a) = \{q_a\}$. Guessing an ordered partition takes $O(|\varphi|\log|\varphi|)$ bits and bottom-up evaluation takes $O(|\varphi|\cdot r^2)$ deterministic time; setting $q_a = a \in \{1, \dots, r\} \subset \mathbb{Q}$ realizes the quasi-quadratic size model property (`appendix_QLMP_specific.tex L185–191`, $0$ discrete states + one $(0,1)_{\mathbb{Q}}$ per open interval). **Sound.**
3. **$O = \{\Diamond, \downarrow, @\}$ (`L58–60`):** Linear-time Skolemization $\mathrm{sk}(\varphi) \in \mathcal{MHL}(\Diamond, @)$ replacing free $y$ by $c_y$ and $\downarrow x.\psi$ by $c_x \land \psi[x/c_x]$. Forward induction with $g(x) := \eta(c_x)$ uses $w = \eta(c_x) \implies g^x_w = g$; backward direction uses single-binding (`prelim.tex (2)`) and absence of $\Box, \neg$, so a minimal witness tree visits every AST node (hence every $\downarrow x$) at most once. *Tiny non-blocking nit (`N2`):* `psi[x/c_x]` substitutes both atomic `x` and subscript `@_x`, standard per `prelim.tex L55` and implemented in `verify.py L253–254`. **Sound.**
4. **$O = \{\Diamond, \Box, \downarrow\}$ (`L61`):** Without $@$, transitivity and irreflexivity of $<$ force any world $w'$ reached inside $\Diamond/\Box$ below $\downarrow x$ to satisfy $w' > w = g^x_w(x)$ (hence $x \equiv \bot$), while unmodalized occurrences below $\downarrow x$ evaluate at $w$ (hence $x \equiv \top$). Polynomial-time equivalence to $\mathcal{MHL}(\Diamond, \Box) \in \mathrm{NP}$ preserves the exact model. **Sound.**

### 4.5 Section 4 — Largest Fragment $\{\Diamond, \Box, \downarrow, @\}$ (`Theorem 4`, `L65–74`)
1. **$\mathrm{PSPACE}$-hardness (`L70–73`):** Prenex NNF `QBFSAT` reduction $f_{\mathbb{Q}}(\varphi) = \downarrow r.\,\Diamond\downarrow s.\,\Diamond h_{\mathbb{Q}}(\varphi)$ with $h_{\mathbb{Q}}(\forall x_k \psi) = \at_r \Box \downarrow x_k.(\at_{x_k}\Diamond s \lor h_{\mathbb{Q}}(\psi))$. Verified both:
   - **Existential non-cheating (monotonicity):** For $x_k \in (r, s)$, both $\at_s x_k$ and $\at_s\Diamond x_k$ are false, while all enclosing operators are monotone and $x_k$ never appears inside an inner $\at_{x_j}\Diamond s$ ($j \neq k$), so moving $x_k$ from $(r, s)$ to $s$ only preserves or improves truth.
   - **Universal guard:** $\at_{x_k}\Diamond s$ is true iff $x_k < s$, skipping $(r, s)$ and enforcing $h_{\mathbb{Q}}(\psi)$ on $x_k = s$ ($\top$) and every $x_k > s$ ($\bot$, non-empty since $\mathbb{Q}$ has no maximum). Also computationally verified that unpatched `Theorem 3.3` fails over $(\mathbb{Q}, <)$ on $\forall x_0(x_0 \lor \neg x_0)$, confirming the guard is strictly necessary.
   **Sound.**
2. **$\mathrm{PSPACE}$-membership & canonical free assignment (`L67, L74`):** By $(\mathbb{Q}, <)$-homogeneity, truth depends only on the weak linear order of $g(V) \cup \{w\}$ ($O(|\varphi|\log|\varphi|)$ bits, recursion depth $\le |\varphi|$, branching over $\le 2m+1$ region slots $> w$), placing it in $\mathrm{AP} = \mathrm{PSPACE}$ (corroborated by standard translation into $\mathrm{Th}(\mathbb{Q}, <) \in \mathrm{PSPACE}$, Ferrante–Rackoff 1979), with $\mathrm{FREE}_\varphi$ mapped into $\{1, \dots, |\mathrm{FREE}_\varphi|\} \subset \mathbb{Q}$ (vacuously $\emptyset$ with $w_0 = 0$ when $\mathrm{FREE}_\varphi = \emptyset$). **Sound.**

---

## 5. Direct Script Execution, AST Purity & Independent Adversarial Stress Tests

All runs executed directly under `OMP_NUM_THREADS=1 .venv/bin/python -u -B`:

1. **Author verifier (`verify.py`, `553` lines, `13` asserts):**
   - Result: **`exit 0`** (`0.28s` real), Suites `0–4`: `ALL VERIFICATION SUITES PASS (elapsed=0.15s)` (`200` $\Diamond$-free + `54` `ORD`, `3SAT`, `60` region, `60` Skolem, `60` irrefl-elim, `24` 2-var QBFs).
   - External AST audit: `floats=[] divs=[] fdivs=[] mods=[] fcalls=[] rands=[]`.
2. **Gate 1+2 independent verifier (`notes/indep_check_check-3.py`, `489` lines, `12` asserts):**
   - Result: **`exit 0`** (`0.08s` real), Suites `1–4`: `INDEP_CHECK_3_GOLLER_1204_RATIONALS_PASS (13 ms)`.
   - External AST audit: `floats=[] divs=[] fdivs=[] fcalls=[] rands=[]` (only exact integer parity `% 2` at `L285, L313`).
3. **Auditor independent adversarial stress tests (`0.20s` real, `exit 0`):**
   - `14` tricky $\Diamond$-free formulas (closed $\mathrm{FREE}=\emptyset$, nested $\Box\at_x\Box y$, rebound variables): exact match across $(\mathbb{Q}, <)$, $(\mathbb{N}, <)$, and canonical $\mathrm{SE}^\varphi$ at $(g_0, 0)$.
   - `7` tricky Skolemization cases (unvisited $\downarrow$, closed $(\Diamond,\downarrow,@)$, multi-use across $\land$), `5` nested irreflexive-bound elimination cases, and `6` closed $(\Diamond,\Box,@)$ formulas ($\mathrm{NOM}=\emptyset$): `100%` exact.
   - Demonstrated unpatched `Theorem 3.3` FAILS on $\forall x_0(x_0 \lor \neg x_0)$ over $(\mathbb{Q}, <)$ while $f_{\mathbb{Q}}$ succeeds across all `64` 3-variable QBFs (`8` quantifier prefixes $\times$ `8` matrices including parity, unused variables, tautologies, contradictions).
   - Verified 3-way separation: $\varphi_d$ SAT on $[0,1]_{\mathbb{Q}} \in \mathrm{lin}$ / UNSAT on $(\mathbb{Q}, <)$, $\varphi_{\mathrm{dense}}$ SAT on $(\mathbb{Q}, <)$ / UNSAT on $(\mathbb{N}, <)$, $\mathrm{suc}(r,s)$ UNSAT on $(\mathbb{Q}, <)$ / SAT on $(\mathbb{N}, <)$.
4. **Repo hygiene:** Verified `0` `__pycache__/` or stray files in `targets/goller-1204.1196-monotone-hybrid-rationals/`.

---

## 6. Non-Blocking Nits & `RESULTS.md` Disclosures

- **Non-blocking clarity nits:** `N1` (`PROOF.md L36`: "no $\Box$-bound nominals" in $\alpha^*$ refers to $\Box\alpha$'s $\Box$-bound nominals, i.e., neither free nor $\Box$-bound in $\alpha^*$, clear from `L35`); `N2` (`PROOF.md L58`: `psi[x/c_x]` replaces both atomic `x` and subscript `@_x`, standard per `prelim.tex L55`).
- **Disclosures to carry in `RESULTS.md`:**
  1. Standard non-peer-review disclosure (`written proof, internally audited`).
  2. Honest attribution noting that `1204.1196v1` (`short_M_np.tex L144–146`, `appendix_QLMP_specific.tex L11–12, L183–184`) informally remarked that the quasi-quadratic reduction for $\mathcal{MHL}(\Diamond, \Box, @)$ carries over to $(\mathbb{Q}, <)$ while posing §6 (`conclusion.tex L18` / *AiML 2012* p. 277) as an explicit open conjecture across all fragments — settled here in full for all 15 proper fragments and extended to all 16 fragments (including the $\mathrm{PSPACE}$-complete largest fragment).
  3. Coverage disclosure: open-access *AiML 2012* Vol. 9 VoR PDF (p. 277), `arXiv:1204.1196v1`, and co-author Arne Meier's March 2026 survey (`arXiv:2603.05055v1`) were verified directly; secondary `S2`/`OpenAlex` sub-queries hit `HTTP 429` (`0` bypasses).
