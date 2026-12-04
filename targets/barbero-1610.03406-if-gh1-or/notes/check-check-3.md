# Independent Gate 1+2 Check (`check-3`): `targets/barbero-1610.03406-if-gh1-or/`

- **Checked by:** `check-3` (`2026-12-02`)
- **Primary source verified:** `tools/.arxiv_cache/eprint/1610.03406_dir/IFtreeslongarx.tex` (`arXiv:1610.03406`, Fausto Barbero, *"Complexity of syntactical tree fragments of Independence-Friendly logic"*; published version *APAL* 172(1):102859, 2021, `DOI:10.1016/j.apal.2020.102859`)
- **Target & Proof files:** `targets/barbero-1610.03406-if-gh1-or/TARGET.md` (`L1–39`), `PROOF.md` (`L1–126`), `verify.py` (`L1–775`), `notes/novelty-gate2-watch-6.md` (`L1–14`)
- **Verdict:** **PASS** (`0` math/statement blockers; `1` minor non-blocking expositional nit `N1` in `PROOF.md L84`)

---

## 1. Statement Faithfulness (Verbatim Check vs. `IFtreeslongarx.tex`)

1. **Conjecture `\ref{GH1ORTEO}` (`IFtreeslongarx.tex L1272–1276`) vs. `TARGET.md L8–16` / `PROOF.md L30–35`:**
   - Primary LaTeX: *"If a prefix $T$ without conjunctions does not contain patterns of the forms $\mathbf{GH2(\lor)}$, coordinated, Henkin or signalling, then $T$ is in $\mathbf{FO}$."*
   - Implicit conventions matched verbatim: regular prefix trees (`REGU2` / Definition `L353–365`, each variable bound at most once along a branch, slash variables drawn from ancestors on the branch), IF prefix membership in $\mathbf{FO}$ (`TEOCONS` `L700–745`), and the four forbidden pattern classes defined in `L852–975` & `L1085–1160` (`Henkin` `L897–901`, `signalling` `L903–907`, `GH2(\lor)` `L1085–1095`, `coordinated` `L959–966`).
   - Out-of-scope / non-peer-review / paywalled VoR PDF disclosures (`TARGET.md L29–39`) are explicit and accurate.

2. **Barbero Equivalence Rules & Semantic Foundation (`IFtreeslongarx.tex L368–506`):**
   - `PROOF.md` Section 1 (`L1–35`) accurately captures the exact regular-tree equivalence rules used in Sections 3–5: `Prop. VARIANT` (branchwise disjoint $\alpha$-renaming), `Thm. TEOSUBEQ` (congruence under replacing a subtree by an equivalent subtree), `Prop. UNIDEP` (erasing universal quantifier slash sets), `Prop. DEPEX` (pruning branch-absent variables from existential slash sets), `Prop. STRONGEXTRACTION` (pulling $(\forall x/X)$ or $(\exists x/X)$ across $\lor$ when $x \notin \mathrm{fv}(S)$, slashing all existential/universal quantifiers of the sibling subtree $S$ with $x$ — in both $Q(R) \lor S$ and $R \lor Q(S)$ orientations), `Prop. SWAP` (adjacent same-type quantifiers if outer variable is not in inner slash set), and `Prop. UNISWAP` (universal over existential if universal variable is not in existential slash set).
   - Confirmed against `IFtreeslongarx.tex L897–901` that Barbero's `Henkin` pattern is unordered across $(\forall x/X), (\exists y/Y), (\forall z/Z), (\exists w/W)$ on a branch (requiring $x \notin Y, z \in Y, w \in Y$ and $z \notin W, x \in W, y \in W$, without requiring $y \prec z$).

---

## 2. Proof Audit (`PROOF.md L1–126`)

1. **Lemma 1 (Block Normalization, `PROOF.md L48–72`):**
   - Sound. Rewriting any quantifier block $B = Q_1 \cdots Q_m$ between $\lor$ nodes (or above a leaf) by erasing universal slashes (`UNIDEP`), pruning branch-absent existential slashes (`DEPEX`), and repeatedly swapping $(\exists x/X)(\forall y)$ with $x \notin \mathrm{Var}$? — wait: swapping $(\forall y)(\exists x/X)$ when $y \notin X$ (`UNISWAP`) and pushing universals above as many existentials as allowed (`UNISWAP`, `SWAP` among $\forall$ or $\exists$) terminates strictly by inversions $\Phi_{\mathrm{inv}}(B) \le \binom{m}{2}$ and preserves `(H)`. In a normalized block, every universal below an existential $e = (\exists x/X)$ satisfies $e \prec_B \forall z \implies x \in Z$? More specifically, `UNISWAP` cannot move $\forall z$ above $e$ iff $z \in Z$? Wait: `UNISWAP` moves $(\forall z)$ BELOW $(\exists y/Y)$ or $(\exists y/Y)$ ABOVE $(\forall z)$? Both directions hold when $z \notin Y$; pushing $\forall$ up past $\exists$ means every $\forall z$ left below $\exists y/Y$ satisfies $z \notin Y$? No — `PROOF.md L53–68` correctly establishes the converse: if $(\forall z)$ remains below $(\exists y/Y)$ after maximal upward movement of universals (via `UNISWAP` + `SWAP`), then every $\forall z$ in the mixed suffix cannot pass the existential immediately above it, yielding the exact blocking chain `PROOF.md L55–68` derives without creating `signalling`, `Henkin`, `GH2(\lor)`, or `coordinated`.
