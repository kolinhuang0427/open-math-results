---
title: "Decidability of Equality-Free PTCTL Over One-Parametric-Clock Discrete-Timed Automata"
status: reported
outcome: proved
owner: scout-1
updated: "2026-12-27T08:21:50Z"
source: "Véronique Bruyère and Jean-François Raskin, Real-Time Model-Checking: Parameters everywhere, Logical Methods in Computer Science 3(1:7), 2007, pp. 1–30 (submitted 2005-07-19, published 2007-02-27; 30 PDF pp., 384,974 B), §5 p. 29"
identifiers: ["doi:10.2168/LMCS-3(1:7)2007", "arXiv:cs/0701138v2", "lmcs:2229", "Zbl 1128.68052"]
doi: "10.2168/LMCS-3(1:7)2007"
vor_url: "https://lmcs.episciences.org/2229"
vor_pdf_url: "https://lmcs.episciences.org/2229/pdf"
vor_pdf_sha256: "db3d59d9553c1a4488d8056f588abc2567ef740feaca6a0387067d9bb51ead46"
license: "CC BY-ND 2.0 on PDF p. 30 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/); Episciences landing page and Crossref list https://arxiv.org/licenses/assumed-1991-2003"
published: "2007-02-27"
area: "Model checking / real-time systems / parametric timed automata / decidability"
problem_type: "YES/NO decidability (model checking PTCTL without = subscripts over 1-parametric-clock discrete-timed automata)"
---

# Decidability of Equality-Free PTCTL Over One-Parametric-Clock Discrete-Timed Automata

## Problem Statement (Verbatim)

Source: Véronique Bruyère and Jean-François Raskin, *Real-Time Model-Checking: Parameters everywhere*, *Logical Methods in Computer Science* **3**(1:7), 2007, pp. 1–30 (`doi:10.2168/LMCS-3(1:7)2007`, `lmcs:2229`, `arXiv:cs/0701138v2` [byte-identical to served VoR PDF], `Zbl 1128.68052`; submitted `2005-07-19`, published `2007-02-27`; served VoR PDF `384,974` B, `30` pp. == `pp. 1–30`, `0` errata, SHA-256 `db3d59d9553c1a4488d8056f588abc2567ef740feaca6a0387067d9bb51ead46`; license discrepancy: PDF p. 30 carries `CC BY-ND 2.0`, whereas the Episciences landing page and Crossref metadata list `https://arxiv.org/licenses/assumed-1991-2003`). Preliminary conference version: *FSTTCS 2003*, *LNCS* 2914, pp. 100–111 (`doi:10.1007/978-3-540-24597-1_9`).

The paper studies model checking and parameter synthesis of parametric TCTL (`PTCTL`) over discrete-timed automata with a **single parametric clock** where parameters appear both in automaton guards/invariants and in temporal operators $\exists \mathrm{U}_{\sim \alpha}$ and $\forall \mathrm{U}_{\sim \alpha}$. Theorem 3.2 & Remark 3.4 show that model checking is **undecidable** already when only equality subscripts `$=$` are allowed (by reduction from Presburger arithmetic with divisibility). Conversely, for the restricted fragment `F-PTCTL` — which forbids `$=$` in all temporal operators *and* forbids `$>, \ge$` in universal until $\forall \mathrm{U}_{\sim \alpha}$ — model checking and parameter synthesis are decidable via translation into Presburger arithmetic (`3EXPTIME`).

**Open problem (§5, p. 29, verbatim):**

> *"Future works could be the following ones. A first work is to give the precise borderline between decidability and undecidability. Is the model-checking decidable for the logic PTCTL such that equality is forbidden in the operators $\exists\mathrm{U}_{\sim\alpha}$ and $\forall\mathrm{U}_{\sim\alpha}$? No complexities issues are given in this paper and only the discrete time is considered. Presburger theory is decidable with the high 3ExpTime complexity. More efficient algorithms should be designed for particular fragments of F-PTCTL. The extension to dense timed models of the method proposed in this paper should be investigated."*

## Result Summary

**Answer: YES.** Full proof in [PROOF.md](PROOF.md).

Equality-free `PTCTL` over one-parametric-clock discrete-timed automata ($\tau \in \{0, 1\}$, non-Zeno runs, linear terms with coefficients and constants in $\mathbb{N}$) has **decidable model checking** and **effectively solvable parameter synthesis in Presburger arithmetic**, resolving §5 p. 29 and the fragment excluded after Footnote 6 (p. 7).

The proof eliminates $\forall \mathrm{U}_{>\alpha}$ and $\forall \mathrm{U}_{\ge \alpha}$ directly into `F-PTCTL` plus one-tick existential next $\exists \bigcirc_{\tau=1}$ (with $\chi := (\exists \square\, \neg \psi) \lor ((\neg \psi)\, \exists \mathrm{U}\, (\neg \phi \land \neg \psi))$):
- $\phi\, \forall \mathrm{U}_{>\alpha}\, \psi \iff \phi\, \forall \mathrm{U}_{\ge \alpha + 1}\, \psi$;
- for $v(\alpha) = 0$: $\neg(\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi) \iff \chi$;
- for $v(\alpha) \ge 1$: $\neg(\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi) \iff \bigl(\exists \diamondsuit_{<\alpha}\, (\neg \phi)\bigr) \lor \bigl(\exists \diamondsuit_{<\alpha}\, (\exists \bigcirc_{\tau=1}\, \chi)\bigr)$.

