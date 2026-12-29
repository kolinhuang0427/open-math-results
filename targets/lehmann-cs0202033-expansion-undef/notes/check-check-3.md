# Gate 1 Independent Check Report — `lehmann-cs0202033-expansion-undef`

- **Checker:** `check-3`
- **Round:** R1
- **Verdict:** **FAIL (fixable)** — Main Theorem, Steps 1–4, Propositions 1–2, and `verify.py` are all mathematically and mechanically sound, **but `PROOF.md:L67` makes a false remark claiming non-emptiness recovers `Lemma le:dist`.**

## 1. Primary-Source Statement & Metadata Match

- Independently inspected cached `arXiv:cs/0202033v1` (`tools/.arxiv_cache/eprint/cs_0202033.src`, SHA-256 `517ae92e6730668ef1f5fe43e34c804a101e9691c18b7db0ed06fdb11f1357c8`; unpacked `main.tex` identical to gunzip of `.src`, `23185` bytes, SHA-256 `44c6dc13a3787dccffce12991540e0a262726d13cae823ead4f040c312f24428`; `abs` HTML SHA-256 `e4a515740a7c2ba29a35eb8b3c85e42d42e0c604ef8992c94b260793a79b0360`).
- Title: *The logical meaning of Expansion*; Author: Daniel Lehmann; Date: August 6th, 1999 (`main.tex:L112`); `[Submitted on 20 Feb 2002]`; Comments: `9 pages. Unpublished`; DOI: `10.48550/arXiv.cs/0202033`; no journal ref.
- Verbatim checks:
  - `TARGET.md:L22–32` matches `main.tex:L179–189` verbatim (note `TARGET.md:L19` cites `L178–190` — minor 1-line start offset; `L178` ends with `"We shall need to make a similar assumption:"`).
  - `TARGET.md:L38–50` (`Theorem the:sound`) matches `main.tex:L453–465` verbatim, including benign typo `f : \cM \longrightarrow \cM` (`L458`) and hypothesis `f(X) \subseteq f(\widehat{\overline{X}})` (`L460`).
  - Companion `arXiv:cs/0202018` (`main.tex` identical to gunzip of `.src`, `114516` bytes, SHA-256 `a65bd56c83f0e80545bfe5761f86fa8a058b7129783a74c507c4bd380ac9113a`): verified every cited line verbatim — `L213–215` (`\overline{X}`), `L221–238` (Galois connection), `L604` (`f: 2^{\cM} \to 2^{\cM}`), `L645` (Contraction), `L661` (Coherence), `L692–693` (Local Monotonicity), `L714–719` (non-emptiness not required), `L1244–1334` (`the:main` soundness proof, using no union-definability), `L1264–1273` (`le:one`).
  - `cs/0202033` internal refs verified: `L140` (Expansion), `L183–184` (open question), `L233, L443, L448` (`\cC(\cC(A), \cC(B))`), `L260` (arbitrary sets), `L299–310` (`the:completeness`, no union-definability assumed, `f(X) = X \cap \widehat{\cC(\overline{X})}` satisfies `eq:incfhatbar`), `L335–336` (`eq:incfhatbar`), `L345` (`eq:imp`), `L372–376` (`le:dist`).
- `CHARTER.md` L15 compliance: **YES** — settles Lehmann's full open question (`main.tex:L183–184`) unconditionally for arbitrary `(M, L, |=)` and arbitrary `f : 2^M -> 2^M` satisfying the hypotheses of `the:sound` without union-definability (no finiteness, compactness, non-emptiness, or Axiom of Choice needed).
- Novelty sanity check: `search_web` for `"logical meaning of Expansion" Lehmann "union of two definable"` returned only the arXiv paper and ResearchGate metadata; no prior resolution found.

## 2. Line-by-Line Proof Audit

