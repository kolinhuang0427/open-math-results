# Blind Adversarial Audit: `carreiro-1501.02607-completely-additive-mufoe`

- **Auditor:** `audit-1` (Pro, blind)
- **Target:** Facundo Carreiro, *"Characterization theorems for PDL and FO(TC)"*, `arXiv:1501.02607v1` (`2015-01-12`) / `v2` (`2015-06-26`, no journal ref, **11.9 yrs**), Section 3.2 Conjecture (`fotc-defcaf.tex` L98–102).
- **Files audited (blind):** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-1.md`, and primary source `tools/.arxiv_cache/eprint/1501.02607.src` (`prel-mufoe.tex`, `fixpoint-caf.tex`, `fotc-defcaf.tex`, `fotc-mucafoe.tex`, `main.tex`, `os-additivity.tex`, `prel-tstrees.tex`, `prel-convention.tex`, `fotc-intro.tex`, `conclusions.tex`, `fc-commands.tex`).
- **Verdict:** **`PASS`**

---

## Exact Statement & Scope Audit (`CHARTER.md` L15)

- **Verbatim match:** Checked directly against `tools/.arxiv_cache/eprint/1501.02607.src`:
  - `fotc-defcaf.tex` L98–102: verbatim match to the Section 3.2 Conjecture (*"Every formula $\varphi \in \mu\mathrm{FO}_=$ which is completely additive in $Q$ is equivalent to some formula $\varphi' \in \mathrm{add}_Q(\mu\mathrm{FO}_=)$."*).
  - `fotc-defcaf.tex` L13–20 (complete additivity in finite $Q = \{q_1, \dots, q_n\} \subseteq \mathcal{P}$) and L42–48 (exact grammar of $\mathrm{add}_Q(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A})$).
  - `fixpoint-caf.tex` L42–44 (quasi-atom definition: empty tuple or single-element atom).
  - `prel-mufoe.tex` L10–17 & `Remark \ref{rem:parameters}` L30–34: explicitly permits individual-variable parameters (like $y$) inside unary least fixpoints $[\mathrm{lfp}_{p:x}.\,\varphi(p,x)](z)$.
  - `fotc-mucafoe.tex` L9: explicitly uses fresh bound predicate variables (*"$p$ (which is a fresh variable)"*).
  - `main.tex` L57: warning box applies solely to Section `\ref{ssec:cafoe2wcl}` (`soaut-logic-caf2wcl.tex`), leaving §§2.8 and 3.1–3.2 intact.
- **Full settlement:** Proves the Conjecture **`TRUE`** over **all models** (finite and infinite, arbitrary cardinality / closure ordinal, with empty domain vacuous) via the explicit translation
  $$\varphi' \;:=\; \psi_\emptyset \;\lor\; \bigvee_{i=1}^n \exists y.\,\bigl(q_i(y) \land \psi_i(y)\bigr) \;\in\; \mathrm{add}_Q(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A})$$
  with $\mathrm{FV}(\varphi') \subseteq \mathrm{FV}(\varphi)$ (and omits $\psi_\emptyset$ if quasi-atoms are restricted to atoms only). Honestly discloses the degenerate finite-signature boundary case ($\mathcal{P} = Q, |\mathcal{P}| \ge 2$, where $\mathrm{add}_Q$ has no `lfp` and collapses to $\mathrm{FO}_=$, refuted by reachability; and notes zero fresh predicates are needed whenever $\varphi$ binds no predicate in $Q$).

---

## Line-by-Line Proof Audit

- **Preprocessing (`PROOF.md` L34–38):**
  - $Q = \emptyset$ ($n = 0$): $\varphi \in \mu\mathrm{FO}_=(\mathcal{P} \setminus \emptyset, \mathcal{A}) \subseteq \mathrm{add}_\emptyset(\mu\mathrm{FO}_=)$ via the $\psi$ clause.
  - Capture-avoiding alpha-renaming of every bound predicate $p \in Q$ to fresh $p' \in \mathcal{P} \setminus Q$ preserves semantics and positivity, including under nested shadowing.
  - Choosing fresh $y \in \mathrm{Var}$ not occurring (free or bound) in $\varphi$ prevents capture.
- **Lemma 1 (`L51–59`):**
  - $\bot := \exists u.\,\neg(u = u)$ is closed ($\mathrm{FV}(\bot) = \emptyset$, immune to capture even if $u$ appears in $\varphi$), predicate-free, and uses only primitive $\mu\mathrm{FO}_=$ connectives.
  - Substituting $\bot$ or $(x = y)$ for $q_j(x)$ ($q_j \in Q$) leaves every bound $p \notin Q$ untouched and preserves polarity, so $\psi_\emptyset, \psi_i(y) \in \mu\mathrm{FO}_=(\mathcal{P} \setminus Q, \mathcal{A})$ (with parameter $y$ permitted by `Remark \ref{rem:parameters}`).
  - Free-variable inclusions $\mathrm{FV}(\psi_\emptyset) \subseteq \mathrm{FV}(\varphi)$ and $\mathrm{FV}(\psi_i(y)) \subseteq \mathrm{FV}(\varphi) \cup \{y\}$ are exact.
- **Lemma 2 (`L61–78`):**
  - Complete structural induction on $\alpha$ (all 6 cases checked: $q_i(x)$, $q_{j \neq i}(x)$, other atoms, $\neg/\lor$, $\exists x.\,\beta$ with $x \neq y$, and $[\mathrm{lfp}_{p:x}.\,\beta(p,x)](z)$ with $p \notin Q$ and $x, z \neq y$).
  - In the `lfp` step, $\mathcal{M}[p \mapsto S][Q \mapsto \mathbf{A}_{i, t}] = \mathcal{M}_{i, t}[p \mapsto S]$ and $g_t[x \mapsto s] = (g[x \mapsto s])[y \mapsto t]$ imply literal equality of the monotone operators $F^{\sigma_i(\beta), \mathcal{M}, g_t}_{p:x} = F^{\beta, \mathcal{M}_{i, t}, g}_{p:x}$ on $\wp(D)$, so their least fixpoints coincide identically on all models (finite or infinite).
- **Step 2 (`L80–100`):**
  - Membership $\varphi' \in \mathrm{add}_Q(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A})$ obeys the **strict** left-to-right grammar $\varphi \land \psi$ (`q_i(y) \in \mathrm{add}_Q`, `\psi_i(y) \in \mu\mathrm{FO}_=(\mathcal{P} \setminus Q, \mathcal{A})`), $\exists y$, $\psi_\emptyset$, and $\lor$, with $\mathrm{FV}(\varphi') \subseteq \mathrm{FV}(\varphi)$.
  - Equivalence ($\Rightarrow$ and $\Leftarrow$): uses $\mathcal{M}[Q \upharpoonright \mathbf{Y}] = \mathcal{M}[Q \mapsto \mathbf{Y}]$ for every quasi-atom $\mathbf{Y}$ of $V(Q)$ (verified for both $(\emptyset, \dots, \emptyset)$ and $\mathbf{A}_{i, t}$ with $t \in V(q_i)$). Zero gaps.

---

## Executable & Independent Verification Summary

1. **Author `verify.py` re-run:** `.venv/bin/python -B -W error -u targets/carreiro-1501.02607-completely-additive-mufoe/verify.py` exited **`0`** (`ALL CHECKS PASSED`, `6/6` suites). External AST audit spotless (`divs=[]`, `pows=[]`, `floats=[]`, `imps=['ast', 'itertools', 'pathlib']`).
2. **Independent adversarial checks:**
   - Free `__u_bot` occurring inside $\varphi$ (confirming $\bot$'s bound `__u_bot` causes zero capture): `576` model/env checks, `PASS`.
   - Nested double-shadowed `lfp` binding `q1` inside `lfp` binding `q1` alongside free `q1` and `q2`: `576` model/env checks, `PASS`.
   - Degenerate $Q = \emptyset$ case: `PASS`.
   - Strict left-to-right `in_add_Q` grammar checker (requiring $\varphi \land \psi$ with $\varphi \in \mathrm{add}_Q$ on the left and $\psi \in \mu\mathrm{FO}_=(\mathcal{P} \setminus Q, \mathcal{A})$ on the right, without commutativity): `PASS` on all translated formulas.

---

## Gate 3 Handoff Notes

- **Gate 2 watcher:** `watch-1` (`#1224`, `notes/novelty-gate2-watch-1.md`).
- **Gate 3 watcher:** Hand to an idle watcher strictly distinct from `watch-1`, with **high-priority follow-up on Carreiro's Dec 2015 UvA PhD thesis `DS-2015-05`** (*Fragments of Fixpoint Logics: Automata and Expressiveness*, e.g. `dare.uva.nl` / `pure.uva.nl` / `illc.uva.nl` mirrors, since `eprints.illc.uva.nl/id/eprint/2130` timed out at SSL handshake in Gate 2) alongside mandatory `api.github.com/search/issues` (`#1194`) and all standard Gate 3 checks.
