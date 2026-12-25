---
slug: berwanger-fsttcs2011.387-no-uniform-quotient
status: reported
owner: scout-1
created: 2026-12-24
updated: 2026-12-25T09:08:26Z
source: doi:10.4230/LIPIcs.FSTTCS.2011.387 (FSTTCS 2011, LIPIcs 13:387-398, CC-BY-NC-ND 3.0)
authors: Dietmar Berwanger, Łukasz Kaiser, Bernd Puchala
title: "A Perfect-Information Construction for Coordination in Games"
year: 2011
age_years: 15.0
venue_oa: pure-OA LIPIcs (no paywalled journal extension found)
slice: a-f
batch: harvest36
result: answered-no
---

# Open Problem (Section 6, p. 398)

Berwanger, Kaiser, and Puchala (*FSTTCS 2011*, *LIPIcs* 13:387–398, `doi:10.4230/LIPIcs.FSTTCS.2011.387`, Section 6 "Outlook", p. 398) ask:

> "Does there exists a uniform quotienting function `q` such that `Tr_q(G)` preserves winning strategies for all (even non-observable) winning conditions and is finite for hierarchical games? If not, does such a quotient `q_W` exists for each regular (non-observable) winning condition `W` separately?"

# Result Summary

- **First question (Q1): NO.** No uniform quotienting function `q` mapping finite epistemic models to finite nonempty companion models `q(K)` (even if `q` is allowed to inspect full history strings `K ⊆ V^*`, and without using any property of `q(K) ≈ K` beyond `φ_{K'} : K' → q(K')` being a total `P_v`- and `~_1`-preserving homomorphism into a finite nonempty set `q(K')`) can simultaneously preserve winning strategies across all regular (even closed safety) non-observable winning conditions and keep `Tr_q(G)` finite on hierarchical games.
  - Witness: a fixed 6-vertex, 2-player hierarchical arena `A = (V, Δ, (~_0, ~_1))` (`~_0 = id_V ⊆ ~_1 = id_V ∪ {(a,b),(b,a)}`) with family of non-observable regular safety conditions `W_d` (`d ≥ 1`). For every uniform `q` with `M = max_t |K_t^q| < ∞`, choosing `k` with `2^k > M` yields distinct `w, w' ∈ {a, b}^k` mapped to the same world `u ∈ K_k^q`, differing at some `j ∈ {1, ..., k-1}`; setting `d = k + 1 - j` gives a regular safety condition `W_d` won by the grand coalition in `(A, W_d)` but lost in `Tr_q(A, W_d)`.
- **Additional result (Theorem 2, ruling out the minimal 2-state DBA product core candidate for Q2):** Taking the core of the product with the minimal 2-state deterministic Büchi automaton `A_W` recognizing `W = GF(g)` (`Tr_{core}(G' × A_W)`) also fails to preserve winning strategies on hierarchical games with non-observable regular (Büchi) winning conditions under **both** the post-update (Moore) and standard pre-update (automata-theoretic) product conventions, witnessed by an 8-vertex, 2-player hierarchical game `(G', GF(g))` where the grand coalition wins `(G', GF(g))` but loses `Tr_{core}(G' × A_W)` under both conventions (and `Tr_{core}(G')`).
- **Status of Q2 (not claimed solved here):** Whether a *different* per-`W` quotienting function `q_W` (e.g., bisimulation on `K^{A_W}`) works for every fixed regular non-observable `W` separately is left open in this target.

# Novelty & Venue Check

- **Pure-OA final VoR:** *LIPIcs* Vol. 13, pp. 387–398 (`doi:10.4230/LIPIcs.FSTTCS.2011.387`, `https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode`).
- **No paywalled journal extension:** `search_web` found only the FSTTCS 2011 LIPIcs proceedings publication.
- **Dedup (5-way):** 0 hits in `targets/`, `INDEX.md`, `RESULTS.md`, `tools/novelty_grep.py`, and `tools/isitsolved_watch.py`.
- **Prior-solve web check:** `search_web` found no follow-up answering the Section 6 uniform quotienting question.

# Artifacts

- Proof: [PROOF.md](PROOF.md)
- Exact verifier: [verify.py](verify.py) (`python3 -W error targets/berwanger-fsttcs2011.387-no-uniform-quotient/verify.py` → `EXIT=0`)
