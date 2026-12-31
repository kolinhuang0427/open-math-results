---
slug: airiau-jair5436-af-rat-k2
title: "Complexity of Multiagent Abstract Argumentation Profile Rationalisation with k = 2 Values"
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-31T04:50:00Z
source: "S. Airiau, E. Bonzon, U. Endriss, N. Maudet, and J. Rossit, Rationalisation of Profiles of Abstract Argumentation Frameworks: Characterisation and Complexity, Journal of Artificial Intelligence Research 60 (2017), 149-177, Section 5 (pp. 162-163) & Section 8 (pp. 173-174)"
doi: "10.1613/jair.5436"
vor_url: "https://www.jair.org/index.php/jair/article/view/11083"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/11083/26270"
vor_pdf_sha256: "c7cb5ba0b7cc35766e07ef36f6b317e604001d015434b5c5563d2a4981864678"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2017 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.5436", "jair:11083/26270", "zbl:1418.68190"]
tags: ["abstract-argumentation", "computational-social-choice", "complexity-theory", "np-completeness", "p-vs-np", "diamond-oa"]
---

# Target: Complexity of Multiagent AF Rationalisation with $k = 2$ Values

- **Source:** Stéphane Airiau, Elise Bonzon, Ulle Endriss, Nicolas Maudet, and Julien Rossit, *Rationalisation of Profiles of Abstract Argumentation Frameworks: Characterisation and Complexity*, *Journal of Artificial Intelligence Research* **60** (2017), 149–177 (submitted `01/17`, published `09/17`; age `9.3` years as of Dec 2026), §5 (pp. 162–163 / PDF pp. 14–15) and §8 (pp. 173–174 / PDF pp. 25–26).
- **PDF checked (publisher VoR):** `29` pages (exact match to printed `pp. 149–177`), `383,193` bytes, SHA-256 `c7cb5ba0b7cc35766e07ef36f6b317e604001d015434b5c5563d2a4981864678`, zero errata/corrigenda/retractions/addenda on the landing page. The authors' `5`-page *IJCAI 2017* extended abstract (`doi:10.24963/ijcai.2017/665`, `108,588` bytes, SHA-256 `515b395054ca011dee978670a644511d9c757d49a44bdabb0954f65c5f36ed70`) reiterates the same open question on p. 4.
- **Prior-art check (`2026-12-27T04:53Z`):** No prior proof or resolution found (`Zbl 1418.68190`; `8/8` resolved citing DOIs checked, `14` disjoint non-self non-VoR OA PDFs / `358` pp. full-text scanned, `0/888` local snapshot hits, `12` registries and `17` web queries checked). Disclosed residuals: unenumerated citing records (`7` on JAIR 2017; `2025:1` on AAMAS 2016 and `2026:1` on IJCAI 2017), closed *AIJ* 2019 (preprint `arXiv:1707.08740` scanned), *CLAR 2021*/*JLC 2023* Li–Liao and *JLC 2023* Yu–Ju–Chen (checked via metadata/web), IOS *Arg. & Comput.* 2016 survey, and two Anubis-gated HAL PDFs (`hal-04213461`, `lirmm-02180318v1`).

## Verbatim Problem Statement

**§5, after Proposition 9 (p. 162 / PDF p. 14):**
> "Whether Proposition 9 can be strengthened to a bound of $k = 2$ or whether rationalisation with two values is tractable is an interesting open question."

**§8 (*Conclusion*), pp. 173–174 (PDF pp. 25–26):**
> "Does Proposition 9, which establishes intractability of this problem for bounds $k \ge 3$ on the number of values, continue to hold for a bound of $k = 2$? And does it continue to hold in case we restrict attention to cases where all agents report the same set of arguments? We have been able to show that the problem becomes tractable in case both of these restrictions are imposed together, but it remains unclear how each of them alone affects complexity."

## Definitions (Definition 4 & Propositions 9–10, pp. 155, 162–163)

Given a profile $\mathbf{AF} = (\langle \mathrm{Arg}_1, \Rightarrow_1 \rangle, \dots, \langle \mathrm{Arg}_n, \Rightarrow_n \rangle)$ of irreflexive finite AFs and a master attack relation $\to$ on $\mathrm{Arg} = \bigcup_{i=1}^n \mathrm{Arg}_i$, decide whether there exist a value set $\mathrm{Val}$ of size $|\mathrm{Val}| \le k$, a labelling $\mathrm{val}: \mathrm{Arg} \to \mathrm{Val}$, and preference orders $(\ge_1, \dots, \ge_n)$ on $\mathrm{Val}$ such that for all $i$ and all $A, B \in \mathrm{Arg}_i$:
$$A \Rightarrow_i B \iff \bigl(A \to B \;\land\; \neg(\mathrm{val}(B) >_i \mathrm{val}(A))\bigr).$$
(Proposition 9 proves `NP`-completeness for $k \ge 3$ with varying $\mathrm{Arg}_i$; Proposition 10 proves `P` for $k = 2$ with common $\mathrm{Arg}_i = \mathrm{Arg}$.)

## Resolution Summary (`outcome: proved`)

**YES — `NP`-complete for $k = 2$ with varying $\mathrm{Arg}_i$.** Full self-contained proof in `PROOF.md`:
- `NP` membership guesses $\mathrm{val} : \mathrm{Arg} \to \{0, 1\}$, per-agent preference orders on $\{0, 1\}$ (and $\to$ if unfixed), and verifies in polynomial time.
- `NP`-hardness reduces from `NAE-3-SAT` ($|\mathrm{Arg}| = 2m + 7r$, $|\to| = m + 8r$ simple DAG of max path length $2$, $2m + 11r$ agents with observer agents enforcing $\bigcup_i \Rightarrow_i = \to$, or $m + 4r$ without observers for fixed $\to$). Soundness assigns strict linear orders on $\{0, 1\}$; completeness uses only irreflexivity of $>_i$. Thus hardness holds across partial, weak, complete, and strict linear preference orders, for both fixed and unfixed master attack relations.

## Verification Baseline

Command:
```text
.venv/bin/python -B -W error -u targets/airiau-jair5436-af-rat-k2/verify.py
```

Verbatim stdout (exit code `0`):
```text
CLEAN_AIRIAU17_AF_RAT_K2_OK nodes=2579 imports=['ast', 'sys'] | SAT_MIXED sols=4 args=20 edges=19 agents=28 | UNSAT_REP sols=0 | MONO_SAT sols=6 | MONO_UNSAT_5 sols=0 | ALL_CHECKS_PASSED
```

AST self-audit metadata: `nodes=2579`, `imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1` (`line 6`: `with open(path, "r", encoding="utf-8") as f:`), and `float`/`complex` appearing only in `line 27` (`isinstance(node.value, (float, complex))`).

## Scope and Non-Claims

- Settles §5 (p. 162) and the second of §8's three open questions (pp. 173–174): multiagent AF rationalisation with $k = 2$ values and varying $\mathrm{Arg}_i$ is `NP`-complete (both fixed and unfixed $\to$, and all preference classes from arbitrary irreflexive orders to strict linear orders).
- Does **not** settle §8's remaining open questions (first: single-agent bounded-$k$ rationalisation without completeness of preferences; third: common $\mathrm{Arg}_i = \mathrm{Arg}$ with $k \ge 3$), nor bounded $|\mathrm{Arg}_i|$ or undirected master attack graphs.
- `verify.py` verifies exact reduction solution-set equality on four finite `NAE-3-SAT` instances (with `include_observers=True`; `include_observers=False` was verified separately in clean-room testing) in pure integer arithmetic (`imports=['ast', 'sys']`, zero floats, division, modulo, exponentiation, shifts, or bitwise ops; `self_audit()` omits explicit `pow`/`divmod`/`round`/`eval`/`exec`/`compile`/`__import__` checks, all independently confirmed absent).
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4.
