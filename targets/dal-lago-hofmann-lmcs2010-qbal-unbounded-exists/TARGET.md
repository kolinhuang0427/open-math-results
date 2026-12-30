---
title: "Embedding Second-Order Intuitionistic Logic into QBAL with Unbounded Existential Quantification"
status: reported
owner: attack-3
outcome: disproved
reported_utc: "2026-12-30T04:31:30Z"
updated: "2026-12-30T04:31:30Z"
source: "Ugo Dal Lago and Martin Hofmann, Bounded Linear Logic, Revisited, Logical Methods in Computer Science 6(4:7), 2010, pp. 1–31 (submitted 2009-11-16, published 2010-12-18; 31 PDF pp., 367,083 B), §2.9 p. 14"
identifiers: ["doi:10.2168/LMCS-6(4:7)2010", "lmcs:1064"]
doi: "10.2168/LMCS-6(4:7)2010"
vor_url: "https://lmcs.episciences.org/1064"
vor_pdf_url: "https://lmcs.episciences.org/1064/pdf"
vor_pdf_sha256: "7b93b82cef2a5247e012bf8603aab6b955787ac7e6e2e8c2fb777060ad2182a7"
license: "CC BY-ND 2.0 (http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 31; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2010-12-18"
area: "Proof theory / linear logic / implicit computational complexity / lambda calculus"
problem_type: "YES/NO (whether unbounded existential quantification embeds all of second-order intuitionistic logic LJ into QBAL)"
---

# Embedding Second-Order Intuitionistic Logic into QBAL with Unbounded Existential Quantification

## Problem Statement (Verbatim)

Source: Ugo Dal Lago and Martin Hofmann, *Bounded Linear Logic, Revisited*, *Logical Methods in Computer Science* **6**(4:7), 2010, pp. 1–31 (`doi:10.2168/LMCS-6(4:7)2010`, `lmcs:1064`; prelim. *TLCA 2009*, LNCS 5608; submitted `2009-11-16`, published `2010-12-18`; served VoR PDF `367,083` B, `31` pp. == `pp. 1–31`, `0` errata, SHA-256 `7b93b82cef2a5247e012bf8603aab6b955787ac7e6e2e8c2fb777060ad2182a7`; license discrepancy: PDF p. 31 prints `CC BY-ND 2.0`, while Episciences landing page lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0`).

In §2.9 (p. 14), after demonstrating that adding unbounded existential quantification $\exists x : \emptyset.\, A$ to $\mathrm{QBAL}$ immediately breaks polynomial-time soundness (defining $N_\infty := \exists x : \emptyset.\, N_x$ and deriving proofs of $N_\infty \vdash N_\infty$ representing $n \mapsto 2n$ and $n \mapsto 2^n$ via linear iteration), Dal Lago and Hofmann pose the exact expressiveness question relative to second-order intuitionistic logic $\mathrm{LJ}$ (Figure 2, p. 10).

**Open question (§2.9, p. 14, verbatim):**

> *"It is not clear whether unbounded existential quantification would be sufficient to embed the whole of second order intuitionistic logic into QBAL."*

## Initial Screening Notes

- See [notes/novelty-scout-1.md](notes/novelty-scout-1.md) for 5-way local dedup (`0` siblings), `novelty_grep.py`, `isitsolved`, OpenAlex (`24` citations, `23` listed), `OCv2` (`10`), and web prior-art checks (`0` prior solutions found).
- See [notes/flash-second-look-scout-1.md](notes/flash-second-look-scout-1.md) for initial proof-theoretic analysis (`HARD` — crisp `16.0y` proof-theory target analyzing `†A := ∃x:∅. !_{y<x+1} A`, why `N_∞` gives towers via linear iteration yet `L∃x`/`P!`/`X` obstruct naive Girard translation of `LJ`).

## Resolution (`#420`, Milestone, reported `2026-12-30`)

- **Outcome:** `disproved` (**NO** — exact characterization **$\mathrm{QBAL}_\exists \equiv \mathrm{PR}$**): adding unbounded existential quantification $\exists x : \emptyset.\, A$ to $\mathrm{QBAL}$ yields exactly the primitive recursive functions (`Theorem 1`: soundness in $\mathcal{E}^{K+3}$ / $F_{K+2}$ via stratified affine-dispatcher realizability; `Theorem 2`: completeness via `copy` + linear-state iteration) and does **not** embed all of second-order intuitionistic logic $\mathrm{LJ}$ / $\mathrm{G2i}$ under non-vacuous computational decoding (`Theorem 3`: System F Ackermann diagonal $A_n(n)$ and 1-bit non-PR diagonal predicate $D(n)$).
- **Formal sharpness caveat (`Proposition 4`):** Without computational non-vacuity, using the unsatisfiable constraint $C_\bot = \{1 \le 0\}$ ($\mathcal{V}_{C_\bot} = \emptyset$), plain polytime $\mathrm{QBAL}$ itself already admits a strongly compositional, $\llbracket\cdot\rrbracket$- and $\mathrm{forget}$-preserving encoding $A^* := \forall x : \{1 \le 0\}.\, !_{z < 0} A^\flat$ of every $\mathrm{G2i}$ proof (vacuously realized, admitting no $\mathrm{QBAL}_\exists$ decoder to $\mathbb{N}_\infty$ or $\mathbf{Bool}$).
- **Label:** `written proof, internally audited` *(this is not external peer review and not formalized in Lean 4).*
- **Promoted files & audit receipts:**
  - Proof: [`PROOF.md`](PROOF.md) (verbatim from `notes/attack-3-proof.md`, SHA-256 `8686aaeed49cddc4266a3f0cfbfdde261279c04b505928a3bf5923ea441feea3`)
  - Verifier: [`verify.py`](verify.py) (verbatim from `notes/attack-3-verify.py`, SHA-256 `2e9a40d11ad559f08dd994b18640fb49fc84b411930ee916cb1e9f8ba340d099`; command `.venv/bin/python -B -W error -u targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/verify.py`, exit `0`, `ALL_CHECKS_PASSED`)
  - Consolidated audit: [`AUDIT.md`](AUDIT.md) (SHA-256 `585f536a2409ba313790dd472f75446e2396eb5827b0b7bb7491046dd416ec73`; records `N1–N3` & independent 3-level stress test)
  - Internal audit: blind Pro `audit-2` **R1 PASS** ([`notes/audit-2-r1.md`](notes/audit-2-r1.md), `0556e3465d9cb61ab0ac785269f7d8f886ffc5b2663c29b9057c19b5be8b9c3f`, `0` blocking, `3` minor nits `N1–N3`)
  - Novelty: G2 `watch-1` `CLEAR` ([`notes/watch-1-g2.md`](notes/watch-1-g2.md), `60cd2e0e35ae9853826439876dbc7503c2365e3ca23581031c579d34fc29db4d`); G3 `watch-2` `PASS/CLEAR` ([`notes/watch-2-g3.md`](notes/watch-2-g3.md), `a1413155d3d49ab9a94a421b72c808f95f1f42eaf7c7c4ada0ed1ebcfb56233d`, `20/20` *LMCS*+*TLCA* citers resolved)
- **Scope and Non-Claims:** Not external peer review and not formalized in Lean 4.
