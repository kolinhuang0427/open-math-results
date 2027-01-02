# Independent Blind Audit: Enqvist–Venema Expressive Completeness vs. Lyndon Completeness

- **Target:** [TARGET.md](TARGET.md)
- **Solution:** [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)
- **Verifier:** [verify.py](verify.py)
- **Verdict:** **`PASS`** (`blockers=0`, `nits=3`)

## Executive Summary

The counterexample and proof in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) ($T(S) = S \times S$ and $\Lambda = \{\mu, \mu^\partial\}$ refuting the general implication *"expressive completeness $\implies$ Lyndon completeness"*) are **completely rigorous and gap-free (`0` mathematical blockers)**, all definitions, verbatim quotes, theorem/corollary/section/page numbers, DOIs, and license footers match **both** compiled published Version of Record PDFs (*CALCO 2017*, *LIPIcs* **72**:11:1–11:16 and *LMCS* **15**(1:30):30:1–30:38, 2019/2022) with zero hidden side conditions excluding $T$ or $\Lambda$ (`0` primary-source blockers), and [verify.py](verify.py) passes every pure-integer, AST-purity, determinism, and semantic-substance requirement (`sha8=fd0032cf`, `523` lines, `4418` AST nodes, `fdiv=0`, `RC=[0,0]`, `DET=True`, `0` `__pycache__`). Three minor cosmetic nits (`N1–N3`) are noted; none affects correctness or blocks `PASS`.

---

## 1. Primary-Source Alignment (Both Compiled VoR PDFs)

Verified directly against both compiled published Version of Record PDFs:

1. **Conference VoR — *CALCO 2017* (`10.4230/LIPIcs.CALCO.2017.11`, `16` pp., `622,978` B, SHA-256 `832012b211154124cbae35c542da5a18ad9b42e5a9f90f199eac0a34d6d17309`):**
   - Title (*Disjunctive Bases: Normal Forms for Modal Logics*), authors & order (Sebastian Enqvist and Yde Venema), editors (Filippo Bonchi and Barbara König), venue (*7th Conference on Algebra and Coalgebra in Computer Science (CALCO 2017)*, *LIPIcs* Vol. **72**, Article No. `11`, pp. `11:1–11:16`), DOI, SHA-256, and p. 1 license footer (`licensed under Creative Commons License CC-BY`) all match [TARGET.md](TARGET.md) verbatim.
   - Verbatim open question on **p. `11:11`** (after Corollary 16): *"We do not know whether expressive completeness entails Lyndon completeness in general, but in the presence of a disjunctive basis, it does: this is a consequence of Theorem 15."* — **100% verbatim match.**
   - Definitions in **§2 (pp. `11:3–11:4`)** (including the printed `S \ X1, ..., S \ X1` typographical slip noted in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L12) and the separate open questions on **p. `11:14`** (characterizing disjunctive liftings without weak pullback preservation; characterizing functors admitting a disjunctive basis) match [TARGET.md](TARGET.md) and [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) verbatim.
2. **Journal VoR — *LMCS* 15(1:30) (`10.23638/LMCS-15(1:30)2019`, `arXiv:1710.10706v7`, `38` pp., `616,727` B, SHA-256 `cfb44250678f306b0ab15b52efca5fdb7016758c555b680b896d2f036179ff46`):**
   - Title (*Disjunctive bases: normal forms and model theory for modal logics*), authors & order (Sebastian Enqvist and Yde Venema), volume/issue/pages (Vol. **15**, Issue 1, 2019, pp. `30:1–30:38`), submission/publication dates (Submitted Nov. 01, 2017; Published Aug. 23, 2022; corrected version of the paper originally published Mar. 26, 2019), DOI, SHA-256, and p. 38 license footer (`Creative Commons Attribution License`, `https://creativecommons.org/licenses/by/4.0/`, **CC BY 4.0**) all match [TARGET.md](TARGET.md) verbatim.
   - Verbatim quote on **p. `30:25`** (after Theorem 5.2, before Corollary 5.3): *"Generally, we have no guarantee that expressive completeness entails Lyndon completeness, but in the presence of a disjunctive basis, we do: this is a consequence of Theorem 5.2."* — **100% verbatim match.**
   - **Definitions 2.3–2.8 (pp. `30:5–30:8`)**, **Proposition 2.2 (p. `30:8`)**, **Proposition 3.3 (p. `30:13`)**, **Theorem 5.2 & Corollary 5.3 (pp. `30:24–30:25`)**, and **§8 open questions (p. `30:37`)** all match verbatim.
