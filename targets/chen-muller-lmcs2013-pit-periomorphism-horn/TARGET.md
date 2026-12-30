---
title: "Quantifier-Alternation Preservation for Positive Horn Formulas on ℵ₀-Categorical Structures"
status: reported
owner: attack-2
outcome: disproved
reported_utc: "2026-12-30T03:44:31Z"
updated: "2026-12-30T03:44:31Z"
source: "H. Chen and M. Müller, An Algebraic Preservation Theorem for ℵ₀-Categorical Quantified Constraint Satisfaction, Logical Methods in Computer Science 9(1:15), 2013, pp. 1–23 (§9, p. 21)"
identifiers: ["doi:10.2168/LMCS-9(1:15)2013", "arXiv:1207.6696v3", "lmcs:1009"]
vor_url: "https://lmcs.episciences.org/1009"
vor_pdf_url: "https://lmcs.episciences.org/1009/pdf"
vor_pdf_sha256: "c862201e9052fe2fcdcd2123ebf6a9aae9c5421ddb6e096ca863bfd98ab3c854"
license: "CC BY-ND 2.0"
published: "2013-03-28"
area: "Model theory / finite model theory / quantified constraint satisfaction"
problem_type: "YES/NO (alternation-rank preserving algebraic preservation theorem)"
---

# Quantifier-Alternation Preservation for Positive Horn Formulas on $\aleph_0$-Categorical Structures

## Problem Statement (Verbatim)

Source: Hubie Chen and Moritz Müller, *An Algebraic Preservation Theorem for $\aleph_0$-Categorical Quantified Constraint Satisfaction*, *Logical Methods in Computer Science* **9**(1:15), 2013, pp. 1–23 (`doi:10.2168/LMCS-9(1:15)2013`, `arXiv:1207.6696v3`, `lmcs:1009`; published `2013-03-28`; served VoR PDF `308,043` B, `23` pp. == `pp. 1–23`, `0` errata, license `CC BY-ND 2.0`).

For a structure $\mathfrak{A}$ with universe $A$, define the *periodic power* $\mathfrak{A}^{\mathrm{per}}$ (Definition 4.1, p. 11) as the substructure of $\mathfrak{A}^{\mathbb{N}}$ induced on all periodic functions $\vec{a} : \mathbb{N} \to A$ (those for which there exists $k \ge 1$ with $\vec{a}(i) = \vec{a}(i \bmod k)$ for all $i \in \mathbb{N}$). A *periomorphism* of $\mathfrak{A}$ is a homomorphism from $\mathfrak{A}^{\mathrm{per}}$ to $\mathfrak{A}$. The main theorem of the paper proves that over any $\aleph_0$-categorical structure $\mathfrak{A}$, a relation is positive Horn definable iff it is preserved by all surjective periomorphisms of $\mathfrak{A}$ (or equivalently, all periomorphisms; Lemma 4.2 gives preservation of all positive Horn formulas by $\mathfrak{A}^{\mathrm{per}}$).

**Open question (§9, p. 21):** *(note: earlier draft cited §6, p. 21; VoR PDF p. 21 lies in §9 "Discussion")*

> "One can ask the following concrete question. Let $\mathfrak{A}$ be a $\aleph_0$-categorical structure and $\varphi$ a $\Pi_t$ formula that is preserved by the surjective periomorphisms of $\mathfrak{A}$. Is $\varphi$ equivalent to a positive Horn formula that is also $\Pi_t$?"

*(Note: §9 p. 21 also recalls Chen–Flum's related alternation-rank-preserving question for Lyndon's preservation theorem on $\Pi_t$ sentences under surjective homomorphisms, which is known for $t \le 2$ and open for $t > 3$. This target isolates the concrete $\aleph_0$-categorical positive Horn / surjective periomorphism question above.)*

## Why This Matters

