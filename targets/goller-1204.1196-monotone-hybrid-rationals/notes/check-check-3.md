# Independent Gate 1+2 Verification Report (`check-3`) — `goller-1204.1196-monotone-hybrid-rationals`

- **Target:** `targets/goller-1204.1196-monotone-hybrid-rationals/`
- **Verifier:** `check-3` (`2026-12-02`)
- **Verdict:** **PASS** (`0` blocking defects)

---

## 1. Statement Faithfulness (Primary Source Audit)

Verified verbatim against `tools/.arxiv_cache/eprint/1204.1196/`:
- **Open Conjecture (`conclusion.tex L18` / *AiML 2012* p. 277):**
  > *"Over \Ratless, we conjecture that all fragments, except possibly for the largest one, have the same complexity and model properties as over \Natless."*
  - Matches `TARGET.md` `L18` verbatim.
- **Definitions & conventions (`prelim.tex L11–65, L76–106, L119–127`, `appendix_QLMP_specific.tex L185–191`):**
  - Operators $O \subseteq \{\Diamond, \Box, \downarrow, @\}$ without $\neg$; atomic propositions replaced by $\top$ (`prelim.tex (3)`); nominals replaced by free state variables when $\downarrow \in O$ (`(1)`); single-binding and no re-binding of free variables (`(2)`); dense linear order $(\mathbb{Q}, <)$ without endpoints; quasi-quadratic size model property (`appendix_QLMP_specific.tex L185–191`).
- **Scope (`TARGET.md L36–39`, `PROOF.md L5–11`):** Confirms the conjecture affirmatively for all 15 proper fragments and completely classifies the 16th largest fragment ($\mathrm{PSPACE}$-complete with linear-size canonical order-type assignment), explicitly illustrating why satisfiability sets differ on $\{\Diamond, \Box, \downarrow, @\}$ ($\varphi_{\mathrm{dense}}$, $\mathrm{suc}(r, s)$, $\varphi_d$).

---

## 2. Mathematical & Structural Proof Audit (`PROOF.md`)

- **Section 2 (8 $\Diamond$-free fragments, `L25–43`):**
  - $O \subseteq \{\downarrow, @\}$ (`L31`): order $<$ unused, identical to $F_0 = (\{0\}, \emptyset)$, $g_0 \equiv 0$, $\mathrm{NC}^1$-complete.
  - $O \in \{\{\Box\}, \{\Box, @\}, \{\Box, \downarrow\}\}$ (`L33–37`): replacing $\Box$-bound occurrences by $\bot$ works via $\ell := \max(\dots) + 1 \in \mathbb{Q}$ (unbounded above); world-independence of $\alpha^*$ holds over $(\mathbb{Q}, <)$ just as over $(\mathbb{N}, <)$ (even for $\downarrow x$ inside $\Box \beta$ since deeper $x$ occurrences are already $\bot$), giving exact language equality and $\eta_0 \equiv \{0\}$ / $g_0 \equiv 0$, $\mathrm{NC}^1$-complete.
  - $O = \{\Box, \downarrow, @\}$ (`L39–43`): `ORD` $\mathrm{LOGSPACE}$-hardness needs only $q > 0 \implies q \neq 0$; `appendix_N-Bda-in-L.tex L36–560` (`Lemma lem:box_lemma_Bda_aux`, `Corollary cor:box_lemma_Bda_cor`, `Lemma lem:box_lemma_Bda`) transfers verbatim via $n_g = \max\{g(x)\} + 1 \in \mathbb{Q}$ and $i + 1 \in \mathbb{Q}$, giving exact language equality and $\mathrm{LOGSPACE}$-completeness.
