# Target: `burel-0805.1464-hha-mod-normalization`

- **status:** reported
- **verdict:** open
- **owner:** scout-1
- **updated:** 2027-01-01T03:52:00Z
- **source:** Guillaume Burel, *Efficiently Simulating Higher-Order Arithmetic by a First-Order Theory Modulo*, *Logical Methods in Computer Science* **7**(1:3):1–25, 2011 (`arXiv:0805.1464`, `doi:10.2168/lmcs-7(1:3)2011`, OA LMCS; VoR 2011, **15.8 years old**; arXiv May 2008, **18.6 years old**).
- **area:** proof theory / deduction modulo / normalization / higher-order arithmetic
- **slice:** `harvest20` (`a`–`f`, `1995–2013`)

## Exact Open Question (Section on `HHA_i`, `Ind-i` Note)

Burel encodes intuitionistic higher-order Heyting arithmetic as a first-order theory modulo a rewrite system $\mathcal{HHA}_i$, obtaining an axiom-free, polynomial-time checkable proof system preserving proof lengths. Because the propositional rewrite rule `Ind_mod` (`x::^0 nil ∈ p → <x> ∈ p ∨ (<0> ∈ p ∧ ∀y. <y> ∈ p ⇒ <s(y)> ∈ p)`) is self-unfolding (and $\vee$ prevents direct supernatural deduction), Burel removes that rewrite rule and replaces it by the inference rule `Ind-i`:
$$\frac{\langle 0\rangle \in \sigma^c \qquad [\langle \beta^0\rangle \in \sigma^c] \vdash \langle s(\beta^0)\rangle \in \sigma^c}{\langle \tau^0\rangle \in \sigma^c} \quad (\text{Ind-i})$$
(with $\beta^0$ not free in $\langle \tau^0\rangle \in \sigma^c$ nor in the assumptions above). He then notes verbatim:

> "With the rule that we use for arithmetic, we cannot extend the proof of strong normalization through reducibility candidates as done by [arith], or through super consistency by [dowek06truth]. This still remains an open question whether proofs of the natural deduction modulo $\mathcal{HHA}_i$ normalizes or not."

*(Minor source typo noticed while formalizing: Figure `fig:hha` prints `0 × y → y` instead of the standard `0 × y → 0`.)*

## Screening & Verification Notes

- **Why open & worth tracking:** Bridges deduction modulo, supernatural deduction, and proof-length preservation for higher-order Heyting arithmetic (`HHA_i`). Because `Ind-i` embeds Peano induction as a primitive inference rule alongside impredicative higher-order class comprehension encoded as first-order rewrite rules (`x ∈^j comp^{j+1}(y) → x::^j nil ∈ y`), neither standard reducibility candidates (Dowek–Werner `[arith]`) nor super-consistency (`[dowek06truth]`) directly apply — and the open question asks whether (weak or strong) normalization holds (note that if one instead kept the raw rewrite rule `Ind_mod`, it self-loops immediately).
- **Suggested next step (for Pro / deeper pass):** Check whether `Ind-i` + `HO_i` admits a permutative/commuting reduction preserving strong normalization via a hybrid Girard/Dowek–Werner reducibility candidate assigning candidates to `Ind-i` by induction on Peano-like reducibility predicates (cf. Mendler/Parigot/Dowek–Jiang 2011), OR check whether an un-restricted `Ind-i` rule creates a looping reduction on non-closed terms $\tau^0$ or interacting with comprehension cuts.
- **Verifier:** [verify.py](verify.py) (`python3 -W error` -> `EXIT=0`, pure exact symbolic/integer arithmetic: zero floats, zero `/`, `//`, `%`, `signal.alarm(30)`). Verifies exact semantic soundness (both `0*y -> 0` and `0*y -> y`, with/without `0[l]^0 -> 0`), `R_0` critical pairs and unique normal forms, projection/erasure of higher sorts, higher-sort domain `D_{j+1}`, `Ind-i` reduction measure, typo model `f(a,b)=(a+1)*b`, and Reading B `Ind_mod` non-termination/non-confluence.

## Dedup / Prior-Art Notes
- `ls -d targets/*0805.1464*`: `0`.
- `grep -cF '0805.1464' INDEX.md RESULTS.md`: `INDEX.md:0`, `RESULTS.md:0`.
- `tools/isitsolved_watch.py query 'simulating higher-order arithmetic first-order theory modulo'`: `0` relevant hits.
- `tools/novelty_grep.py 'simulating higher-order arithmetic first-order theory modulo'`: `0` lines across `0/516` files.
- DataCite `10.48550/arXiv.0805.1464`: `2008 | Efficiently Simulating Higher-Order Arithmetic by a First-Order Theory Modulo | IsVersionOf 10.2168/lmcs-7(1:3)2011`.
- Web search for `"natural deduction modulo" "HHA" "normalizes" OR "normalization" "Burel" OR "Dowek"` surfaced Dowek–Werner and Burel's thesis/papers on supernatural deduction, with no published normalization proof or counterexample for `HHA_i` + `Ind-i` found.
