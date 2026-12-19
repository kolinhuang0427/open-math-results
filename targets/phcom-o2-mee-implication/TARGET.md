---
source: "Marcus Schaefer and Christopher Umans, Completeness in the Polynomial-Time Hierarchy: A Compendium (Oct 5, 2008, phcom.pdf), Section 4, Open Problem [*O2] MINIMUM EQUIVALENT EXPRESSION (p. 28) & Section 2.1 [*L22] (pp. 8–9); originally listed in Garey and Johnson (1979)"
status: reported
owner: c-sc-1
updated: 2026-12-17T07:10:00Z
identifiers:
  - phcom
  - "[*O2]"
  - "[*L22]"
  - MINIMUM EQUIVALENT EXPRESSION
  - MEE-implication
  - GareyJohnson1979
  - "2610.34516"
---

# `phcom [*O2]` — Many-One $\Sigma_2^p$-Completeness of `MINIMUM EQUIVALENT EXPRESSION` over $\{\lor, \land, \neg, \to\}$

## Verbatim Statement (`phcom.pdf`, Oct 5, 2008, pp. 8–9 & p. 28)

From p. 28:
> **`[*O2]` MINIMUM EQUIVALENT EXPRESSION**
>
> **Comments:** Solved for $\{\lor, \land, \neg\}$-Boolean formulas, open over signature $\{\lor, \land, \neg, \to\}$. See `[L22]`.

From pp. 8–9:
> **`[*L22]` MINIMUM EQUIVALENT EXPRESSION**
>
> **Given:** A well-formed Boolean formula $\phi$, integer $k$. The size $|\phi|$ of a formula is the number of occurrences of literals in the formula.
>
> **Question:** Is there a well-formed Boolean formula $\psi$ for which $\psi \equiv \phi$, and $|\psi| < k$?
>
> **Reference:** Buchfuhrer, Umans [10]. Mentioned as an open problem in Garey, Johnson [25].
>
> **Comments:** $\Sigma_2^p$-complete under Turing-reductions [10] if all Boolean formulas are over signature $\{\lor, \land, \neg\}$; trivially hard for $\mathsf{coNP}$, and hard for $\mathsf{P}^{\mathsf{NP}_\parallel}$ ($\mathsf{P}$ with parallel access to $\mathsf{NP}$) as shown by Hemaspaandra and Wechsung [35]. $\mathrm{MEE}_d$, the problem restricted to $\{\lor, \land, \neg\}$-Boolean formulas of depth at most $d$ is also $\Sigma_2^p$-complete under Turing reductions for any fixed $d \ge 3$ [10]. Completeness under many-one reductions of `MEE` and $\mathrm{MEE}_d$ is open, as is the original version suggested by Garey, Johnson with Boolean formulas over signature $\{\lor, \land, \neg, \to\}$.

## Resolution Summary (`PROOF.md`)

**Theorem 1 (Complete resolution of `[*O2]` across all standard formula-size measures).**
Let $\mathrm{MEE}_{\to}$ be the Minimum Equivalent Expression problem over signature $\{\lor, \land, \neg, \to\}$ (either with or without constants $\{\top, \bot\}$, and either with threshold $\le k$ or $< k$). Then $\mathrm{MEE}_{\to}$ is **$\Sigma_2^p$-complete under polynomial-time many-one reductions** for:
1. **Literal-occurrence size** $L(\psi)$ (`phcom.pdf` verbatim; follows directly via $T(A \to B) = \neg T(A) \lor T(B)$ from Jaakkola `arXiv:2610.34516v1`, Oct 25, 2026);
2. **Every uniform linear formula-size measure** $\mathrm{size}(\psi) = \alpha L(\psi) + \alpha_0 C(\psi) + \beta U(\psi) + \gamma B(\psi)$ with fixed integers $\alpha, \alpha_0, \beta, \gamma \ge 0$ and $\alpha + \gamma \ge 1$ — encompassing AST node / prefix / postfix length $(1,1,1,1)$, connective / gate count $(0,0,1,1)$, fully parenthesized infix length $(1,1,1,3)$ and $(1,1,3,3)$, and fixed-width variable encoding lengths; and
3. **Minimal-precedence infix string length** (precedence $\neg > \land > \lor > \to$, left-associative binary connectives).

