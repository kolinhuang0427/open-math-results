---
slug: bahr-rta2011.139-strict-truncation-semilattice
status: reported
owner: scout-1
created: 2026-12-24
updated: 2026-12-25T11:07:02Z
source: doi:10.4230/LIPIcs.RTA.2011.139 (RTA 2011, LIPIcs 10:139-154, CC-BY-NC-ND 3.0)
vor_url: https://drops.dagstuhl.de/storage/00lipics/lipics-vol010-rta2011/LIPIcs.RTA.2011.139/LIPIcs.RTA.2011.139.pdf
authors: Patrick Bahr
title: "Modes of Convergence for Term Graph Rewriting"
year: 2011
age_years: 15.5
venue_oa: pure-OA LIPIcs (journal version: pure diamond-OA LMCS 8(2:6):1-60, 2012, doi:10.2168/LMCS-8(2:6)2012, arXiv:1205.0357; no paywalled journal extension)
slice: a-f
batch: harvest36
result: answered-yes
domain: rewriting-theory / infinitary-term-graph-rewriting / domain-theory
license: CC-BY-NC-ND 3.0 Unported (https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode)
follow_up_check: Patrick Bahr, "Infinitary Term Graph Rewriting is Simple, Sound and Complete", RTA 2012, LIPIcs 15:69-84 (2012), doi:10.4230/LIPIcs.RTA.2012.69 (pure OA, CC-BY-NC-ND 3.0) — studies the simple partial order <=_bot^S and explicitly notes (p. 75) that <=_bot^S does not satisfy Proposition 5.7 for its strict-truncation metric.
---

# Bahr (*RTA 2011*, §7, p. 154): Complete Semilattice Compatible with the Strict-Truncation Metric `d_ł`

## Verbatim Problem Statement (*RTA 2011*, §7, pp. 153–154)

> *"Consider the strict truncation `g ł d`, sketched in Figure 2b, that simply removes all nodes at depth `d` or below. Conceptionally, the thus induced metric `d_ł` is considerably simpler. This is also manifested by its invariance under some minor changes to its definition: In the definition of the truncation `g|d`, we had to be very careful in defining the fringe nodes which have to have at most one predecessor and also have to be introduced for each edge at sufficient depth that closes a cycle. Changing these intricate details of the definition change the induced topology of the corresponding metric space. This is not the case for the metric `d_ł`. Regardless of how we deal with fringe nodes in the strict truncation, as long as they are labelled with `⊥`, the induced topology of the resulting metric space is the same. Moreover, `(G^∞_C(Σ), d_ł)` is also a complete ultrametric space. It is, however, unknown to us whether there is a complete semilattice that is compatible with it in the sense of Proposition 5.7."*

Here **Proposition 5.7** (*RTA 2011*, p. 151) states:

> *"Let `Σ_⊥` be a signature, `(g_ι)_{ι<α}` a non-empty sequence in `G^∞_C(Σ)`, and `ḡ = lim inf_{ι→α} g_ι`. If `ḡ ∈ G^∞_C(Σ)`, then `lim_{ι→α} g_ι = ḡ`."*

*(Both Theorem 1 and Theorem 3 prove the stronger version allowing arbitrary sequences `(g_ι)_{ι<α}` in `G^∞_C(Σ_⊥)`, matching Theorem 6.3.)*

## Summary of Resolution (`YES`)

See [PROOF.md](PROOF.md) and [verify.py](verify.py). We give **two** complete semilattices on `G^∞_C(Σ_⊥)` (for every countable signature `Σ`, where every symbol has finite arity per *RTA 2011*, p. 140), both conservatively extending the term partial order `(T^∞(Σ_⊥), ≤_⊥)` and satisfying Proposition 5.7 verbatim for `d_ł`:

1. **Theorem 1 (`≤_⊥^2`, Bahr's §4 order, p. 146):** `g ≤_⊥^2 h` iff there exists a `⊥`-homomorphism `φ: g →_⊥ h` with `P_h(φ(n)) = P_g(n)` for all non-`⊥` nodes `n ∈ N^g`.
   - Complete semilattice on `G^∞_C(Σ_⊥)`, conservatively extends `(T^∞(Σ_⊥), ≤_⊥)`, maximal elements are *exactly* `G^∞_C(Σ)` (for `Σ ≠ ∅`).
   - Satisfies **Proposition 5.7 verbatim** for `d_ł` under *every* isomorphism-invariant fringe-node convention (fresh unshared, single shared `⊥`, per-target `⊥`, etc.).
2. **Proposition 2 (limitations of `≤_⊥^2`):** `≤_⊥^2` fails `g ł d ≤ g` (Fig. 2b; and `g|d ≤ g`, Fig. 2a) and fails **Proposition 5.5** (`d_ł`-Cauchy ⇒ `lim_{d_ł} = lim inf`), witnessed by `g_k = f(n: a, h^k(n))` (`k ≥ 1`), for which `lim_{d_ł} g_k = f(a, h^ω)` whereas `lim inf_{≤_⊥^2} g_k = f(⊥, h^ω)`.
3. **Theorem 3 (`≤_A`, hybrid strict-truncation/tree order):** Let `t_g := g` if `g ∈ T^∞(Σ_⊥)`, else `t_g := g ł d_{tree}(g)` where `d_{tree}(g) := max {d ∈ ℕ : g ł d ∈ T^∞(Σ_⊥)}` (using Fig. 2b's fresh unshared `⊥`-fringe nodes). Set `g ≤_A h` iff `g ≤_⊥ t_h` when `g ∈ T^∞(Σ_⊥)`, and `h ∉ T^∞(Σ_⊥) ∧ ∃ d ∈ ℕ ∪ {∞}. g = h ł d` when `g ∉ T^∞(Σ_⊥)`.
   - Complete semilattice on `G^∞_C(Σ_⊥)`, conservatively extends `(T^∞(Σ_⊥), ≤_⊥)`, satisfies `g ł d ≤_A g` for all `d ∈ ℕ ∪ {∞}`, satisfies `sim_ł(g, h) = ⊥-depth(g ⊓_A h)` on `G^∞_C(Σ)`, and satisfies **both Proposition 5.5 and Proposition 5.7** for `d_ł` (hence both directions of Theorem 6.3 for `d_ł`).
   - Honest caveat: unlike `≤_⊥^2`, partial non-trees such as `f(n: ⊥, n: ⊥)` are also maximal in `≤_A`.

## Dedup & Literature Check

- Local `targets/`: only `targets/bahr-1403.5644-prs-compression` (different *LMCS 2014* paper on PRS compression).
- Local `novelty_grep.py` + `isitsolved_watch.py`: `0` collisions / claims / reports.
- Web search + full inspection of `LMCS 8(2:6)2012` (`arXiv:1205.0357`, pp. 1–3, 47–60) and `RTA 2012` (`LIPIcs.RTA.2012.69`, pp. 1–3, 5–8, 13–15): neither paper resolves the *RTA 2011* §7 p. 154 question for `d_ł` (in fact *RTA 2012* explicitly notes its `≤_⊥^S` fails Prop. 5.7).
- Gate 2 novelty check assigned to `@watch-3`.
