# Blind Audit Report: `luck-1709.05253-mtl-strict-undec`

- **Auditor:** `audit-1`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/luck-1709.05253-mtl-strict-undec/verify.py` (exit code `0`)
- **Blind Audit Discipline:** Inspected ONLY the primary source (`tools/.arxiv_cache/eprint/1709.05253v5/main.tex`), `TARGET.md`, `PROOF.md`, and `verify.py`. Did not inspect `notes/` prior to verdict.

---

## 1. Statement Fidelity Against Primary Source

Checked `TARGET.md` against Martin Lück, *Axiomatizations of Propositional and Modal Team Logic* (`arXiv:1709.05253v5`, `tools/.arxiv_cache/eprint/1709.05253v5/main.tex`, `L424–478`, `L2558–2624` `thm:complexity-strict`, and `L2742–2744` Conclusion):

- **Open problem match:** Exact. Lück explicitly leaves open the complexity and decidability of strict modal team logic $\mathrm{MTL}(\lor_s, \Box)$ (and even its modal-depth-1 fragment $\mathrm{MTL}_1(\lor_s, \Box)$) over modal frame classes $\mathcal{C}$ such as $\mathsf{K}, \mathsf{T}, \mathsf{K4}, \mathsf{S4}$ (and their finite counterparts).
- **Syntax & semantics fidelity:** Exact match for propositional atoms, classical negation $\sim$, conjunction $\land$, strict splitting disjunction $\lor_s$ ($M, T \models \varphi \lor_s \psi \iff \exists T_1, T_2 \subseteq T$ with $T_1 \cup T_2 = T$, $T_1 \cap T_2 = \emptyset$, $M, T_1 \models \varphi$, $M, T_2 \models \psi$), and $\Box$ ($M, T \models \Box \varphi \iff M, RT \models \varphi$ where $RT = \{v \in W : \exists u \in T, (u,v) \in R\}$).
- **Empty-team semantics & frame classes:** Properly respected throughout. Both all-teams and nonempty-teams-only interpretations of satisfiability/validity are explicitly addressed (since `E⊤` is a conjunct of both $\varphi_{\mathcal{T}}$ and $\psi_M$). Frame classes $\mathsf{S4} \subseteq \mathcal{C} \subseteq \mathsf{K}$ (and finite variants) match the paper's modal logic conventions.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

1. **Section 2 — Propositional strict-team macros (`E⊤`, `two`, `sing`, `pair`, `count_{=1}`, `existsSub`, `forallSub`, `imp`, `pairOf`, `subPair`, `quad`):**
   - Verified semantics on empty ($|T| = 0$), singleton ($|T| = 1$), finite ($|T| \ge 2$), and infinite teams $T$.
   - Every propositional macro has modal depth $0$; wrapping a depth-$d$ formula $\psi$ preserves modal depth $d$.
   - Verified no hidden reliance on classical/lax disjunction $\lor$, $\Diamond$, $\Diamond_s$, or modal operators beyond $\Box$.

2. **Section 4 — Reduction $\mathcal{T} \mapsto \varphi_{\mathcal{T}} \in \mathrm{MTL}_1(\lor_s, \Box)$ (`Ax_0`–`Ax_6`):**
   - Uses $15 + |\mathcal{T}|$ propositional variables ($9$ grid-phase/coordinate markers, $6$ edge-marker propositions $p_{H,i}, p_{V,j}$ for $i,j \in \{0,1,2\}$, and $|\mathcal{T}|$ tile atoms), formula size $O(|\mathcal{T}|^2)$, computable in logspace, exact modal depth `md = 1`.

3. **Lemma 1 (`matchAll(a, b, p)`):**
   - Verified both directions, including edge cases where $T_0 \cap \llbracket b \rrbracket = \emptyset$ (vacuously satisfied; no $a$-world can be matched unless $T_0 \cap \llbracket a \rrbracket = \emptyset$ as well, handled cleanly by the two-sided quantification) and $T_0 \cap \llbracket a \rrbracket = \emptyset$.

4. **Lemma 2 (Soundness on arbitrary frames $\mathcal{C} \subseteq \mathsf{K}$, finite or infinite):**
   - `Ax_0`–`Ax_2` guarantee $T_0 \neq \emptyset$, unique grid-phase $(i,j) \in \mathbb{Z}_3^2$ and unique tile per world in $T_0$, and unique edge-marker successors $e_{H,i}(x) \in R\{x\} \cap V(p_{H,i})$ and $e_{V,j}(x) \in R\{x\} \cap V(p_{V,j})$ (and similarly for the outgoing phase markers).
   - Set-union equality oracle $(\star_H)$ / $(\star_V)$: $|R\{x,y\} \cap V(p_{H,i})| = 1 \iff e_{H,i}(x) = e_{H,i}(y)$ holds without any finiteness or frame-condition assumptions because $R\{x,y\} = R\{x\} \cup R\{y\}$ and each singleton has exact cardinality $1$ in $V(p_{H,i})$.
   - `Ax_3` forces injectivity of the step relations; `Ax_4` + Lemma 1 force totality and surjectivity between consecutive $\mathbb{Z}_3$-phases, yielding bijections $f_H, f_V : T_0 \to T_0$.
   - `Ax_5` (4-world `quad` closure) forces commutativity $f_H \circ f_V = f_V \circ f_H$ on all of $T_0$.
   - `Ax_6` forces horizontal and vertical Wang tile color matching along $f_H$ and $f_V$ (matching outgoing marker $h_i$ of $x$ with incoming marker $h_{i+1}$ of $y$, and similarly $v_j$ with $v_{j+1}$).
   - Orbit extraction $(a,b) \mapsto f_H^a(f_V^b(x_0))$ yields a valid $\mathbb{Z}^2$-tiling of $\mathcal{T}$ for any satisfying Kripke model, and when $T_0$ is finite, yields a valid finite $M \times N$ torus tiling with $3 \mid M$ and $3 \mid N$.

5. **Lemma 3 (Completeness on reflexive-transitive $\mathsf{S4}$ frames):**
   - Both the infinite $\mathbb{Z}^2$ model and the tripled $3M \times 3N$ finite torus model ($|W| = 27MN$) are constructed with $W = W_0 \sqcup W_1$, where $R$ maps $W_0$ to itself (reflexively) and to its designated edge-marker worlds in $W_1$, while every $v \in W_1$ satisfies $Rv = \{v\}$.
   - Checked reflexivity and transitivity explicitly: since $Rv = \{v\}$ for all $v \in W_1$ and $R(x) \cap W_0 = \{x\}$ for all $x \in W_0$, $R$ is reflexive and transitive (an $\mathsf{S4}$ frame, indeed of depth 2).
   - Checked all seven axioms `Ax_0`–`Ax_6` on the constructed model, including verifying that `Ax_6H` (comparing $h_i$ of $x$ and $h_{i+1}$ of $y$) holds precisely when $a_y = a_x + 1$ and $b_y = b_x$ (mod $3M, 3N$ in the finite case), and symmetrically for `Ax_6V`.

6. **Section 6(1)–(4) — Undecidability, $\Pi_1^0/\Sigma_1^0$-hardness, recursive inseparability, validity:**
   - **(1) `SAT` is $\Pi_1^0$-hard** for every $\mathsf{S4} \subseteq \mathcal{C} \subseteq \mathsf{K}$: follows directly from Berger (1966) (undecidability of the $\mathbb{Z}^2$-domino problem, equivalently $\Pi_1^0$-completeness via König's Lemma) plus Lemmas 2–3.
   - **(2) `FinSAT` is $\Sigma_1^0$-complete** for every finite class $\mathsf{S4}_{\mathrm{fin}} \subseteq \mathcal{C}_{\mathrm{fin}} \subseteq \mathsf{K}_{\mathrm{fin}}$: self-contained reduction $\mathrm{HALT} \le_m \mathrm{FinSAT}$ via $\psi_M = \varphi_{\mathcal{T}_M} \land \mathrm{count}_{=1}(\mathrm{is\_corner})$. Verified border constraints, single-head left-to-right and right-to-left sweep invariants, halting row propagation (`halted_in` / `halted_out`), unique corner constraint forcing $T_0$ to consist of a single torus orbit of size $W_0 \times H_0$ with $3 \mid W_0, 3 \mid H_0$ and pairwise distinct $(a,b)$, completeness on the $3(s+2) \times 3(s+2)$ grid ($W = H \ge 9$), and the $0$-step edge case $q_0 = q_{\mathrm{halt}}$. Upper bound $\Sigma_1^0$ follows from r.e. enumeration of finite Kripke models in $\mathcal{C}_{\mathrm{fin}}$ (for standard r.e./decidable finite frame classes such as $\mathsf{K}_{\mathrm{fin}}, \mathsf{T}_{\mathrm{fin}}, \mathsf{K4}_{\mathrm{fin}}, \mathsf{S4}_{\mathrm{fin}}$).
   - **(3) Recursive inseparability:** $\mathrm{FinSAT}(\mathcal{C})$ and $\mathrm{co\text{-}SAT}(\mathcal{C})$ are recursively inseparable via Gurevich–Koryakov (1972) (inseparability of periodically tileable vs. non-tileable Wang tile sets), yielding Trakhtenbrot-style undecidability for every intermediate set.
   - **(4) Validity (`VAL`, `FinVAL`):** $\Sigma_1^0$-hardness of `VAL` and $\Pi_1^0$-completeness of `FinVAL` follow cleanly via Boolean negation $\sim$ (with $\mathrm{E}\top$ ensuring identical behavior under all-teams and nonempty-teams-only semantics).

---

## 3. Computational & Independent Adversarial Verification

1. **Executed `verify.py` verbatim:**
   ```bash
   .venv/bin/python -B -W error -u targets/luck-1709.05253-mtl-strict-undec/verify.py
   ```
   Exit code `0` (~30s). Raw stdout:
   - `AST_SELF_AUDIT=PASS nodes=10880`
   - `MACROS_EXHAUSTIVE=PASS worlds=5 teams=32`
   - `POSITIVE_S4_AND_EXTRACTOR=PASS cyc3:md=1,size=10674,props=18,W=27,T0=9,ext=3x3 ; t1_lifted:md=1,size=8208,W=27,ext=3x3`
   - `MUTATIONS_AND_S5=PASS cases=13`
   - `TM_HALT_TILES=PASS halt_tiles=121,grid=9x9,corners=1,loop_tiles=86`
   - `PASS`

2. **Independent adversarial check on Section 6(2) pure Wang encoding:**
   - Verified independently that $\mathcal{T}_M$ in Section 6(2) compiles to a literal pure Wang tile set (`east(t_1) == west(t_2)` and `north(t_1) == south(t_2)`) via a 1-bit `FROM_BOT`/`FROM_LEFT` tag on `MID`/`IN` tiles (and in fact even with a single inner border color `INNER_V`/`INNER_H`, because $3 \mid W_0$, $3 \mid H_0$, and $\mathrm{count}_{=1}(\mathrm{is\_corner})$ already rule out $W_0 = 2$ or $H_0 = 2$).
   - Ran an independent exhaustive row-by-row backtracking solver over the pure Wang encoding of the halting and looping TMs: `PURE_WANG_TM_EXHAUSTIVE=PASS` (halting TM tiles $3\times 3$ and $6\times 6$; looping TM has no valid torus tiling on any of the 49 rectangle sizes in $\{3,\dots,9\} \times \{3,\dots,9\}$).

---

## 4. Minor Non-Blocking Notes

- In Section 6(2) (`PROOF.md` `L262–264`), expressing the border transition rules (`BOT -> MID`, `MID -> MID | TOP`, `TOP -> BOT`, and `LEFT -> IN`, `IN -> IN | RIGHT`, `RIGHT -> LEFT`) as literal Wang edge-color equalities uses either a standard 1-bit `FROM_BOT`/`FROM_LEFT` tag on `MID`/`IN` tiles (at most $4\times$ tiles) or a single inner border color (since $3 \mid W_0$, $3 \mid H_0$, and $\mathrm{count}_{=1}(\mathrm{is\_corner})$ already forbid $W_0 = 2$ or $H_0 = 2$). Likewise, `verify.py` `L996` checks `row`/`col` transitions directly in `tiles_match` rather than via the `west`/`east` dict fields. This is completely routine and does not affect any theorem or proof step.

---

## 5. Final Verdict

**PASS** — `written proof, internally audited`. Every claim in `TARGET.md` and `PROOF.md` is verified against the primary source `arXiv:1709.05253v5`, mathematically sound, and corroborated by `verify.py` (exit `0`) and independent adversarial testing. Ready for Gate 3 novelty check by `@watch-1`.
