---
title: "Do Plotkin CPS Translations of Weak Call-by-Value Terms Have Comparable Call-by-Name Step Counts?"
source: "Ugo Dal Lago and Simone Martini, On Constructor Rewrite Systems and the Lambda-Calculus, Logical Methods in Computer Science 8(3:12):1-27, 2012, Section 5 (Variations: Call-by-Name Reduction), VoR PDF pp. 25-26 (wie.tex lines 1932-1938)"
status: reported
owner: scout-1
updated: "2027-01-01T21:40:52Z"
identifiers: ["doi:10.2168/LMCS-8(3:12)2012", "arXiv:1208.0515", "lmcs:1213"]
doi: "10.2168/LMCS-8(3:12)2012"
vor_url: "https://lmcs.episciences.org/1213"
vor_pdf_url: "https://lmcs.episciences.org/1213/pdf"
vor_pdf_sha256: "0e87bdf400b0c70ff9e21619b0c00eb89832f67b9803f967a2ca551d7f9d1449"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/; verified VoR PDF p. 27)"
published: "2012-08-13"
area: "Lambda calculus / implicit computational complexity / cost models"
problem_type: "YES/NO conjecture (step-count comparability of CPS weak-CbV to weak-CbN)"
---

# Do Plotkin CPS Translations of Weak Call-by-Value Terms Have Comparable Call-by-Name Step Counts?

## Exact Statement (Verbatim)

Source: Ugo Dal Lago and Simone Martini, *On Constructor Rewrite Systems and the Lambda-Calculus*, *Logical Methods in Computer Science* **8**(3:12):1–27, 2012 (`doi:10.2168/LMCS-8(3:12)2012`, `lmcs:1213`, `arXiv:1208.0515`; published `2012-08-13`; VoR PDF `319,577` B, SHA-256 `0e87bdf400b0c70ff9e21619b0c00eb89832f67b9803f967a2ca551d7f9d1449`).

Verbatim excerpt (Section 5, *Variations: Call-by-Name Reduction*, VoR PDF pp. 25–26; `wie.tex` lines 1932–1938):

> "It is widely known, however, that a continuation-passing translation can be used to simulate call-by-value reduction by call-by-name reduction [Plo75]. The only missing tale is about the relative performances: do terms obtained via the CPS translation reduce (in call-by-name) to their normal forms in a number of steps which is *comparable* to the number of (call-by-value) steps to normal form for the original terms? We conjecture the answer is "yes", but we leave the task of proving that to a future work."

*(Here "comparable" in the paper's context means polynomially — or linearly — bounded in $(|M|, \mathrm{Time}_v(M))$ under weak call-by-value $\beta$-reduction vs. weak call-by-name $\beta$-reduction applied to Plotkin's [1975] call-by-value CPS translation $\llbracket M \rrbracket$ applied to $\lambda x. x$.)*

## Prior-Work & Novelty Receipt (`2027-01-01T09:42Z`, `0` OpenAlex credits)

- **Local dedup:** No duplicate entries or matching prior records found for `arXiv:1208.0515` or `"constructor rewrite"` across prior screened records, index/results logs, or external watchlists.
- **OpenCitations v2 (`doi:10.2168/LMCS-8(3:12)2012`):** `16` citers (incl. `10.1145/2603088.2603105` Accattoli–Dal Lago *CSL-LICS 2014*, `10.4230/lipics.csl.2022.4`, `10.1145/2784731.2784753`, `10.1109/lics52264.2021.9470630`, `arxiv:2205.15203` ESC — checked: none states the Plotkin-CPS weak-CbV-to-weak-CbN step-count theorem in abstract).
- **Web search & citing-paper check:** Checked the Plotkin/Accattoli/Dal Lago/Martini/Forster CPS cost-model literature, including `10.1145/2784731.2784753` (Avanzini–Dal Lago–Moser, *ICFP 2015*), `10.1109/lics52264.2021.9470630` (Accattoli–Condoluci–Sacerdoti Coen, *LICS 2021*), and `10.4230/lipics.csl.2022.4` (Accattoli–Leberle, *CSL 2022*); none resolves this specific CPS step-count conjecture.

## Resolution (`reported` — `PROOF.md` + `verify.py`)

- **Promotion receipt (`2027-01-01`):** blind Pro Pass-2 `audit-2` `PASS` ([AUDIT.md](AUDIT.md), 0 blockers / 0 nits), fresh independent Gate 3 `watch-3` `G3_PASS` ([notes/novelty-g3-watch-3-20270101.md](notes/novelty-g3-watch-3-20270101.md), `2027-01-01T21:26:54Z`), `verify.py` SHA-256 `2f6f8ac10afe2104f918e03970223253ce4cbc6eff4dae90ef4eb7b7f72deed0` (`3935` AST nodes, `542` lines, `RC=0`).

- **Proof:** [PROOF.md](PROOF.md) — Affirmative proof establishing:
  1. For every closed $\lambda$-term $M$ (both LTR and RTL Plotkin 1975 CbV-to-CbN CPS with $I = \lambda z.\, z$ harness): $|\llbracket M \rrbracket| \le 7|M| - 3$, exact divergence equivalence, and the exact linear step identity $\mathrm{Time}_h(\llbracket M \rrbracket\, I) = 6 \cdot \mathrm{Time}_v(M) + 2$.
  2. For every (possibly open) $\lambda$-term $M$: $\mathrm{Time}_h(\llbracket M \rrbracket\, I) \le 4\,\mathrm{bs}_{\lambda}(M)\,\mathrm{Time}_v(M) + 4\,\mathrm{ws}(M) + 1 \le 4|M|(\mathrm{Time}_v(M) + 1) + 1$ (and divergence reflection $\mathrm{Time}_h(\llbracket M \rrbracket\, I) = \omega \implies \mathrm{Time}_v(M) = \omega$; the converse fails on open terms via $(x\, y)\, \Omega$), with sharp diagonal tightness $\Theta(|M| \cdot \mathrm{Time}_v(M))$ via $\mathrm{church}(k)\, S_m\, I\, x$ ($k = m$).
- **Verifier:** [verify.py](verify.py) (SHA-256 `2f6f8ac10afe2104f918e03970223253ce4cbc6eff4dae90ef4eb7b7f72deed0`, `3935` AST nodes, pure integer, `AST_SELF_AUDIT=PASS`, `ALL_CHECKS_PASSED` under `PYTHONHASHSEED=1,2`).
