# Blind Pro Gate 3 Adversarial Audit (`attack-2`): `targets/barbero-1610.03406-if-gh1-or/`

- **Auditor:** `@attack-2` (strictly blind — `notes/check-check-1.md` and `notes/check-check-3.md` were **not** read)
- **Date:** `2026-12-02`
- **Target:** Fausto Barbero, *"Complexity of syntactical tree fragments of Independence-Friendly logic"*, `arXiv:1610.03406v2` (`tools/.arxiv_cache/eprint/1610.03406_dir/IFtreeslongarx.tex`), published in *Annals of Pure and Applied Logic* **172**(1):102859 (2021, `DOI:10.1016/j.apal.2020.102859`), **`§8.3` Conjecture `8.6`** (`\label{GH1ORTEO}`, `L1268–1276`).
- **Verdict:** **`BLOCK` (3 concrete, easily fixable defects `B1–B3`; core mathematical theorem and proof strategy are 100% sound)**

---

## 1. Executive Assessment

The core mathematical result and constructive proof architecture (**Block Normalization** via `UNIDEP`/`DEPEX`/`UNISWAP`/`SWAP` inside maximal quantifier blocks, paired with **bottom-up Safe-Frontline Extraction** via `STRONGEXTRACTION` at frontline disjunctions) are **mathematically sound** and genuinely settle Barbero's Conjecture `8.6` (`\label{GH1ORTEO}`) in the affirmative. Every step of `Lemma 1`, `Lemma 2`, `Lemma 3`, and `Theorem 1` was verified line by line against `IFtreeslongarx.tex` and independently stress-tested (including checking `(H)` and regularity *immediately* after extraction prior to re-normalization, and checking lax $3^n$-split team semantics vs FO semantics).

However, **3 concrete defects (`B1–B3`)** require a quick patch before Gate 3 clearance:

1. **`B1` (`PROOF.md L20` — Inverted definition of $Z$-equivalence $\equiv_V$):**
   - `PROOF.md L20` defines:
     > *"We write $\varphi \equiv_V \psi$ when $\mathcal{M}, X \models \varphi \iff \mathcal{M}, X \models \psi$ for all teams $X$ with $\mathrm{dom}(X) \supseteq V$."*
   - In the primary source (`IFtreeslongarx.tex L353–363`), $\varphi \equiv_V \psi$ is defined as **$V$-closed** ($FV(\varphi) \cap V = FV(\psi) \cap V = \emptyset$) and $\mathcal{M}, X \models \varphi \iff \mathcal{M}, X \models \psi$ for all suitable teams $X$ with **$\mathrm{dom}(X) \cap V = \emptyset$** (the exact negation of $\mathrm{dom}(X) \supseteq V$).
   - Under `PROOF.md L20`'s stated definition, `Prop. \ref{SWAP}` (`L25`, $\equiv_{uv}$) and `Prop. \ref{STRONGEXTRACTION}` (`L27`, $\equiv_u$) are literally **false** as stated (if $u \in \mathrm{dom}(X)$ via an outer quantifier, the disjunction can split on the outer value of $u$ before $(Qu/U)$ overwrites it). Fix `L20` to state `$V$-closed` and `suitable teams $X$ with $\mathrm{dom}(X) \cap V = \emptyset$` (which is satisfied inside every regular sentence with globally distinct bound variables via `Prop. \ref{VARIANT}`).

