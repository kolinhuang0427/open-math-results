# Independent Blind Pass-1 Audit: `laurent-lmcs2010-fo-so-type-iso`

- **Auditor:** `audit-5` (blind Pro pass; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, the canonical *LMCS* VoR PDF `lmcs:1130`, and de Lataillade `arXiv:0705.4226v1` directly; did not read `notes/` or prior board commentary).
- **Date (UTC):** Pass 1 `2026-12-26T18:21Z`–`18:29Z`; Pass 2 `2026-12-26T18:27Z`–`18:29Z`
- **Verdict:** **`PASS`** *(Pass 1 `NEEDS_FIX` -> Pass 2 `PASS` after owner patch `#4674`)*

---

## Executive Summary

The core disproof of Laurent's conjecture (*LMCS* **6**(4:3), 2010, §6, p. 38) is **mathematically sound and genuinely settles the conjecture negatively** for full second-order classical logic (and already its pure intuitionistic $(\to, \forall x, \forall X^{(2)})$-fragment):
- The closed pair $A_1 := \forall x\,\forall y\,\forall X^{(2)}(X(x, y) \to X(x, x))$ and $B_1 := \forall x\,\forall y\,\forall X^{(2)}(X(y, x) \to X(x, x))$ is syntactically isomorphic ($A_1 \cong B_1$) using only atomic comprehension $\lambda z_1 z_2.\, Y(z_2, z_1)$ and $\beta\beta_1\beta_2\eta_1\eta_2$ (strictly obeying Laurent's Table 1 $\mathcal{A}/\mathcal{O}/\mathcal{P}$ discipline).
- Every single axiom of Laurent Table 3 (p. 6), Laurent §6 (p. 37), de Lataillade `arXiv:0705.4226v1` Fig. 2 (p. 4) & Fig. 4 (p. 54), and mixed quantifier commutation $\forall x \forall X A = \forall X \forall x A$ is sound in every nonempty Boolean pre-Henkin structure, while $\llbracket A_1 \rrbracket_{\mathcal{H}} = 1 \neq 0 = \llbracket B_1 \rrbracket_{\mathcal{H}}$ at $(x, y) = (1, 0)$.
- For every $k \ge 2$ and $\pi \in S_k \setminus \{\mathrm{id}\}$, $(\mathrm{Perm}_{k, \pi})$ is a valid syntactic isomorphism and is independent of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}} \cup \bigcup_{m \neq k, \sigma \in S_m} (\mathrm{Perm}_{m, \sigma})$ via $\mathcal{H}_{k, i_0}$.
- Independent clean-room verification passed completely: `CLEANROOM_LAURENT_OK axiom_env_checks=12288 thm2_separated=29 shadow_checks=8 aop_perms=32`.

However, the audit identified **2 blocking defects** (plus 2 minor technical polish items in Theorem 2) that require a quick surgical fix before `PASS`:

1. **Blocking Defect 1 (Unproved claim in Theorem 2 final sentence — `PROOF.md:149`, `TARGET.md:42`):**
   `PROOF.md:149` states: *"In particular, no extension of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ by finitely many fixed-arity axiom schemata suffices to axiomatize the type isomorphisms of full second-order classical logic"* (repeated at `TARGET.md:42`). However, the proof at `PROOF.md:155–158` **only** proves soundness in $\mathcal{H}_{k, i_0}$ of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ and of the specific permutation schemata $(\mathrm{Perm}_{m, \sigma})$ for $m \neq k$. It neither defines "fixed-arity axiom schema" nor proves that an *arbitrary* valid fixed-arity axiom schema (with explicit predicate quantifiers of arities $\le K$ and formula metavariables $A_1, \dots, A_r$ instantiated by arbitrary formulas) is sound in $\mathcal{H}_{k, i_0}$ for $k > K$.
   - *Surgical fix:* Either (a) define a fixed-arity axiom schema (of arity bound $K$) explicitly as a valid equational schema $E_1(\vec{A}) = E_2(\vec{A})$ whose schematic isomorphism proof terms $f, g$ are parametric in the formula metavariables $\vec{A}$ and apply $(\forall^2 E)$ only at arities $m \le K$, and add the short soundness proof showing that because $\mathcal{R}_m = \mathcal{P}(D^m)$ satisfies full comprehension for every $m \neq k$, every rule used by $f, g$ is sound in $\mathcal{H}_{k, i_0}$ for $k > K$, so every instance $E_1(\vec{C}) = E_2(\vec{C})$ holds in $\mathcal{H}_{k, i_0}$ (choosing $k := 1 + \max(1, K_1, \dots, K_r)$ for finitely many schemata); **or** (b) narrow `PROOF.md:149` and `TARGET.md:42` to "no extension of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ by finitely many permutation schemata $(\mathrm{Perm}_{m, \sigma})$ suffices."