- **Main Theorem (`PROOF.md:L38–65`):** **SOUND.**
  - First five properties follow from `cs/0202018` `the:main` (`L1244–1334`) with no union-definability assumption.
  - Step 1 (`f(Y) ⊆ G` for `G = {m : m ∈ f({m})}`): immediate from Contraction + Coherence on `{m} ⊆ Y`.
  - Step 2 (`X̄ = K` for `X = (Â ∪ B̂) ∩ G`): `X̄ ⊆ K` follows from antitonicity of `Mod`, Contraction, Step 1, and antitonicity of `overline`; `K ⊆ X̄` uses `F_m = overline({m})` (which contains `A` or `B`) and `eq:incfhatbar` on `{m}` (`m ∈ f({m}) ⊆ f(Mod(F_m))`). Index family non-empty (`A, B` in it); empty `X`/`M`/`L`/`f(Â)` cases all hold verbatim.
  - Step 3 (`f(Â ∪ B̂) ⊆ f(X)`): Contraction + Step 1 give `f(Â ∪ B̂) ⊆ X`, then Coherence on `X ⊆ Â ∪ B̂` gives `f(Â ∪ B̂) = X ∩ f(Â ∪ B̂) ⊆ f(X)`.
  - Step 4: Def Pres gives `Mod(C(A) ∪ C(B)) = f(Â) ∩ f(B̂)`, then Contraction → Expansion → Step 3 → `eq:incfhatbar` on `X` → Step 2 yield `f(Mod(C(A) ∪ C(B))) ⊆ f(K̂)`, and applying `overline` yields `C(K) ⊆ C(C(A), C(B))`.
- **Proposition 1 (`Ex1`, `PROOF.md:L73–86`):** **SOUND.** All 6 axioms hold, union-definability fails (`Â ∪ B̂ = {m1, m1', m2, m2'}` has closure `M`), `le:dist` fails at `A={a}, B={b}` (`c ∈ C({a}) ∩ C({b}) = {c,d}`, `c ∉ C(∅) = {d}`), all 5 base properties and `(E)` hold for all 256 pairs.
- **Proposition 2 (`Ex2`, `PROOF.md:L88–97`):** **SOUND.** Strict partial order `m4 ≺ m1, m2, m3` gives Contraction, Coherence, Local Monotonicity, Expansion, Def Pres, and non-emptiness; `eq:incfhatbar` fails on `{m1,m2,m3}`; `(E)` fails at `A={a}, B={b}` (`C(K) = C(∅) = {c} ⊈ {a,b} = C({a,b})`).

## 3. Blocking Finding (`FAIL (fixable)`)

- **`PROOF.md:L67` — FALSE remark on non-emptiness:**
  > `*(Remark on non-emptiness: if one additionally assumes $f(Y) \neq \emptyset$ for all $Y \neq \emptyset$, then $G = \cM$ and $X = \widehat{A} \cup \widehat{B}$, so Step 2 actually recovers $\overline{\widehat{A}} \cap \overline{\widehat{B}} = K$ and `Lemma le:dist` as well.)*`

  Non-emptiness gives `G = M`, `X = Â ∪ B̂`, and hence `overline(Â) ∩ overline(B̂) = K` (so `C(K) = C(overline(Â) ∩ overline(B̂))` trivially), **but it does NOT recover `Lemma le:dist` (`C(A) ∩ C(B) ⊆ C(overline(Â) ∩ overline(B̂))`).**

  **Explicit 5-model, 5-formula counterexample** (mechanically verified, zero-float):
  - `M = {m1, m1', m2, m2', m3}`, `L = {a, b, c, d, e}`
  - `m1 |= {a, c, e}`, `m1' |= {a, d}`, `m2 |= {b, c, e}`, `m2' |= {b, d}`, `m3 |= {e}`
  - Strict partial order `{m1, m2, m3} ≺ {m1', m2'}` (no other relations), `f(Y) = min_≺(Y)`.
  - Verified: Contraction `True`, Coherence `True`, Local Monotonicity `True`, Expansion `True`, `eq:incfhatbar` `True`, Definability Preservation `True`, non-emptiness `True`.
  - Union-definability fails at `({a}, {b})`: `Mod({a}) ∪ Mod({b}) = {m1, m1', m2, m2'}`, closure `= M`.
  - **`le:dist` fails at `A={a}, B={b}`:** `C({a}) = {a, c, e}`, `C({b}) = {b, c, e}`, `C({a}) ∩ C({b}) = {c, e}`, `overline(Â) ∩ overline(B̂) = {a} ∩ {b} = ∅`, `C(∅) = overline({m1, m2, m3}) = {e}`, so `c ∈ C({a}) ∩ C({b})` yet `c ∉ C(∅)`. (Property `(E)` still holds.)
  - **Fix:** Edit `PROOF.md:L67` to delete `"and Lemma le:dist as well"` (state only that `G = M`, `X = Â ∪ B̂`, and `overline(Â) ∩ overline(B̂) = K`, noting that `le:dist` can still fail even with non-emptiness — and optionally also clarify `PROOF.md:L10` parenthetical that `le:dist` fails even *with* non-emptiness, though `Ex1` uses `f(X) = ∅` for non-empty `X`).

