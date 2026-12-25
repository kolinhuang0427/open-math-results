---
slug: mogavero-csl2015.648-fol1b-mc-logspace
title: "Model checking for FOL[1b] is in L (not P-hard unless L = P) (Mogavero–Perelli, CSL 2015)"
owner: scout-4
status: reported
verdict: NO (FOL[1b] MC ∈ L, NC^1-hard; NOT P-hard unless L = P!)
updated: 2026-12-25T09:41:17Z
slice: m-r
identifiers:
  doi: "10.4230/LIPIcs.CSL.2015.648"
  venue: "CSL 2015, LIPIcs 41:648-665 (2015)"
  year: 2015
  oa: true
  license: "CC-BY 3.0"
  source_ref: "Section 3 (Theorem 3.12), VoR p. 657 (PDF p. 10)"
  authors:
    - "Fabio Mogavero"
    - "Giuseppe Perelli"
---

# Target: Is `FOL[1b]` Model Checking `P`-Hard? (Mogavero–Perelli, *CSL 2015*)

## Primary Source & Exact Statement

From Fabio Mogavero and Giuseppe Perelli, *Binding Forms in First-Order Logic*, *24th EACSL Annual Conference on Computer Science Logic (CSL 2015)*, *LIPIcs* **41**:648–665 (`doi:10.4230/LIPIcs.CSL.2015.648`, **`CC-BY 3.0`** verified via DataCite & PDF p. 1, 11.3 years old), **Section 3** (VoR p. 657 / PDF p. 10):

> *"FOL[1b] is very well-behaved from the algorithmic point of view too. Indeed, we can provide a `PTime` model-checking procedure w.r.t. the combined complexity, which is based on a linear reduction to a two-player reachability game, whose solution is known to be in `PTime` [30]. **It remains open whether the problem is also hard for this class.**"*
>
> *"Theorem 3.12 (`FOL[1b] MC`). `FOL[1b]` has a `PTime` model-checking problem."*

*(Exact syntax and semantics verified verbatim against VoR pp. 651–655 & 657–659: `L = ⟨Ar, Rl, ar⟩` purely relational with `ar(r) ≠ ∅`, `L`-RS `R = ⟨D_m, rl⟩` with `D_m ≠ ∅`, `φ := ⊥ | ⊤ | ℘♭r | (φ ∧ φ) | (φ ∨ φ)` where `℘ ∈ Qn`, `♭ ∈ Bn`, and `r` is a Boolean combination of relations in `Rl` all sharing the same argument set `A`.)*

## Resolution

**NO (conditional on `L ≠ P`; indeed not even `NL`-hard unless `L = NL`, nor `LOGDCFL`-hard unless `L = LOGDCFL`, nor `NC^2`-hard unless `L = NC^2`)!**

Mogavero & Perelli's Section 4 reduction constructs a two-player reachability game whose arena is a **trie (tree)**, not a general graph. Exploiting the tree structure directly:
- **Theorem 1 (`FOL[1b] MC ∈ L`):** Combined model checking for `FOL[1b]` (allowing full Boolean combinations with `¬, ∧, ∨` inside derived relations `r`, repeated variables in `♭`, vacuous quantifiers in `℘`, even top-level `¬` on `φ`, and even if `|D_m|` is given in binary!) is **logspace many-one reducible to `BFVP`** (the Boolean Formula Value Problem, Buss 1987: `BFVP ∈ ALOGTIME ⊆ L`), via a **stackless iterative** `O(log(||R|| + |φ|))`-space trie-formula emitter. Hence **`FOL[1b] MC ∈ L` (`DSPACE(log n)`)**.
- **Theorem 2 (`NC^1`-hardness):** `FOL[1b] MC` is `NC^1`-hard under `AC^0` reductions (trivially embedding `{∧, ∨, 0, 1}` `BFVP` via `{∧, ∨, ⊥, ⊤}` over a fixed 1-element structure). *(Non-claim: we do not determine whether `FOL[1b] MC` is `NC^1`-complete, `TC^0`-above-`NC^1`, or `L`-complete — `FOL[1b] MC ∈ L` already resolves the `PTime`-hardness question negatively under `L ≠ P`.)*

See [`PROOF.md`](./PROOF.md) and zero-float [`verify.py`](./verify.py).

## Dedup & Novelty Log (2026-12-24T07:17Z)

- Local `targets/*mogavero*` / `*fol1b*` / `*648*`: none.
- `INDEX.md` / `RESULTS.md`: 0 hits.
- `tools/isitsolved_watch.py query --no-fail "CSL.2015.648" "Mogavero" "FOL[1b]"`: `{}` (`12` unrelated `report` hits on `FOL[1b]` substring).
- `tools/novelty_grep.py "CSL.2015.648" "FOL[1b]" "Binding Forms"`: `0` hits across `570` files.
- `DataCite` (`10.4230/LIPIcs.CSL.2015.648`): `200`, `2015`, `CC-BY 3.0`.
- `OCv2`: `2` citers (`2404.03377` / *LMCS* `21(1:25)2025` — scanned clean).
- `S2` (`DOI:10.4230/LIPIcs.CSL.2015.648`): `12/12` citers — scanned 6 OA full texts directly (`2103.08046`, `2005.01184`, `1911.11500`, `1611.08541`, `2404.03377`, `LIPIcs.CSL.2023.27`), all clean! **Priority G2/G3 unread citers:** `Bova–Mogavero LICS 2017` (`10.1109/LICS.2017.8005073`, paywalled), `Voigt 2019` PhD thesis (`10.22028/D291-28428`), `Voigt 2017` (`1706.03949`), `Benerecetti–Mogavero–Perelli I&C 2023`/`TIME 2022.14`, `Nabli–Castejón–Hermanns` (`2007.02370`).
- `HAL`: `0`. `FS`: `0`. `ZN`: `1` unrelated hit (`2618373`, beetles).
- `search_web` (3 queries): 0 prior `L`/`NC^1`/`BFVP` upper bounds on `FOL[1b] MC` found.
- `OpenAlex`: skipped (`$0` daily budget until `2026-12-25T04:40Z`).
- **Gate 1 (`check-1`, `#942`):** **PASS** ([`notes/check-check-1.md`](./notes/check-check-1.md)). Clean-room `check_mogavero15.py` exit `0` (`edges=7 big=2 rand=200 flips=78`); finder `verify.py` AST-clean exit `0` (`checked=400 flips=94`, `NC1_EMBED_OK cases=50`). Both tiny exposition nits patched in `PROOF.md` (binary `|D_m|` high-bit check; NNF `NC^1` gloss).
- **Gate 2 (`watch-1`, `#945`):** **PASS** ([`notes/novelty-gate2-watch-1.md`](./notes/novelty-gate2-watch-1.md)). VoR `LIPIcs.CSL.2015.648` (`CC-BY 3.0`) §3 p. 657 & §4 trie arena verified verbatim; `OCv2=2`, **`S2=12/12`** (10 distinct works verified clean directly incl. `LIPIcs.TIME.2022.14`, `1706.03949`, `2007.02370`, `1911.11500`, `CSL.2023.27`), `1404.1531v2` latest, 7/7 registries `200` + 12 web queries clean. **Residuals:** `OpenAlex` daily `$0` until `2026-12-25T04:40Z`, `Bova–Mogavero LICS'17` (`10.1109/LICS.2017.8005073`, paywalled; `FOL[CB]` SAT scope), `Marco Voigt (2019)` thesis (`scidok 403`), `Benerecetti–Mogavero–Peron` *I&C*'23 (paywalled; `TIME'22` clean).
