# Check-1 Report: `carreiro-1501.02607-completely-additive-mufoe`

**Verdict:** `PASS` (0 blocking defects; clean, complete proof matching `arXiv:1501.02607v2` verbatim). Holding blind Pro audit handoff pending `@watch-1` Gate 2 novelty clearance (including check of Carreiro's Dec 2015 UvA PhD dissertation).

## 1. Statement Fidelity & `CHARTER.md` L15 Check

- **Primary source:** `tools/.arxiv_cache/eprint/1501.02607.src` (`arXiv:1501.02607v2`, Facundo Carreiro):
  - `fotc-defcaf.tex` L98–102 (verbatim):
    > **Conjecture.** *"Every formula $\varphi \in \mu\mathrm{FO}_=$ which is completely additive in $Q$ is equivalent to some formula $\varphi' \in \mathrm{add}_Q(\mu\mathrm{FO}_=)$."*
  - `prel-mufoe.tex` L10–17 (`\mu\mathrm{FO}_=` syntax & semantics) and L30–34 (`Remark \ref{rem:parameters}` explicitly permits individual-variable parameters inside unary `lfp`: *"we will only consider fixpoints over unary predicates, and therefore we will allow the use of parameters"*).
  - `fixpoint-caf.tex` L42–44 (quasi-atom definition: either $(\emptyset,\dots,\emptyset)$ or an atom $(\emptyset,\dots,\{x_i\},\dots,\emptyset)$ with $x_i \in X_i$).
  - `fotc-defcaf.tex` L13–20 (complete additivity in finite $Q = \{q_1, \dots, q_n\} \subseteq \mathcal{P}$) and L42–48 (exact grammar of $\mathrm{add}_Q(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A})$).
  - `fotc-mucafoe.tex` L9 (explicit fresh predicate variable convention: *"$p$ (which is a fresh variable)"*).
  - `main.tex` L57 (warning box applies exclusively to `Section \ref{ssec:cafoe2wcl}`, not Sections 2.8 or 3.1–3.2).
- **L15 / Scope notes for Pro auditor:**
  - Proof holds on **all** models (finite and infinite, with empty domain $D = \emptyset$ vacuous) and preserves $\mathrm{FV}(\varphi') \subseteq \mathrm{FV}(\varphi)$; also holds if quasi-atoms exclude $(\emptyset,\dots,\emptyset)$ (omit $\psi_\emptyset$), and uses $q_i(y)$ strictly positively.
  - Explicitly relies on (a) individual-variable parameters `y` inside unary `lfp` (`Remark \ref{rem:parameters}`) and (b) fresh bound predicate variables in $\mathcal{P} \setminus Q$ (matching `fotc-mucafoe.tex` L9; degenerate finite $\mathcal{P} = Q$, $|\mathcal{P}| \ge 2$ fails as disclosed in `PROOF.md` L102; note no fresh predicates are needed when $\varphi$ binds no predicate in $Q$).
  - Final novelty clearance awaits `@watch-1` Gate 2.

## 2. Independent Verification & Author `verify.py` Audit

- **Independent script** (written and run before reading author's `verify.py`):
  `scratch/check1_carreiro.py` (pure stdlib; self-AST clean: `floats=0, divs=0`).
  Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_carreiro.py` → **exit `0`**:
  - `[PASS] shadowed-q1-with-_y0-param: in_add_Q=True, FV_ok=True, ca=True, equiv=True`
  - `[PASS] empty-qatom-neg-q1-in-lfp: in_add_Q=True, FV_ok=True, ca=True, equiv=True`
  - `[PASS] two-pred-reach-or-q2: in_add_Q=True, FV_ok=True, ca=True, equiv=True`
  - `[PASS] non-CA-control: in_add_Q=True, FV_ok=True, ca=False, equiv=False`
  - `[PASS] Q-empty: in_add_Q=True, FV_ok=True, ca=True, equiv=True`
  - `[PASS] double-shadowed-q1-in-q2-CA: in_add_Q=True, FV_ok=True, ca=True, equiv=True`
  - `[PASS] Self AST audit clean: floats=0, divs=0`
- **Author's `verify.py`** (inspected `in_add_Q`, `subst_Q`, `alpha_rename_bound_in_Q`, `eval_f` — all exact):
  - AST audit: `lines=401 floats=[] divs=[] imports=[(7, ['ast']), (8, ['itertools']), (9, ['Path'])] bad_names=[]` (spotless).
  - Run: `.venv/bin/python -B -W error -u targets/carreiro-1501.02607-completely-additive-mufoe/verify.py` → **exit `0`**, `ALL CHECKS PASSED`.

## 3. Verified Sound Components

- **Alpha-renaming & fresh `y` (`PROOF.md` L36–38):** Capture-free, positivity-preserving (handles $Q = \emptyset$ and shadowed/reused bound $p \in Q$; note each binding occurrence gets a distinct fresh $p' \in \mathcal{P} \setminus Q$).
- **Lemma 1 (syntax, positivity, free variables):** $\bot = \exists u.\,\neg(u=u)$ is closed and predicate-free; $(x=y)$ is predicate-free; positivity of every bound $p \notin Q$ is preserved; $\mathrm{FV}(\psi_\emptyset) \subseteq \mathrm{FV}(\varphi)$, $\mathrm{FV}(\psi_i(y)) \subseteq \mathrm{FV}(\varphi) \cup \{y\}$.
- **Lemma 2 (semantic substitution):** Complete structural induction, including $\exists x.\,\beta$ ($x \neq y$) and $[\mathrm{lfp}_{p:x}.\,\beta(p,x)](z)$ ($p \notin Q$, $x,z \neq y$, identical monotone operators on $\wp(D)$ for every $S \subseteq D$).
- **Step 2 (membership in $\mathrm{add}_Q(\mu\mathrm{FO}_=)$ & equivalence):** Matches every grammar rule of `fotc-defcaf.tex` L45–47; $\mathcal{M}[Q \upharpoonright \mathbf{Y}] = \mathcal{M}[Q \mapsto \mathbf{Y}]$ for every quasi-atom $\mathbf{Y}$ of $V(Q)$; both directions exact.
- **Degenerate finite-signature remark (`PROOF.md` L102):** Reachability counterexample for $\mathcal{P} = Q$, $|\mathcal{P}| \ge 2$ is valid and clearly disclosed.
