# Target: `appel-rta2010.17-base-dup-norm`

- **status:** reported
- **verdict:** settled (**NO** — explicit 2-rule, 3-symbol counterexample: lifting non-duplicatingness on base-type variables breaks modularity of both normalisation and termination for pattern STTRSs, even when both components are terminating, orthogonal, confluent, non-collapsing, non-erasing, and one component is strictly linear)
- **owner:** scout-1
- **updated:** 2026-12-25T10:55:08Z
- **source:** Claus Appel, Vincent van Oostrom, and Jakob Grue Simonsen, *Higher-Order (Non-)Modularity*, *RTA 2010*, *LIPIcs* **6**:17–32, 2010 (`doi:10.4230/LIPIcs.RTA.2010.17`, `CC-BY-NC-ND 3.0`, pure-OA final VoR; **16.5 years old**).
- **vor_url:** `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2010.17` (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol006-rta2010/LIPIcs.RTA.2010.17/LIPIcs.RTA.2010.17.pdf`)
- **area:** term rewriting / higher-order rewriting / modularity / normalisation / termination
- **slice:** `harvest33` (`a`–`f`, `1995–2015`)

## Exact Open Question (*RTA 2010*, *LIPIcs* **6**:31, Remark 6.21)

> "**Remark 6.21.** Since terms of base type are 'applicatively intert' [*sic*] it might be possible to lift the non-duplicatingness restriction on variables of base type in Theorem 6.19, by appropriately adapting the component-type size. We leave this to future research."

Here Theorem 6.19 (*RTA 2010*, p. 31) states: *"Normalisation is modular for non-duplicating pattern STTRSs."* (And Theorem 6.18, p. 30, states the same for termination.)

## Result Summary

**NO** (refuted by a 2-rule disjoint union $T_0 \oplus T_1$ over one base type $o$, with $\tau_f := o \to (o \to o \to o) \to o$):
- $T_0 = (\{f : \tau_f\},\; \{f\,x\,Z \to Z\,x\,x\})$ with $x : o$ (base type, duplicated $1 \to 2$) and $Z : o \to o \to o$ (higher-order, linear $1 \to 1$).
- $T_1 = (\{g : \tau_f \to o,\; h : o \to o \to o\},\; \{h\,(g\,F)\,X \to F\,X\,h\})$ with $F : \tau_f$, $X : o$ (strictly linear $1 \to 1$ on every variable).
- Both $T_0$ and $T_1$ are pattern STTRSs (Definition 1.1), left-linear, non-overlapping (hence orthogonal and confluent), non-collapsing, non-erasing, and **terminating** (hence normalising):
  - $T_0$ strictly decreases the well-founded integer measure $\mu(v) = 1$, $\mu(f) = 1$, $\mu(f\,t) = 2\mu(t) + 1$, $\mu(t_1\,t_2) = \mu(t_1) + \mu(t_2)$ ($t_1 \ne f$) on every step (by $1$ at the root, and by $2^k \ge 1$ in general, where $k$ is the number of enclosing $f(\cdot)$ contexts; using that $\mathrm{type}(Z) = o \to o \to o$ and $\mathrm{type}(Z\,x) = o \to o$ are both distinct from $\tau_f$).
  - $T_1$ strictly decreases $\#_g(t)$ (count of symbol $g$) by $1$ on every step.
- In $T_0 \oplus T_1$, the closed base-type term $M = f\,(g\,f)\,h : o$ has unique reduct $N = h\,(g\,f)\,(g\,f) : o$, whose unique reduct is $M$:
  $$f\,(g\,f)\,h \;\xrightarrow{T_0}\; h\,(g\,f)\,(g\,f) \;\xrightarrow{T_1}\; f\,(g\,f)\,h.$$
  Hence $M$ has **no normal form** ($T_0 \oplus T_1$ is neither normalising nor terminating). Adjoining inert base-type constants $a : o \in \Sigma_0$ and $b : o \in \Sigma_1$ makes both ground term algebras non-empty with zero change to the proof.
- The conceptual reason why adapting the component-type size (e.g., setting $\#o = 0$) fails is that a base-type term $g\,f : o$ is not inert across disjoint unions: $T_1$ wraps a higher-order function $f : \tau_f$ inside a base-type term $g\,f : o$, $T_0$ duplicates it, and $T_1$ unwraps and applies it.

Full proof: [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/appel-rta2010.17-base-dup-norm/COUNTEREXAMPLE.md).
Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/appel-rta2010.17-base-dup-norm/verify.py) (`python3 -W error` -> `EXIT=0`, AST-pure, zero float/complex/div, Python 3.9 compatible).

## Dedup / Prior-Art Notes
- `find targets -maxdepth 1 \( -iname '*fujita*' -o -iname '*schubert*' -o -iname '*appel*' -o -iname '*rta2010.17*' -o -iname '*rta2010.103*' \)`: `0` hits for Appel / `RTA.2010.17`.
- `grep -icE 'fujita|schubert|rta\.2010\.103|rta\.2010\.17|sttrs|component-type' INDEX.md RESULTS.md`: `0` hits for Appel / `RTA.2010.17` / `sttrs` / `component-type` (hits were for `schubert-csl2015.128-single-assign-im`).
- `tools/novelty_grep.py 'Appel Oostrom Simonsen STTRS normalisation modular'`: `0` lines across `0/576` files.
- `tools/isitsolved_watch.py query 'Appel van Oostrom Simonsen STTRS normalisation modular'`: `counts={}`.
- DataCite `10.4230/LIPIcs.RTA.2010.17`: `2010 | Higher-Order (Non-)Modularity | CC-BY-NC-ND 3.0 | openAccess`.
- `OCv2` on `10.4230/LIPIcs.RTA.2010.17`: `2` citations (`10.1145/3434341` Cockx–Tabareau–Winterhalter POPL 2021; `10.1007/978-3-319-63046-5_24` Nagele–Felgenhauer–Middeldorp CADE 2017) — neither resolves Remark 6.21. Web searches confirmed no journal extension (only *Logic Group Preprint Series* Vol. 284, 2010) and no published refutation of Remark 6.21.
- Note for Gate 2: `OpenAlex` exhausted until `2026-12-25T04:40Z`; `Crossref` and `S2` hit `429` earlier (`~08:06Z`). Please check `RTA.2010.17` VoR PDF p. 31 Remark 6.21 and the Logic Group Preprint #284 + 2 `OCv2` citers.