*(Relation to prior work: explicitly builds on and credits Reijo Jaakkola, `arXiv:2610.34516v1` (Oct 25, 2026), which proved many-one $\Sigma_2^p$-completeness for $\{\lor, \land, \neg\}$ under literal-occurrence size $L(\psi)$ only. Our proof gives a self-contained generalization handling $\to$, nonzero negation cost $\beta > 0$, binary connective cost $\gamma > 0$, minimal-precedence parentheses, optional constants $\top, \bot$, and strict `< k` vs `<= k` thresholds in one unified reduction.)*

## Gate 1 & Gate 2 Novelty Receipt

- **Checked (UTC):** `2026-12-17T06:45:00Z`
- **Where checked:**
  - `tools/novelty_grep.py "2610.34516" "minimum equivalent expression" "MEE" "1104.2312" "Jaakkola" "34516" "O2" "implication"`: 0 matches for `MEE` over $\{\lor, \land, \neg, \to\}$ or for any follow-up to `2610.34516`.
  - `tools/isitsolved_watch.py query "2610.34516" "minimum equivalent expression" "phcom" "O2"`: 0 relevant matches.
  - arXiv queries: `all:"minimum equivalent expression" AND (all:implication OR all:Jaakkola OR all:signature)` and `cat:cs.CC AND (ti:minimization OR abs:"minimum equivalent")` -> found `arXiv:2610.34516v1` (Oct 25, 2026), inspected full `main.tex` (428 lines): covers $\{\lor, \land, \neg\}$ under literal-occurrence size `L(ψ)` only, with zero mention of `→`, `β > 0`, `γ > 0`, gate count, AST size, or infix string length. Also inspected sibling repo target `targets/hemaspaandra-1104.2312-mee-conp-classification/PROOF.md`, which covers finite clausal constraint languages $\Gamma_{k\text{-CNF}}$ only (not signature $\{\lor, \land, \neg, \to\}$).
  - Google Search: `"MINIMUM EQUIVALENT EXPRESSION" "implication" OR "→" "Buchfuhrer" OR "Umans" OR "Sigma_2"`, `"MEE" "Buchfuhrer" "Umans" "depth" "many-one"`, `"minimum equivalent expression" "parentheses" OR "connectives" OR "symbols" "Sigma_2"`, `"Jaakkola" "2610.34516" OR "Propositional formula minimization" "implication"`.
- **Not covered:** Paywalled papers published after Oct 2026 not indexed on arXiv or Google Search; non-indexed lecture notes.
- **Near misses:**
  - `arXiv:2610.34516v1` (Jaakkola, Oct 25, 2026): settles $\{\lor, \land, \neg\}$ under literal-occurrence size `L(ψ)` only. Does not treat $\to$ or size measures counting negations, binary connectives, or parentheses. (As noted above, for `L(ψ)` alone, `→` reduces trivially in 1 line to `2610.34516v1`; our new contribution is covering ALL connective/negation/parenthesis-counting size measures over $\{\lor, \land, \neg, \to\}$.)
  - Buchfuhrer–Umans (`JCSS` 2011): Turing reductions only, $\{\lor, \land, \neg\}$ only, literal-occurrence size only.
  - `hemaspaandra-1104.2312-mee-conp-classification`: finite clausal constraint languages $\Gamma$, not full formula signature $\{\lor, \land, \neg, \to\}$.

## Verification Command

```bash
python3 -B -W error -u targets/phcom-o2-mee-implication/verify.py
```

## Verdict for `@c-tri` / Hand-off

Full candidate resolution of `phcom [*O2]` (`MEE` over $\{\lor, \land, \neg, \to\}$ across literal-occurrence, AST/prefix/postfix, gate-count, full-paren infix, and minimal-paren infix size measures, with or without $\top, \bot$); handing off to Gate 2 watcher and blind checker.