- **Section 3 (7 $\Diamond$-containing proper fragments, `L47–62`):**
  - $\mathrm{NP}$-hardness (`L52`): `short_M_np.tex` uses 3 states $0 < 1 < 2 \in \mathbb{Q}$.
  - $(2r+1)$-region quotient $\mathcal{R}_r$ (`L53–57`): density and unboundedness of $(\mathbb{Q}, <)$ make $\{\mathrm{reg}(w') : w' > w\}$ exact (`I_a` self-loop, `P_a` irreflexive), yielding $\mathrm{NP}$-membership ($O(|\varphi|\log|\varphi|)$ witness bits, $O(|\varphi| r^2)$ check) and quasi-quadratic size model property ($q_a = a \in \{1..r\}$, $0$ discrete states, one $(0,1)_{\mathbb{Q}}$ per open interval).
  - Skolemization (`L58–60`): single-binding (`prelim.tex (2)`) + monotonicity/no-$\Box$/no-$\neg$ gives witness-tree equivalence $\mathcal{MHL}(\Diamond, \downarrow, @) \le_p \mathcal{MHL}(\Diamond, @)$.
  - Irreflexive-bound elimination (`L61`): irreflexivity and transitivity of $<$ + absence of $@$ guarantees any modalized occurrence below $\downarrow x$ evaluates at $w' > w$, hence $\bot$, while unmodalized occurrences evaluate to $\top$.
- **Section 4 (Largest fragment $\{\Diamond, \Box, \downarrow, @\}$, `L65–74`):**
  - $\mathrm{PSPACE}$-hardness (`L70–73`): adding $\at_{x_k} \Diamond s$ inside $\forall x_k$ handles $x_k \in (r, s)$ cleanly, and monotonicity of $\mathcal{MHL}$ ensures $\exists x_k$ cannot profitably pick $(r, s)$ (where both $\at_s x_k$ and $\at_s \Diamond x_k$ are false).
  - $\mathrm{PSPACE}$-membership (`L74`): $(\mathbb{Q}, <)$-homogeneity makes truth invariant under weak linear order of active variables + current world (`O(|\varphi|\log|\varphi|)` space per frame, depth $\le |\varphi|$), placing it in $\mathrm{AP} = \mathrm{PSPACE}$ (corroborated by $\mathrm{Th}(\mathbb{Q}, <) \in \mathrm{PSPACE}$).

---

## 3. Independent & Author Verifier Results (Raw Execution + AST Audit)

1. **Independent verifier (`notes/indep_check_check-3.py`, `489`L, written before inspecting `verify.py`):**
   - Command: `OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/goller-1204.1196-monotone-hybrid-rationals/notes/indep_check_check-3.py`
   - Result: `INDEP_CHECK_3_GOLLER_1204_RATIONALS_PASS (11 ms)`, `exit 0` (`0.05s` real, `20,004,864` bytes / `~19.1 MiB` max RSS).
   - Suites:
     - Suite 1: $\varphi_{\mathrm{dense}}$ (`Q`-SAT, discrete-UNSAT), $\mathrm{suc}(r, s)$ (`Q`-UNSAT, `N`-SAT), $\varphi_d$ (`Q`-UNSAT).
     - Suite 2: $\mathcal{MHL}(\Box, @)$ and $\mathcal{MHL}(\Box, \downarrow)$ canonical $0$-model equivalence + `Lemma lem:box_lemma_Bda` over $(\mathbb{Q}, <)$.
     - Suite 3: $(2r+1)$-region quotient $\mathcal{R}_r$ equivalence, Skolemization, and irreflexive-bound elimination across satisfiable and unsatisfiable $\Diamond$-proper formulas.
     - Suite 4: Exact symbolic $(\mathbb{Q}, <)$ order-type verification of `f_Q` across `10` True/False QBFs (`EA, AE, EE, AA, EAE, AEA, AEE`).
   - AST check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.
2. **Author verifier (`verify.py`, `553`L):**
   - Command: `OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/goller-1204.1196-monotone-hybrid-rationals/verify.py`
   - Result: `Suites 0–4` `ALL VERIFICATION SUITES PASS (elapsed=0.29s)`, `exit 0` (`0.51s` real, `26,345,472` bytes / `~25.1 MiB` max RSS).
   - AST check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.

---

## 4. Gate 2 Prior-Art Status

- Gate 1 receipt logged in `TARGET.md L27–33` (`aiml.net` Vol. 9 PDF, `arXiv:2603.05055v1`, `novelty_grep.py`, `isitsolved_watch.py`); specialist Gate 2 audit (`watch-4` `#2346`) pending/in progress.