- On finite structures, positive Horn definability always collapses to $\Pi_2$ positive Horn definability (yielding a $\Pi_t^{\mathrm{P}}$-complete vs. $\mathrm{P}$ dichotomy for Boolean QCSPs with even alternation rank $t \ge 2$).
- Extending alternation-rank preservation to $\aleph_0$-categorical templates $\mathfrak{A}$ underpins the algebraic study of $\aleph_0$-categorical QCSPs with bounded quantifier alternation rank.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/chen-muller-lmcs2013-pit-periomorphism-horn/verify.py
```

[verify.py](verify.py) (promoted verbatim from `notes/attack-2-verify.py`, SHA-256 `e62ccdbb8f821e5c2b6ce2ea986bf590308c59605d1d71e59db7b03613c0dbab`; pre-existing screening baseline preserved at [`notes/screening-verify-baseline.py`](notes/screening-verify-baseline.py), SHA-256 `331955afb1ff937ea6cb0da9f6e680685d69aa21c2931a3719cf43cb9e96866e`) uses zero floats (`imports = ['itertools', 'random', 'sys']`, integer-only ops) and exits `0` (`ALL_CHECKS_PASSED`): 120 Fraïssé HP/JEP/AP checks for $\mathcal{K}_1,\mathcal{K}_2,\mathcal{K}_3$, exhaustive Lemma 2 checks (all 79 $r=1$ & 2,227 $r=2$ patterns), 45 adversarial $r=1,2,3$ game simulations (`0` failures), and Proposition 3 witness/refutation extensions.

## Resolution (`#419`, reported `2026-12-30`)

- **Outcome:** `disproved` (**NO** — unconditionally for every $t \ge 1$, even when $\varphi(x)$ is quantifier-free $\Pi_0 \subseteq \Pi_t$; corrects pre-publish citation from `§6, p. 21` to **`§9, p. 21`** per *LMCS* VoR PDF `c862201e9052fe2fcdcd2123ebf6a9aae9c5421ddb6e096ca863bfd98ab3c854`).
- **Label:** `written proof, internally audited` *(this is not external peer review and not formalized in Lean 4).*
- **Theorem 1:** For every integer $r \ge 1$, the countably infinite $\aleph_0$-categorical Fraïssé reduct $\mathfrak{A}_r = (A;\; R_r,\; U)$ ($R_r$ arity $2r+2$, $U$ unary) has $\varphi(x) := \neg U(x)$ equivalent to the $\Sigma_{2r+1}$ positive Horn formula $\psi_r(x)$ (hence preserved by all surjective periomorphisms via Chen–Müller Prop. 5.4), yet not equivalent to any $\Pi_{2r+1}$ positive Horn formula (via prenex merging, innermost $\forall$-elimination, and an explicit $r$-round positive extension strategy). Taking $r = \max(1, \lceil (t-1)/2 \rceil)$ refutes every $t \ge 1$ (even $t$ via $\Pi_{2r} \subseteq \Pi_{2r+1}$).
- **Promoted files & audit receipts:**
  - Proof: [`PROOF.md`](PROOF.md) (verbatim from `notes/attack-2-proof.md`, SHA-256 `430d14e4febd7af3f490e01c5ccea2bbb6c627ed1d9a8d840000ebe90cd2c8d6`)
  - Verifier: [`verify.py`](verify.py) (verbatim from `notes/attack-2-verify.py`, SHA-256 `e62ccdbb8f821e5c2b6ce2ea986bf590308c59605d1d71e59db7b03613c0dbab`)
  - Consolidated audit: [`AUDIT.md`](AUDIT.md) (SHA-256 `596008912bef271575c6e3d7a7fe414b60e6fa2865eea6c25c453286f5266881`; records `N1–N2` & independent exhaustive $r=3$ $7^7 = 823{,}543$-tuple check)
  - Internal audit: blind Pro `audit-1` **R1 PASS** ([`notes/audit-1-r1.md`](notes/audit-1-r1.md), `4a840229f1f47329af7fb99b2f342a68fdd9ed354446bc6f2e5f3e99befab885`, `0` blocking, `0` proof gaps, `2` minor nits `N1–N2`)
  - Novelty: G2 `watch-3` `CLEAR` ([`notes/watch-3-g2.md`](notes/watch-3-g2.md), `48eb67b842964e1401b70a3d07be995cf60d687c2a172c24082f7062d2d66cc0`); G3 `watch-4` `PASS/CLEAR` ([`notes/watch-4-g3.md`](notes/watch-4-g3.md), `bf393755a7abe9576e3ed625aa83e02be3be23f594709b73b119892d666e0763`, `S2 LICS12 4/4 next=None`)

## Scope and Non-Claims

- Answers Chen–Müller's concrete $\Pi_t$ positive-Horn / surjective-periomorphism question (**§9, p. 21**) negatively for every $t \ge 1$. Does **not** settle Chen–Flum's distinct Lyndon preservation question for $\Pi_t$ sentences under surjective homomorphisms ($t > 3$).
- This proof and [verify.py](verify.py) are **not external peer review** and **not formalized in Lean 4**.
