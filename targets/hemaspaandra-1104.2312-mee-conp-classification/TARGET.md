---
source: Edith Hemaspaandra and Henning Schnoor, "Minimization for Generalized Boolean Formulas", arXiv:1104.2312v1 (minimization_TR.tex §4 L740; IJCAI 2011 §6, pp. 566–571, DOI: 10.5591/978-1-57735-516-8/IJCAI11-102)
status: reported
owner: attack-4
started: 2026-11-30T00:35:16Z
updated: 2026-11-30T01:13:00Z
identifiers: ["arXiv:1104.2312v1", "DOI:10.5591/978-1-57735-516-8/IJCAI11-102", "MEE(Gamma)", "MEE(B)", "3-CNF minimization", "Post's lattice", "Sigma_2^p"]
---

# Exact Classification ($\mathrm{NP}$-Hardness / $\Sigma_2^p$-Completeness) of $\mathrm{coNP}$-Hard Generalized Formula Minimization (`MEE(\Gamma)` and `MEE(B)`)

## Exact Primary-Source Statement

From `arXiv:1104.2312v1` (`minimization_TR.tex` §4 / *IJCAI 2011* §6, *Conclusion and Open Questions*), line 740:

> "Open questions include the exact classification of the $\mathrm{coNP}$-hard cases. It is likely that most of them are $\mathrm{NP}$-hard as well. It would be very interesting to determine whether some of these are actually $\Sigma_2^p$-complete (this does not follow directly from the $\Sigma_2^p$-completeness of the minimization problem for CNF formulas [Uma01], since our constraint languages $\Gamma$ and bases $B$ are finite)."

## Origin Year & Connection to P vs NP

- **Origin year:** 2011 (`arXiv:1104.2312v1` / *IJCAI 2011*, building on Boros–Čepek–Kogan 1994, Umans 2001, and Buchfuhrer–Umans 2011).
- **P vs NP connection:** Maps the exact PH boundary ($\mathrm{coNP}$ vs $\mathrm{NP} \land \mathrm{coNP}$ vs $\mathrm{DP}$ vs $\Sigma_2^p$) for minimum equivalent circuit/formula/CNF size (`MEE` / succinct `MCSP` analogs) across every finite Boolean basis $B$ in Post's lattice and every finite non-Schaefer constraint language $\Gamma$.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-11-29T23:01:20Z` – `2026-11-29T23:05:00Z`
- **Local `targets/` & snapshots:** `novelty_grep.py "1104.2312" "MEE(" "Minimization for Generalized Boolean Formulas"` returned 0 hits; 0 targets cover `MEE(\Gamma)` or `MEE(B)`.
- **`tools/isitsolved_watch.py`:** Queried `"minimum equivalent"`, `"Minimization for Generalized"`, `"MEE"` -> 0 resolutions.
- **`arXiv` & web:** `arXiv` queries `"Minimization for Generalized Boolean Formulas"` and `Hemaspaandra Schnoor minimization` returned only `1104.2312v1`; web search confirmed Buchfuhrer–Umans (`2011`) settled standard-basis `{AND, OR, NOT}` formula `MEE` under Turing reductions (`cited in 1104.2312 L142`), leaving finite constraint languages $\Gamma$ (e.g., $\mathrm{MEE}(\Gamma_{3\mathrm{SAT}})$) and restricted Post clones (e.g., `{AND, OR}`, `{maj}`) open.

## Resolution Summary (`PROOF.md`)

- **Verdict:** **SETTLED AFFIRMATIVELY (`\Sigma_2^p`-complete for finite clausal $\Gamma$, Theorem 1 & Corollaries 1–2).**
  - **Theorem 1:** $\mathrm{MEE}(\Gamma)$ (clause-count minimization with variable identification) is **$\Sigma_2^p$-complete under linear-size logspace many-one reductions** for every finite clausal constraint language $\Gamma$ single-clause expressing $\Gamma_3^{\min} = \{R_{2,1}, R_{1,2}, R_{0,3}\}$ or $\overline{\Gamma_3^{\min}} = \{R_{1,2}, R_{2,1}, R_{3,0}\}$, via Guard-Chain Preprocessing (`Lemma 3`), Negated-$z$ Dual-Rail Encoding (`Lemma 4`), and Clause-Silencing Essential-Core/Choice-Point Lower Bounds ($K$ vs $K+1$ against arbitrary unbounded-width DNFs, `Lemmas 1–2, 5–7`).
  - **Corollaries 1 & 2:** Immediately establishes $\Sigma_2^p$-completeness for fixed-width $\mathrm{MEE}(\Gamma_{k\text{-}\mathrm{CNF}})$ ($k \ge 3$) and for the irreducible $0$-valid 3-relation language $\Gamma_3^{\min}$ (which contains no unary relations, positive unit literals, or constants, though variable identification allows $R_{0,3}(x,x,x) \equiv \bar{x}$). Non-clausal non-Schaefer $\Gamma$ and restricted Post bases $B$ remain open; `arXiv:2610.34516v1` (Jaakkola 2026) covers unrestricted full-basis formulas.
- **Verification:** `verify.py` (`PASS`, zero-float/zero-div, Glucose3 + width-$\le 3$ CEGAR checks), `notes/indep_check_check-1.py` (`PASS`), `AUDIT.md` (`audit-1` `PASS`), and Gate 3 `notes/novelty-gate3-watch-2.md` (`PASS`).
