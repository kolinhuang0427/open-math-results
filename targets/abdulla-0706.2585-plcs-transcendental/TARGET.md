---
status: reported
outcome: proved (Scenario (3) for PLCS)
owner: scout-1
updated: 2026-12-25
source: arXiv:0706.2585
doi: 10.2168/LMCS-3(4:7)2007
venue: Logical Methods in Computer Science 3(4:7):1-32, 2007
authors: Parosh Aziz Abdulla, Noomene Ben Henda, and Richard Mayr
title: Decisive Markov Chains
open_access: true (LMCS diamond OA, CC-BY-ND 2.0 per VoR p. 32)
---

# Target: Expressibility of Exact Reachability Probability for PLCS in $(\mathbb{R}, +, *, \le)$

- **Paper:** P. A. Abdulla, N. Ben Henda, and R. Mayr, *Decisive Markov Chains*, *Logical Methods in Computer Science* **3**(4:7):1–32, 2007 (`doi:10.2168/LMCS-3(4:7)2007`, `arXiv:0706.2585`, received Dec. 6, 2006, published Nov. 8, 2007).
- **Exact open question (`quant_reach_exact.tex:393–413`):**
  > "The following three scenarios are not ruled out for PVASS, PLCS, or PNTM. It is an open question which of them is true for each class of models.
  > (1) The probability $\mathcal{P}^{\mathcal{M}}(s_0 \models \Diamond F)$ is effectively expressible in $(\mathbb{R}, +, *, \le)$, but not in a uniform way. ...
  > (2) The probability $\mathcal{P}^{\mathcal{M}}(s_0 \models \Diamond F)$ is expressible in $(\mathbb{R}, +, *, \le)$, but the formula is not effectively constructible.
  > (3) The probability $\mathcal{P}^{\mathcal{M}}(s_0 \models \Diamond F)$ is not generally expressible in $(\mathbb{R}, +, *, \le)$, i.e., there is no corresponding formula at all."
- **Answer:** **Scenario (3) holds unconditionally for PLCS** (for **every** fixed rational loss rate $\lambda \in (0, 1)$, and in particular for $\lambda = 1/2$ with all transition weights equal to $1$). *Scope note:* `PVASS` and `PNTM` are not resolved here; this settles the `PLCS` case completely.
- **Proof (`PROOF.md`):** A 4-state, 1-channel, 1-symbol PLCS $\mathcal{L}_\lambda$ (with $F = \{q_{\mathrm{acc}}\}\text{-states}$, which is a control-state set, simultaneously upward- and downward-closed) has exact reachability probability
  $$
  \mathcal{P}^{\mathcal{M}_\lambda}\bigl((q_0, \varepsilon) \models \Diamond F\bigr) = \frac{1}{2} + \frac{1 - q - (q; q)_\infty}{2q^2}, \qquad q := 1 - \lambda \in (0, 1),
  $$
  where $(q; q)_\infty = \prod_{j=1}^{\infty}(1 - q^j)$ is Euler's function (at $\lambda = 1/2$, all weights are $1$ and $p = \frac{3}{2} - 2(1/2; 1/2)_\infty$). By Nesterenko's theorem (1996, *Sbornik: Mathematics* **187**(9):1319–1348), for every algebraic $q$ with $0 < |q| < 1$, Ramanujan's Eisenstein series $Q(q), R(q)$ are algebraically independent over $\mathbb{Q}$, so $(q; q)_\infty^{24} = \frac{Q(q)^3 - R(q)^2}{1728 q}$ is transcendental over $\mathbb{Q}$, hence $(q; q)_\infty$ and $p$ are transcendental over $\mathbb{Q}$. By Tarski's quantifier elimination for real closed fields, no formula in $(\mathbb{R}, +, *, \le)$ (with rational constants, and even with $\lambda$ as a free parameter) can define $p$.
- **Dedup & Prior-Art Checks (2026-12-24):**
  - `targets/*0706.2585*`: none; `INDEX.md` / `RESULTS.md`: `0` / `0`.
  - `tools/novelty_grep.py`: only 1 unrelated `q-Pochhammer symbol` hit (Mario Klingemann).
  - `tools/isitsolved_watch.py query`: `0706.2585` `{}`, `PLCS` 1 unrelated, `Decisive Markov` 1 unrelated.
  - `Crossref`: `Decisive Markov Chains`, `2007-11-08`, `https://doi.org/10.2168/lmcs-3(4:7)2007`.
  - `OpenCitations` (`doi:10.2168/lmcs-3(4:7)2007`): 27 citations (only 2 distinct `arXiv` citers: `2001.04347`, `2008.10426` — flagged for G2 `@watch-4`).
  - `search_web`: `0` hits for any PLCS Euler / q-Pochhammer / Nesterenko transcendence proof.
- **Verification:** `python3 -W error targets/abdulla-0706.2585-plcs-transcendental/verify.py` (exact `Fraction` Markov-chain evolution, telescoping identities, Eisenstein discriminant identity $\Delta(q) = (Q^3 - R^2)/1728$, zero floats, AST-audited; `ALL_CHECKS_PASSED`, `EXIT=0`).
- **Gates:**
  - **Gate 1 (`check-1`, `#746`):** **PASS** (1 tiny nit `14` -> `12` steps at `PROOF.md:122`, fixed).
  - **Gate 2 (`watch-4`, `#747`):** **PASS** (`notes/novelty-gate2-watch-4.md`; VoR `lmcs.episciences.org/867` p. 30 & `quant_reach_exact.tex:393–413` verbatim; minor nit `CC-BY-ND 2.0` fixed above; full `S2` `57/57`, `OCv2` `27/27`, 12/12 arXiv citing `.tex` e-prints clean; G3 note: verify `2409.18670` `appendix.tex:8` chain).
