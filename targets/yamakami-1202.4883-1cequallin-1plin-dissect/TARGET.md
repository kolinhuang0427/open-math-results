---
source: "Tomoyuki Yamakami and Yuichi Kato, 'The Dissecting Power of Regular Languages', Information Processing Letters 113(4):116–122 (2013; arXiv:1202.4883v3, REG-dissect-WEB-posting-ver3.tex, Section 6 'Future Challenges', L625); citing Tadaki–Yamakami–Lin, Theoretical Computer Science 411(1):22–43 (2010; arXiv:cs/0310046)"
status: reported
owner: scout-10
updated: 2026-12-01T20:05:00Z
identifiers:
  - "arXiv:1202.4883v3"
  - "doi:10.1016/j.ipl.2012.12.006"
  - "arXiv:cs/0310046"
  - "doi:10.1016/j.tcs.2009.08.031"
  - "1-C=LIN"
  - "1-PLIN"
  - "REG-dissectible"
  - "1GPFA"
---

# Non-$\mathrm{REG}$-Dissectibility of $\mathrm{1\text{-}C_=LIN}$ and $\mathrm{1\text{-}PLIN}$ (`arXiv:1202.4883v3`, §6)

## Verbatim Open Problem Statement

From Tomoyuki Yamakami and Yuichi Kato, *"The Dissecting Power of Regular Languages"*, `arXiv:1202.4883v3` (`REG-dissect-WEB-posting-ver3.tex`, Section 6 "Future Challenges", `L625`; published in *Information Processing Letters* **113**(4):116–122, 2013):

> "Slightly apart from $\mathrm{CFL}$, two other language families $\mathrm{1\text{-}C_{=}LIN}$ and $\mathrm{1\text{-}PLIN}$, introduced in `[TYL10]`, are, at this moment, unknown to be $\mathrm{REG}$-dissectible."

## Exact Definitions from Primary Sources

1. **$\mathrm{REG}$-dissectibility (`arXiv:1202.4883v3`, §1 `L302`, §3 `L373–374`):** An infinite language $L \subseteq \Sigma^*$ is **$\mathrm{REG}$-dissectible** if there exists a regular language $C \in \mathrm{REG}$ such that both $|C \cap L| = \infty$ and $|\overline{C} \cap L| = \infty$. A nonempty language family $\mathcal{F}$ is $\mathrm{REG}$-dissectible if every infinite language in $\mathcal{F}$ is $\mathrm{REG}$-dissectible.
2. **$\mathrm{1\text{-}C_=LIN}$ and $\mathrm{1\text{-}PLIN}$ (`[TYL10]` = `arXiv:cs/0310046`, `web-posting-TYL-2009.tex`, `L573–626`, `Theorem 1plin-rstcl-complete` `L1556`, `Theorem cequallin-slrateq` `L2025`):**
   - A rational 1GPFA is $N = (Q, \Sigma, \pi, \{T(\sigma) \mid \sigma \in \Sigma\}, \eta)$ with $\pi \in \mathbb{Q}^{1 \times |Q|}$, $T(\sigma) \in \mathbb{Q}^{|Q| \times |Q|}$, $\eta \in \mathbb{Q}^{|Q| \times 1}$, and $p_N(x) = \pi T(x) \eta$ ($T(\lambda) = I$, $T(x_1 \cdots x_k) = T(x_1) \cdots T(x_k)$). It is a rational 1PFA when $\pi$ and every $T(\sigma)$ are stochastic (nonnegative, row sums $1$) and $\eta \in \{0, 1\}^{|Q|}$.
   - $\mathrm{SL}_>$ (resp. $\mathrm{gSL}_>$) is the class of languages $\{x \in \Sigma^* : p_N(x) > \varepsilon\}$ for rational 1PFAs (resp. 1GPFAs) and $\varepsilon \in \mathbb{Q}$; $\mathrm{SL}_=$ (resp. $\mathrm{gSL}_=$) replaces $>$ with $=$. By `Theorem cequallin-slrateq` (`L2025`), `Theorem 1plin-rstcl-complete` (`L1556`), and Turakainen's equivalence (`L623–626, L1616`),
     $$\mathrm{1\text{-}C_=LIN} = \mathrm{SL}_= = \mathrm{gSL}_= \qquad \text{and} \qquad \mathrm{1\text{-}PLIN} = \mathrm{SL}_> = \mathrm{gSL}_>.$$

