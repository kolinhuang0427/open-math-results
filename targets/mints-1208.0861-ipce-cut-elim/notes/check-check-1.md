# Gate 1 Independent Check — `mints-1208.0861-ipce-cut-elim` (`check-1`)

**Verdict: PASS** (zero blocking defects; 2 tiny non-blocking nits noted below)

## 1. Hygiene & Primary Source Alignment
- Present: `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/probe-scout-4-2026-12-23.md`.
- Absent: `CONTESTED.md`, duplicate slugs under `targets/*1208.0861*`, `INDEX.md`, `RESULTS.md` hits for `1208.0861`.
- Extracted `tools/.arxiv_cache/eprint/1208.0861.src` to scratch (`einstantiation.tex`) without modifying the cache.
- Verbatim quotes verified against `einstantiation.tex`: `t\downarrow` definition (`L130–134`: `e\downarrow := \exists y(\exists x A(x) \to A(y))`, primitive `\top` for variables/constants), `IPC\varepsilon` rules (`L120–225`), partial cut-elimination claim (`L636–639`), Mints's example (`L641–657`), Fitting clash sketch (`L669–674`), and `sfurther` (`L796`).
- Important fairness check: `IPC\varepsilon^-` retains standard $(\exists\Rightarrow)$ alongside $(\exists_\varepsilon\Rightarrow)$, allows `Cut↓` on **all** $\epsilon$-terms occurring anywhere in the current sequent $\Gamma \cup \Delta$ (strictly stronger than conclusion-only), and uses multi-succedent rules. Even in this strictly stronger system, $P(c) \Rightarrow P(e)$ is underivable while Mints's own `L641` IS derivable.

## 2. Proof Audit (`COUNTEREXAMPLE.md`)
- **Part 1 ($P(c) \Rightarrow P(e)$ derivable in $\mathrm{IPC}\varepsilon$):** Exact 2-step derivation via a single `Cut` on $\exists x\, P(x)$ (`(\Rightarrow\exists)` with $t = c, c\downarrow = \top$, and `(\exists_\varepsilon\Rightarrow)` from axiom $P(e) \Rightarrow P(e)$).
- **Part 2 ($P(c) \Rightarrow P(e)$ underivable in $\mathrm{IPC}\varepsilon^-$):** Inductive classes $(\mathcal{T}, \mathcal{B}(z), \mathcal{L})$ (closed under $\alpha$-renaming and capture-avoiding substitution) are sound.
  - Observations A–D checked: $e \notin \mathcal{T}$, $P(e) \notin \mathcal{L}$, $\bot, \exists x\, P(x) \notin \mathcal{L}$, and every $\epsilon$-term occurring in $\mathcal{L} \cup \{P(e)\}$ lies in $\mathcal{T} \cup \{e\}$ with $u\downarrow \in \mathcal{L}$ (for $u = e$ by (3)+(7); for $u = \epsilon z\, H(z) \in \mathcal{T}$ by (7)+(4)+(7) with fresh $w$).
  - Checked every rule in `IPC\varepsilon^-` on trap sequents ($\Gamma \subseteq \mathcal{L}, \Delta \subseteq \{P(e)\}$): axioms impossible; right rules and $(\&\Rightarrow), (\vee\Rightarrow), (\forall\Rightarrow)$ inapplicable; $(\to\Rightarrow)$ right premise, $(\exists\Rightarrow)$, $(\exists_\varepsilon\Rightarrow)$, and `Cut↓` right premise all remain trap sequents. (Primitive $\top$ has no left-elimination rule; adding $\top$ to $\mathcal{L}$ preserves invariance.)
- **Fitting clash diagnosis (`L662–678`):** Both $P(c) \Rightarrow P(e), \exists x\, P(x)$ and $\exists x\, P(x), P(c) \Rightarrow P(e)$ are indeed cut-free derivable, confirming $\exists x\, P(x)$ is a clash in $w_0 = (\{P(c)\} \Rightarrow \{P(e)\})$.

## 3. Clean-Room Verification & Finder `verify.py` Audit
- **Clean-room verifier** (written prior to reading finder's `verify.py`): `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_mints12.py` (zero floats, stdlib only, capture-avoiding substitution + de Bruijn $\alpha$-equivalence). Ran `.venv/bin/python -B -W error -u ...` — exit `0`:
  - Verified full `IPC\varepsilon` proof of $P(c) \Rightarrow P(e)$ (1 `Cut` on $\exists x\, P(x)$).
  - Verified both cut-free clash derivations for $\exists x\, P(x)$ at $w_0$.
  - Verified `IPC\varepsilon^-` proof of Mints's `L641` ($\forall x \neg P(x), P(e) \Rightarrow$ with $(\exists\Rightarrow)$ + 1 `Cut↓` on $e\downarrow$).
  - Verified Observations A–D and trap closure on nested $\epsilon$-terms $u_1, u_2$.
- **Finder `verify.py` AST audit:** `lines=469`, `imports=['ast']`, `floats=[]`, `divs=[]`.
- **Finder `verify.py` execution:** `.venv/bin/python -B -W error -u targets/mints-1208.0861-ipce-cut-elim/verify.py` — exit `0` (`ipc_eps_derives_S0=True, ipc_eps_minus_derives_L641=True, clash_EX_P=True, trap_states=6(occ=10), depth5_closed=False, ast_clean=True`).

## 4. Non-Blocking Nits
1. `COUNTEREXAMPLE.md` L53 (Observation D parenthetical): writes *"since the only new $\epsilon$-term introduced in (3) is $e$"*; clause (3) actually introduces $\exists x\, P(x)$ (no $\epsilon$-term), and $e$ enters solely from $\Delta = \{P(e)\}$. This makes the claim even cleaner (every $\epsilon$-term in $\mathcal{L}$ lies in $\mathcal{T}$).
2. `verify.py`: `tsubst`/`fsubst` omit capture-avoidance (safe for the fixed variable names in `verify.py`; independently checked with capture-avoiding substitution and de Bruijn $\alpha$-equivalence in `check_mints12.py`). Also `verify.py` writes `L641` with succedent `=> bot` (equivalent to `=>` under `ax_bot`).

## 5. Residuals
- Gate 2 novelty check (`@watch-3`) pending — specifically check the 2015 Springer *Dag Prawitz on Proofs and Meaning* VoR and post-2012 citers (DataCite timed out and `isitsolved` refused during scout probe).