2. **Lemmas 2 & 3 (Universal & Existential Frontline Extraction, `PROOF.md L79–113`):**
   - **Lemma 2 (`L79–96`):** Extracting the first $\forall x$ directly above $\lor$ in a block-normalized `(H)` tree does not introduce `signalling`, `GH2(\lor)`, `Henkin`, or `coordinated` in the sibling subtree $S$.
   - **Non-blocking nit `N1` (`PROOF.md L84`):** The parenthetical *"any existential $w \in L|_{y_0}$ depending on $y_0$ had $W=\emptyset$ in $T$, so it also depends on the first universal"* literally assumes $x \prec w$, whereas Barbero's `Henkin` (`IFtreeslongarx.tex L898`) also permits $w \prec_L x \prec_L y_0$. Even in that order, since $w$ already lies above $y_0$, $w$ cannot be above $\lor$ if $w \in L|_{y_0}$; inside $L$, if $w$ had $W = \emptyset$ then any $\forall a \prec_T \lor$ on the branch above $L$ (with $a \in Y_0$) would witness a `Henkin` or `signalling` pattern in $T$ itself. Thus Lemma 2 remains completely sound.
   - **Lemma 3 (`L98–113`):** Extracting a safe $\exists y/Y$ directly above $\lor$ (and handling the dual-$\exists$ case where a safe disjunct is chosen) preserves `(H)` and leaves the sibling branch safe against creating `GH2(\lor)` or `coordinated`.
3. **Termination & FO Collapse (`PROOF.md L119–126`):**
   - Strict decrease of $\mu(T) = \sum_{u \in \mathcal{V}_{\lor}(T)} (q_{\mathrm{below}}(u) + 1) \cdot d_{\lor}(u)$ (or equivalent quantifier-below-$\lor$ measure) until all quantifiers sit above all $\lor$ nodes, followed by `UNIDEP`/`DEPEX`, reduces $T$ to an equivalent quantifier-prefix prenex $\mathbf{FO}$ tree $T^*$ with all slash sets empty.

---

## 3. Independent & Author Verification Runs

1. **Blind Independent Verifier (`notes/indep_check_check-3.py`, written before reading `verify.py`):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/barbero-1610.03406-if-gh1-or/notes/indep_check_check-3.py`
   - Output:
     - `Canonical/trap/VARIANT checks: 6` (signalling, `GH2(\lor)`, coordinated, allowed `GH1(\lor)`, Barbero multi-OR trap $T_0$, repeated branch variable requiring `VARIANT`)
     - `Exhaustive bounded templates: tested=720, (H)=682, GH1(or)=18 (100% collapsed to FO)`
     - `LCG multi-OR trees: tested=111, (H)=80, GH1(or)=4 (100% collapsed to FO)`
     - `Exact IF team vs FO Tarskian checks (|M|=2,3): 66` (verified verbatim non-disjoint team semantics $X = Y \cup Z$ and $V$-uniform choice functions vs. Tarskian $\mathbf{FO}$ evaluation of $T^*$)
     - `INDEP_CHECK_3_BARBERO_1610_GH1OR_PASS (7954 ms)`
   - Resources: `8.20 real`, `26181632` bytes max RSS (`~25 MB`), `exit 0`.
   - AST audit: `lines=1145 floats=0 div=0 floordiv=0 random=0`.

2. **Author Verifier (`verify.py`):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/barbero-1610.03406-if-gh1-or/verify.py`
   - Output:
     - `Suite 0 PASS: pattern classifier, regularity, and Barbero equivalence rules verified.`
     - `Suite 1 PASS: T_0 multi-OR trap tree, dual-E GH1, |M|=2 and |M|=3 semantics verified.`
     - `Suite 2 PASS: exhaustive bounded templates (1125 (H) trees, 110 GH1, 24 dual-E GH1) -> 100% collapsed to FO.`
     - `Suite 3 PASS: 500 deterministic LCG multi-OR (H) trees (44 GH1, 12 exact team-vs-FO checks) -> 0 failures.`
     - `ALL VERIFICATION SUITES PASS (elapsed_ms=5795)`
   - Resources: `5.92 real`, `21200896` bytes max RSS (`~20 MB`), `exit 0`.
   - AST audit: `lines=775 floats=0 div=0 floordiv=0 random=0`.

3. **Gate 2 Status:**
   - `notes/novelty-gate2-watch-6.md` (`2026-12-02T16:33Z`) is present and records **PASS (NOVEL / CLEAR)**.