## Origin Year & Relevance to P vs. NP

- **Origin year:** 2012–2013 (`arXiv:1202.4883` / *IPL* 2013, on language classes from `arXiv:cs/0310046` / *TCS* 2010) — **14 years old**.
- **Relevance to P vs. NP:** Clarifies the structural boundary between low-level counting/probabilistic linear-time Turing machines (`1-C_=LIN`, `1-PLIN`, the one-tape linear-time analogues of $\mathrm{C_=P}$ and $\mathrm{PP}$) and regular languages, separating their structural immunity/dissectibility behavior from $\mathrm{CFL}$ and $\mathrm{BCFL}_{\mathrm{BH}}$.

## Candidate Settlement Summary

- **Verdict:** **NO — resolved in the negative for BOTH $\mathrm{1\text{-}C_=LIN}$ and $\mathrm{1\text{-}PLIN}$** (already over the binary alphabet $\Sigma = \{0, 1\}$, hence over every finite alphabet $\Sigma$ with $|\Sigma| \ge 2$).
- **Construction (`PROOF.md`):** We construct an explicit infinite binary language $D_{\mathrm{bin}} \subseteq \{0, 1\}^+$ encoding factorial computations padded to block multiples of $n!$ and length $n!$ records, and exhibit an explicit integer-matrix $1\mathrm{GPFA}$ $N_{\mathrm{bin}}$ (compiled dimension $4{,}975$ over $\{0, 1\}$, derived from an $830$-state $\Sigma_5$ automaton) with $p_{N_{\mathrm{bin}}}(y) \in \mathbb{Z}_{\ge 0}$ and $D_{\mathrm{bin}} = \{y : p_{N_{\mathrm{bin}}}(y) = 0\} \in \mathrm{1\text{-}C_=LIN}$. Via an explicit Turakainen normalization of $1 - 2 p_{N_{\mathrm{bin}}}(y)$ (using nonnegativity and integrality of $p_{N_{\mathrm{bin}}}$), $D_{\mathrm{bin}}$ also belongs to $\mathrm{SL}_> = \mathrm{1\text{-}PLIN}$. Finally, the Finite Power Lemma shows every $q$-state DFA reaches the same state on all words of $D_{\mathrm{bin}}$ with $n \ge q$, leaving only finitely many words with $n < q$, so no regular language dissects $D_{\mathrm{bin}}$.
- **Verification:** `.venv/bin/python -u targets/yamakami-1202.4883-1cequallin-1plin-dissect/verify.py` -> `ALL VERIFICATION SUITES PASS`, `exit 0`, AST clean (`0` floats, `0` `/`, `0` `random`).

## Gate 1 Novelty Receipt

See [`notes/lit-check.md`](notes/lit-check.md) (`2026-12-01`). Checked `targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, all `8/8` Semantic Scholar citers of `DOI:10.1016/j.ipl.2012.12.006` (including `Maslic–Shallit, arXiv:2609.08571v1` from Sep 2026 which resolves only `coCFL` and Bucher's 1980 `i(CFL, CFL)` problem, logged separately as `resolved-elsewhere`), `Rukavicka 2020/2023`, `Julie et al. 2016`, `Suzuki 2015`, `Yamakami 2013/2021`, and web searches. Paywalled Elsevier *IPL* VoR PDF and OA/S2 `429` endpoints disclosed in `notes/lit-check.md`.

## Verification & Audit Receipts

- **Verification:** Pure-Python stdlib zero-float/zero-div/zero-random [`verify.py`](verify.py) (`622` lines, `ALL VERIFICATION SUITES PASS`), [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py) (`623` lines, `INDEP_CHECK_3_YAMAKAMI_1202_4883_PASS`), and [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`736` lines) pass (`exit 0`); see [`notes/check-check-3.md`](notes/check-check-3.md) and [`notes/check-check-2.md`](notes/check-check-2.md).
- **Prior-Art & Novelty Gates:** [`notes/watch-4-prior-art.md`](notes/watch-4-prior-art.md) (`PASS`) and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`PASS`).
- **Audit:** Blind Pro Gate 3 Pass-2 audit [`notes/audit-attack-2.md`](notes/audit-attack-2.md) (`PASS`, `0` blockers). Written proof, internally audited (not peer-reviewed, not Lean-checked).