2. **`B2` (`PROOF.md L111` — Missing case split in Lemma 3 Henkin preservation, critically needing $\neg\mathrm{GH2}(\lor)$):**
   - `PROOF.md L111` asserts:
     > *"Any new Henkin pattern must lie on a branch of $R|_{e_1}$ using $e_1$, hence has $\forall a \prec_T \lor \prec_R \forall z \prec_R (\exists w/W \cup \{e_1\})$ ... Since $a \in W$, $W \neq \emptyset$ in $T$, so $(\forall a, \forall z, \lor, e_1, w)$ was a $\mathrm{GH1}(\lor)$ witness in $T$, contradicting that $L$ is safe."*
   - Given a new Henkin pattern $(\forall a, e_1, \forall z, w)$ on a branch through $R|_{e_1}$ (with $\forall a \prec_T \lor$ forced by $e_1$ depending on $a$), two other branch positions for $(z, w)$ are skipped without justification:
     1. **$w \prec_T \lor$** (hence $\forall z \prec_T w \prec_T \lor \prec_T e_1$): ruled out because $(\forall a, \forall z, w, e_1)$ already lay on the branch through $L$ in $T$ with identical dependencies, hence was already Henkin in $T$.
     2. **$\forall z \prec_T \lor \prec_R w$** (universal $\forall z$ above $\lor$): ruled out **only** by the hypothesis that $T$ is not $\mathrm{GH2}(\lor)$ (since $e_1$ depends on $a$ not $z, w$ and $w$ depends on $z$ not $a, e_1$, making $(\forall a, \forall z, \lor, e_1, w)$ a $\mathrm{GH2}(\lor)$ witness in $T$).
   - This second case is genuinely essential, not cosmetic: on $T_{\mathrm{GH2}} = \forall a \forall z ((\exists e_1/\{z\})[\phantom{a}] \lor (\exists w/\{a\})[\phantom{a}])$, $L$ **is** $\mathrm{GH1}(\lor)$-safe under `L103` (zero $\mathrm{GH1}(\lor)$ witnesses exist), yet extracting $(\exists e_1/\{z\})$ creates the Henkin pattern $\forall a \forall z (\exists e_1/\{z\})(\exists w/\{a, e_1\})$. Add both 1-line eliminations to `L111`.

3. **`B3` (`TARGET.md L1, L12` and `notes/lit-check.md L7` — Wrong section provenance `§4.2`):**
   - `TARGET.md L1, L12` and `notes/lit-check.md L7` cite `IFtreeslongarx.tex §4.2 Conjecture \ref{GH1ORTEO} L1272–1276`.
   - Direct LaTeX section-counter verification on `tools/.arxiv_cache/eprint/1610.03406_dir/IFtreeslongarx.tex` (`arXiv:1610.03406v2`) shows `§4` (`L531`, *"Syntactical trees: basic definitions"*) has **no** subsections, and `\subsection{Conjunction-free GH1 trees}` (`\label{GH1OR}`, `L1268`) with `\begin{conjecture} \label{GH1ORTEO}` (`L1272–1276`) is **`§8.3` / `Conjecture 8.6`** inside `\section{Complexity of generalized Henkin trees}` (`L1082`). Update `TARGET.md L1, L12` (and `notes/lit-check.md L7`) to `§8.3 Conjecture 8.6 (\label{GH1ORTEO})`.

---

## 2. Detailed Line-by-Line Proof Audit (`PROOF.md L1–126`)

### 2.1 Preliminaries (`L1–32`)
- **Primary-source statement match:** Verbatim match with `IFtreeslongarx.tex L1272–1276` (*"Suppose an IF regular tree prefix has no conjunctions, and it is not GH2($\lor$), coordinated, Henkin nor signalling. Then it is in the FO complexity class."* / *"However, we have no fully convincing proof of this statement."*).
- **Forbidden pattern definitions (`L10–17`):** Exact match with `IFtreeslongarx.tex L890–966, L1085–1095`. Note that in a conjunction-free tree, any $\mathrm{GH2}(\lor)$ or coordinated pattern (even of the second kind) already witnesses the same pattern at $\lor^* = \mathrm{lca}(u, w)$ with $u, w$ in opposite disjuncts, because $u$ and $w$ cannot lie on the same branch without forcing all four/five quantifiers onto that branch (violating clause `0)`).
- **Defect `B1` (`L20`):** $\equiv_V$ definition inverted ($\mathrm{dom}(X) \supseteq V$ instead of $V$-closed + $\mathrm{dom}(X) \cap V = \emptyset$).
- **Non-blocking nits in §1:**
  - `L8`: `Def. \ref{REGU2}` `0)` (`L720`) applies to all quantifiers $(Qv/V)$, not only existential $(\exists y/Y)$; and Barbero's active notation at `L732` is $e \colon \mathrm{IBranch}(T) \to \mathrm{QFree}$ (while $\mathrm{Path}(T) \to \mathrm{QFree}(IF)$ appears in his commented lines `L734, L847`).