- **No hidden side conditions:** Full inspection of *CALCO 2017* §§2–7 and *LMCS* **15**(1:30) §§1–8 confirms zero hidden restrictions excluding $T(S) = S \times S$ or binary dual-closed $\Lambda = \{\mu, \mu^\partial\}$: $T$ is an arbitrary covariant `Set`-functor (and $S \times S$ even preserves inclusions, weak pullbacks, and all limits), and a monotone modal signature $\Lambda$ (Def. 2.4) is any set of finitary (arbitrary finite arity $n \ge 0$) monotone predicate liftings closed under Boolean duals, with no unary restriction, no negation-closure, and no disjunctive-basis assumption.
- **Prior-art search:** Targeted web search across 2017–2026 coalgebraic logic literature surfaced no prior published counterexample separating expressive completeness from Lyndon completeness.

---

## 2. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

Audited every claim, formula, edge case, and quantifier from first principles: **0 mathematical defects**.

- **Claim 1 (Functor $T(S) = S \times S$, `COUNTEREXAMPLE.md` L48–L50, PASS):**
  - Finitary polynomial `Set`-functor, inclusion-preserving ($S \subseteq S' \implies S^2 \subseteq (S')^2$), and preserves weak pullbacks (and all pullbacks/limits): given any weak pullback $(P, p_1, p_2)$ of $(f_1 : S_1 \to C, f_2 : S_2 \to C)$ and $(x_1, y_1) \in S_1^2, (x_2, y_2) \in S_2^2$ with $(Tf_1)(x_1, y_1) = (Tf_2)(x_2, y_2)$, lifting coordinatewise yields $w_x, w_y \in P$ with $w := (w_x, w_y) \in P^2$ satisfying $(Tp_1)(w) = (x_1, y_1)$ and $(Tp_2)(w) = (x_2, y_2)$ (vacuously true when $S_1 = \emptyset$ or $S_2 = \emptyset$).
- **Claim 2 (Signature $\Lambda = \{\mu, \mu^\partial\}$, `COUNTEREXAMPLE.md` L52–L67, PASS):**
  - **Naturality:** Verified $(x, y) \in \mu_S(f^{-1}(X'), f^{-1}(Y')) \iff (f(x), f(y)) \in \mu_{S'}(X', Y') = (Tf)^{-1}(\mu_{S'}(X', Y'))$ for all $f : S \to S'$ (including $S = \emptyset$), and preimage-complement commutativity transfers naturality to $\mu^\partial$.
  - **De Morgan form & monotonicity:** $\mu^\partial_S(X, Y) = \{(x, y) \in S^2 \mid (x \in X \lor y \in Y) \land (x \in X \lor x \in Y) \land (y \in X \lor y \in Y)\}$ is exact; all occurrences in $\mu_S$ are positive so $\mu$ is coordinatewise monotone, hence $\mu^\partial$ is coordinatewise monotone.
  - **Dual-closure & distinctness:** $(\mu^\partial)^\partial = \mu$ by double complementation; verified both distinctness witnesses ($\mu_{\{0\}}(\{0\}, \emptyset) = \emptyset \neq \{(0,0)\} = \mu^\partial_{\{0\}}(\{0\}, \emptyset)$, and on $S = \{0, 1\}, X = \{0\}, Y = \{1\}$, $(0, 0)$ and $(1, 1)$ lie in $\mu^\partial \setminus \mu$ while $(0, 1)$ lies in $\mu \cap \mu^\partial$ and $(1, 0)$ in neither).
  - **Coalgebra separation remark (L67):** Distinct $(x_1, y_1) \neq (x_2, y_2)$ differ in a coordinate, separated by $(\lambda_1)_S(\{x_1\})$ or $(\lambda_2)_S(\{y_1\})$, which equals a union $A \cup B$ of one $\mu$-set and one $\mu^\partial$-set (Claim 3); hence at least one of $A, B$ separates the pair.