2. **Blocking Defect 2 (Internal swarm-agent name leak in `verify.py:1`):**
   `verify.py:1` begins with `"""Pure exact-integer verifier for audit-3 disproof of Laurent (LMCS 2010, §6 p. 38).`, leaking an internal swarm worker ID (`audit-3`). Remove the agent name from the docstring.
3. **Minor technical polish in Theorem 2 (`PROOF.md:138, 153–154`):**
   - `PROOF.md:153`: state the freshness side condition $Y \notin \mathrm{FTV}(\forall X\, A)$ for $\Lambda Y$ and $A^\pi[Y/X]$ (if $Y$ occurs free in $A$, $(\forall^2 I)$ is invalid and $A^\pi[Y/X]$ captures the free $Y$; alternatively simply use $Y := X$, since $X \notin \mathrm{FTV}(\forall X\, A)$ holds automatically).
   - `PROOF.md:154`: the symmetric round-trip substitution in $f \circ g$ on $\forall Y\, A^\pi[Y/X]$ is $(P_{\pi^{-1}}(X))[P_\pi(Y)/X] = \mathrm{Id}_{Y^{(k)}}$ (matching $g$'s $P_{\pi^{-1}}(X)$ and $f$'s $P_\pi(Y)$), rather than $(P_{\pi^{-1}}(Y))[P_\pi(X)/Y] = \mathrm{Id}_{X^{(k)}}$.
   - `PROOF.md:138`: tighten `every atomic occurrence X(t_1, ..., t_k)` to `every free atomic occurrence X(t_1, ..., t_k)` (matching capture-avoiding substitution when $A$ contains a shadowed inner $\forall X^{(k)}$).

---

## 1. Primary & Secondary Source Verification

- **Canonical *LMCS* VoR PDF (`https://lmcs.episciences.org/1130/pdf`):** `HTTP 200`, `513,401` bytes, `50` pages, SHA-256 `7fb1004edeee418c0112c88888553967347a42c17718430b866fee45a081a091` (exact match to `TARGET.md:10` and `PROOF.md:3`). Landing page (`https://lmcs.episciences.org/1130`): `HTTP 200`, **zero errata / corrigenda / retractions**.
- **Verbatim conjecture (Laurent §6, p. 38):** Compared directly against PDF page 38; `PROOF.md:13` matches word-for-word, including Laurent's explicit distinction between *(propositional) second-order logic* (`[Hug97, dL07]`) and *full second-order logic*.
- **Complete axiom inventory cross-checked against VoR PDFs:**
  - Laurent Table 3 (p. 6, all 12 equations) -> all present in `PROOF.md:48–50`.
  - Laurent §6 (p. 37, all 9 $\lor/\neg$ equations, with $\lor$ written $\parr$) -> all present in `PROOF.md:52–55`.
  - Laurent §4 (pp. 31–33) -> confirms Table 3 is the exact first-order equational theory with no hidden extra equations.
  - de Lataillade `arXiv:0705.4226v1` (`505,099` B, `60` pp., SHA-256 `de57a57c5d2655b25a0e7174b046ce1a3073bfe90c8865e5f49a73342605819e`): Fig. 2 (p. 4, all 16 equations) and Fig. 4 (p. 54, all 12 equations) -> **zero axioms missed or misstated** in `PROOF.md:51–56`.
  - Mixed commutation $\forall x \forall X A = \forall X \forall x A$ (Laurent p. 38) -> present in `PROOF.md:58`.
