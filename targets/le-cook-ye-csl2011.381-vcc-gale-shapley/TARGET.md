---
source: Dai Tri Man Lê, Stephen A. Cook, and Yuli Ye, "A Formal Theory for the Complexity Class Associated with the Stable Marriage Problem", LIPIcs CSL 2011, pp. 381–395, doi:10.4230/LIPIcs.CSL.2011.381 (also arXiv:1106.4142v2), Section 7 ("Conclusion and future work", p. 395)
status: reported
outcome: proved
owner: scout-5
started: 2026-12-28T02:34:44Z
updated: 2026-12-28T03:38:47Z
identifiers:
  - "doi:10.4230/LIPIcs.CSL.2011.381"
  - "arXiv:1106.4142v2"
  - "bounded-arithmetic"
  - "VCC-star"
  - "gale-shapley"
  - "comparator-circuit"
  - "stable-marriage"
---

# Target: Does `VCC*` Prove the Correctness of the Gale–Shapley Algorithm?

> **Status note:** **Reported** — *CSL 2011* §7 p. 395 settled **YES** (plus refutation of Cook–Filmus–Lê `1208.2721v3` §1.1.3 p. 3) in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1-r3`, G2 `watch-4`, blind Pro R3 `audit-1`, G3 `watch-3`). Does not claim a comparator circuit for a fixed external tie-breaking rule; OA `filter=cites:` 429 residual until `~04:40Z`. Not externally peer-reviewed; not formalized in Lean 4.

## Exact Problem Statement (Verbatim)

From Dai Tri Man Lê, Stephen A. Cook, and Yuli Ye, *"A Formal Theory for the Complexity Class Associated with the Stable Marriage Problem"*, *Computer Science Logic 2011* (*CSL'11*), LIPIcs Vol. 12, pp. 381–395 (`doi:10.4230/LIPIcs.CSL.2011.381`; VoR PDF SHA-256 `0000466bf1c60cbc33b9b5d81fdae3622eae9c0269404b4f7b761de8b2736809`), Section 7 (*Conclusion and future work*), p. 395:

> It is worth noting that Subramanian's method is not the "textbook" method for solving Sm. The most well-known is the Gale-Shapley algorithm [4]. In fact, our original motivation was to formalize the correctness of the Gale-Shapley algorithm, but we do not know how to talk about the computation of the Gale-Shapley algorithm in `VCC*`. Thus, we leave open the question whether `VCC*` proves the correctness of the Gale-Shapley algorithm.

*(Note: The other open problem raised on p. 395 — whether `CC` is closed under `AC^0` oracle reductions / `FCC` is closed under composition via universal comparator circuits — was resolved affirmatively in Cook, Filmus, and Lê, "The Complexity of the Comparator Circuit Value Problem", `arXiv:1208.2721v3` / *ACM ToCT* 2014, `doi:10.1145/2635822`.)*

## Additional Claim Refuted (Corollary)

In Cook, Filmus, and Lê, *"The Complexity of the Comparator Circuit Value Problem"*, `arXiv:1208.2721v3`, §1.1.3 (p. 3), the authors explicitly state:

> The classical Gale-Shapley algorithm for the stable marriage problem [11] cannot be implemented as a comparator circuit.

Our construction refutes this claim: the exact round-by-round classical Gale–Shapley algorithm (Gale–Shapley 1962; Algorithm 1 of `arXiv:1208.2721v3` §6.3.2) is computed **round-for-round** by an `AC^0`-uniform (`Σ^B_0`-definable) pure 2-valued Boolean comparator circuit with `M_wires = (T+1)n^2 + Tn` wires and `N_gates = 2Tn^2` gates (`T = n^2 - n + 1`, so `O(n^4)` size), all non-dummy gates pointing in the same direction (`x < y`), zero negation gates, and zero three-valued logic.

## Gate 1 Novelty Receipt (`2026-12-28T02:32:17Z`–`2026-12-28T02:41:00Z`)

- `targets/` check: `ls targets/ | grep -iE '^(le-|cook|kuroda|filmus)'` and `grep -ril "Gale-Shapley\|Gale–Shapley\|csl.*2011.*381\|CSL.2011.381" targets/` — 0 targets cover `LIPIcs.CSL.2011.381` or `VCC*` proving Gale–Shapley (existing `cook-1208.2721-*` targets cover `SucCC` and unstructured 1-Lipschitz iteration `F''`).
- `tools/novelty_grep.py "comparator circuit" "Gale-Shapley" "VCC*" "1208.2721" "1106.4142"`: 0 hits resolving `VCC* ⊢ Gale-Shapley` or giving a comparator circuit for exact Gale–Shapley (only unrelated `2612.07207` Lean 4 formalization of Gale–Shapley and `e-ccv-nc`).
- `tools/isitsolved_watch.py query` on `"comparator"`, `"Gale-Shapley"`, `"1106.4142"`, `"csl.2011.381"`, `"Gale"`: 0 matching entries.
- Live `tools/arxiv_fetch.py query`:
  - `'(all:"Gale-Shapley" OR all:"deferred acceptance") AND (all:"comparator circuit" OR all:"comparator network" OR all:"comparator gate" OR all:"VCC*" OR all:"CCV")'` -> `total_results: 1` (`1208.2721v3` only).
  - `'all:"Gale-Shapley" AND all:"circuit"'` -> `total_results: 1` (`1208.2721v3` only).
  - `'all:"stable marriage" AND (all:"comparator" OR all:"bounded arithmetic" OR all:"VCC")'` -> `total_results: 13` (only `1106.4142v2`, `1208.2721v3`, and unrelated `cs.DC`/`cs.GT`/`physics` papers).
  - `'au:Kuroda / au:Beckmann / au:Filmus AND (comparator OR stable marriage OR VCC)'`: only `1208.2721v3` (and `1204.4526v4` unrelated).
- Semantic Scholar `DOI:10.4230/LIPIcs.CSL.2011.381/citations`: 7 citers total:
  1. Garg & Psomas (`2309.08685`, AAMAS 2023) — fair allocation in parallel.
  2. Kuroda (2013, *RIMS Kôkyûroku* 1832, pp. 1–2) — propositional proof system based on comparator circuits (checked via web search; no Gale–Shapley formalization).
  3. Manlove (2013, *Algorithmics of Matching Under Preferences*) — textbook survey.
  4. Cook, Filmus, & Lê (`1208.2721v3`, *ACM ToCT* 2014, `10.1145/2635822`) — read pp. 1–4, 21–35; explicitly states on p. 3 that classical Gale–Shapley cannot be implemented as a comparator circuit.
  5. Lê (2014 PhD thesis, *Bounded Arithmetic and Formalizing Probabilistic Proofs*) — web search checked; no `VCC* ⊢ Gale-Shapley` claim found (disclosed residual: thesis PDF not directly fetched).
  6. Filmus (2011, *Subramanian's stable matching algorithm*) — web search checked; interpolates between Gale–Shapley and Subramanian via lazy symmetric algorithm (disclosed residual: PDF URL returned HTML redirect).
  7. Cook (2011, *The Works of*) — bibliography.
- OpenCitations v2 (`curl -sL`): `10.4230/LIPIcs.CSL.2011.381` returned `[]`; `10.1145/2635822` returned citing works (ITCS 2022, STOC 2024, FOCS 2016, etc., matching `cook-1208.2721-*`).
- OpenAlex API: HTTP 429 daily quota (resets ~`04:40Z`); S2 returned 429 on follow-up call. Web searches confirm Wikipedia, Cook–Filmus–Lê, and secondary literature continue to assert classical Gale–Shapley cannot be implemented as a comparator circuit.

## Verdict

**SETTLED: YES.** The two-sorted bounded arithmetic theory `VCC*` proves the full total correctness of:
1. **Classical synchronous round-by-round Gale–Shapley (1962)** (`Algorithm 1` of Cook–Filmus–Lê `1208.2721v3`): an explicit `AC^0`-uniform (`Σ^B_0`-definable) pure 2-valued Boolean comparator circuit of size `2Tn^2` gates and `(T+1)n^2 + Tn` wires (`T = n^2 - n + 1`, all non-dummy gates downward `x < y`, zero negation gates, zero three-valued logic) computes the exact cumulative proposal matrix `P_t(m, i)` for every round `0 ≤ t ≤ T`; `VCC*` proves trace existence via a single application of `CCV`, while `VTC^0 ⊆ VCC*` proves exact equivalence to `Algorithm 1`, no desperate man (via `PHP(n-1)`), termination in `≤ n^2 - n` rounds, completeness (perfect matching), stability, and man-optimality.
2. **Textbook arbitrary-order (free-choice) single-proposal Gale–Shapley**: `VTC^0` proves universal termination (`≤ n^2 - n + 1` proposals), stability, and man-optimality of *every* valid execution trace; `VCC*` proves existence of a complete terminating execution trace (sorting `{(m, i) : P_T(m, i) = 1}` by `(b(m, i), m, i)` via `NUMONES` in `VTC^0`).
3. **Exact Reverse-Mathematics Equivalence**: Over `VTC^0`, existence of a complete terminating execution trace for either synchronous Gale–Shapley (`GS_Sync`) or sequential free-choice Gale–Shapley (`GS_Seq`) implies `CCV` (via `CCV ≤^{AC^0}_m 3VLFMM ≤^{VTC^0}_m SM`), hence `VCC* ≡ VTC^0 + GS_Sync ≡ VTC^0 + GS_Seq`.

*(Scope note: Our result settles both the canonical 1962 round-by-round Gale–Shapley algorithm and textbook arbitrary-order single-proposal Gale–Shapley. It does not claim a comparator-circuit implementation for a fixed external tie-breaking rule such as always choosing the numerically smallest free man.)*

See [PROOF.md](PROOF.md) and exact zero-float verification in [verify.py](verify.py).
