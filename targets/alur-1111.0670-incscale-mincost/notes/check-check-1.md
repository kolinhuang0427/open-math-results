# Independent Check Report (`check-1`) — `alur-1111.0670-incscale-mincost`

- **Checker:** `check-1` (Flash independent check lane)
- **UTC:** `2026-12-20T19:27Z`
- **Verdict:** **PASS** (primary-source match, CHARTER.md L15 compliance, clean-room literal-AST exact verification, manual proof audit, and author `verify.py` audit all PASS)

## 1. Primary-Source Statement Match & CHARTER.md L15

Independently inspected cached `arXiv:1111.0670v2` (`tools/.arxiv_cache/abs/1111.0670.html` and `tools/.arxiv_cache/eprint/scan_1111.0670/arxivsub.tex`):
- **Metadata match:** Alur, D'Antoni, Deshmukh, Raghothaman, Yuan, *"Regular Functions, Cost Register Automata, and Generalized Min-Cost Problems"*, `arXiv:1111.0670v2` (v1: 2 Nov 2011; v2: 21 Feb 2012), `cs.FL`/`cs.LO`. Matches `TARGET.md`.
- **Verbatim statement (`arxivsub.tex` L2872–2882):** Matches `TARGET.md` L21–25 verbatim (exact sentence: `"The min-cost problem for this class of functions is still open."` for $\mathrm{reg}(\mathbb{Q}, +c, *d)$ via SSTTs over $\mathcal{G}(+c, *d)$).
- **Definitions (`arxivsub.tex` L588–592, L603–618, L987–1034, L2380–2386):** Inc-scale grammar $t := +(t,c) \mid *(t,d) \mid c$; unrestricted rational cost model $(\mathbb{Q}, +c, *d)$ (explicitly contrasted with $(\mathbb{Q}^+, +c, [0,1], *d)$ at L612 & L2825); parameterized terms $\mathcal{T}_?$ with at most one hole $\hole$; copyless $\mathrm{pexpr}(+c, *d, X)$ with substitution $e[e]$; complete output terms via $\mu(q)$. All match `TARGET.md` and `PROOF.md`.
- **CHARTER.md L15 compliance:** **PASS.** Completely settles the min-cost problem for $\mathrm{reg}(\mathbb{Q}, +c, *d)$ as **undecidable** with a uniform constant gap $0$ vs. $\frac{1}{2}$ on total functions $f_M : \Sigma^* \to \mathbb{Q}_{\ge 0}$ (9 copyless registers, $c \in \{-4, 0, 1\}$, $d \in \{\frac{1}{2}, 2\}$), refuting every standard decision, computation, additive $< \frac{1}{2}$, and finite multiplicative approximation formulation (and `Theorem 2` further shows min-attainment undecidable even with $c \in \{0,1,2,3\} \subset \mathbb{Q}_{\ge 0}$, $d \in \{\frac{1}{4}, \frac{1}{2}, 2, 4\} \subset \mathbb{Q}_{>0}$). Non-claims ($d \in [0, 1]$ restriction, $\inf$ under $c \ge 0$, tropical CRA equivalence) are honestly disclosed.

## 2. Clean-Room Literal-AST Exact Verification (Written Before Reading `verify.py`)

Wrote `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_alur.py` (exact `Fraction`, zero floating-point, literal left-linear `G(+c, *d)` ASTs with strict `hole_count <= 1` and static copylessness checks on every step and output rule):
- Verified **Theorem 1** ($c \in \{-4, 0, 1\}, d \in \{\frac{1}{2}, 2\}$) and **Theorem 2** ($c \in \{0, 1, 2, 3\}, d \in \{\frac{1}{4}, \frac{1}{2}, 2, 4\}$) on:
  - 6-step halting 2CM exercising `INC1`, `INC2`, `JZDEC1`, `JZDEC2` (both parities): valid run gives $0$ (Thm 1) and $2$ (Thm 2), independent of arbitrary non-hole/affine initial register trees;
  - 15 randomized counter-perturbed traces matching the exact closed-form sums $\sum (2^{e_{r,\ell}} + 2^{-e_{r,\ell}} - 2)$ (all $\ge \frac{1}{2}$ when erroneous) and $2 + \sum 2^{-(m-\ell)}(A_\ell - 4)/4$ (all $> 2$ when erroneous);
  - malformed words, empty string, and trailing symbols after `q_acc` (outputting $1$ / $3$);
  - 1-step boundary halting machine ($m = 1$) and non-halting cheating traces (including early-error loop confirming Thm 2 non-claim vs Thm 1 uniform $\frac{1}{2}$ gap);
  - exact gap $g(e) = 2^e + 2^{-e} - 2 \ge \frac{1}{2}$ for all $e \in [-30..30] \setminus \{0\}$ and $g(0) = 0$.
- Result: `CLEAN-ROOM ALUR CHECK: PASS` (exit code 0).

## 3. Manual Proof Review (`PROOF.md`)

- **Lemma 1 (Parameter-Preserving Affine Lemma):** Verified $\mathrm{dbl}(t') = (*(t', 2))[*(\hole, \frac{1}{2})] \in \mathrm{shift}(2A)$, $\mathrm{hlf}(t') \in \mathrm{shift}(A/2)$, composition $t'_1[t'_2] \in \mathrm{shift}(A_1 + A_2)$, $t'[0] = A$, single-hole left-linear tree preservation, and copylessness. Airtight.
- **Theorem 1 (9-register copyless SSTT reduction from Minsky 2CM):** Verified `s_0 = s_halt` base case, complete overwrite of all 9 registers at `q_{0,b} -> |` (removing initial-register dependence), disjointness of closing pair $\bar{i}$ (flushed & reset) vs active pair $i$ ($\Delta$-updated) on `|`, exactness invariant by induction on $t \ge 1$ (including `m = 1`), zero-test tracking $z_{1,t}, z_{2,t}$, well-formedness enforcement (even if $M$ does not halt, any word reaching `q_acc` must have some $e_{r,\ell} \neq 0$), and strict monotonicity of $t + t^{-1} - 2$ on $[1, \infty)$ giving uniform gap $0$ vs $\ge \frac{1}{2}$. Airtight.
- **Theorem 2 ($c \ge 0$ min-attainment):** Verified $\frac{2S + A_\ell}{4} = 2 + \frac{S-2}{2} + \frac{A_\ell - 4}{4}$ and induction $f_M^+(w) = 2 + \sum_{\ell=1}^m 2^{-(m-\ell)} \frac{A_\ell - 4}{4} \ge 2$ with equality iff all $e_{r,\ell-1} = 0$. Airtight.

## 4. Author `verify.py` Audit & Run

- Ran `.venv/bin/python -B -W error -u targets/alur-1111.0670-incscale-mincost/verify.py`: exit code `0`, prints `PASS` (Checks 1–5 OK).
- Code inspection: stdlib `fractions` + `random` only, zero floating-point, zero `/` or `**`, genuine literal AST execution + copylessness + constant-set assertions + initial-register independence + mutations. No tautologies or cheating. (Minor cosmetic typo: parameter `shalf` for `shalt` in `build_sstt`.)