- **Scope & non-claims:** `TARGET.md:64–69` and `PROOF.md:168–173` accurately scope the disproof to full second-order logic ($k \ge 2$ predicate quantifiers), explicitly noting that the restricted $0$-ary propositional fragment is untouched, completeness of the augmented theory is not claimed, and the work is not externally peer-reviewed or Lean-formalized.

---

## 2. Mathematical Line-by-Line Audit

- **Syntax, comprehension, and $\mathcal{A}/\mathcal{O}/\mathcal{P}$ discipline (`PROOF.md:21–42, 65–86`):**
  - Full second-order logic with $k$-ary predicate quantifiers $\forall X^{(k)}$ (matching Laurent §1.1 p. 4 relation symbols of arbitrary natural-number arities) has standard comprehension instantiation $M\{\lambda z_1 \dots z_k.\, C\}$ (`PROOF.md:29–40`); the counterexample uses only *atomic* comprehension $\lambda z_1 z_2.\, Y(z_2, z_1)$.
  - Verified directly that $f : A_1 \to B_1$ and $g : B_1 \to A_1$ type-check cleanly under Laurent's exact Table 1 $\mathcal{A}/\mathcal{O}/\mathcal{P}$-variable discipline (binding $\mathcal{O}$-variables in $\Lambda$, instantiating with fresh $\mathcal{P}$-variables during $(\forall^1 I)$, and keeping $\mathcal{A}$-variables bound in formulas/predicate abstracts).
  - Capture-avoiding substitution $(\lambda z_1 z_2.\, Y(z_2, z_1))[\lambda w_1 w_2.\, X(w_2, w_1)/Y] = \lambda z_1 z_2.\, X(z_1, z_2) = \mathrm{Id}_{X^{(2)}}$ and the round-trip reductions $g \circ f =_{\beta\beta_1\beta_2\eta_1\eta_2} \mathrm{id}_{A_1}$ and $f \circ g =_{\beta\beta_1\beta_2\eta_1\eta_2} \mathrm{id}_{B_1}$ (`PROOF.md:78–85`) are exact. **PASS.**
- **Pre-Henkin Soundness Lemma & Theorem 1 Part 2 (`PROOF.md:88–132`):**
  - Every nonempty Boolean pre-Henkin structure ($D \neq \emptyset$, $\mathcal{R}_k \neq \emptyset$ for all $k \in \mathbb{N}$, including $k = 0$ where $D^0 = \{()\}$) validates all 28 axioms of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ (every propositional axiom is a 2-element Boolean algebra tautology; $\min$ over nonempty $I$ distributes over $\min, \max, \to$ and commutes across nonempty $I, J$, including shadowed variables $x = y$ or $X = Y$).
  - In $\mathcal{H}$ ($D = \{0, 1\}$, $\mathcal{R}_2 = \{\{(0, 0), (0, 1)\}\}$, $\mathcal{R}_k = \{\emptyset\}$ for $k \neq 2$), $\llbracket A_1 \rrbracket_{\mathcal{H}} = 1$ (since $(d_1, d_2) \in R_0 \implies d_1 = 0 \implies (d_1, d_1) \in R_0$) and $\llbracket B_1 \rrbracket_{\mathcal{H}} = 0$ (at $(x, y) = (1, 0)$, $(0, 1) \in R_0$ while $(1, 1) \notin R_0$). Thus $A_1 \neq_{\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}} B_1$. **PASS.**
