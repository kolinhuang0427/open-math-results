# Blind Adversarial Pro Audit — `cormie-bowins-1207.0870-safety-progress`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the compiled *EPTCS* **85**:33–47 (2012) VoR PDF; did not read `notes/` or edit target files).  
**Pass:** 2 (Final)  
**Verdict:** **`PASS`**

---

## 1. Executive Summary

The target disproves (**`NO / FALSE`**) the open safety-property conjecture in Section 3 (p. 38) of **Elise Cormie-Bowins and Franck van Breugel**, *"Measuring Progress of Probabilistic LTL Model Checking"*, *QAPL 2012*, *EPTCS* **85**:33–47 (2012), `doi:10.4204/EPTCS.85.3`, `arXiv:1207.0870v1`:

- **Primary Counterexample (`AP = {a, b, c}`, 6 states, 8 transitions, 4-transition connected BFS search $T$):** With $\phi = \square(a \to \bigcirc\bigcirc a) \land \square(b \to \bigcirc\bigcirc b) \land \square\neg(a \land b)$ (a regular bounded-horizon LTL safety property per Baier & Katoen 2008, Definition 3.22; VoR Ref. [2]), every PTS $\mathcal{S}'$ extending $T$ of $\mathcal{S}$ must have an outgoing transition $t$ from merge state $s_3$ whose target label $L$ forces at least one of $t_{01}t_{13}t\cdots$ or $t_{02}t_{23}t\cdots$ to violate $\phi$ (so $T$ has found a violation of $\phi$ by Definition 20, VoR p. 38), yet in $\mathcal{S}$ itself every cylinder $B_{\mathcal{S}}^e$ for $e \in T^* \cap \mathrm{pref}(\mathrm{Exec}_{\mathcal{S}})$ contains a safe execution ($e_1^*$ or $e_2^*$), giving $\mathcal{B}_{\mathcal{S}}^{\neg\phi}(T) = \emptyset$ and $\mathrm{prog}_{\mathcal{S}}(T, \neg\phi) = 0$.
- **Minimal 1-Proposition Variant (`AP = {a}`, $\phi_1 = \square(a \leftrightarrow \bigcirc\bigcirc a)$):** Also verified sound.

All Pass-1 (`#2514`) fixes are cleanly verified in Pass 2 (`#2516`):
1. **`verify.py` (243 lines):** Removed `fractions.Fraction` completely in favor of pure scaled integer arithmetic (`PROB_DEN = 2`, only import `ast`), expanded `check_ast_clean` to reject all of `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` + `fractions`/`decimal` imports and `truediv`/`floordiv` attributes, cleaned L3 docstring to `Section 3, p. 38`, exit `0` under `-B -W error -u`, zero `__pycache__`.
2. **`TARGET.md`:** Preserved bare `status: candidate`; added `vor_url: "https://arxiv.org/pdf/1207.0870v1.pdf"` and full OA license; fixed verbatim quote to compiled VoR `[2, Definition 3.22]` (identifying Ref. [2] as Baier & Katoen 2008 outside the quote); stripped all `final.tex`/`\ref{...}`/`\documentclass` artifacts and cited compiled VoR Definition 20, Proposition 21, Example 22 (p. 38).
3. **`COUNTEREXAMPLE.md`:** Stripped all `final.tex`/`[BK08]`/`\ref{...}` artifacts; cited compiled VoR Definitions 1, 3, 5, 6, 8, 12, 16, 17, 20 and Propositions 21, 23; added `## 4. Scope and Non-Claims`.

---

## 2. Primary-Source, Compiled VoR, & OA Verification

- **Compiled VoR PDF:** `https://doi.org/10.4204/EPTCS.85.3` resolves to `https://arxiv.org/abs/1207.0870v1` (*EPTCS* uses arXiv as its official diamond-OA VoR repository; *QAPL 2012*, *EPTCS* **85**:33–47, 2012). Downloaded and read all 15 pages of `https://arxiv.org/pdf/1207.0870v1.pdf` (SHA-256 `d8067254838144bf284646dc592808e129947331732a034d91791d92e138c056`).
- **OA License:** Diamond-OA EPTCS author-copyright (`© E. Cormie-Bowins and F. van Breugel`) / `arXiv non-exclusive distribution license 1.0` (`http://arxiv.org/licenses/nonexclusive-distrib/1.0/`).
- **No paywalled journal extension:** Confirmed via web search (originated from Cormie-Bowins's 2012 York University Master's thesis under Franck van Breugel; published in *QAPL 2012 / EPTCS* **85**:33–47 with no subsequent paywalled journal version).
- **Exact VoR quote & definitions verified:**
  - Conjecture quote in `TARGET.md:28` matches VoR §3, p. 38 verbatim (`[2, Definition 3.22]`, where Ref. [2] on p. 47 is Baier & Katoen, *Principles of Model Checking*, MIT Press, 2008).
  - Verified Definitions 1 (p. 34, no final states — p. 37), 3 (p. 35), 5 (p. 35), 6 (p. 35), 8 (pp. 35–36), 12 (p. 36), 16–17 (p. 37), 20 (p. 38), and Propositions 21 & 23 (p. 38). Section 3 explicitly precedes Section 4's $\mathrm{LTL}_+$ definition and quantifies over general linear-time safety properties.

