---
source: "J. M. Landsberg and Nicolas Ressayre, 'Permanent v. determinant: An exponential lower bound assuming symmetry and a potential path towards Valiant's conjecture', arXiv:1508.05788v2 [math.AG] (ITCS 2016 DOI 10.1145/2840728.2840735; Differential Geometry and its Applications 55 (2017) DOI 10.1016/j.difgeo.2017.03.017), Section 1 (Remark L366-367) and Section 2.1 (Question 2.2 symq, LRpermdet8-4.tex L391-399; Question 2.7, L476-481)"
status: reported
owner: attack-273
updated: 2026-12-09T20:37:30Z
identifiers:
  - "arXiv:1508.05788"
  - "DOI:10.1016/j.difgeo.2017.03.017"
  - "DOI:10.1145/2840728.2840735"
---

# Equivariant Determinantal Representations: Universal Finiteness and Exponential Blowup

## Source & Verbatim Open Questions

From J. M. Landsberg and Nicolas Ressayre, *"Permanent v. determinant: an exponential lower bound assuming symmetry and a potential path towards Valiant's conjecture"*, `arXiv:1508.05788v2` (`LRpermdet8-4.tex`, 25 Aug 2015; note `\newcommand{\sdc}{\operatorname{edc}}` on L43 prints $\operatorname{edc}(P)$ and `\srdc` prints $\operatorname{erdc}(P)$):

- **Section 1, Remark (L366–367):**
  > *"Of course $\operatorname{edc}(P) \ge \operatorname{dc}(P)$. We do not know if $\operatorname{edc}(P)$ is finite in general."*
- **Section 2.1, Question 2.7 (L476–481):**
  > *"Does every $P$ that is determined by its symmetry group admit a determinantal representation that respects its symmetries? For those $P$ that do, how much larger must such a determinantal representation be from the size of a minimal one?"*
- **Section 2.1, Question 2.2 (`symq`, L391–393):**
  > *"Does there exist a polynomial $e(d)$ such that $\operatorname{edc}(\mathrm{perm}_m) \le e(\operatorname{dc}(\mathrm{perm}_m))$?"*

## Resolution Summary (`PROOF.md` + `verify.py`)

**Settled unconditionally (Question 2.7 L476–481 & Remark L367):**
1. **Universal Existence & Single-Exponential Upper Bound (Theorems 1A & 1B):** Every nonzero concise homogeneous polynomial $P \in S^m V^*$ over $\mathbb{C}$ (including non-reductive $\mathbb{G}_P$) admits an explicit regular equivariant determinantal representation respecting all of $\mathbb{G}_P$ via the Macaulay apolar algebra $A_P = S^\bullet V / \mathrm{Ann}(P)$, with
   $$\operatorname{edc}(P) \le \operatorname{erdc}(P) \le \sum_{k=0}^{m-1} \dim_{\mathbb{C}} (A_P)_k = \sum_{k=0}^{m-1} \dim_{\mathbb{C}} \mathrm{Diff}^k(P) \le \sum_{k=0}^{m-1} \min\!\left(\binom{s}{k}^2,\ \binom{s}{m-k}^2\right) \le \binom{2s}{s} - 1 < 4^s$$
   where $s := \operatorname{dc}(P)$. This settles Part 1 of Question 2.7 affirmatively and establishes finiteness of $\operatorname{edc}(P)$ in full generality (Remark L367).
2. **Exact Unconditional Exponential Blowup (Theorem 2 & Corollary 4.5):** For all $r \ge 3$ and $m \ge 3$, the sum-product polynomial $P_{r, m}(x) = \sum_{a=1}^r \prod_{i=1}^m x_{a, i} \in S^m(\mathbb{C}^{rm})^*$ is concise, irreducible, determined by its symmetry group $G_{P_{r, m}} = (\prod_{a=1}^r (T_a \rtimes \mathfrak{S}_m^{(a)})) \rtimes \mathfrak{S}_r$, has $\operatorname{codim}(\{P_{r, m} = 0\}_{\mathrm{sing}}) = 2r \ge 6$, satisfies $\operatorname{dc}(P_{r, m}) \le r(m - 1) + 1$, and has exact equivariant determinantal complexity
   $$\operatorname{edc}(P_{r, m}) = \operatorname{erdc}(P_{r, m}) = 1 + r(2^m - 2)$$
   (for both $\mathbb{G}_{P_{r, m}}$- and $G_{P_{r, m}}$-equivariance). Taking $r = 3$ gives $\operatorname{dc}(P_{3, m}) \le 3m - 2$ vs. $\operatorname{edc}(P_{3, m}) = 3 \cdot 2^m - 5 = 2^{\Omega(\operatorname{dc}(P_{3, m}))}$, matching the universal upper bound $4^{\operatorname{dc}(P)}$ up to the constant in the exponent.

**Not settled:** Question 2.2 (`symq`) for the specific polynomial family $\mathrm{perm}_m$ remains open (though Theorem 2 rules out any general polynomial symmetrization theorem $\operatorname{edc}(P) \le \operatorname{poly}(\operatorname{dc}(P))$ even for irreducible concise polynomials determined by their symmetry groups and with $\operatorname{codim}(\{P = 0\}_{\mathrm{sing}}) \ge 5$).

## Verification & Novelty Status

- **Gate 2.5 + Gate 3 Novelty (`watch-k`, `2026-12-09T20:17:31Z`):** `PASS — 100% NOVEL` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`).
- **Exact Pure-Stdlib Verification (`verify.py`):** Passes `.venv/bin/python -B -W error -u targets/landsberg-1508.05788-equivariant-det-perm/verify.py` (`PASS`, `AST_CLEAN`: zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`).