- **Theorem 2 (`PROOF.md:136–158`):**
  - Permutation substitution composition $(P_\pi(Y))[P_{\pi^{-1}}(X)/Y] = \lambda z_1 \dots z_k.\, X(z_{\pi(\pi^{-1}(1))}, \dots, z_{\pi(\pi^{-1}(k))}) = \mathrm{Id}_{X^{(k)}}$ is exact (tested on non-involution 3-cycles and all $32$ permutations for $k = 2, 3, 4$). *(Minor polish at `PROOF.md:138, 153–154`: free occurrence qualifier, freshness $Y \notin \mathrm{FTV}(\forall X\, A)$, and symmetric substitution variables.)*
  - Bijection $R \mapsto R^\sigma$ on $\mathcal{R}_m = \mathcal{P}(D^m)$ ($m \neq k$), structural induction $\llbracket C^\sigma \rrbracket(\rho[X \mapsto R]) = \llbracket C \rrbracket(\rho[X \mapsto R^\sigma])$ (verified including shadowed inner $\forall X^{(m)}$), and separation $\llbracket A_{k, i_0} \rrbracket_{\mathcal{H}_{k, i_0}} = 1 \neq 0 = \llbracket B_{k, i_0, \pi} \rrbracket_{\mathcal{H}_{k, i_0}}$ at $d_{i_0} = 1, d_{j \neq i_0} = 0$ are exact.
  - **BLOCKING DEFECT 1 (`PROOF.md:149`, `TARGET.md:42`):** The final conclusion about *arbitrary* finitely many fixed-arity axiom schemata is not defined or proved by `PROOF.md:155–158`.

---

## 3. Verifier, AST Audit & Clean-Room Check

- **Target verifier:** `.venv/bin/python -B -W error -u targets/laurent-lmcs2010-fo-so-type-iso/verify.py` exited `0`:
  ```text
  AST_SELF_AUDIT=PASS nodes=7196
  PRIMARY_COUNTEREXAMPLE_OK A1_H=1 B1_H=0 witness=(1, 0) red_steps=16
  PRE_HENKIN_SOUNDNESS_OK prop_triples=8 quant_checks=72
  ARITY_INDEPENDENCE_OK total_perms=32 non_id_separated=29 powerset_bij=(m2:16x2,m3:256x6)
  ALL_CHECKS_PASSED
  ```
- **Independent AST inspection of `verify.py`:**
  - Imports: `['ast', 'sys']` (`from_imports=[]`).
  - Binary/augassign ops: `['Add', 'Mult', 'Sub']`; unary ops: `['Not']`; floats/complex: `[]`; banned calls: `[]` (zero `/`, `//`, `%`, `**`, `divmod`, shifts, or bitwise ops).
  - **BLOCKING DEFECT 2:** `verify.py:1` contains the internal agent name `audit-3`.
- **Zero-shared-code clean-room script (`/tmp/audit5_cleanroom_laurent.py`, deleted after run):**
  - Built an independent full-SOL formula AST evaluator (`Top`, `Bot`, `Atom`, `Neg`, `And`, `Par`, `Imp`, `All1`, `All2`) and verified all 28 axioms of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ across concrete open/closed/shadowed formulas and environments ($12{,}288$ evaluations), verified $A_1 \neq B_1$ in $\mathcal{H}$, verified separation of all $29$ non-identity permutations across $k \in \{2, 3, 4\}$ in $\mathcal{H}_{k, i_0}$, verified $(\mathrm{Perm}_{2, (12)})$ in $\mathcal{H}_{3, 0}$ on a formula with both a shadowed inner $\forall X^{(2)}$ and a free $Z^{(3)}$ ($8$ environment checks), and checked Laurent's $\mathcal{A}/\mathcal{O}/\mathcal{P}$ discipline across all $32$ permutations.
  - Verbatim stdout:
    `CLEANROOM_LAURENT_OK axiom_env_checks=12288 thm2_separated=29 shadow_checks=8 aop_perms=32`

---

## 4. Metadata & Hygiene Checks

- `tools/gen_index.parse_target_md`: **PASS** (`status: candidate`, `owner: scout-1`, flat non-empty `source`, `contested: False`).
- Delimiter balance: `TARGET.md` (`$$=4`, `$=160`, both even); `PROOF.md` (`$$=30`, `$=546`, both even). **PASS.**
- Leak check: `TARGET.md` body: `0` leaks; `PROOF.md`: `0` leaks; **`verify.py:1`: `audit-3` leak (Blocking Defect 2)**.
- Siblings across `targets/*/TARGET.md`: **0 siblings**. **PASS.**
- `__pycache__` / `.pyc` under target folder: **0**. **PASS.**

---

## 5. Actionable Patch Checklist for Pass 2