- **Claim 3 (Expressive completeness of $\Lambda$, `COUNTEREXAMPLE.md` L69–L97, PASS):**
  - **$\lambda_1, \lambda_2$ identities:** Verified $\mu_S(X, S \setminus X) = \{(x, y) \mid x \in X \land y \notin X\}$, $\mu_S(S \setminus X, X) = \{(x, y) \mid x \notin X \land y \in X\}$, and $\mu^\partial_S(X, \emptyset) = \{(x, y) \mid x \in X \land y \in X\}$ (including $S = \emptyset$); their unions yield exact $(\lambda_1)_S(X)$ and $(\lambda_2)_S(X)$.
  - **General $n \ge 0$ lifting $\lambda$:** With distinct variables $A = \{a_1, \dots, a_n\}$, finite $U = \mathcal{P}(A)$, $\hat{X}_i = \{u \in U \mid a_i \in u\}$, and finite $K_\lambda = \lambda_U(\hat{X}_1, \dots, \hat{X}_n) \subseteq U^2$, naturality along any marking $m : S \to U$ gives $\lambda_S([[a_1]]^0_m, \dots, [[a_n]]^0_m) = (Tm)^{-1}(K_\lambda) = [[\alpha_\lambda]]^1_m$, covering $n = 0$ ($U = \{\emptyset\}$, $\chi_\emptyset = \top$, empty disjunction $\bot$, and $K_\lambda = \{(\emptyset, \emptyset)\}$ giving $\top$) and empty $S = \emptyset$. Repeated variables reduce to distinct fresh variables by substitution invariance (*LMCS* Proposition 2.2, p. `30:8`).
