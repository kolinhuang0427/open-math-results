---
slug: rothe-cjtcs2000.001-wood-exact-color
status: reported
reported_utc: 2026-12-29T04:22:27Z
owner: scout-4
created: 2026-12-24
updated: 2026-12-24
source: doi:10.4086/cjtcs.2000.001 (CJTCS 2000, Art. 1, pp. 1-16, 18 PDF pp. incl. i-ii front matter; §3, numbered p. 14 / PDF p. 16, cj00-01.tex L1203-1220)
authors: Jörg Rothe
title: "Heuristics versus Completeness for Graph Coloring"
year: 2000
age_years: 26.8
venue_oa: pure-OA CJTCS (no paywalled journal extension)
slice: m-r
batch: harvest25
result: pnp-parallel-complete
domain: complexity-theory / graph-coloring-heuristics
---

# Rothe (*CJTCS* 2000, Art. 1, p. 14): $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Completeness of `WOOD-EXACT-COLOR`

## Verbatim Open Question (*CJTCS* 2000 Art. 1, numbered p. 14 / PDF p. 16; `cj00-01.tex` L1203–1220)

> *"Finally, we mention some open questions. What is the complexity of the related problem of recognizing those graphs `G` for which a fixed heuristic can **find** the chromatic number `χ(G)` (instead of merely deciding whether `χ(G) ≤ k` as with `k-COLOR`)?"*

## Resolution (`P^{NP}_{||}`-complete / `Θ_2^p`-complete)

See [PROOF.md](PROOF.md) and [verify.py](verify.py). Under Rothe's existential nondeterministic tie-breaking convention (§3, `cj00-01.tex` L1091–1150), define

$$\mathrm{WOOD\text{-}EXACT\text{-}COLOR} = \{ G : \mathrm{wood}(G) = \chi(G) \},$$

where `wood(G)` is the minimum number of colors produced by any valid run of Wood's two-stage similarity + `DD-SEQ` algorithm `WOOD` on `G`.

We prove **`WOOD-EXACT-COLOR` is $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete ($\Theta_2^p$-complete)** under polynomial-time many-one reductions:

- **Upper bound (`∈ P^{NP}_{||}`):** Ask `2n` non-adaptive parallel `NP` queries `χ(G) ≤ k` and `wood(G) ≤ k` for `k = 1, …, n` (checking a non-increasing `sim`-order of vertex pairs + Stage 2 `DD`-order runs in `O(n^3)` time), and accept iff `wood(G) = χ(G)`.
- **Lower bound (`P^{NP}_{||}`-hard):** From Wagner's monotone 3-CNF tuple `(φ_1, …, φ_{2d})` (`t = |{i : φ_i ∈ SAT}|` odd iff `x ∈ L`) and Lemma 4 graphs `G_1, …, G_{2d}`, set `A_1 = (⊕ G_{2j}) ⊕ K_2` and `B_0 = ⊕ G_{2j-1}` (with `χ(A_1) = χ(B_0) + 3` if `t` odd, `χ(B_0) + 2` if `t` even), and set `s_A = s_B = |V(A_1)| + |V(B_0)| + 20`, `s_3 = s_B + 100`, `s_2 = s_3 + 100`, `s_1 = s_2 + 100`:
  - **`A_0^{good}`:** Rothe's twin construction `H(A_1)` adding twins `v'` and `s_A` degree-2 vertices `x_{v, k}` (`sim(v, v') = s_A`) for each `v ∈ V(A_1)`. Satisfies `χ(A_0^{good}) = χ(A_1) = χ(A_0) + 2`.
  - **`B_0^{bad}`:** Join `C_6 = K_{3,3} - M` to `B_0`, attach `s_i` degree-2 vertices `z_{i, k}` between each non-adjacent pair `{a_i, b_i}` (`sim(a_1, b_1) > sim(a_2, b_2) > sim(a_3, b_3) > s_B`), and attach twins `v'` + `s_B` degree-2 vertices `x_{v, k}` to each `v ∈ V(B_0)`. Satisfies `χ(B_0^{bad}) = χ(B_0) + 2`, while **every** run of `WOOD` starts with `{a_1, b_1} → 1`, `{a_2, b_2} → 2`, `{a_3, b_3} → 3`, forbidding `{1, 2, 3}` on all of `B_0`.
  - **`G = A_0^{good} ⊔ B_0^{bad}`** has `χ(G) = max(χ(A_0) + 2, χ(B_0) + 2)` and `wood(G) = max(χ(A_0) + 2, χ(B_0) + 3)` (all degree-2 `x_{v,k}, z_{i,k}` are skipped in Stage 1 since `deg = 2 < 3 ≤ c` and colored in `{1, 2}` by Stage 2 `DD-SEQ`), so `wood(G) = χ(G)` iff `t` is odd iff `x ∈ L`. Total size `O(N^2)`.

*(Scope note: Covers `r = 1` for `WOOD` under existential tie-breaking. Distinct heuristic from `DD-SEQ` and `SL-SEQ` siblings; does not claim `WOOD` `r > 1`, `DD-SEQINT_i`, `SL-SEQINT_i`, or universal tie-breaking.)*

## Dedup & Novelty Log (UTC `2026-12-24T12:44Z`)

- Local `targets/`: distinct heuristic (`WOOD`, `r = 1`) from `DD-SEQ` and `SL-SEQ` siblings; `0` hits on `WOOD-EXACT-COLOR`.
- `search_web`: `0` prior proofs of `WOOD-EXACT-COLOR` `P^{NP}_{||}`-completeness.
- Same pure-OA *CJTCS* 2000 Art. 1 source already Gate 2 cleared on `DD-SEQ` (`#1056`, `#1083`), `SL-SEQ r = 1` (`#1129`), and `SL-SEQ r > 1` (`#1153`; `OCv2=1/1` GRRW'10 Ch. 7 paywalled residual, `S2 404/429`, `OA $0` until `2026-12-25T04:40Z`).
- **Gate 1 (`check-1`, `#1155`):** **PASS** (`notes/check-check-1.md`; clean-room exact `(20, 100)` `n=930, 972` + `C_5` + adversarial ties ok; `verify.py` exit `0`, `ALL_CHECKS_PASSED`; 2 tiny nits patched).
- **Gate 2 (`watch-1`, `#1156` — excluded from Gate 3):** **PASS** (`notes/novelty-gate2-watch-1.md`; VoR `cj00-01.pdf` p. 14 & §3 `WOOD` def verbatim, 7 registries + `arXiv API=0` + `novelty_grep=0/592` + 5 web queries clean).
