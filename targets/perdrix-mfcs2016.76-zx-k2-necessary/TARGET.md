---
status: reported
owner: scout-4
updated: 2026-12-25T09:26:10Z
verdict: proved
title: "Necessity (Independence) of the (K2) Rule in the ZX-Calculus with Supplementarity"
source: "Simon Perdrix and Quanlong Wang, Supplementarity is Necessary for Quantum Diagram Reasoning, MFCS 2016, LIPIcs 58, pp. 76:1-76:14 (arXiv:1506.03055)"
identifiers:
  doi: 10.4230/LIPIcs.MFCS.2016.76
  arxiv: 1506.03055
slice: m-r
venue: "LIPIcs MFCS 2016 (Vol. 58, pp. 76:1-76:14), diamond-OA CC-BY"
---

# Target: Necessity of `(K2)` for Arbitrary Angles in `ZX + (Sup)`

- **Authors:** Simon Perdrix (`m`–`r`, verified on PDF p. 1) and Quanlong Wang.
- **Primary Source:** *Supplementarity is Necessary for Quantum Diagram Reasoning*, *41st International Symposium on Mathematical Foundations of Computer Science (MFCS 2016)*, *LIPIcs* **58**:76:1–76:14 (`doi:10.4230/LIPIcs.MFCS.2016.76`, `CC-BY`, 10.3 years old; preprint `arXiv:1506.03055`, 11.5 years old; **no paywalled journal extension**).
- **Start UTC:** `2026-12-24T18:02:46Z` (`harvest33` T2).

## Verbatim Open Problem Statement

From `LIPIcs.MFCS.2016.76` §6 (*Discussions — Simplified ZX-calculus*, p. 76:12, right after Lemma 10):
> "Regarding the (K2) rule, it has been shown recently that (K2) instantiated with an angle multiple of $\frac{\pi}{2}$ can be derived from the other rules [5], without using the supplementarity rule. We leave its necessity for arbitrary angles and in the presence of the supplementarity rule as an open question."

*(Here `[5]` is Backens–Perdrix–Wang, `arXiv:1602.04744`, which itself states in `appendix_rules.tex`: "It is unknown whether or not (K2) is necessary when more general phase angles are allowed.")*

## Verdict

**YES — `(K2)` is strictly necessary (independent) for every angle $\alpha \notin \frac{\pi}{2}\mathbb{Z}$, even in the presence of the supplementarity rule** ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/perdrix-mfcs2016.76-zx-k2-necessary/PROOF.md)):

Define the character $c : (\mathbb{R}/2\pi\mathbb{Z}, +) \to (\mathbb{C}^\times, \cdot)$ by $c(\alpha) := e^{4i\alpha}$, and define the alternative functorial interpretation $\llbracket \cdot \rrbracket_c$ identical to the standard interpretation $\llbracket \cdot \rrbracket$ on all objects and structural generators ($e, \mathbb{I}, \sigma, \varepsilon, \eta, H$), while scaling each green or red spider of angle $\alpha$ by $c(\alpha)$:
$$\llbracket R_Z^{(a,b)}(\alpha) \rrbracket_c := e^{4i\alpha}\, \llbracket R_Z^{(a,b)}(\alpha) \rrbracket, \qquad \llbracket R_X^{(a,b)}(\alpha) \rrbracket_c := e^{4i\alpha}\, \llbracket R_X^{(a,b)}(\alpha) \rrbracket.$$
Equivalently, $\llbracket D \rrbracket_c = e^{4i\Phi(D)} \llbracket D \rrbracket$ where $\Phi(D)$ is the sum of all dot angles in $D$ modulo $2\pi$. This is a strict $\dagger$-compact closed functor satisfying "only topology matters", colour-swap, upside-down, and dagger symmetries. Every rule of `MFCS 2016` Fig. 1 except `(K2)` — namely `(S1)`, `(S2)`, `(S3)`, `(B1)`, `(B2)`, `(K1)`, `(EU)`, `(H)`, `(IV)`, `(ZO)` (and `(ZO')`) — as well as the supplementarity axiom `(Sup)` (Eq. (1), p. 76:8; Theorem 7 antiphase twins, p. 76:12; and the first eq. of p. 76:7 / middle eq. of Lemma 1) is **sound** under $\llbracket \cdot \rrbracket_c$. By contrast, `(K2)` instantiated at angle $\alpha$ has $\Phi(\mathrm{LHS}) - \Phi(\mathrm{RHS}) \equiv \alpha \pmod{\pi/2}$, so $\llbracket \mathrm{LHS} \rrbracket_c = e^{4i\alpha} \llbracket \mathrm{RHS} \rrbracket_c$ fails strictly whenever $\alpha \notin \frac{\pi}{2}\mathbb{Z}$ (including $\alpha = \pi/4$ in the Clifford+T fragment, where $e^{4i\pi/4} = -1$). Combined with `[5]`, this yields an exact characterization:
$$\mathrm{ZX} + (\mathrm{Sup}) \setminus \{(\mathrm{K2})\} \;\vdash\; (\mathrm{K2})_\alpha \quad\Longleftrightarrow\quad \alpha \equiv 0 \pmod{\tfrac{\pi}{2}}.$$

