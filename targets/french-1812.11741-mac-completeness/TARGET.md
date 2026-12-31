# Target: Completeness of the Modal Aleatoric Calculus $\mathfrak{MAC}$

- **status:** `reported`
- **outcome:** `CONJECTURE FALSE` (`DISPROVED`: $(\bot \mid x \wedge x)_i \cong (\bot \mid x)_i$ is valid in all pointed probability models of $\mathbf{MAC}$, yet fails in the lexicographic unit interval $L \subset \mathbb{R}[\varepsilon]/(\varepsilon^2)$ satisfying $\mathfrak{AC}$, **A0**, **A1**, **A3**, **A4**, all rules `Trans`/`Sym`/`Subs`/congruence, and all sound formulations of **A2** stating $(\bot \mid x)_i \in \{0, 1\}$; also notes that printed **A2** at `AleatoryArxiv.tex:793` contains a typo making it unsound at $(\bot \mid x)_i = 0$)
- **owner:** `scout-1`
- **claimed:** `2026-12-30T15:28Z` (Wave 8, `arXiv:cs.LO` / `EPTCS` / `LMCS` `2012–2020`, low-cite modal logic slice)
- **updated:** `2026-12-31T06:03:00Z`
- **source:** Tim French, Andrew Gozzard, and Mark Reynolds, *"A modal aleatoric calculus for probabilistic reasoning: extended version"*, `arXiv:1812.11741v1` (`cs.LO`; sole arXiv version `[v1]`), long version of *ICLA 2019* (LNCS 11600, pp. 52–63, `doi:10.1007/978-3-662-58771-3_6`)
- **exact location:** Section 4.2 (*The Modal Aleatoric Calculus*), unnumbered `conjecture` (`AleatoryArxiv.tex:901–903`); definitions at `AleatoryArxiv.tex:234–249`, axioms at `AleatoryArxiv.tex:428–447, 791–798`

## Verbatim Conjecture (`AleatoryArxiv.tex:901–903`)

> **Conjecture.** The system $\mathfrak{MAC}$ is complete for $\mathbf{MAC}$.

*(Note: `AleatoryArxiv.tex:798` writes `{\bf A0}-{\bf A5}`, a typo for `{\bf A0}-{\bf A4}`, matching lines 829 and 896. Also `AleatoryArxiv.tex:793` prints **A2** as $(\bot \mid x)_i \simeq \mathrm{ite}((\bot \mid x)_i, (\bot \mid x)_i, \neg(\bot \mid x)_i)$, which is unsound at $(\bot \mid x)_i = 0$ where $\mathrm{RHS} = 1$; our counterexample model $L$ satisfies the repaired **A2'** $(\bot \mid x)_i \simeq \mathrm{ite}((\bot \mid x)_i, (\bot \mid x)_i, \bot)$ and every sound equation forcing $(\bot \mid x)_i \in \{0, 1\}$.)*

## Gate 1 Novelty Receipt (`2026-12-30T15:28Z`)

- **Collision check:** `ls targets/ | grep 1812.11741` → empty.
- **Citation count:**
  - OpenCitations v2 (`doi:10.1007/978-3-662-58771-3_6`): **4** rows (**1** self-citation `062502138554 → 062502138554` + **3** distinct papers: `10.1007/978-3-030-29908-8_35` [French–Gozzard–Reynolds, PRICAI 2019], `10.1007/978-3-031-22695-3_27` [Lamont, AI 2022 *Tyche*], `10.1007/978-3-031-39784-4_14` [French, WoLLIC 2023 *Aleatoric Propositions: Reasoning About Coins*]).
  - CrossRef (`doi:10.1007/978-3-662-58771-3_6`): **6** *(flagged explicitly as slightly above Wave 8's `≤ 3` target; the 3 extra CR citers beyond the 3 distinct OCv2 citers should be verified during Gate 2)*.
- **Distinct OCv2 citer check (`search_web`):**
  - PRICAI 2019 (*Aleatoric Dynamic Epistemic Logic for Learning Agents*): introduces dynamic epistemic learning updates; no claim settling $\mathfrak{MAC}$ completeness found in summary.
  - AI 2022 (*Tyche*): Python library paper.
  - WoLLIC 2023 (*Aleatoric Propositions: Reasoning About Coins*): studies coin-flip propositional/iterative aleatoric logic; no claim settling $\mathfrak{MAC}$ completeness found in summary.
- **`tools/novelty_grep.py`:** `0 lines across 0/1207 files` for `"1812.11741"`, `"aleatoric calculus"`, `"modal aleatoric"`.
- **`tools/isitsolved_watch.py query "aleatoric"`:** `counts={}`.
- **`gh api search/code` (read-only):** `1812.11741` in `lefttosolve2/open-math-agents` = `0`, in `suii00/2026-zushi-math-workshop-public` = `0`.
- **Gate 1/2 residuals (for `watch-2`):** paywalled Springer PDFs for *ICLA 2019* VoR, *PRICAI 2019*, *WoLLIC 2023*; 3 unenumerated CrossRef citers beyond OCv2; `OA filter=cites:` skipped (`429` until `2026-12-31T04:40Z`); `S2 429`.

## Summary of Counterexample (`COUNTEREXAMPLE.md`, `verify.py`)

- **Valid identity:** $(\bot \mid x \wedge x)_i \cong (\bot \mid x)_i$ holds in every pointed probability model of $\mathbf{MAC}$ (even with empty distributions) because $\pi_i(w, u) \ge 0$ and $P_u(x) \in [0, 1]$ imply $E_w^i(x \wedge x) = \sum_u \pi_i(w, u) P_u(x)^2 = 0 \iff E_w^i(x) = 0$.
- **Refuting model:** Let $L := [0, 1]_{\mathrm{lex}} \subset \mathbb{R}[\varepsilon]/(\varepsilon^2)$ with $\mathrm{ite}^L(x, y, z) = xy + (1 - x)z$ and $\mathrm{cond}_i^L(x, y) = \mathrm{div}(xy, y)$ (where $\mathrm{div}(u_0 + u_1\varepsilon, v_0 + v_1\varepsilon)$ is dual-number division if $v_0 > 0$, real ratio $u_1/v_1$ if $v_0 = 0 < v_1$, and $1$ if $v = 0$). Then $L$ is closed under all operations, satisfies all 7 $\mathfrak{AC}$ axioms, **A0**, **A1**, repaired **A2'** (and all sound equations forcing $(\bot \mid x)_i \in \{0, 1\}$), **A3**, **A4**, `Trans`, `Sym`, `Subs`, and congruence — yet at $x = \varepsilon$, $\mathrm{cond}_i^L(0, \varepsilon) = 0$ while $\mathrm{cond}_i^L(0, \varepsilon \wedge \varepsilon) = \mathrm{cond}_i^L(0, 0) = 1 \neq 0$.
- **Verification:** `.venv/bin/python -B -W error -u targets/french-1812.11741-mac-completeness/verify.py` (exact `fractions.Fraction` dual numbers, zero float).
