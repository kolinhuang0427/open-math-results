# Gate 1 Check — `terui-1804.11066-omega-classical-unsound`

- **Verifier:** `check-1` (independent clean-room verifier)
- **Verdict:** **PASS** (0 blocking defects, 2 minor non-blocking nits)
- **Target files checked:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/terui-1804.11066-omega-classical-unsound/TARGET.md) (30 lines), [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/terui-1804.11066-omega-classical-unsound/COUNTEREXAMPLE.md) (92 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/terui-1804.11066-omega-classical-unsound/verify.py) (272 lines); no `CONTESTED.md`; local dedup clean (`0` hits in `INDEX.md` / `RESULTS.md`).
- **Primary sources audited:**
  - `arXiv:1804.11066v2` ([omegajournal3.tex](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/terui18/omegajournal3.tex), 157,111 B, 4,121 lines; [arxiv.pdf](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/terui18/arxiv.pdf), 592,276 B, 35 pp.): §4 p. 15 defines full Heyting-valued term structures for any language $L$ (`omegajournal3.tex:573–577,1744–1792`); §4 p. 18 Prop. 4.4 (`:2059–2115`) asks verbatim: *"This invokes a natural question. Is it possible to find a Boolean-valued counterexample? In other words, is the $\Omega$-rule classically sound? This question is left open."*
  - `LIPIcs.CSL.2018.37` ([lipics.pdf](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/terui18/lipics.pdf), 542,386 B, 19 pp., CC-BY 3.0): Prop. 11, p. 37:12 contains the identical open question verbatim.

