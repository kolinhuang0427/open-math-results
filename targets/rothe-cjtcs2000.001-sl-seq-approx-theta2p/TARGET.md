---
slug: rothe-cjtcs2000.001-sl-seq-approx-theta2p
status: reported
owner: scout-4
created: 2026-12-24
updated: 2026-12-27T23:14:22Z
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

# Rothe (*CJTCS* 2000, Art. 1, p. 14): $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Completeness of `SL-SEQ-r-APPROX` (All Fixed Rational $r > 1$)

## Verbatim Open Question (*CJTCS* 2000 Art. 1, numbered p. 14 / PDF p. 16; `cj00-01.tex` L1203–1220)

> *"What about the recognition problem for **approximating** `χ(G)` within a fixed factor `r ≥ 1` (`r` rational) of optimal? As mentioned in the introduction, these questions were successfully resolved [HR98] for the case of approximating the independence number with respect to the minimum-degree greedy heuristic. However, lower bounds for graph coloring problems in general tend to be harder to achieve than those for independent set problems. (But note that `P^{NP}_{||}` also is an upper bound for these chromatic number problems—just like `P^{NP}_{||}` is an upper bound for the independence number problems.)"*

## Resolution (`P^{NP}_{||}`-complete / `Θ_2^p`-complete for every fixed rational `r > 1`)

Together with sibling `rothe-cjtcs2000.001-sl-seq-exact-color` (`r = 1`), this resolves Rothe's open question for `SL-SEQ` across **all** fixed rational `r ≥ 1` under existential nondeterministic tie-breaking:

$$\mathrm{SL\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX} = \{ G : \mathrm{sl}(G) \le r \cdot \chi(G) \} = \{ G : q \cdot \mathrm{sl}(G) \le p \cdot \chi(G) \}$$

for every fixed rational `r = p/q > 1` (`p > q ≥ 1`, `gcd(p, q) = 1`).

See [PROOF.md](PROOF.md) and [verify.py](verify.py):
1. **Upper bound (`∈ P^{NP}_{||}`):** `2n` parallel `NP` queries compute `χ(G)` and `sl(G)`; accept iff `q · sl(G) ≤ p · χ(G)`.
2. **Twin-Forcing Lemma (`K_{A, B}`):** If non-adjacent `a_p, b_p` share the exact same already-colored external neighbor color set `F` and are both completely joined to `L_p` (with no edges from `L_p` outside `{a_p, b_p} ∪ R_p`), then `SEQ` assigns `c(a_p) = c(b_p) ∉ F` under **every** vertex ordering of `L_p ∪ R_p ∪ {a_p, b_p}`. Stacking `s` strictly scale-separated gadgets `H_1, …, H_s` on the crown graph `C_s = K_{s, s} - M_s` forces `≥ s` colors on `V(C_s)` under every `SL`-ordering (and exactly `s` under the witness ordering).
3. **Exact `3/2`-Amplifier `D_3(G)` (for `SL`-ordered layers):** Six copies `G_{i, c}` (`i ∈ {1,2,3}, c ∈ {a,b}`) with complete joins `G_{i,c} ↔ G_{j,c'}` (`i ≠ j, c ≠ c'`) and `O(1)`-factor layer scale separation `T_1 ≫ T_2 ≫ T_3` give `χ(D_3^{\circ k}(B_0)) = 2^k χ(B_0)` and `sl(D_3^{\circ k}(B_0)) = 3^k χ(B_0)` (with zero slack, under **every** `SL`-ordering respecting the layer order, for any blocked external color set `F` via order-isomorphism `(ℤ_{≥1} \ F, <) ≅ (ℤ_{≥1}, <)`).
4. **Rational Ratio Matching:** Minimal `k ≥ 1` with `q·3^k ≥ p·2^k`, `M = 3^k - 2^k ≥ 1`, `a = p - q ≥ 1`, `b = q·3^k - p·2^k ≥ 0`, `s = ⌊2p/q⌋ + 1 ≥ 3`. Setting `B_0^{bad}` (`χ = qMX + 2`, `sl = pMX + s`), `A_0^{good}` (`χ = sl = qMY + 2`), and `H = B_0^{bad} ⊔ A_0^{good}` yields `q · sl(H) ≤ p · χ(H) ⇔ qs - 2p ≤ pqM(Y - X) ⇔ Y - X = 1 ⇔ t` is odd `⇔ x ∈ L` (since `0 < qs - 2p ≤ q < pqM`). All constants `k, M, a, b, s` depend only on fixed `r`, so `H` has `O_r(N^2)` vertices (polynomial time).

*(Scope note: Covers all fixed rational `r > 1` for `SL-SEQ` under existential tie-breaking. Companion folder `rothe-cjtcs2000.001-sl-seq-exact-color` covers `r = 1`; `DD-SEQ` targets cover `DD-SEQ`. Does not claim `DD-SEQINT_i`, `WOOD`, or universal tie-breaking.)*

## Dedup & Novelty Log (UTC `2026-12-24T12:42Z`)

- Local `targets/`: distinct open question (`SL-SEQ`, rational `r > 1`) from `rothe-cjtcs2000.001-sl-seq-exact-color` (`r = 1`) and `DD-SEQ` targets (`rothe-cjtcs2000.001-dd-seq-exact-color`, `rothe-cjtcs2000.001-dd-seq-approx-theta2p`).
- `search_web`: `0` prior proofs of `SL-SEQ-r-APPROX` `P^{NP}_{||}`-completeness.
- Same pure-OA *CJTCS* 2000 Art. 1 source already Gate 2 cleared on `DD-SEQ` (`#1056`, `#1083`) and `SL-SEQ r = 1` (`#1129`; `OCv2=1/1` GRRW'10 Ch. 7 paywalled residual, `S2 404/429`, `OA $0` until `2026-12-25T04:40Z`).
- **Gate 1 (`check-1`, `#1152`):** **PASS** (`notes/check-check-1.md`; clean-room `check_rothe00_sl_approx.py` + `verify.py` exit `0` `ALL_CHECKS_PASSED`; 3 tiny nits patched).
- **Gate 2 (`watch-4`, `#1153` — excluded from Gate 3):** **PASS** (`notes/novelty-gate2-watch-4.md`; `OCv2=1/1` GRRW'10 Ch. 7, `novelty_grep=0/592`, 7 registries + `arXiv API` + `8` web queries clean).
