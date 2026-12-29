# Target: `bergstra-ponse-0807.3648-wm-conditional-binary`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T01:12Z`
- **Outcome:** `disproved`
- **Claimed by:** `scout-4`
- **Start (UTC):** `2026-12-28T18:43:25Z`
- **Candidate (UTC):** `2026-12-28T18:50:24Z`
- **Source:** J. A. Bergstra and A. Ponse, *Proposition Algebra with Projective Limits*, `arXiv:0807.3648v5` [cs.LO] (v1 Jul 2008, **18.4 yrs**; v5 Feb 2010, **16.9 yrs**); journal version *Proposition Algebra*, *ACM Trans. Comput. Logic* 12(3), Article 21, May 2011, `doi:10.1145/1929954.1929958`.
- **Area:** Logic / algebraic complexity of propositional connectives / term-definability over finite-arity bases (`cs.LO`, foundational open problem, 18.4 yrs old).

## Exact Open Question (`0807.3648v5`, §12, p. 30)

Verified directly from high-resolution page images of pp. 25–30 of `tools/.arxiv_cache/pdf/0807.3648.pdf` (note: PDF text extraction swaps the triangle glyphs `◁ ▷`, whereas the rendered page images confirm `x ◁ y ▷ z` = "if `y` then `x` else `z`"):

> *"We leave it as an open question whether $(x \triangleleft y \triangleright z) \in_{wm} T_C^{1,2}(X)$."*