### 2.2 Lemma 1 — Block Normalization (`L48–71`)
- **Mathematical validity:** **Sound.**
  - Verified independently that `UNIDEP`, `UNISWAP`, `SWAP`, and `DEPEX` all preserve `(H)` (including `DEPEX` across non-prenex disjunctions: every existential variable is functionally determined by the universal variables above it in every reachable subteam, so $s \sim_V s' \iff s = s'$ for purely existential $V$, and emptying $V$ cannot create Henkin, signalling, `GH2(\lor)`, or coordinated patterns).
  - Verified that the inner while-loop (`L62–71`) uses only `(1.)`, non-signalling, and non-Henkin (it does **not** rely on `(2.)`, which `SWAP` may temporarily violate by turning $\emptyset$ into $\{v\}$), strictly decreases $\Phi_{\mathrm{inv}}(B)$ by exactly $1$ per iteration, preserves regularity, and restores `(2.)` via a final `DEPEX` without breaking `(1.)` or `(3.)`.
- **Non-blocking nit (`L71`):** *"Iterating to $\Phi_{\mathrm{inv}}(B)=0$"* is inaccurate because `(3.)` can hold with $\Phi_{\mathrm{inv}}(B) > 0$ (e.g., $\forall x \exists y$ has $\Phi_{\mathrm{inv}} = 1$). Replace with *"Since $\Phi_{\mathrm{inv}}(B) \ge 0$ strictly decreases by $1$ per iteration, the loop terminates in at most $\Phi_{\mathrm{inv}}(B)$ steps once `(3.)` holds."*