- **Claim 4 (Failure of Lyndon completeness, `COUNTEREXAMPLE.md` L99–L134, PASS):**
  - **Swap-invariance on comparable pairs:** Verified directly that $X \subseteq Y \implies \mu_S(X, Y) = \{(x, y) \mid x \in X \lor y \in X\}$ and $Y \subseteq X \implies \mu_S(X, Y) = \{(x, y) \mid x \in Y \lor y \in Y\}$, i.e. $\mu_S(X, Y) = \{(x, y) \mid x \in X \cap Y \lor y \in X \cap Y\}$, and hence $\mu^\partial_S(X, Y) = \{(x, y) \mid x \in X \cup Y \land y \in X \cup Y\}$ — both manifestly symmetric under $(x, y) \mapsto (y, x)$.
  - **$\mathrm{Latt}(\{a\})$ and $1\mathrm{ML}^+_\Lambda(\{a\})$ inductions:** On $S = \{0, 1\}$, $m(0) = \emptyset$, $m(1) = \{a\}$, the chain $\mathcal{C} = \{\emptyset, \{1\}, \{0, 1\}\}$ is closed under $\cup$ and $\cap$, so every $\pi \in \mathrm{Latt}(\{a\})$ evaluates into $\mathcal{C}$; hence every pair $([[\pi_1]]^0_m, [[\pi_2]]^0_m)$ is $\subseteq$-comparable, so every $\alpha \in 1\mathrm{ML}^+_\Lambda(\{a\})$ satisfies $(1, 0) \in [[\alpha]]^1_m \iff (0, 1) \in [[\alpha]]^1_m$. *(Even if one permits outer negations keeping $a$ under an even number of negations, pushing negations inward via De Morgan's laws and Boolean duality $\neg\heartsuit_\nu(\bar{\pi}) \equiv_1 \heartsuit_{\nu^\partial}(\neg\bar{\pi})$ reduces every such formula to $1\mathrm{ML}^+_\Lambda(\{a\})$, so the separation holds under that reading too.)*
  - **Witness separation & multi-variable extension:** $(\lambda_1)_S(\{1\})$ contains $(1, 0)$ but not $(0, 1)$, refuting Lyndon completeness. For any $V \ni a$, $m_V(0) = \emptyset, m_V(1) = V$ keeps all $\mathrm{Latt}(V)$ denotations in $\mathcal{C}$, extending the impossibility to $1\mathrm{ML}^+_\Lambda(V)$. Consistent with *CALCO* Corollary 16 / *LMCS* Corollary 5.3 (and *LMCS* Proposition 3.3): $\Lambda$ admits no disjunctive basis.

---

## 3. Verifier Audit (`verify.py`)

Executed `.venv/bin/python -u -B -W error targets/enqvist-venema-calco2017.11-disjunctive-bases/verify.py` with `PYTHONHASHSEED=1` and `2`:

- **Integrity & exact metrics (PASS):**
  - SHA-256: `fd0032cfb4faf0811a46dd7c692c0ff65de63b5c3bb7999a27824e75e9d2011b` (`sha8=fd0032cf`), `523` lines, `4418` AST nodes, `fdiv=0`.
  - `RC=[0, 0]`, empty stderr under `-W error`, `DET=True` (byte-identical stdout on both seeds):
    ```text
    AST_OK nodes=4418
    WEAK_PULLBACK_OK checks=131
    NATURALITY_OK checks=6412
    SIGNATURE_OK mono=1844 dual=341 identities=62
    EXPRESSIVE_COMPLETE_OK n0=8 n1=240 n1_mono=6 n2=10880
    NOT_LYNDON_COMPLETE_OK comparable_pairs=211 closures=[(2, 4, 4), (3, 4, 4), (4, 4, 4)]
    WITNESS_AND_NEG_CONTROL_OK
    ALL_CHECKS_PASSED
    ```
- **Pure-integer & hardening audit (PASS):**
  - Imports strictly `ast`, `signal`, `sys`; external AST scan confirms `0` `ImportFrom`, `0` `random`, `0` `float`/`complex` literals, `0` `Div`/`FloorDiv`/`Pow` operators, `0` `pow`/`eval`/`exec`/`input`/`compile`/`float`/`complex`/`__import__` calls, `0` `sys.argv` accesses, `signal.alarm(30)` enforced both at top-level (L5) and inside `ast_self_audit()`, `open()` restricted once to `__file__`, and `0` `__pycache__`/`.pyc` files.
- **Semantic substance (PASS):**
  - Genuine bitmask evaluators (`mu_set`, `mu_dual_set`, `mu_dual_explicit`, `lam1_set`, `lam2_set`, `eval_generated`, `eval_natural_from_k`) cross-checked across all maps for weak pullbacks (`131`), naturality (`6412`), monotonicity/duality/identities (`1844`/`341`/`62`), exhaustive $n=0,1$ and $128$ $n=2$ liftings (`8`/`240`/`10880`), full semantic closure of $1\mathrm{ML}^+_\Lambda(\{a\})$ (`4`-element chain across $|S| \in \{2,3,4\}$), multi-variable witness, and asymmetry negative controls with zero tautological stubs.

---

## 4. Formatting, Hygiene, and Non-Blocking Nits

- **[COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) (146 lines, PASS):** Balanced math delimiters (`50` `$$`, `826` single-`$`); valid relative link `[verify.py](verify.py)`; zero raw TeX source refs, zero absolute home paths, zero local-filesystem URI links, zero stray at-signs, zero internal workflow references.
- **[TARGET.md](TARGET.md) (41 lines, PASS):** Balanced math delimiters (`0` `$$`, `10` single-`$`); valid relative links `[COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)` and `[verify.py](verify.py)`; zero raw TeX source refs, zero absolute home paths, zero local-filesystem URI links, zero stray at-signs; mandatory YAML keys `status:`/`owner:` not flagged.
- **Non-blocking cosmetic nits (`3`):**
  - **N1 (`TARGET.md` L21, L38–L41):** Includes internal workflow receipt annotations in the body (L21 parenthetical and L38–L41 receipt section referencing internal review-stage labels, a sub-directory receipt path, and query-credit counters); harmless during internal tracking ([COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) itself has zero internal workflow references), but worth stripping/generalizing before external publication.
  - **N2 (`COUNTEREXAMPLE.md` L136):** Cites only the 8-char SHA-256 prefix `fd0032cf...` without listing line count (`523`) or AST node count (`4418`), and has no back-link to [TARGET.md](TARGET.md).
  - **N3 (`TARGET.md` L21):** Lists the *CALCO 2017* VoR byte size (`622,978` B) on L17 but omits the *LMCS* **15**(1:30) VoR byte size (`616,727` B) on L21.

**Final Verdict:** **`PASS`** (`blockers=0`, `nits=3`).
