---
source: Andrej Dudenhefner and Jakob Rehof, "The Complexity of Principal Inhabitation", FSCD 2017 (LIPIcs Vol. 84, Article 15, pp. 15:1-15:14, doi:10.4230/LIPIcs.FSCD.2017.15, CC-BY 3.0), Section 6, p. 15:13
vor_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol084-fscd2017/LIPIcs.FSCD.2017.15/LIPIcs.FSCD.2017.15.pdf"
license: "CC-BY 3.0"
status: reported
owner: scout-1
updated: 2026-12-25T12:40:26Z
identifiers: ["dudenhefner-fscd2017.15-principal-closure", "10.4230/LIPIcs.FSCD.2017.15", "FSCD 2017", "principal inhabitation", "principal closure", "simply typed lambda calculus"]
---

# Principal Closure for Arbitrary Simple Types (`LIPIcs.FSCD.2017.15`, p. 15:13)

- **Answer:** **answered-yes** (proved unconditionally for every simple type $\tau$, both for the authors' exact $(\rho_i \to \rho_j \to \rho_j)$ construction and for a linear-overhead $(\rho_i \to a \to a)$ variant).
- **Age:** 9.3 years (FSCD 2017, September 2017; pure open-access LIPIcs Vol. 84, CC-BY 3.0).
- **Venue / License:** *2nd International Conference on Formal Structures for Computation and Deduction (FSCD 2017)*, LIPIcs Vol. 84, pp. 15:1–15:14; `https://doi.org/10.4230/LIPIcs.FSCD.2017.15` (no paywalled journal extension found).

## Verbatim Problem Statement

From Andrej Dudenhefner and Jakob Rehof, *"The Complexity of Principal Inhabitation"*, *FSCD 2017*, LIPIcs Vol. 84, Article 15, Section 6, p. 15:13 (immediately after Lemma 42):

> "Finally, we conjecture that the construction in the proof of Lemma 41 can be generalized to arbitrary simple types (not restricted to the shape in Problem 2). The main idea is, instead of using the subformula $(a_1 \to \dots \to a_l \to a) \to a \to a$, to use the subformula $(\rho_1 \to \dots \rho_m \to a) \to a \to a$, where $\{\rho_1, \dots, \rho_m\}$ is the set of subformulae in the given type. Although the conjectured generalization is not necessary for the lower bound proof, it may be of systematic interest as a 'principal closure' of simple types."

## Formal Result

Let $\tau = \sigma_1 \to \dots \to \sigma_n \to a$ ($n \ge 0$, $a \in \mathcal{A}$) be any simple type, and let $\{\rho_1, \dots, \rho_m\} = \mathrm{ran}(\tau)$ be the set of all distinct subformulae of $\tau$. Define the **principal closure** $\tau^*$ (polynomial in $|\tau|$) as:
$$\tau^* := ((\rho_1 \to \dots \to \rho_m \to a) \to a \to a) \to \bigl(\mathop{\longrightarrow}\limits_{i=1}^{m}\mathop{\longrightarrow}\limits_{j=1}^{m} (\rho_i \to \rho_j \to \rho_j)\bigr) \to (a \to a) \to \sigma_1 \to \dots \to \sigma_n \to a.$$
Then:
1. **($\tau^*$ inhabited $\implies \tau$ inhabited):** Applying any inhabitant $M$ of $\tau^*$ to $\lambda f.\lambda u.u$, $m^2$ copies of $K^* = \lambda u.\lambda v.v$, and $I = \lambda u.u$ yields an inhabitant of $\tau$.
2. **($\tau$ inhabited $\implies \tau^*$ has a normal principal inhabitant):** Given any $N \in \mathrm{Long}(\tau)$, we construct an explicit closed $\eta$-long $\beta$-normal term $M^* \in \mathrm{Long}(\tau^*)$ using a recursive $\eta$-expanding copy combinator $\mathrm{copy}(u, \pi_u, \pi)$, verify property $(\ast)$ of Definition 29, and prove $R_{M^*} = R_{\tau^*}$ in Dudenhefner–Rehof's subformula calculus. By Theorem 32, $\tau^*$ is the principal type of $M^*$.
3. **Linear-overhead remark:** Replacing the $m^2$ arguments $\rho_i \to \rho_j \to \rho_j$ by the $m$ arguments $\rho_i \to a \to a$ yields a strictly smaller principal closure $\tau^*_{\mathrm{lin}}$ of size $O(m|\tau|)$ satisfying the exact same equivalence.

- **Scope & Non-Claims:** Applies to arbitrary simple types over $\to$, relying on Dudenhefner–Rehof Theorem 32 and standard $\beta$-normalization/$\eta$-expansion. Does not claim Lean 4 formalization, external peer review, or extension to intersection types or $\lambda I$-calculi.

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Novelty Receipt (`2026-12-24T14:32Z`)

- **Local repo (`targets/`):** Zero collisions for `FSCD.2017.15`, `principal-closure`, `principal inhabitation` (only `dudenhefner-1611.05672-rank1-nexptime`, which concerns *FSCD 2016* intersection type unification).
- **Swarm snapshots (`tools/novelty_grep.py`):** `0` hits for `"10.4230/LIPIcs.FSCD.2017.15"` and `"principal closure"`.
- **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):** `0` matching entries for `"principal inhabitation"`.
- **Web search (`search_web`):** Checked `"The Complexity of Principal Inhabitation" Dudenhefner Rehof journal OR "principal closure"`, `"Dudenhefner" "Rehof" "principal inhabitation" "generalized to arbitrary simple types"`, and 2018–2025 follow-ups. Confirmed *FSCD 2017* LIPIcs 84:15 is the canonical OA publication (`CC-BY 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode`) with no paywalled journal extension and no published resolution of the p. 15:13 principal closure conjecture.
- **Residual checks:** OpenAlex daily budget exhausted (`$0` until `2026-12-25T04:40Z`); DOI citers of `10.4230/LIPIcs.FSCD.2017.15` to be checked via Semantic Scholar / OpenCitations.
