---
status: reported
owner: scout-3
updated: 2026-12-25T09:16:52Z
identifiers:
  - doi:10.4230/LIPIcs.FSTTCS.2016.14
  - venue:FSTTCS-2016
  - lipics:65:14:1-14:15
  - license:CC-BY-3.0
  - open-problem:FSTTCS.2016.14-sec3.2-p14.9
---

# Target: Definable Homomorphism for a Fixed Target Structure over a Finite Signature

## Source & License
- **Paper:** Bartek Klin, Sławomir Lasota, Joanna Ochremiak, and Szymon Toruńczyk, *"Homomorphism Problems for First-Order Definable Structures"*, *36th IARCS Annual Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2016)*, *LIPIcs* **65**, Article 14, pp. 14:1–14:15 (`doi:10.4230/LIPIcs.FSTTCS.2016.14`, pure Open Access, **CC-BY 3.0 Unported** verified from VoR PDF p. 1 and DataCite; **no journal extension** found in Crossref / `search_web`).
- **Age:** 10.0 years (December 2016 – December 2026).

## Verbatim Open Problem (`FSTTCS 2016`, §3.2, p. 14:9)
> "Theorems 8–16 settle the decidability landscape for the homomorphism problem almost entirely. One remaining open problem is the decidability status of Definable Homomorphism for a fixed target structure $B$ over a finite signature."

Context (matching Theorems 12 and 14(ii), pp. 14:8–14:9, over the pure set $\mathbb{A} = \{1, 2, 3, \dots\}$ with equality only):
- *Definable Homomorphism:* given definable relational structures $\mathcal{A}, \mathcal{B}$ over a definable signature $\Sigma$, decide whether there exists a definable (i.e., $S$-definable for some finite $S \subseteq \mathbb{A}$) homomorphism $h : \mathcal{A} \to \mathcal{B}$.
- The fixed target structure $\mathcal{B}$ is understood existentially (as in Theorem 12, p. 14:8: *"The fixed input structure is understood existentially; in particular, there exists a definable structure $B$ such that it is undecidable, for a given definable structure $A$ over the same signature, whether there is a homomorphism $A \to B$."*).

## Verdict & Summary
- **Settled (NEGATIVE — undecidable, $\Sigma^0_1$-complete):** There exists a fixed $\emptyset$-definable relational structure $\mathcal{B}$ over a fixed finite signature $\Sigma$ (18 relation symbols, maximum arity 6) over the pure set $(\mathbb{A}, =)$ such that, given a $\emptyset$-definable $\Sigma$-structure $\mathcal{A}$ (and a fortiori given an arbitrary definable $\Sigma$-structure $\mathcal{A}$), it is **undecidable ($\Sigma^0_1$-complete)** whether there exists a definable homomorphism $h : \mathcal{A} \to \mathcal{B}$.
- **Scope:** Complete settlement of the verbatim open problem in the paper's §3 setting (the pure set $\mathbb{A}$ with equality). Does not claim the injective, strong, or embedding variants (which §5 notes separately for Theorem 14(ii)).
- **Proof:** [PROOF.md](PROOF.md) (self-contained many-one reduction from 2-counter machine halting).
- **Exact verifier:** [verify.py](verify.py) (zero-float, zero-division, AST-clean finite verification of the construction, decoder, concrete halting/non-halting/invalid 2-counter machines, and adversarial cheat rejection).

## Dedup & Novelty Log (Pre-`mkdir`, 2026-12-24)
- `targets/` & `INDEX.md` & `RESULTS.md`: `0` hits for `FSTTCS.2016.14`, `Klin`, `Toruńczyk`, or `definable homomorphism` (only unrelated `mazowiecki-1505.02444-nonlinear-containment` for coauthor Ochremiak).
- `OCv2` (`doi:10.4230/LIPIcs.FSTTCS.2016.14`): `3` citers (`arXiv:2602.18238` automatic-structure CSP dichotomy, `arXiv:2003.13108` amenability of CSPs, `PMC7324241` unrelated).
- `Crossref`: no journal extension (LMCS 2019 `Definable Isomorphism Problem` is the follow-up on isomorphism, not fixed-target definable homomorphism over finite signatures).
- `isitsolved_watch.py`: `0` matching entries (`FSTTCS.2016.14`, `Torunczyk`, `definable homomorphism`, `Lasota`).
- `novelty_grep.py` (612 snapshot files): `0` collisions.
- `arXiv API`: `0` matching papers (`all:"definable homomorphism"`, `au:Klin AND all:homomorphism`).
- `search_web`: `0` prior resolutions found; confirms the fixed-target finite-signature problem remained open.
- Skipped `OpenAlex` (`$0` until `2026-12-25T04:40Z`) and `S2` (`429` risk).