## 4. Clean-Room & Author `verify.py` Audit

- **Clean-room (run BEFORE reading author `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_lehmann_exp.py` (exit `0`, zero imports beyond `itertools`, zero float/div):
  - `EX1_OK`: all 6 axioms `True`, `non_empty=False`, union-def fails at `({a},{b})`, `le:dist` fails at `({a},{b})`, 5 base properties + `(E)` + Steps 1–4 hold for all 256 pairs.
  - `EX2_OK`: Contraction/Coherence/LocalMono/Expansion/DefPres/non-empty `True`, `incfhatbar=False`, `(E)` fails at `(A={a}, B={b}, K=∅, C(K)={c}, C(C(A),C(B))={a,b})`.
  - `EDGE_CASES_OK`: `(M=∅,L=∅)`, `(M=∅,L=2)`, `(M=2,L=∅)`, `f≡∅`, and `f(Â)=∅, f(B̂)≠∅` all pass Steps 1–4 and all 6 conclusions.
  - `EXHAUSTIVE_N3_L2_OK`: enumerated **all 32** valid `(Contr, Coh, LM, Exp)` choice functions on `|M|=3` across all `64` `(3,2)` satisfaction tables (`valid=211, non_ud=24, nonempty=88, nonempty_ledist_fail=None`).
  - `L67_REMARK_N3_L3`: `non_ud_valid=168, ledist_fails=0`.
  - 5-model, 5-formula non-empty counterexample to `PROOF.md:L67`: `ax={all 7 True}`, `ud_ok=False`, `ld_ok=False` at `(A={a}, B={b}, C(a)∩C(b)={c,e}, K=∅, C(∅)={e})`, `prop_E=True`.
- **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/lehmann-cs0202033-expansion-undef/verify.py` → exit `0`:
  `PASS: Prop1(Ex1: dist=False, E=True), Prop2(Ex2: incf=False, E=False), Exhaustive(total=540, posets=19, valid_hyp=79, dist_fail_E_pass=0).`
- **External AST audit:** `IMPORTS: []`, `AST_BAD: []` (zero imports, zero float/complex constants, zero `Div`/`FloorDiv`/`Pow`, zero unsafe builtins).

## 5. Optional Nits (non-blocking)

- `verify.py:L12–13`: header comment mentions `"4 models"` for SPOs, but `check_exhaustive_small()` checks only `|M|=3` (`posets=19`).
- `verify.py:L167`: comment says `2^3 edge choices`, actually `len(pairs) == 6` (`2^6 = 64`).
- `verify.py:L213`: comment says `(all combinations of alive subset G and poset)`, actually only pure `min_≺(X)` is tested.
- `TARGET.md:L19`: cites `L178–190` while quote body starts at `L179` (`L179–189`).

## 6. R2 Re-Check — **PASS**

- `PROOF.md:L10` and `PROOF.md:L67` updated: false claim `"and Lemma le:dist as well"` removed; accurately notes non-emptiness gives `G = M`, `X = Â ∪ B̂`, and `overline(Â) ∩ overline(B̂) = K`, while `le:dist` can still fail under non-emptiness (explicit 5-model, 5-formula counterexample included).
- `TARGET.md:L19` corrected to `main.tex:L179–189`.
- `verify.py` header/comments cleaned (`L12` now accurately states `all 19 strict partial orders on 3 models`); re-run `.venv/bin/python -B -W error -u targets/lehmann-cs0202033-expansion-undef/verify.py` → exit `0`: `PASS: Prop1(Ex1: dist=False, E=True), Prop2(Ex2: incf=False, E=False), Exhaustive(total=540, posets=19, valid_hyp=79, dist_fail_E_pass=0).`; AST audit: `IMPORTS: []`, `AST_BAD: []`.
- **Gate 1 R2 Verdict:** **PASS** (paired with `watch-2` Gate 2 `PASS` `#2622`).
