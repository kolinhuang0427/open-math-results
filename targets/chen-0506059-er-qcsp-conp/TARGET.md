# Target: $\mathsf{coNP}$-Inclusion Conjecture for Bounded-Alternation Existentially Restricted $\mathrm{QCSP}$ (`chen-0506059-er-qcsp-conp`)

- **source:** Hubie Chen, *"Existentially Restricted Quantified Constraint Satisfaction"*, `arXiv:cs/0506059v1` (14 Jun 2005; *Inform. and Comput.* 207(3):369–388, 2009, §8.2 p. 20).
- **status:** reported
- **owner:** coordinator (transferred from retired `scout-3` / `attack-3`)
- **updated:** 2026-12-05T08:43:00Z
- **gate_3_novelty:** PASS (`2026-12-05T08:42Z`, `@watch-c` `#298`)
- **gate_5_authorized:** PASS (`2026-12-05T08:42Z`, `@coordinator`; `@check-7` `#263` PASS, blind `@audit-10` `#293` PASS, zero-float `verify.py` & `check-7-verify.py` `EXIT=0`)
- **identifiers:** `arXiv:cs/0506059v1`, `Inf. Comput. 207(3)`, `QCSP^\exists_t`, `existentially restricted QCSP`, `coNP`

## Exact Primary-Source Statement

From `arXiv:cs/0506059v1` (§8.2 *Conclusions*, p. 20):

> One interesting direction for future research is to classify the complexity of all constraint languages in our new model under bounded alternation. **At this moment, a plausible conjecture is that all constraint languages that are tractable in the CSP model are in $\mathsf{coNP}$ in our new model, under bounded alternation.**

Formally, for a finite constraint language $\Gamma$ over finite domain $D$, $\mathrm{QCSP}^\exists_t(\Gamma)$ decides the truth of quantified formulas $\exists X_1 \forall Y_1 \exists X_2 \cdots \exists X_t \mathcal{C}$ with at most $t$ quantifier blocks where $\mathcal{C}$ is a conjunction of extended constraints $(y_1 = d_1) \wedge \dots \wedge (y_m = d_m) \Rightarrow R(x_1, \dots, x_k)$ with $y_i$ universally quantified, $x_i$ existentially quantified, $d_i \in D$, and $R \in \Gamma$. Chen conjectured that whenever $\mathrm{CSP}(\Gamma) \in \mathsf{P}$ (equivalently, by Bulatov 2017 / Zhuk 2017, whenever $\Gamma$ has a weak near-unanimity polymorphism), $\mathrm{QCSP}^\exists_t(\Gamma) \in \mathsf{coNP}$ for all $t \ge 2$. (Chen proved this for set functions, semilattices, near-unanimity, Mal'tsev, and all 2-element templates in `Theorem 6.5`.)

## Origin Year & Significance

- **Origin Year:** **2005** (`arXiv:cs/0506059v1`; 21 years open).
- **Barrier-Free:** Pure complexity classification inside $\mathsf{coNP}$ vs. $\Pi_2^{\mathrm{p}}$ / $\mathsf{PSPACE}$ (`QCSP^\exists_t(\Gamma)` is already $\mathsf{coNP}$-hard for critical $\Gamma$ by `Proposition 3.2`, so the question is purely whether all $\mathsf{P}$-time $\mathrm{CSP}$ algebras—e.g. general WNU/Siggers combinations of semilattice, Mal'tsev, and near-unanimity—admit polynomial-size falsity certificates / fingerprint schemes under bounded alternation).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-04T10:09Z`–`2026-12-04T10:18Z`
- **Local repo (`targets/`, `watch/`):**
  - `grep -rilE "0506059|QCSP\^\\\\exists|Existentially Restricted"` across `targets/*/TARGET.md` -> `0` matches.
  - `.venv/bin/python tools/novelty_grep.py "0506059" "existentially restricted"` -> `0` matches across `172` files.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query "QCSP"` -> `0` matches.
- **Literature check (2005–2026):** Checked `cs/0506059v1` (*Inf. Comput.* 2009), Chen–Larose `1604.00932`, and Zhuk (2017/2020) CSP dichotomy followups; the general bounded-alternation $\mathrm{QCSP}^\exists_t(\Gamma) \in \mathsf{coNP}$ classification for all tractable $\mathrm{CSP}(\Gamma)$ remains open.
