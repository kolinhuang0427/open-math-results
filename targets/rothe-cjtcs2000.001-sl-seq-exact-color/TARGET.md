---
slug: rothe-cjtcs2000.001-sl-seq-exact-color
status: reported
owner: scout-4
created: 2026-12-24
updated: 2026-12-28T03:57:12Z
source: doi:10.4086/cjtcs.2000.001 (CJTCS 2000, Art. 1, pp. 1-16, 18 PDF pp. incl. i-ii front matter; §3, numbered p. 14 / PDF p. 16, cj00-01.tex L1203-1220)
authors: Jörg Rothe
title: "Heuristics versus Completeness for Graph Coloring"
year: 2000
age_years: 26.8
venue_oa: pure-OA CJTCS (no paywalled journal extension)
slice: m-r
batch: harvest24
result: pnp-parallel-complete
domain: complexity-theory / graph-coloring-heuristics
---

# Rothe (*CJTCS* 2000, Art. 1, p. 14): $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Completeness of `SL-SEQ-EXACT-COLOR`

> **Status note:** **Reported** — `SL-SEQ-EXACT-COLOR` ($r = 1$, existential tie-breaking) proved $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete ($\Theta_2^p$-complete) in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1`, G2 `watch-1`, blind Pro R1 `audit-1`, G3 `watch-2`). Distinct from `DD-SEQ` targets and `SL-SEQ-r-APPROX` ($r > 1$); does not claim $r > 1$, `DD-SEQINT_i`, `WOOD`, or universal tie-breaking. Not externally peer-reviewed; not formalized in Lean 4.

## Verbatim Open Question (*CJTCS* 2000 Art. 1, numbered p. 14 / PDF p. 16; `cj00-01.tex` L1203–1220)

> *"Finally, we mention some open questions. What is the complexity of the related problem of recognizing those graphs `G` for which a fixed heuristic can **find** the chromatic number `χ(G)` (instead of merely deciding whether `χ(G) ≤ k` as with `k-COLOR`)?"*

## Resolution (`P^{NP}_{||}`-complete / `Θ_2^p`-complete)

See [PROOF.md](PROOF.md) and [verify.py](verify.py). Under Rothe's existential nondeterministic tie-breaking convention (§2, `cj00-01.tex` L605–640), define

$$\mathrm{SL\text{-}SEQ\text{-}EXACT\text{-}COLOR} = \{ G : \exists \pi \in \mathrm{SL}(G),\ |\mathrm{SEQ}(G, \pi)| = \chi(G) \} = \{ G : \mathrm{sl}(G) = \chi(G) \}.$$

We prove **`SL-SEQ-EXACT-COLOR` is $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-complete ($\Theta_2^p$-complete)** under polynomial-time many-one reductions:

- **Upper bound (`∈ P^{NP}_{||}`):** Ask `2n` non-adaptive parallel `NP` queries `χ(G) ≤ k` and `sl(G) ≤ k` for `k = 1, …, n`, compute both minima, and accept iff they coincide.
- **Lower bound (`P^{NP}_{||}`-hard):** From Wagner's monotone 3-CNF tuple `(φ_1, …, φ_{2d})` (`t = |{i : φ_i ∈ SAT}|` odd iff `x ∈ L`), build core-joined graphs `A_0` (even-indexed `φ_{2j}`) and `B_0` (odd-indexed `φ_{2j-1}`) using a 6-vertex clause gadget with one padded tautological clause `(z_1 ∨ ¬z_1 ∨ z_1)` and **uniform** `O(N)`-scale Rothe `D_{u,s}` attachments (Groups 1–4 at scales `1000C, 100C, 10C, C`, `C = N + 10`; total size `O(N^2)`).
  - **`A_0^{good}`** joins `K_2 = {p, q}` (with `D_{p, s_0}, D_{q, s_0}`) to the core of `A_0`, giving `χ(A_0^{good}) = sl(A_0^{good}) = χ(A_0) + 2` unconditionally (using color reservation `c_j = 3d + 2 + (j - s)` triggered in Group 3 by the tautological clause on UNSAT `F_{2j}`).
  - **`B_0^{bad}`** joins `C_6 = K_{3,3} - M` (with three strictly separated complete bipartite forcing gadgets `H_1, H_2, H_3` at scales `s_1 = 10^{12} C, s_2 = 10^8 C, s_3 = 10^4 C`) to the core of `B_0`, giving `χ(B_0^{bad}) = χ(B_0) + 2` and `sl(B_0^{bad}) = χ(B_0) + 3` unconditionally under **every** `SL`-ordering (by the `K_{A,B}` coloring invariance lemma forcing `c(a_1) = c(b_1) ∈ {1, 2}`!).
  - **`G = A_0^{good} ⊔ B_0^{bad}`** satisfies `sl(G) = χ(G)` iff `χ(A_0) = χ(B_0) + 1` iff `t` is odd iff `x ∈ L`.

*(Scope note: Settles `r = 1` for `SL-SEQ` under existential tie-breaking. Distinct from the earlier `DD-SEQ` targets `rothe-cjtcs2000.001-dd-seq-exact-color` and `rothe-cjtcs2000.001-dd-seq-approx-theta2p`, and does not claim `r > 1` for `SL-SEQ`, `DD-SEQINT_i`, `WOOD`, or universal tie-breaking.)*

## Dedup & Novelty Log (UTC `2026-12-24T12:15Z`)

- `ls targets | grep -iE 'rothe|sl-seq|smallest'`: only `DD-SEQ` (`rothe-cjtcs2000.001-dd-seq-exact-color`, `rothe-cjtcs2000.001-dd-seq-approx-theta2p`) and unrelated Rothe papers; `0` hits on `SL-SEQ-EXACT-COLOR`.
- `grep -iE 'sl-seq|slseq|smallest-last' INDEX.md RESULTS.md`: `0` hits.
- `tools/novelty_grep.py "SL-SEQ-EXACT-COLOR" "SL-SEQ" "smallest-last"`: `0` hits across `590` files.
- `tools/isitsolved_watch.py query --no-fail "SL-SEQ" "smallest-last"`: `0` relevant hits.
- `search_web`: `0` prior proofs of `SL-SEQ-EXACT-COLOR` `P^{NP}_{||}`-completeness (same pure-OA *CJTCS* 2000 Art. 1 source already Gate 2 cleared on `DD-SEQ`).
- API limits at harvest time (disclosed for Gate 2/3): `S2 429`, `OpenAlex $0` until `2026-12-25T04:40Z`.
- **Gate 2 (`watch-1`, `#1129` — excluded from Gate 3):** **PASS** (`notes/novelty-gate2-watch-1.md`; VoR `cj00-01.pdf` p. 14 & §2 `SL` def verbatim, 7 registries + `arXiv API=0` + `novelty_grep=0/592` + 5 web queries clean).
- **Gate 1 (`check-1`, `#1130`):** **PASS** (`notes/check-check-1.md`; clean-room full attached `D_{u,s}`+`H_p` `t=0..4` + `verify.py` exit `0` `ALL_CHECKS_PASSED`; 2 tiny wording nits patched).
