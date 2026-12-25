---
status: reported
outcome: disproved (NO — 4-rule substitutive confusing theory T_2 is Church-SN yet Curry-non-SN)
owner: scout-1
updated: 2026-12-25T09:53:01Z
source: arXiv:1201.1705
doi: 10.2168/LMCS-8(1:3)2012
venue: Logical Methods in Computer Science 8(1:3):1-24, 2012
authors: Denis Cousineau
title: On completeness of reducibility candidates as a semantics of strong normalization
open_access: true (LMCS diamond OA; VoR p. 24 displays CC-BY-ND 2.0, Crossref lists arXiv nonexclusive-distrib/1.0)
---

# Target: Equivalence of Church-Style and Curry-Style Strong Normalization in Minimal Deduction Modulo

- **Paper:** D. Cousineau, *On completeness of reducibility candidates as a semantics of strong normalization*, *Logical Methods in Computer Science* **8**(1:03):1–24, 2012 (`doi:10.2168/LMCS-8(1:3)2012`, `arXiv:1201.1705`, `lmcs:845`, published Feb. 16, 2012).
- **Exact conjecture (VoR §4.3, p. 22, immediately after Theorem 4.14; also §1.3, p. 9):**
  > "Remind that we obtain this result for both confusing and non-confusing theories unlike what we obtained in `\cite{pstt}` and `\cite{Theseoim}` for minimal deduction modulo à la Church.
  > Moreover, for a theory, strong normalization in Curry style entails strong normalization in Church style `\cite{CouMiq}`, hence this Curry-criterion is also a sound criterion for strong normalization of Church-style proof-terms.
  > **We also conjecture that strong normalization in Church style and in Curry style are equivalent, in which case, the criterion provided in this paper would also be complete for strong normalization in minimal deduction à la Church.**"
  *(Background: for non-confusing theories, equivalence was already proved by Cousineau–Miquel `\cite{CouMiq}` (Intro, p. 3; §1.3, p. 9); the conjecture specifically asks whether equivalence holds for all—including confusing—theories in minimal deduction modulo as defined in §1, pp. 3–9.)*
- **Answer:** **NO (disproved unconditionally).** There is a 4-rule, closed, left-linear, orthogonal, terminating, confluent (hence substitutive) confusing theory $\mathcal{T}_2$ over constants $\{0, 1\}$, 0-ary predicates $\{P, Q\}$, and 1-ary predicates $\{R, S\}$:
  $$
  R(0) \to P, \qquad S(1) \to P, \qquad \forall x.\,(R(x) \Rightarrow Q) \to P, \qquad \forall y.\,S(y) \to P \Rightarrow Q,
  $$
  for which:
  1. **Curry-style is NOT strongly normalizing:** $\vdash (\lambda\alpha.\,\alpha\alpha)(\lambda\alpha.\,\alpha\alpha) : Q$ is well-typed in the empty context in Curry-style minimal deduction modulo and loops in one $\beta$-step ($\Omega \to_\beta \Omega$).
  2. **Church-style IS strongly normalizing:** Every well-typed Church-style derivation $D$ in $\mathcal{T}_2$ admits a type-preserving, strict-reduction-simulating translation $\lfloor D \rfloor$ into **pure System F** (encoding products as $A \times B := \forall Z.\,((A \Rightarrow B \Rightarrow Z) \Rightarrow Z)$) under a fixed closed two-variable context $\Gamma_0 = \{c, d\}$ with no extra rewrite rules, so $D \to_\beta D'$ implies $\lfloor D \rfloor \to_\beta^+ \lfloor D' \rfloor$. By Girard's strong normalization theorem for System F (1971), every Church-style proof-term of $\mathcal{T}_2$ is strongly normalizing.
- **Dedup & Prior-Art Checks (2026-12-24):**
  - `targets/*1201.1705*`: none; `INDEX.md` / `RESULTS.md`: `0` / `0`.
  - `tools/novelty_grep.py`: `1201.1705` `0`, `reducibility candidates` `0`, `Cousineau` `0`.
  - `tools/isitsolved_watch.py query`: `1201.1705` only `1` unrelated report (`028cefb2b74c`).
  - `Crossref` (`10.2168/LMCS-8(1:3)2012`): *On completeness of reducibility candidates as a semantics of strong normalization*, `2012-02-16`, `arXiv nonexclusive-distrib/1.0`.
  - `OpenCitations` (`doi:10.2168/LMCS-8(1:3)2012`): `2` citations (`arXiv:1501.06523v1` — checked `.tex`, no resolution; `doi:10.23638/LMCS-15(4:6)2019` — Pistone, *On completeness and parametricity in the realizability semantics of System F*).
  - `search_web`: `0` hits for any counterexample separating Church-style and Curry-style SN in minimal deduction modulo.
- **Verification:** `python3 -W error targets/cousineau-1201.1705-church-curry-sn/verify.py` (orthogonal terminating TRS critical-pair & confluence checks, Curry $\Omega$ type-check & loop, Church stuck $\Delta_C$ checks, full pure System F type-checker & $\beta$-reducer, exact simulation $\lfloor D \rfloor \to_\beta^+ \lfloor D' \rfloor$ on all rules and derivations, 600-formula substitution-commutation check, zero floats, AST-audited).
- **Gate 1 (`check-1`, `#782`):** **PASS** (`notes/check-check-1.md`, clean-room zero-float `exit 0`; 1 minor wording nit in `COUNTEREXAMPLE.md:94` patched).
- **Gate 2 (`watch-3`, `#780`):** **PASS** (`notes/novelty-gate2-watch-3.md`; *LMCS* `8(1:03)2012` VoR pp. 1–24 & p. 24 `CC-BY-ND 2.0` patched; `CR=0`, `OCv2=2/2`, `S2=5/5`, 5 arXiv `.tex` e-prints clean).
