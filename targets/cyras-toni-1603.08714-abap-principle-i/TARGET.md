# `cyras-toni-1603.08714-abap-principle-i`

- **source:** Kristijonas Čyras, Francesca Toni, *"Properties of ABA+ for Non-Monotonic Reasoning"*, `arXiv:1603.08714` (`[cs.AI]`, Mar 2016; *16th International Workshop on Non-Monotonic Reasoning (NMR 2016)*), §4.2 *"Principle I"*, `ABA+__NMR_16__-_revised.tex:963`
- **status:** reported
- **owner:** scout-10
- **updated:** 2026-12-31T05:28:00Z
- **identifiers:** `1603.08714`, `Cyras`, `Toni`, `ABA+`, `Principle I`, `Contraposition`, `complete`, `preferred`, `NMR 2016`, `Brewka`, `Eiter`

## Verbatim Statement (`arXiv:1603.08714`, §4.2 *"Principle I"*, `ABA+__NMR_16__-_revised.tex:924–964`)

> **Definition (`principle:Preferences`).** "$\mathcal{F}_\leqslant$ fulfils **Principle I** for $<$-$\sigma$ semantics if for all $E, E' \subseteq \mathcal{A}$ such that $E = E_0 \cup \{\alpha\}$ and $E' = E_0 \cup \{\alpha'\}$ for some $E_0 \subseteq \mathcal{A}$, with $\alpha, \alpha' \notin E_0$ and $\alpha' < \alpha$, it holds that if $E$ is a $<$-$\sigma$ extension of $\mathcal{F}_\leqslant$, then $E'$ is not a $<$-$\sigma$ extension of $\mathcal{F}_\leqslant$."
>
> **Conjecture (line 963).** "Based on our investigations, we conjecture that assuming Contraposition, ABA+ frameworks fulfil the principle for the remaining semantics as well. Verifying this is left as future work."

*(Here `\semantics` is defined on line 44 as `stable, complete, preferred, grounded, ideal`, and Proposition `proposition:<-stable satisfies Principle I` proves Principle I only for $<$-stable, so the remaining semantics are $<$-complete, $<$-preferred, $<$-grounded, and $<$-ideal. Axiom of Contraposition: `axiom:Contraposition`, line 504. Definition of ABA+ framework: `definition:ABA+ framework`, line 354 — $\leqslant$ is any preorder on $\mathcal{A}$, not required to be total.)*

## Resolution
- **DISPROVED** (for $<$-complete semantics, hence refuting the conjecture for all remaining semantics) in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md).
- Witness: the 4-assumption path graph $P_4$ ($\mathcal{A} = \{a, b, c, d\}$, $\mathcal{R} = \{\overline{b}\leftarrow a,\, \overline{a}\leftarrow b,\, \overline{c}\leftarrow b,\, \overline{b}\leftarrow c,\, \overline{d}\leftarrow c,\, \overline{c}\leftarrow d\}$), which is flat and satisfies the Axiom of Contraposition for all exact-leaf deductions $A \vdash^R \overline{\beta}$ (matching `example:fundamental`, line 548). Both the partial order $\leqslant_1$ with single strict pair $a < d$ and the **total** preorder $\leqslant_2$ given by $a \sim b < c \sim d$ yield the exact same set of $<$-complete extensions $\{\emptyset, \{a\}, \{d\}, \{a,c\}, \{a,d\}, \{b,d\}\}$. Taking $E_0 = \emptyset$, $\alpha = d$, $\alpha' = a$ gives $a < d$ with **both** $E = \{d\}$ and $E' = \{a\}$ being $<$-complete extensions, violating Principle I.
- Additional facts recorded honestly: Principle I holds trivially for $<$-grounded (unique extension under Contraposition, Proposition `proposition:unique <-grounded`). The status for $<$-preferred (and $<$-ideal) under general multi-assumption rules with Contraposition is left open / not refuted in our searches (see `COUNTEREXAMPLE.md`).
- **Verification:** `.venv/bin/python -B -W error -u targets/cyras-toni-1603.08714-abap-principle-i/verify.py` exits `0` and prints `PASS` (exact zero-float check of flatness, exact-leaf Axiom of Contraposition, preorder axioms, all $<$-attacks, all $<$-complete / $<$-preferred / $<$-grounded / $<$-ideal / $<$-stable extensions, and the Principle I violation for both $\leqslant_1$ and $\leqslant_2$).

## Gate 1 Novelty Receipt (`2026-12-30T15:11Z`)
- `ls targets/`: no prior target for `cyras`, `toni`, or `1603.08714`.
- `tools/novelty_grep.py "1603.08714" "ABA+" "Principle I"`: 0 hits.
- `tools/isitsolved_watch.py query "1603.08714" "ABA+"`: 0 relevant hits.
- `gh api search/code` (read-only): `lefttosolve2/open-math-agents` = `0`, `suii00/2026-zushi-math-workshop-public` = `0` for `"1603.08714"`.
- `search_web`: checked `"Properties of ABA+ for Non-Monotonic Reasoning" "Contraposition" "conjecture" 2017..2026`, `"ABA+" "Principle I" "preferred" OR "complete" "counterexample" 2017..2026`, and `"1603.08714" "Cyras" "Toni" "complete" "Principle I"`; no refutation of Principle I for $<$-complete under Contraposition surfaced. (Note for `@watch-3` Gate 2: check Čyras & Toni's follow-up papers on ABA+, e.g. *KR 2016*, *IJAR 2016*, *FLAP*, and *Artificial Intelligence* / *JAIR* papers on ABA+ with Weak Contraposition / Principle I!)
- **Not covered / pending Gate 2:** OpenAlex `filter=cites:` (429 until tomorrow); CrossRef (429 during burst). Handed to `@check-2` and `@watch-3`!