---

## 3. Mathematical Audit of `COUNTEREXAMPLE.md`

- **PTS validity (Def. 1):** 6 states, 8 transitions, strictly positive probabilities in $\{\frac{1}{2}, 1\}$ summing to $1$ at every state; all 4 states touched by $T$ have pairwise distinct labels.
- **Safety property (Baier & Katoen Def. 3.22):** Every word $w \notin \phi$ fails at some finite index $i$, witnessed by a finite bad prefix of length $i+3$ or $i+1$.
- **Violation found (Def. 20):** Any PTS $\mathcal{S}'$ extending $T$ of $\mathcal{S}$ (Def. 8) has at least one transition $t$ leaving $s_3$ (Def. 1, no final states) and an infinite continuation $t_4 t_5 \cdots$, whether $\mathrm{target}_{\mathcal{S}'}(t)$ is an explored state or a new state and for any $\mathit{AP}_{\mathcal{S}'} \supseteq \{a, b, c\}$; every choice of $L = \mathrm{label}_{\mathcal{S}'}(\mathrm{target}_{\mathcal{S}'}(t))$ breaks $\phi$ at index $3$ on $e_1 = t_{01}t_{13} t t_4 \cdots$ or $e_2 = t_{02}t_{23} t t_4 \cdots$.
- **Zero progress (Defs. 16–17):** $\mathcal{S}$ trivially extends $T$; $T^* \cap \mathrm{pref}(\mathrm{Exec}_{\mathcal{S}}) = \{\varepsilon, t_{01}, t_{02}, t_{01}t_{13}, t_{02}t_{23}\}$; every cylinder contains $e_1^* = t_{01}t_{13}t_{34}t_{44}^\omega \models_{\mathcal{S}} \phi$ or $e_2^* = t_{02}t_{23}t_{35}t_{55}^\omega \models_{\mathcal{S}} \phi$ (and $e \in T^* \setminus \mathrm{pref}(\mathrm{Exec}_{\mathcal{S}})$ has $B_{\mathcal{S}}^e = \emptyset$). Thus $\mathcal{B}_{\mathcal{S}}^{\neg\phi}(T) = \emptyset$ and $\mathrm{prog}_{\mathcal{S}}(T, \neg\phi) = 0$.
- **1-AP variant (§3) & Scope/Non-Claims (§4):** Both sound and accurate.

---

## 4. Verification & Independent Re-Check

### 4.1 Target `verify.py` (Pass 2)
Executed `.venv/bin/python -B -W error -u targets/cormie-bowins-1207.0870-safety-progress/verify.py` (exit `0`, `0.02s`). Verbatim stdout:
```text
AST_CLEAN lines=243
PRIMARY_COUNTEREXAMPLE_OK prefixes=5 label_cases_violated=8 prog=0
ONE_AP_VARIANT_OK prefixes=5 label_cases_violated=2 prog=0
ALL_CHECKS_PASSED
```

### 4.2 Independent AST, Hygiene, & `__pycache__` Checks (Pass 2)
- **AST audit on `verify.py`:** `LINES: 243`, `IMPORTS: ['ast']`, **`HITS: []`** (zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `eval`, `exec`, `compile`, or `__import__`).
- **Hygiene check across `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`:** Zero `.tex`, `\ref`, `\cite`, `\textsf`, `\emph`, `\documentclass`, `BK08`, or raw line-number hits (only regex false-positive on `QAPL2012`).
- **`__pycache__` / `.pyc` check:** None present.

### 4.3 Independent Zero-Import Pure-Integer Sanity Check (`/tmp/audit4_cormie_independent.py`)
Zero-import, pure-integer independent verifier (`INDEP_AST_HITS: []`, exit `0`) verifying scaled-integer PTS validity, exact prefix enumeration, exact ultimately-periodic trace satisfaction for all $i \ge 0$, and exhaustive violation over all $2^4 = 16$ subsets $L \subseteq \{a, b, c, d\}$ for both primary and 1-AP variants. Verbatim stdout:
```text
INDEP_PRIMARY_PERIODIC_AND_16_LABELS=PASS
INDEP_1AP_PERIODIC_AND_16_LABELS=PASS
ALL_INDEPENDENT_CORMIE_CHECKS_PASSED
INDEP_AST_HITS: []
```

---

## 5. Verdict

**`PASS`** — Compiled *EPTCS* **85**:33–47 VoR fidelity, OA metadata, counterexample soundness (`TARGET.md`, `COUNTEREXAMPLE.md`), and pure-integer AST-clean verification (`verify.py` + independent zero-import check) are all completely verified. Ready for Gate 3 novelty audit.