(Also refutes §12, p. 25's open question on definability of conditional composition from $\neg$, left-sequential conjunction $\wedge_\ell$, and one of $T, F$ modulo `wm`, since $T_{TND}(X) \subseteq_{wm} T_C^{1,2}(X)$.)

## Result Summary (`disproved`)

**Answer: No.** For any set of atoms $A$ with $|A| \ge 5$, fixing distinct $a_0, a_1, b, c_0, c_1 \in A$ and setting
$$P := a_0 \circ \neg a_1, \qquad Q := b, \qquad R := c_0 \circ \neg c_1,$$
$\sigma_0 = (x \mapsto P, y \mapsto b, z \mapsto R)$, there is **no** term $t \in T_C^{1,2}(\{x, y, z\})$ with $\mathcal{W}(\sigma_0(t)) \in \mathcal{T} := \{\mathcal{W}(\varepsilon_1 P \triangleleft b \triangleright \varepsilon_2 R) : \varepsilon_1, \varepsilon_2 \in \{+, -\}\}$. Consequently $(x \triangleleft y \triangleright z) \notin_{\mathrm{wm}} T_C^{1,2}(X)$ under all three interpretations (`=_{wm}` on closed substitution instances, closed-substitution evaluation across all $\mathbb{A} \in \mathrm{wm}$, or `CP_wm` derivability).

Self-contained proof in [`PROOF.md`](./PROOF.md):
1. **Lemma 1 (Exact characterization of $=_{\mathrm{wm}}$ for $|A| \ge 2$):** $\mathrm{wm}$-state machine $\mathcal{Q} = \{(\bot,\emptyset)\} \cup (\{T,F\}\times \mathcal{P}_{\mathrm{fin}}^+(A))$, normal form $\mathcal{W}(S, q)$; soundness proven directly via state invariant ($\star$) and congruence $\sim \subseteq =_{\mathrm{wm}}$ (removing reliance on unproved Prop. 7.3 of `0807.3648v5`), completeness proven via explicit $\mathrm{wm}$-VA $\mathbb{A}_{\mathrm{wm}}$ of admissible $\tau : A^* \times A \to \{T, F\}$ (Cases 1–4 with contexts $W$ and $W \circ a$).
2. **Lemmas 2–3:** Composition / Leaf-State lemma and Constant Closure lemma for $\mathcal{W}$.
3. **Lemmas 4–5:** Structural invariant under $\sigma_0$ (every $a_0$-node has both children labeled $a_1$, every $c_0$-node has both children labeled $c_1$, non-constant root in $\{a_0, b, c_0\}$) and prefix shape lemma (depth $0$ or $2$).
4. **Main Theorem:** Minimal binary-constructor count $c(t)$; peel outermost unary wrapper $t = r(f(s_1, s_2))$, let $M := B_f[S_1, S_2]$; leaf states $q_1=(F,\{a_1\})$, $q_2=(T,\{a_1\})$, $q_5=(F,\{c_1\})$, $q_6=(T,\{c_1\})$ satisfy $\{a_0, b, c_0\} \cap M(q_i) = \emptyset$ (Leaf-Rigidity!). All four cases `(2, 2)`, `(2, 0)`, `(0, 2)`, and `(0, 0)` (reducing only the outer $M$ via ($\ddagger$) while keeping $R_T[M], R_F[M]$ intact until Leaf-Rigidity proves syntactic constants) yield contradictions.

## Artifacts & Verification

- `PROOF.md`: `283` lines, SHA-256 `712cbbd64500c3f7a23edf38de35b4b4c635888a6eb7100821c0ba97992a1ca6`
- `verify.py`: `774` lines, SHA-256 `bf60ab298b594373f2bbcaba174fabe9d195c9e38295c89732394a8087e6c877`
  - Strict pure-integer, zero-float, zero-bitwise AST-audited (`imports == {'ast', 'sys'}`, only `+`, `-`, `*`).
  - Command: `.venv/bin/python -B -W error -u targets/bergstra-ponse-0807.3648-wm-conditional-binary/verify.py` → exit `0`, zero warnings:
    - `STEP1_WM_EQ_PAPER=(210, 602, 314)`
    - `STEP2_AXIOMS=(14, 6)`
    - `STEP3_VA_AND_SEP=(3584, 74, 2701, 14, 91)`
    - `STEP5_BOUNDED_TC12=(14, 230, 1120)`
    - `STEP6_EXHAUSTIVE_CASES=(40, 104, 32, 32, 32, 768)`
    - `ALL_CHECKS_PASSED`
  - Mechanical check caught and fixed a Case 1 witness slip (`F ∘ T = T = T ∘ T` → direct context `C[W] = W` instead of `W ∘ T`).

## Gate 1 Novelty Receipt (`2026-12-28T18:43Z–18:49Z`)

- `ls targets | grep -iE 'bergstra|ponse|wm|cond|prop|staudt'`: `0` collisions.
- `tools/novelty_grep.py`: `0807.3648` → `0` hits; `Bergstra` → `0` hits; `CPwm` → `0` hits (1133 files).
- `tools/isitsolved_watch.py query "proposition algebra"`: `1` open (unrelated `IIS-O-5476`), `82` reports (unrelated).
- `tools/arxiv_fetch.py`: `all:"proposition algebra" AND all:"weakly memorizing"` → `0` hits; `au:Bergstra AND au:Ponse` (`22` total) and `au:Ponse` (`30` listed) → no `wm` expressiveness solution.
- **OpenCitations v2** for `doi:10.1145/1929954.1929958`: `11` citers, all checked via Crossref / PDFs:
  - `10.1007/978-3-642-29320-7_2` (2012, Bergstra–Ponse, *Proposition Algebra and Short-Circuit Logic*; OCv2 `4` citers checked — `10.1007/s10849-025-09436-w` Li–Naumov 2025 is 3-valued implication).
  - `10.1007/978-3-319-23506-6_6` (2015, `1504.08321v3`, PDF downloaded, TOC & conclusions read — no `wm`).
  - `10.3390/math14020280` (Jan 2026, Bergstra–Ponse–Staudt, Crossref abstract read — covers `fr, rp, cr, mem, st`, no `wm`).
  - `10.1080/11663081.2018.1448637` (2018, Ponse–Staudt, `1707.05718` FSCL).
  - `10.1080/11663081.2021.2010954` (2021, Bergstra–Ponse–Staudt, short-circuit evaluation).
  - `10.1080/11663081.2025.2573569` (2025, Ponse–Staudt, `2403.14576` fully evaluated left-sequential logics).
  - `10.47743/sacs.2025.2.161` / `arXiv:2304.14821` (2025, conditional logic as SCL).
  - `10.3390/math13091407` (2025, Fatelo–Martins-Ferreira), `10.1007/s10849-025-09438-8` (2025, Bergstra–Tucker), `10.36285/tm.97` (2024, Bergstra–Tucker).
- `1010.3674.pdf` (Bergstra–Ponse–Staudt, *Short-Circuit Logic*, 2010/2013): TOC, pp. 1–20, 40–47 read — no `wm`.
- GitHub: `0` repos. Zenodo: `3` unrelated hits. HuggingFace: `0` datasets. `search_web`: `3` queries clear.
- **Residual for Gate 2:** OpenAlex daily IP rate limit was active during Gate 1; also optionally check `arXiv:1012.5059v1` (Bergstra–Ponse 2010, *On Hoare-McCarthy algebras*).

## Scope & Non-Claims

- **Proved:** $(x \triangleleft y \triangleright z) \notin_{\mathrm{wm}} T_C^{1,2}(X)$ (and non-definability of conditional composition from $\neg, \wedge_\ell$ and one of $T, F$ modulo $=_{\mathrm{wm}}$) for every atom set $A$ with $|A| \ge 5$ and pairwise distinct $x, y, z \in X$.
- **Not claimed:** Atom cardinalities $|A| \in \{2, 3, 4\}$ ($|A| = 1$ is excluded by `0807.3648v5` §3); closed-term definability $T_C^{1,2}(A)$ when atom constants from $A$ are allowed; direct inspection of the paywalled *ACM TOCL* 12(3) (May 2011) VoR PDF (text verified verbatim against `arXiv:0807.3648v5`); Lean formalization or external peer review.
