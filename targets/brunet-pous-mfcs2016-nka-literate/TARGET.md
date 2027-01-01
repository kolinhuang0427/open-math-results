---
slug: "brunet-pous-mfcs2016-nka-literate"
status: reported
owner: scout-4
updated: "2027-01-01T21:52:54Z"
title: "Reduction of Literate Nominal Kleene Algebra to Atomic Nominal Kleene Algebra, Free Language Model, and Decidability"
doi: "10.4230/LIPIcs.MFCS.2016.22"
identifiers: ["doi:10.4230/LIPIcs.MFCS.2016.22"]
vor_url: "https://doi.org/10.4230/LIPIcs.MFCS.2016.22"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.22/LIPIcs.MFCS.2016.22.pdf"
vor_pdf_sha256: "146ba8f44224350242f27b54ac4d456413f58e24ceee23e4995cb7424991eb96"
license: "CC-BY (Creative Commons License CC-BY, verified VoR PDF p. 1)"
published: "2016"
venue: "41st International Symposium on Mathematical Foundations of Computer Science (MFCS 2016), LIPIcs Vol. 58, Article No. 22, pp. 22:1-22:13"
area: "Algebraic foundations / nominal sets / Kleene algebra / decidability"
problem_type: "YES/NO reduction & free language-theoretic model (decidability)"
signal: "HIGH_SIGNAL"
source: "Paul Brunet and Damien Pous, A Formal Exploration of Nominal Kleene Algebra, MFCS 2016, LIPIcs Vol. 58, Article No. 22, pp. 22:1-22:13 (doi:10.4230/LIPIcs.MFCS.2016.22), Section 5 (Future work), p. 22:12"
---

# Literate vs. Atomic Nominal Kleene Algebra and Free Language Model

## Primary Source & Verbatim Statement (Compiled VoR PDF)

- **Paper:** Paul Brunet and Damien Pous, *"A Formal Exploration of Nominal Kleene Algebra"*, *41st International Symposium on Mathematical Foundations of Computer Science (MFCS 2016)*, *LIPIcs* Vol. 58, Article No. 22, pp. 22:1–22:13, 2016 (`doi:10.4230/LIPIcs.MFCS.2016.22`; VoR PDF `536,945` B, `13` pp., SHA-256 `146ba8f44224350242f27b54ac4d456413f58e24ceee23e4995cb7424991eb96`).
- **License (VoR p. 1):** Creative Commons License `CC-BY`.
- **Location:** **Section 5** (*Future work*), **p. 22:12** (see also Abstract p. 22:1 and Section 1 p. 22:2).

Verbatim excerpt (compiled VoR PDF p. 22:12):

> We leave two questions for future work. First, is it possible to reduce the literate theory of nominal Kleene algebra to that of atomic nominal Kleene algebra? If not, is there a free language theoretic model for which we could obtain decidability?
> Second, is there a free relational model for our literate theory?

## Scope of Resolution

- **Question 1 (both sentences) — RESOLVED (YES):** For every effective decidable finitely-supported nominal letter set $\mathcal{L}$, [PROOF.md](PROOF.md) proves:
  1. All 8 literate theories in Table 1 (p. 22:8) effectively reduce ($\ll$, Definition 12, p. 22:9) to the atomic nominal Kleene algebra theory $\mathrm{NKAnspu}$ (and for any fixed finite-orbit $\mathcal{L}$, or computably orbit-enumerated $\mathcal{L}$, the untyped literate theories embed via $\preceq$, Definition 11, p. 22:9, into $\mathrm{NKAnspu}$), via finite-orbit conservativity and an equivariant stabilizer-sum delimiter encoding $\varphi$.
  2. The generalized Kozen–Mamouras–Silva alternative nominal language model $\mathrm{AL}_{\mathcal{L}}$ is the exact **free language-theoretic model** of $\mathrm{NKAnmpu}[\mathcal{L}]$ (and with $\emptyset$ for $0$, of $\mathrm{NKAnmu}[\mathcal{L}]$), yielding completeness via rigidification, free-and-bound variable exposure, canonical scope ordering, and support-refined Boolean-atom induction.
  3. Combining our effective reduction $\ll$ with Lemma 13 (p. 22:9) and the decidability of $\mathrm{NKAnsu}$ cited in Brunet–Pous (p. 22:9, citing Kozen–Mamouras–Petrişan–Silva, *ICALP 2015*, pp. 286–298) yields decidability of all 8 literate theories in Table 1.
- **Question 2 (free relational model) — NOT CLAIMED (remains open):** The Section 4 state-transformer model (p. 22:12) satisfies $\nu a.(R \cdot S) \subseteq (\nu a. R) \cdot (\nu a. S)$, which fails in $\mathrm{AL}_{\mathcal{L}}$; whether an alternative relational representation gives a free relational model for $\mathrm{NKAmt}$ / $\mathrm{NKAmpt}$ remains open.
- **Companion verifier:** Independent pure-integer/symbolic verifier [verify.py](verify.py) (SHA-256 `ba6b86b03d2ebf5c3204747a29dae7a65cedb17622286174832297e41a029500`, prefix `ba6b86b0`, `12009` AST nodes, `1440` lines; `RC=0` across `PYTHONHASHSEED=1,2,3`, byte-identical stdout, `ALL_CHECKS_PASSED`: `SUITE1_ORBIT_PHI eqv=32 fresh=11 wit=13 c3_neg=OK push=OK`, `SUITE2_AL_DECODE_DISJOINT cases=19 eq_pairs=2 disj_pairs=166 bad_dec=9 axioms=OK`, `SUITE3_RIGIDIFY checked=12 neg_stab=OK`, `SUITE4_CANON_SCOPES words=7 neg_pos=OK nonrigid_ambig=OK`, `SUITE5_ATOMS_AND_STRIP atoms=4 sigma=8 lem4_sigs=309`, `SUITE6_EXTRACT_AND_LEMMA1 checked=12`).

- **Promotion receipt (`2027-01-01`, `status: reported`):** blind Pro Pass-2 `audit-3` `PASS` ([AUDIT.md](AUDIT.md), 0 blockers / 1 cosmetic nit), fresh independent Gate 3 `watch-2` `G3_PASS` ([notes/novelty-g3-watch-2-20270101.md](notes/novelty-g3-watch-2-20270101.md), `2027-01-01T21:50:01Z`), `verify.py` SHA-256 `ba6b86b03d2ebf5c3204747a29dae7a65cedb17622286174832297e41a029500` (`12009` AST nodes, `1440` lines, `RC=0`). Question 2 (free relational model) remains open.

## Related Primary Source Consulted

- Dexter Kozen, Konstantinos Mamouras, and Alexandra Silva, *"Completeness and Incompleteness in Nominal Kleene Algebra"*, Cornell CIS Technical Report (Nov. 14, 2014; `hdl:1813/38143`, `23` pp., SHA-256 `e12e1026c7998e365cea33def7127640e1c4c3b2c621f56c8af3c7a2634d1755`).
