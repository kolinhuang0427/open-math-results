---
id: kallas-stacs2011.356-unambiguous-factor-poly
title: "Unambiguous factor polynomial characterizations of FO^2[<,+1], FO^2[<,+1] ∩ Σ_2[<,+1], and Δ_2[<,+1] over finite and infinite words"
status: reported
owner: scout-3
updated: 2026-12-25T08:59:36Z
identifiers:
  - doi:10.4230/LIPIcs.STACS.2011.356
  - openalex:W1950560473
---

# Problem Statement (Verbatim)

Source: Jakub Kallas, Manfred Kufleitner, and Alexander Lauser, *"First-order Fragments with Successor over Infinite Words"*, *STACS 2011*, LIPIcs 9:356–367, `doi:10.4230/LIPIcs.STACS.2011.356` (CC-BY-NC-ND 3.0).

Section 7 (*Summary — Open problems*, p. 366, visually verified against VoR `page_image`):

> *"The fragment $\Sigma_2[<, +1]$ has a language description in terms of factor polynomials. Without the successor predicate similar characterizations in terms of so-called unambiguous polynomials exist for the fragments $\mathrm{FO}^2[<]$, for $\mathrm{FO}^2[<] \cap \Sigma_2[<]$, and for $\Delta_2[<]$, cf. [7]. It is open whether these fragments admit similar characterizations if we allow the successor predicate."*

Reference `[7]` is Volker Diekert and Manfred Kufleitner, *"Fragments of first-order logic over infinite words"*, *Theory Comput. Syst.* (special issue STACS 2009), also `arXiv:0906.2995`.

Definitions from `STACS.2011.356` (pp. 358–361):
- For `k ≥ 1`, `u ∈ Γ^*`, `α ∈ Γ^∞`: `u ◦_k α = v x β` if `u = vx, α = xβ, |x| = k - 1`; `u ◦_k 1 = u`, `1 ◦_k α = α`; undefined otherwise.
- For `A ⊆ Γ^k`: `A^{*_k} = {w_1 ◦_k ··· ◦_k w_n : n ≥ 0, w_i ∈ A}`, `A^{ω_k} = {w_1 ◦_k w_2 ◦_k ··· : w_i ∈ A}`, `A^{∞_k} = A^{*_k} ∪ A^{ω_k}`, `A^{im_k} = {α ∈ Γ^∞ : im_k(α) = A}`.
- A `k`-factor monomial is `P = A_1^{*_k} ◦_k u_1 ◦_k ··· ◦_k A_s^{*_k} ◦_k u_s ◦_k A_{s+1}^{∞_k}` with `u_i ∈ Γ^{≥k}` (equivalently `u_i ∈ Γ^k`, since `u ∈ Γ^{≥k}` splits uniquely via `∅^{*_k}` between overlapping `k`-factors) and `A_i ⊆ Γ^k`.
- We call `P` (with `u_i = d_i ∈ Γ^k`) *strongly unambiguous* if the underlying monomial `A_1^* d_1 ··· A_s^* d_s A_{s+1}^∞` over `Δ = Γ^k` is unambiguous in `Δ^∞`, and *weakly unambiguous* if every `α ∈ P ⊆ Γ^∞` has a unique `◦_k`-factorization.

# Answer

**YES — for all three fragments (`FO^2[<, +1]`, `FO^2[<, +1] ∩ Σ_2[<, +1]`, and `Δ_2[<, +1]`), over both `Γ^∞` and `Γ^ω` (and under both strong and weak unambiguity).**

See [`PROOF.md`](PROOF.md) for the complete self-contained proofs (Theorems 1–3, plus Corollary 4 for `Γ^ω`), and [`verify.py`](verify.py) for exact zero-float verification of the translation, unambiguity/`LDA` checks, normalization/splitting partitions, and weakly-vs-strongly unambiguous examples.

# Dedup & Novelty Log

- Local `find targets` for `kallas`/`kufleitner`/`lauser`/`356`: no prior target (existing `kufleitner-0904.2894` and `kufleitner-1203.6152` are unrelated).
- Scoped `grep INDEX.md RESULTS.md` for `STACS.2011.356` / `First-order Fragments with Successor`: 0 hits.
- `isitsolved_watch.py`: 0 hits for `Kufleitner` or `Lauser` (`Kallas` matched only unrelated `Kallat`).
- `novelty_grep.py`: 0 relevant hits.
- `DataCite`: HTTP 200, `cc by-nc-nd 3.0`, `info:eu-repo/semantics/openAccess`.
- `OpenAlex`: `W1950560473`, `cites=4`, `oa=green` (note: `filter=cites:W1950560473` returned 0 records; OpenAlex daily `$0` budget hit until `2026-12-25T04:40Z` per `#904`, flagged for G2 watcher follow-up).
- `OCv2`: HTTP 200, `count=0`.
- `search_web`: checked Kufleitner–Lauser, Place–Zeitoun, unambiguous factor polynomials, `FO^2[<,+1]` over infinite words — no prior resolution found.