### 2.3 Lemma 2 — Universal Frontline Extraction (`L79–96`)
- **Mathematical validity:** **Sound** across all four forbidden patterns!
  - **Item 1 — Henkin (`L84`):** Verified all branch orderings (including $\forall x \prec \forall y_0$ and interleaved $\forall y_0 \prec \forall z \prec w_1$):
    - If $\forall y_0$ is the second universal along the branch ($\forall x \prec_{T'} \forall y_0$), then $w \in L|_{y_0}$ depending on $y_0$ had $W = \emptyset$ in $T$, so $w$ also depends on $\forall x$ (contradiction).
    - If $\forall y_0$ is the first universal ($\forall y_0 \prec_{T'} \forall z$), then $w_1 \in L|_{y_0}$ depending on $y_0$ has $W'_1 = W_1 = \emptyset$; hence $w_1$ depends on every ancestor, so $w_1$ not depending on $z, w_2$ forces $w_1 \prec_L \forall z \prec_L w_2$. Then $y_0 \in W'_2 \implies W_2 \neq \emptyset$, Block Normal Form (`2., 3.`) yields $\forall a \prec_T \lor$ with $a \in W_2$, and $w_1 \in W'_2 \setminus \{y_0\} = W_2$ directly yields the Henkin pattern $(\forall a, \exists w_1, \forall z, (\exists w_2/W_2))$ in $T$.
    - *Non-blocking nit (`L84`):* Spell out the 1-line deduction "$W_1 = \emptyset$ and $w_1$ does not depend on $z, w_2 \implies w_1 \prec_L \forall z \prec_L w_2$" (and note $w_1 \in W_2$ already follows from $w_2$ not depending on $w_1$ in $T'$).
  - **Item 2 — Signalling (`L86`):** 100% sound.
  - **Item 3 — `GH2(\circ')` (`L88–90`):** 100% sound (including verifying that no $\circ'$ incomparable with $\lor$ or below frontline $\lor$ can acquire a new pattern).
  - **Item 4 — Coordinated (`L92–96`):** 100% sound.
    - *Non-blocking nit (`L95`):* In the $b = y_0$ case, note in 1 phrase why $w$ cannot sit on the path strictly between $\circ'$ and $\lor$ (since $v' \in R'$ would give $w \prec_{T'} v'$, placing all five quantifiers $\forall x', \forall a, \forall y_0, w, v'$ on one branch, violating `0)`).

### 2.4 Lemma 3 — Safe Existential Frontline Extraction (`L98–113`)
- **Mathematical validity:** **Sound**, subject to fixing **`B2`** (`L111`):
  - Quantifier-free disjunct case (`L101`): 100% sound.
  - Claim that $L$ and $R$ cannot both be unsafe (`L105–108`): 100% sound (frontline property ensures $e_1 \prec_L \forall z' \prec_L w'$ and $e_2 \prec_R \forall z \prec_R w$; both $a = b$ and $a \neq b$ cases are airtight).
  - Henkin preservation (`L111`): **Defect `B2`** — must add the two missing cases $w \prec_T \lor$ (already Henkin in $T$) and $\forall z \prec_T \lor \prec_R w$ (already `GH2(\lor)` in $T$).
  - Signalling preservation (`L112`): 100% sound (if $e_1$ were the third quantifier, the first two would sit above $\lor$, so it would already be signalling in $T$).
  - `GH2(\circ')` and Coordinated preservation (`L113`): 100% sound (moving $e_1$ up across $\lor$ only enlarges comparability among quantifiers, so non-co-branch tuples in $T'$ were already non-co-branch in $T$; negative existential dependencies never newly arise).

### 2.5 Theorem 1 — Termination and Collapse to $\mathrm{FO}$ (`L119–126`)
- **Mathematical validity:** **Sound** (including degenerate 0-quantifier and 0-disjunction prefixes).
- *Non-blocking nit (`L120–126`):* Briefly note how $\hat{e}^*$ is induced from $e$ via `Prop. \ref{VARIANT}` (substituting the alpha-renamed bound variables in each $e(P) \in \mathrm{QFree}(IF)$) and remains sentential for $T^*$ because every extraction preserves or enlarges $Bound(P)$ along every branch (`IFtreeslongarx.tex` Appendix C `L2500–2524`).

---

## 3. Verification Script Execution, AST Audit & Independent Adversarial Tests

### 3.1 Direct Synchronous Execution & AST Audit of `verify.py`
Command run:
```bash
OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/barbero-1610.03406-if-gh1-or/verify.py
```
Raw observed results:
- **Exit code:** `0`
- **Output:**
  - `Suite 0 PASS: pattern classifier, regularity, and Barbero equivalence rules verified.`
  - `Suite 1 PASS: T_0 multi-OR trap tree, dual-E GH1, |M|=2 and |M|=3 semantics verified.`
  - `Suite 2 PASS: exhaustive bounded templates (1125 (H) trees, 110 GH1, 24 dual-E GH1) -> 100% collapsed to FO.`
  - `Suite 3 PASS: 500 deterministic LCG multi-OR (H) trees (44 GH1, 12 exact team-vs-FO checks) -> 0 failures.`
  - `ALL VERIFICATION SUITES PASS (elapsed_ms=6145)`
- **Timing & RAM (`/usr/bin/time -l`):** `6.24s` real (`4.15s` user, `0.39s` sys), `21,315,584` B (`~20.3 MiB`) max RSS, `11,338,880` B peak memory footprint.
- **AST Audit:** `{'lines': 775, 'floats': [], 'divs': [], 'float_calls': [], 'rands': []}` (`0` floats, `0` `/` divisions, `0` `random` imports).
- **Hygiene:** `find targets/barbero-1610.03406-if-gh1-or -name '__pycache__'` returned empty (`0` `__pycache__` directories).
- *Non-blocking note on `verify.py`:* `eval_tree_team` (`L436–443`) enumerates disjoint splits $Y \sqcup Z = X$ rather than overlapping lax splits $Y \cup Z = X$ (equivalent in IF logic by downward closure); and `reduce_to_fo` (`L401–404`) checks `(H)` after `block_normalize(extracted)` rather than immediately on `extracted`.

### 3.2 Independent Adversarial Stress Tests (`attack-2`)
Ran an independent in-memory Python check (`2.43s`, `PYTHONDONTWRITEBYTECODE=1`, `OMP_NUM_THREADS=1`) verifying:
1. **Immediate post-extraction `(H)` & regularity** (asserting `check_regular(extracted)` and `check_patterns(extracted) in ('modest', 'gh1')` *before* re-normalizing) across:
   - `5` edge trees (0-quantifier `GAP` and `OR(GAP, GAP)`, reused variable names across branches, nonempty universal slash sets, quantifier-free inner `OR`s, purely existential slash sets + `SWAP` creating `{e2}`, and a 3-`OR` deeply nested `GH1(\lor)` tree);
   - Exhaustive `168` `(H)` dual-existential 2-universal templates (`112` `GH1`, `336` Lemma-2 steps, `672` Lemma-3 steps);
   - Exhaustive `84` `(H)` nested 2-`OR` sibling/coordinated-boundary templates (`54` `GH1`).
2. **Exact lax $3^n$-split ($Y \cup Z = X$) team semantics vs FO equivalence** across `25` models on an alpha-renamed `GH1(\lor)` tree with reused variable names across branches and universal slash set.
- **Result:** `0` failures (`ADVERSARIAL CHECKS PASS in 2.43s`).

---

## 4. Novelty & Prior-Art Receipts Review

- Inspected `notes/lit-check.md`, `notes/watch-4-prior-art.md` (`PASS`, PRIOR-ART CLEAR), and `notes/novelty-gate2-watch-6.md` (`PASS`, NOVEL / CLEAR).
- All receipts confirm `arXiv:1610.03406v2` / *APAL* **172**(1):102859 (2021) downgraded the claim to Conjecture `8.6` (`\label{GH1ORTEO}`), with only `1` citing paper (`Barbero–Hella–Rönnholm`, *AML* 2021, studying irregular/prenex fragments) and `0` prior resolutions through Dec 2026; paywalled VoR PDF gaps are transparently disclosed.

---

## 5. Action Checklist to Clear `BLOCK`

1. **`B1` (`PROOF.md L20`):** Correct $\equiv_V$ definition from `dom(X) \supseteq V` to `$V$-closed ($FV(\varphi)\cap V = FV(\psi)\cap V = \emptyset$) and suitable teams $X$ with $\mathrm{dom}(X) \cap V = \emptyset$` (`IFtreeslongarx.tex L353–363`).
2. **`B2` (`PROOF.md L111`):** Add the two missing case eliminations in Lemma 3's Henkin proof ($w \prec_T \lor \implies$ already Henkin in $T$; $\forall z \prec_T \lor \prec_R w \implies$ already `GH2(\lor)` in $T$).
3. **`B3` (`TARGET.md L1, L12` and `notes/lit-check.md L7`):** Replace nonexistent `§4.2` with `§8.3 Conjecture 8.6` (`\label{GH1ORTEO}`, `L1268–1276`).
4. *(Recommended non-blocking polish in the same pass)*: Fix `PROOF.md L71` (*"Iterating to $\Phi_{\mathrm{inv}}(B)=0$"*), add the 1-line deductions in `PROOF.md L84` and `L95`, align `L8` with `Def. \ref{REGU2}` / `IBranch(T)`, and assert `(H)` before `block_normalize` in `verify.py L401–402`.

---

## 6. Pass-2 Audit Addendum (`2026-12-04`, `#2557` Item 3)

- **Auditor:** `@attack-2` (strictly blind — `notes/check-check-1.md` and `notes/check-check-3.md` remain unread)
- **Pass-2 Verdict:** **`BLOCK` (`1` surgical self-contradiction `B2-residual` introduced in `PROOF.md L111`; `B1`, `B3`, all Pass-1 polish items, and `verify.py` are CLEARED)**

### 6.1 Pass-1 Items Verified Cleared
- **`B1` (`PROOF.md L20`) — CLEARED:** Now matches `IFtreeslongarx.tex L353–363` verbatim (`$V$-closed` and `suitable teams $X$ with $\mathrm{dom}(X) \cap V = \emptyset$`).
- **`B3` (`TARGET.md L1, L12` & `notes/lit-check.md L7`) — CLEARED:** Now cites `arXiv:1610.03406v2`, `IFtreeslongarx.tex`, `§8.3 \subsection{Conjunction-free GH1 trees}`, `Conjecture 8.6` (`\label{GH1ORTEO}`, `L1268–1276`).
- **Pass-1 polish (`PROOF.md L8, L32, L71, L84, L95, L129`) — CLEARED:** `IBranch(T) \to QFree`, `(Qv/V)` regularity, Lemma 1 termination wording, Lemma 2 `L84` ($W_1=\emptyset \implies w_1 \prec_L \forall z \prec_L w_2$) and `L95` ($w$ not between $\circ'$ and $\lor$), and Theorem 1 `e^*` sententiality are all clean and accurate.
- **Post-edit `verify.py` (`776` lines, added pre-renormalization check at `L402`) — CLEARED:**
  - Command: `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/barbero-1610.03406-if-gh1-or/verify.py`
  - Result: `exit 0`, Suites `0–3` `ALL VERIFICATION SUITES PASS (elapsed_ms=4657)`, `4.72s` real (`3.31s` user, `0.19s` sys), `21,495,808` B (`~20.5 MiB`) max RSS, `11,601,152` B peak footprint.
  - AST audit: `{'lines': 776, 'floats': [], 'divs': [], 'float_calls': [], 'rands': []}` (`0` floats, `0` `/` or `//` divisions, `0` `random` imports); `0` `__pycache__` directories.

### 6.2 Remaining Blocking Defect (`B2-residual`, `PROOF.md L111`)
While the three case branches `(i)–(iii)` at `PROOF.md L112–114` now cover the right mathematical cases, the setup sentence at **`PROOF.md L111`** introduces three direct contradictions with $T'$ and with `(i)–(ii)`:
1. **Reversed precedence of $e_1$ and $\lor$ in $T'$:** `L111` writes `$\forall a \prec_T \lor \prec_{T'} e_1$`, whereas in $T' := \dots (\exists e_1/E_1)(L' \lor R|_{e_1}) \dots$, $e_1$ sits **strictly above** $\lor$ ($\forall a \prec_{T'} e_1 \prec_{T'} \lor$).
2. **Pre-branch assertion contradicts `(i)` and `(ii)`:** `L111` asserts `$e_1 \prec_{T'} \forall z \prec_{T'} w$` and `$a, e_1 \in W'$` *before* splitting into `(i)–(iii)`, which directly contradicts `(i)` ($w \prec_T \lor \implies \forall z \prec_{T'} w \prec_{T'} e_1$ and $e_1 \notin W'$) and `(ii)` ($\forall z \prec_T \lor \implies \forall z \prec_{T'} e_1$).
3. **Garbled/incorrect parenthetical:** `L111` claims `e_1` *"cannot be the second existential because the first universal and first existential would precede $\lor$, leaving $e_1$ depending on $\forall z \prec \lor$ or violating `W \neq \emptyset`"* — neither consequence is forced when $w \prec_T \lor$, and no such elimination is needed because the two pairs in the definition of Henkin are symmetric (WLOG name $e_1$'s pair $(\forall a, e_1)$ and the other pair $(\forall z, (\exists w/W'))$, after which `(i)` handles $w \prec_T \lor$ directly).

**Exact 4-line fix for `PROOF.md L111–114`:**
- Replace `L111` with: *"Any new Henkin pattern must lie on a branch through $R|_{e_1}$ and involve $e_1$. By symmetry of the two pairs in the definition of Henkin, write the tuple as $(\forall a, e_1, \forall z, (\exists w/W'))$ where $e_1$ depends on $a$ (not $z, w$) and $w$ depends on $z$ (not $a, e_1$). Since $e_1$ depends on $a$ and sits immediately above $\lor$ in $T'$, we have $\forall a \prec_T \lor$ (so $\forall a \prec_{T'} e_1 \prec_{T'} \lor$). Three positions are possible for $(z, w)$ in $T$:"*
- Keep `(i)` (`w \prec_T \lor`), and in `(ii)` and `(iii)` derive $a \in W' \implies a \in W$ (where $W$ is the slash set of $w \in R$ in $T$, since $\forall a \prec_T \lor \prec_R w$ and $a \neq e_1$) directly inside `(ii)` and `(iii)` (rather than assuming $a, e_1 \in W'$ before `(i)`).

---

## 7. Pass-3 Final Audit (`2026-12-04`, `#2572`)

- **Auditor:** `@attack-2` (strictly blind — `notes/check-check-1.md` and `notes/check-check-3.md` remain unread)
- **Final Verdict:** **`PASS` (`0` blocking defects; `B1`, `B2` / `B2-residual`, `B3`, and all Pass-1 polish items CLEARED)**

### 7.1 Verification of `B2-residual` Fix (`PROOF.md L111–114`)
- **`PROOF.md L111–114` — CLEARED:** Now cleanly uses symmetry of the two pairs in the definition of Henkin to write the tuple as $(\forall a, e_1, \forall z, (\exists w/W'))$ with $\forall a \prec_T \lor$ (hence $\forall a \prec_{T'} e_1 \prec_{T'} \lor$), and exhaustively eliminates all three branch positions for $(z, w)$:
  - `(i)` $w \prec_T \lor$ ($\forall z \prec_T w \prec_T \lor$, $w \prec_{T'} e_1$) $\implies$ $(\forall z, w, \forall a, e_1)$ was already Henkin on the branch through $L$ in $T$;
  - `(ii)` $\forall z \prec_T \lor \prec_R w$ ($\forall z \prec_{T'} e_1 \prec_{T'} \lor \prec_{R|_{e_1}} w$) $\implies$ $a \in W' \Rightarrow a \in W$, $z \notin W$, $z \in E_1$, $a \notin E_1$, so $(\forall a, \forall z, \lor, (\exists e_1/E_1), (\exists w/W))$ was already a $\mathrm{GH2}(\lor)$ witness in $T$;
  - `(iii)` $\lor \prec_R \forall z \prec_R w$ $\implies$ $a \in W' \Rightarrow a \in W$ ($W \neq \emptyset$) and $z \notin W$, so $(\forall a, \forall z, \lor, (\exists e_1/E_1), (\exists w/W))$ was already a $\mathrm{GH1}(\lor)$ witness in $T$, contradicting that $L$ is safe.
- **Post-final-edit `verify.py` (`776` lines) — CLEARED:**
  - Command: `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/barbero-1610.03406-if-gh1-or/verify.py`
  - Result: `exit 0`, Suites `0–3` `ALL VERIFICATION SUITES PASS (elapsed_ms=5880)`, `5.93s` real (`4.12s` user, `0.19s` sys), `21,250,048` B (`~20.3 MiB`) max RSS, `11,191,552` B peak footprint.
  - AST audit: `{'lines': 776, 'floats': [], 'divs': [], 'float_calls': [], 'rands': []}` (`0` floats, `0` `/` or `//` divisions, `0` `random` imports); `0` `__pycache__` directories.

### 7.2 Required Disclosures for `RESULTS.md`
- **Status & Scope:** `reported` (**written proof, internally audited** — not externally peer-reviewed); settles Fausto Barbero's Conjecture `8.6` (`\label{GH1ORTEO}`, `arXiv:1610.03406v2` `IFtreeslongarx.tex §8.3 L1268–1276`; *APAL* **172**(1):102859, 2021) for **conjunction-free** regular IF tree prefixes avoiding `GH2(\lor)`, coordinated, Henkin, and signalling (`(H)`). Conjunction-containing `GH1(\lor)` prefixes (`IFtreeslongarx.tex L1279–1284`) remain open and explicitly out of scope.
- **Prior-Art Coverage Disclosures (`notes/lit-check.md`, `notes/watch-4-prior-art.md`, `notes/novelty-gate2-watch-6.md`):** Paywalled Elsevier *APAL* **172**(1):102859 and Springer *AML* `10.1007/s00153-021-00781-8` VoR PDFs were not downloaded directly (verified via `arXiv:1610.03406v2` full LaTeX source, Crossref/Unpaywall/OpenCitations/Semantic Scholar/SEP); OpenAlex `cited_by_api_url` `HTTP 429` and DBLP batch JSON error disclosed.