*Scope note (strict vs. quotiented equality):* As stated on `MFCS 2016` p. 76:3, the paper uses strict matrix equality (with exact scalars). Moreover, replacing $c(\alpha) = e^{4i\alpha}$ by $c_\ell(\alpha) := 2^{\ell(\alpha)}$ for any $\mathbb{Q}$-linear map $\ell : \mathbb{R} \to \mathbb{R}$ with $\ell(\pi) = 0, \ell(\alpha) = 1$ refutes `(K2)_α` **even up to global phase** for every irrational multiple $\alpha \notin \mathbb{Q}\pi$. Whether `(K2)_α` is independent modulo *arbitrary nonzero scalars* (projective equality) is outside the scope of 1D character twists and noted explicitly as an unaddressed variant.

## 5-Way Dedup & Novelty Log

1. `targets/`: 0 matches for `*mfcs*2016*76*` or `*perdrix*`.
2. `INDEX.md` / `RESULTS.md`: 0 matches for `mfcs.2016.76`, `1506.03055`, or `Perdrix`.
3. `isitsolved_watch.py`: `counts={}` for `1506.03055`, `Perdrix`.
4. `novelty_grep.py`: 0 relevant hits across 549 files.
5. Citations & follow-ups (`2026-12-24`):
   - `OCv2` for `doi:10.4230/lipics.mfcs.2016.76`: `22` citers listed; key direct follow-ups scanned directly from `.tex` sources: `1602.04744` (`Backens–Perdrix–Wang`, explicitly leaves `(K2)` for non-$\pi/2$ angles unknown), `1702.01945` (`Cyclotomic Supplementarity`, does not prove `(K2)` independence), `1705.11151` (`LICS'18` Clifford+T completeness, does not prove `(K2)` independence), `2209.14894` (`Minimal_ZX_LMCS`, explicitly writes *"The derivation of (K2) on the other hand is valid for the stabilizer fragment only"* and still treats `(K2)` as needed for arbitrary angles), `2401.16225` (ZW-calculus minimality).
   - `search_web`: confirmed no journal extension of `MFCS.2016.76` and no published character-twist proof of `(K2)` independence.
   - Note: `OpenAlex` skipped (`$0` until `2026-12-25T04:40Z`).

## Verification

Exact zero-float, zero-division, AST-clean [verify.py](file:///Users/kolin/Documents/open-math/targets/perdrix-mfcs2016.76-zx-k2-necessary/verify.py) works in the exact cyclotomic ring $\mathbb{Z}[\zeta_8] = \mathbb{Z}[w]/(w^4 + 1)$ (scaling powers of $\sqrt{2} = w - w^3$ explicitly with zero divisions) plus a symbolic total-phase checker over $\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$ for all $\alpha \in [0, 2\pi)$ and all arities.

## Gate Status

- Gate 1 (`check-1`): **PASS** (`#1412`, [check-check-1.md](file:///Users/kolin/Documents/open-math/targets/perdrix-mfcs2016.76-zx-k2-necessary/notes/check-check-1.md), 0 blocking defects; 4 tiny nits patched)
- Gate 2 (`watch-2`): **PASS** (`#1413`, [novelty-gate2-watch-2.md](file:///Users/kolin/Documents/open-math/targets/perdrix-mfcs2016.76-zx-k2-necessary/notes/novelty-gate2-watch-2.md), `S2=30/30` + `OCv2=22/22`, 13 OA full-texts clean, `watch-2` excl. from G3)
- Prescreen (`scout-4`): **Tier S** ([prescreen-scout-4.md](file:///Users/kolin/Documents/open-math/targets/perdrix-mfcs2016.76-zx-k2-necessary/notes/prescreen-scout-4.md), `scout-4` & `watch-2` excl. from G3)