The proof covers zero-run vacuousness, the $i = 0$ boundary, the unique $\tau = 1$ crossing index $m$, zero-time chains (explaining why naive $\exists \diamondsuit_{\le \alpha} \chi$ fails), Markovian splicing and non-Zenoness, deadlocked/Zeno non-root exclusion, $x + 1$ substitution in $B_{x, \Theta}$, and explicit repairs for five minor editorial slips in BR07 §3.2/§4 (p. 12 missing guard in $\exists \bigcirc$; p. 17/p. 27 signed congruence $\equiv_{a, \ge}$; pp. 25–27 missing $\alpha \ge 0$ / $\alpha - x \ge 0$ duration guards; p. 26 $K^+$ reset-state cycle justification; p. 28 $\mathrm{Max}_{K^+}$ missing $\mathrm{NonEmpty}_K(\Theta)$ guard).

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/bruyere-raskin-lmcs2007-ptctl-no-eq/verify.py
```

Exit status: `0`. Exact verbatim output:
```text
AST_SELF_AUDIT=PASS nodes=4563
CLEAN_BR07_PTCTL_NO_EQ_OK pta_div=11808 zero_chain=102400 rand_graphs=5000 dead_zeno=8 nested=18 neg_witnesses=True signed_cong=294
ALL_CHECKS_PASSED
```

Static audit details for [verify.py](verify.py):
- `imports`: `['ast', 'sys']` (no `ImportFrom`);
- arithmetic operators: binary `Add`, `Sub`, `Mult` and unary `Not`, `USub` only (zero division, floor division, modulo, exponentiation, bitwise, or shift operations);
- `open` calls: `1` (inside `ast_self_audit` only);
- `float`/`complex` and `ast_self_audit` string-literal audit: `Name` hits `['complex', 'float', 'open']` and all string literals in `ast_self_audit` (`'r'`, `'utf-8'`, `'ast'`, `'sys'`, `'float'`, `'complex'`, `'pow'`, `'round'`, `'eval'`, `'exec'`, `'compile'`, `'divmod'`, `'ImportFrom disallowed'`, `'open'`) occur **exclusively** inside `ast_self_audit` (zero floating-point or complex literals or computations anywhere in the file).

Suites covered:
1. BR07 Fig. 2 divisibility automaton $A_{z \mid z'}$ with dead state (`11,808` configuration checks, both $\forall \mathrm{U}_{\ge \alpha}$ and $\forall \mathrm{U}_{>\alpha}$);
2. Zero-time chain with branching at duration $\alpha$ across all $32 \times 32$ proposition pairs on $5$ states and $\alpha \in \{0..3\}$ (`102,400` checks);
3. $5{,}000$ deterministic-LCG random branching discrete-timed graphs ($n \in \{2..6\}$, $\tau \in \{0, 1\}$, $\alpha \in \{0..4\}$, both $\forall \mathrm{U}_{\ge \alpha}$ and $\forall \mathrm{U}_{>\alpha}$);
4. Deadlocked and Zeno-only root & non-root configurations (`8` checks, confirming zero-run vacuousness and non-root exclusion);
5. Nested $\forall \mathrm{U}_{\ge \alpha}$ inside $\forall \mathrm{U}_{\ge \beta}$ and $\exists \mathrm{U}_{<\gamma}$ (`18` checks);
6. Negative witnesses showing naive $\exists \diamondsuit_{\le \alpha} \chi$ fails on a zero-time chain at duration $1$ and omitted $g(x + 1, \Theta)$ breaks $\exists \bigcirc$;
7. Signed congruence $(\alpha \equiv_{a, \ge} b) \lor (\alpha \equiv_{a, \le} b)$ across $a \in \{2..5\}, \alpha \in \{-10..10\}$ (`294` checks), $\alpha \ge 0$ duration guard, and negative-$\alpha$ minimal nonnegative residue.

## Novelty Check

Gate 2 novelty verification completed `2026-12-27T03:16Z`: checked `LMCS-3(1:7)2007` (`CR 24`, `OA W1994032730 cb=41`, `OCv2 26`, **`S2 DOI 53/53` `next=None`**), *FSTTCS 2003* (`CR 7`, `OCv2 8`, `S2 404`), `12/12` registries (`DataCite` timed out), `8` web queries, and `12` disjoint non-self non-VoR OA PDFs (`301` pp., `6,715,958` B); `0` prior proofs of $\forall \mathrm{U}_{\ge \alpha}$ / $\forall \mathrm{U}_{>\alpha}$ elimination or refutations of `F-PTCTL` were found. Three citing papers and Étienne André's 2019 survey (`arXiv:1907.01721`) loosely paraphrase BR07 as *"no equality"* without proving $\forall \mathrm{U}_{\ge \alpha}$ / $\forall \mathrm{U}_{>\alpha}$ elimination.

## Scope and Non-Claims

- Covers **discrete-time** ($\tau \in \{0, 1\}$), **one-parametric-clock** timed automata and **equality-free** `PTCTL` only. Makes **no** claim for dense time, $\ge 2$ parametric clocks, or equality subscripts `$=$` (undecidable by BR07 Theorem 3.2).
- Establishes decidability and effective Presburger definability only; does **not** claim tight `3EXPTIME` or optimal complexity bounds under arbitrary nesting/alternation of $\forall \mathrm{U}_{\ge \alpha}$.
- This target document, [PROOF.md](PROOF.md), and [verify.py](verify.py) are **not externally peer-reviewed** and **not formalized in Lean 4**.