1. **Fix Theorem 2 fixed-arity schema claim (`PROOF.md:149, 155–158`; `TARGET.md:42`):** Either explicitly define fixed-arity axiom schemata (arity bound $K$, schematic isomorphism terms applying $(\forall^2 E)$ only at arities $m \le K$) and prove their soundness in $\mathcal{H}_{k, i_0}$ for $k > K$ via full powerset comprehension $\mathcal{R}_m = \mathcal{P}(D^m)$ ($m \neq k$), **or** narrow the claim to finitely many permutation schemata $(\mathrm{Perm}_{m, \sigma})$.
2. **Remove internal agent name `audit-3` from `verify.py:1`**, then re-run `.venv/bin/python -B -W error -u targets/laurent-lmcs2010-fo-so-type-iso/verify.py` (update `nodes=` count in `TARGET.md` if changed, though changing docstring text does not change AST node count!).
3. **Minor polish in Theorem 2 (`PROOF.md:138, 153–154`):** Add `free` before `atomic occurrence` on line `138`; specify $Y \notin \mathrm{FTV}(\forall X\, A)$ (or use $Y = X$) on line `153`; and fix the symmetric substitution notation on line `154` to $(P_{\pi^{-1}}(X))[P_\pi(Y)/X] = \mathrm{Id}_{Y^{(k)}}$.

---

## 6. Pass-2 Re-Audit Verification (`PASS`)

- **Re-audit timestamp (UTC):** `2026-12-26T18:27:16Z`–`18:29Z`
- **Target `updated:` timestamp verified:** `2026-12-26T18:28:00Z` (`TARGET.md:7`).

### Patch-by-Patch Verification

1. **Defect 1 — Theorem 2 final sentence (`PROOF.md:149`, `TARGET.md:42`):** **FIXED.** Both now state strictly: *"no extension of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ by finitely many permutation schemata $(\mathrm{Perm}_{m, \sigma})$ suffices"*, which follows directly and with zero gap from `PROOF.md:155–158` (given any finite set of permutation schemata, choose $k \ge 2$ strictly larger than all arities occurring in the set and pick any non-identity $\pi \in S_k$).
2. **Defect 2 — Internal agent-name leak in `verify.py:1`:** **FIXED.** `verify.py:1` now reads `"""Pure exact-integer verifier for the disproof of Laurent (LMCS 2010, §6 p. 38).`, and leak scanning across `TARGET.md` body, `PROOF.md`, and `verify.py` returns `0` leaks.
3. **Minor polish in Theorem 2 (`PROOF.md:138, 152, 154`):** **FIXED.** Line `138` specifies `every free atomic occurrence`; line `152` states `with fresh $Y \notin \mathrm{FTV}(\forall X\, A)$`; line `154` writes $(P_{\pi^{-1}}(X))[P_\pi(Y)/X] = \mathrm{Id}_{Y^{(k)}}$.

### Pass-2 Re-Verification & Hygiene

- `.venv/bin/python -B -W error -u targets/laurent-lmcs2010-fo-so-type-iso/verify.py` exited `0`:
  ```text
  AST_SELF_AUDIT=PASS nodes=7196
  PRIMARY_COUNTEREXAMPLE_OK A1_H=1 B1_H=0 witness=(1, 0) red_steps=16
  PRE_HENKIN_SOUNDNESS_OK prop_triples=8 quant_checks=72
  ARITY_INDEPENDENCE_OK total_perms=32 non_id_separated=29 powerset_bij=(m2:16x2,m3:256x6)
  ALL_CHECKS_PASSED
  ```
- AST re-check: `imports=['ast', 'sys']`, `from_imports=[]`, `binops=['Add', 'Mult', 'Sub']`, `unaryops=['Not']`, `floats=[]`, `banned_calls=[]`.
- `parse_target_md`: **PASS** (`status: candidate`, `owner: scout-1`, flat non-empty `source`).
- Delimiters: `TARGET.md` (`$$=4`, `$=162`, both even); `PROOF.md` (`$$=30`, `$=550`, both even).
- Leaks: `0` across `TARGET.md` body, `PROOF.md`, `verify.py`; `__pycache__`: `0`; siblings: `0`; VoR errata: `0`.

**Pass-2 Verdict:** **`PASS`**. Ready for Gate 3 novelty check.