## Proof Audit
- **Model & formula validity:** $\mathcal{L} = \{<\}$ (one binary predicate, no constants/functions/equality) has nonempty countably infinite term domain $\mathrm{Tm} = \mathrm{Var} = \{x_0, x_1, \dots\}$. $\mathcal{M} = \langle \{0, 1\}, \mathrm{Tm}, \{0, 1\}^{\mathrm{Tm}}, \{<\} \rangle$ is a full complete Boolean-valued term structure. $\phi(X) := (\exists x.\,X(x)) \to \exists x.\,(X(x) \land \forall y.\,(y < x \to (X(y) \to \bot)))$ is in $\mathrm{Fm} = \mathrm{FMP}_{-1}$ with $\mathrm{FV}(\phi) = \{X\}$ and $\mathrm{Fv}(\forall X.\,\phi) = \emptyset$, so $\forall X.\,\phi \in \mathrm{FMP}_0$ is a sentence. Valuation $V(X)(t) = 0$ matches Terui's Prop. 4.4 setup.
- **Part 1:** Well-ordering of $(\mathbb{N}, <)$ guarantees every nonempty $F \in \{0, 1\}^{\mathrm{Tm}}$ has a least element $i_0$, so $V(\forall X.\,\phi(X)) = 1$.
- **Part 2:**
  - Reduction $\mathbf{LI} \subseteq \mathbf{LK} \subseteq \mathbf{LK}_\omega$ is valid (substitutions $\circ$ commute with finite-height proofs, turning $(\forall x\text{ right})$ into $(\omega\text{ right})$ over $\mathrm{Tm}$ and dually for $(\exists x\text{ left})$, under Terui's capture-avoiding $\alpha$-convention at `:606–609`).
  - Substitution $X_k \mapsto \lambda t.\,\bot$ for $X_k \in \mathrm{FV}(\Delta)$ ($Y \notin \{X_1, \dots, X_s\}$) preserves $V(\Delta') = V(\Delta)$ and preserves $\mathbf{LK}_\omega$-derivability (axioms $X_k(t) \Rightarrow X_k(t)$ become $\bot \Rightarrow \bot$, valid by $(\bot\text{ left})$; $\bot$ has no variables so quantifier/$\omega$-rules commute). Handles $\Delta = \emptyset$ and $\mathrm{Fv}(\Delta') = \emptyset$ cleanly (`K = 0`).
  - $3^r$-gap Ehrenfeucht–Fraïssé lemma on $(\omega, <)$ vs $(\omega + \mathbb{Z}, <^*)$ starting from $(0,0),\dots,(K,K)$: checked every case (`r = 0`, repeat pebble $\mathcal{I}_r \implies \mathcal{I}_{r-1}$, above max pebble, exact gap $\le 3h$, large gap $> 3h$ with $\delta_L \le h$, $\delta_R \le h$, or both $> h$, cross-copy $\omega \to \mathbb{Z}$ intervals, and symmetry in $\mathcal{A}$ vs $\mathcal{B}$). All inequalities ($2h + 1 > h$, $2h > h$, $3h + 1 > h + 1$, non-negativity in $\omega$) hold for all $h = 3^{r-1} \ge 1$.
  - Countable bijection $\pi : \mathrm{Tm} \to \omega + \mathbb{Z}$ fixing $x_i \mapsto i \in \omega$ ($0 \le i \le K$) produces a full Boolean-valued term structure $\mathcal{M}^*$ and valuation $V^*$ ($Y \mapsto \pi^{-1}(\mathbb{Z})$) with $V^*(\Delta') = 1$ and $V^*(\phi(Y)) = 0$. Every rule of $\mathbf{LK}_\omega$ (including $(\omega\text{ left/right})$ over $\mathrm{Tm}$) is sound in $(\mathcal{M}^*, V^*)$ for $\circ = \mathrm{id}$, yielding $1 \le 0$, contradiction.
- **Remarks on $\mathcal{L} = \{*\}$:**
  - Remark 1 ($\mathbf{LI}$-based $|\forall X.\,\phi|_0$ over $\mathbf{B} = \{0, 1\}$): sound (identical Craig interpolation argument to Terui's Prop. `p-counter` at `:1349–1356`, since $\Delta$ and $\phi(Y)$ share no predicates or set variables and pure first-order formulas without predicates/set variables over a nonempty domain reduce to $\top$ or $\bot$; $\mathbf{LI} \not\vdash (Y(*) \to \bot) \lor Y(*)$).
  - Remark 2 ($\mathbf{LK}$-based $|\forall X.\,\phi|_0^{\mathbf{LK}}$ over any complete Boolean algebra $\mathbf{B}$): sound (if $\mathbf{LK} \vdash \phi(Y)$ then $\emptyset, \{\top\} \in |\forall X.\,\phi|_0^{\mathbf{LK}}$ have value $1$; otherwise downward Löwenheim–Skolem gives a countable countermodel whose surjective pullback along $\mathrm{Tm} \twoheadrightarrow M_0$ with $* \mapsto *^{\mathcal{M}_0}$ lives in $\{0, 1\}^{\mathrm{Tm}} \subseteq \mathbf{B}^{\mathrm{Tm}}$, preserving all arbitrary infima/suprema and evaluating $\phi$ to $0$).

## Non-Blocking Nits
1. `COUNTEREXAMPLE.md:92` (Remark 2): the $\mathbf{LK} \vdash \phi(Y)$ branch holds for $\Delta = \emptyset$ as well as $\{\top\}$ and yields soundness for arbitrary RHS $y \in \mathbf{B}$ (not just $\bot$), including the trivial algebra $0 = 1$.
2. `verify.py:13` docstring mentions `r = 1..4` and `:193` comment mentions `r = 2`, while the code executes `range(1, 4)` (`r = 1..3`) and `check_tree(..., 3)`.

## Independent Clean-Room Verification
- Script: [check_terui18.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_terui18.py) (zero-float).
- Exit code `0`:
  - `EF_3POW_STRATEGY_OK leaves=42237` (recursive game trees for $K = 0..3$, $r = 2..4$, plus cross-copy $\omega \to \mathbb{Z}$ initial config at $r = 3$)
  - `GAP_BOUND_CHECK_OK (3v4_sep_in_2, 4v5_ok_in_2, 9v10_ok_in_2)`
  - `PHI_OMEGA_TRUE_AND_OMEGA_PLUS_Z_FALSE_OK` (all $2^n$ subsets for $n = 1..8$ plus symbolic $\omega + \mathbb{Z}$)
  - `L_STAR_REMARKS_OK` (2-world Kripke frame and 4-element Boolean algebra pullback)
  - `CLEANROOM_TERUI18_ALL_OK`

## Audit of Finder's `verify.py`
- Read in full (272 lines). AST audit clean:
  - `imports: []`
  - `floats: [] float_calls: [] divs: [] fdivs: []`
- Executed with `.venv/bin/python -B -W error -u targets/terui-1804.11066-omega-classical-unsound/verify.py`, exit code `0`:
  - `HEYTING_AND_BOOLEAN_EM_OK`
  - `WF_FINITE_AND_NONWF_COUNTERMODEL_OK`
  - `EF_3POW_R_STRATEGY_OK (boundary tests r=1..3 + full 3-round game tree from K=2)`
  - `ALL_CHECKS_PASSED`

## Residuals
- Gate 2 novelty check (`watch-4`) pending, covering both `LIPIcs.CSL.2018.37` and `arXiv:1804.11066v2` (LMCS journal version if published).
