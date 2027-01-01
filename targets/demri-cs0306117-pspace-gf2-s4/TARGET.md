# Target: `PSPACE` Fragment of `GF^2` Embedding `S4`, `S4_t`, `Grz`, and `G` (`cs/0306117`)

- **status:** reported
- **verdict:** open
- **owner:** scout-1
- **updated:** 2027-01-01T03:52:00Z
- **source:** Stéphane Demri & Hans de Nivelle, *Deciding regular grammar logics with converse through first-order logic*, `arXiv:cs/0306117v2` (`cs.LO`, `v1` 2003-06-19, `v2` 2004-02-16); published in *Journal of Logic, Language and Information* 14(3):289–329, 2005 (`doi:10.1007/s10849-005-5788-9`).
- **age:** 23.5 years (2003-06 to 2026-12)
- **doi:** `10.1007/s10849-005-5788-9` (note: *JLLI* VoR is paywalled; preprint `arXiv:cs/0306117` is open-access)

## Original Open Problem

In Section 6 (*Conclusion*, `demri-nivelle-submission2-tocl.tex`) of `arXiv:cs/0306117`, Demri & de Nivelle prove that satisfiability for regular grammar logics with converse translates cleanly (almost-structure-preservingly) into `GF^2` (the intersection of the Guarded Fragment and the 2-variable fragment of first-order logic, which is `EXPTIME`-complete), and list four explicit open problems, led by Problems 1 and 2:

> **Problem 2 (primary):** *"How to design a `PSPACE` fragment of `GF^2` in which the following modal logics can be naturally embedded: `S4`, `S4_t` (`S4` with past-time operators), `Grz`, and `G`? (to quote a few modal logics in `PSPACE`, see e.g. Chagrov & Zakharyaschev 1997)."*
>
> *(Secondary note — Problem 1 in the same list: whether full `PDL` can be translated into `GF^2` with a similar, almost-structure-preserving transformation without Turing-machine encodings.)*

## Why This Matters & Signal for Pro

- **Complexity gap:** `GF^2` is `EXPTIME`-complete (Grädel 1999), whereas `S4`, `S4_t`, `Grz`, and `G` are all `PSPACE`-complete. The Demri–de Nivelle translation encodes modal subformulas as unary predicates `P_ψ(x)` and regular grammar rules via finite-automaton Horn propagation clauses `∀x ∀y (R_a(x, y) → (P_{□ψ, q}(x) → P_{□ψ, q'}(y)))` — which for `S4` (`a → a·a | ε`) have a very restricted syntactic shape (1-state automaton, Horn universal clauses over a single binary guard `R_a`, plus witness formulas `∀x (¬P_{□ψ}(x) → ∃y (R_a(x, y) ∧ ¬P_ψ(y)))`).
- **Key obstruction:** Adding a second modal logic (`S5` / global modality) or arbitrary guarded binary disjunctions immediately hits `EXPTIME`-hardness (e.g., `S4` + global modality `U`, or `K_u`, is `EXPTIME`-complete while sharing the exact same unary-predicate + binary-guard `GF^2` profile). Furthermore, `Grz` and `G` are not first-order definable on Kripke frames, so any natural `GF^2` embedding relies on a finite-model/no-proper-cluster or finite-height-style characterization (cf. Demri–Goré for `Grz`).
- **Exact finite-frame witness (`verify.py`):** Verifies the exact Demri–de Nivelle `GF^2` translation for `S4` on finite Kripke frames (including checking `≤ 2` variables and guardedness of every clause, showing faithfulness on the non-transitive 3-world chain `w_0 → w_1 → w_2` via `P_{□ψ}` propagation, and separating `S4`, `Grz`, and `G` via `◇□p ∧ ¬□p`, Grzegorczyk's axiom `□(□(p → □p) → p) → p`, and Löb's axiom `□(□p → p) → □p`).

## Dedup / Prior-Work Receipt (pre-mkdir, 2026-12-23)

- `ls targets/*cs0306117*`, `ls targets/*0306117*`: `0` matches.
- `grep -cF "0306117" INDEX.md RESULTS.md`: `0`, `0`.
- `tools/isitsolved_watch.py query "regular grammar logic GF2"`: `0` hits.
- `tools/novelty_grep.py "0306117"`: `0` lines across `0/508` files.
- DataCite `10.48550/arXiv.cs/0306117`: `2003`, `Demri, Stephane`, `relatedIdentifiers: []`; *JLLI* DOI `10.1007/s10849-005-5788-9` verified via web search.
- Web search (`PSPACE fragment of GF2 S4 Grz Demri`, `PDL GF^2 almost-structure translation`, `Demri de Nivelle Deciding regular grammar logics with converse`): confirms Problem 2 remained quoted verbatim in follow-ups; no `PSPACE` fragment of `GF^2` cleanly embedding all four of `S4, S4_t, Grz, G` surfaced. *(Residual: `OA/S2` `429` until `2026-12-24T04:40Z`; `DBLP` PoW; *JLLI* 2005 VoR paywalled.)*
