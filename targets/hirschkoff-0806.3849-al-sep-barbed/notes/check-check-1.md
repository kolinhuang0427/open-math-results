# Gate 1 Independent Verification — `hirschkoff-0806.3849-al-sep-barbed`

**Verdict: PASS** (with 1 small proof-justification nit and 3 tiny typo/citation nits; none affect the result).

## 1. Files, Deduplication & Primary Source
- Confirmed [TARGET.md](../TARGET.md) (49 lines), [COUNTEREXAMPLE.md](../COUNTEREXAMPLE.md) (191 lines), and [verify.py](../verify.py) (517 lines) exist; `CONTESTED.md` is absent.
- Local dedup clean (`INDEX.md`, `RESULTS.md`, `targets/` contain no other `0806.3849` target; `targets/hirschkoff-cs0608059-uccs-repl-subst/` is a distinct paper).
- Extracted `https://arxiv.org/e-print/0806.3849` (102,573 bytes; cached in `tools/.arxiv_cache/eprint/0806.3849.src`) to scratch and checked verbatim:
  - `intro.tex:355–361` matches `TARGET.md` verbatim (`"As counterexamples to the inclusion ≈ ⊆ =_L, we have found three axiom schemata. We do not know whether they are complete, that is, if they exactly describe the difference between the two relations on MA."`).
  - `maif.tex:44–96` (`Theorem 5.1`, `\label{t:eqLbis}`) matches `TARGET.md` verbatim: `(1) in n. in n = in n | in n`, `(2) (x)(y)0 = (x)0 | (y)0`, `(3) (x){x} = 0`, finite distribution law from `[22]` (`hirschkoff:pous:fossacs07`), and remark that `"Probably the above are not the only laws that make =_L finer than ≈"`.
  - Public `MA` (`background.tex:120–165`) includes replication `!P`; `AL` (`tableFOR.tex`, `background.tex:522–560`) includes `¬`, `∨`, `0`, `|`, so `1comp := ¬(¬0 | ¬0) ∧ ¬0` is a valid closed `AL` formula.
  - Note on scope: `(P, Q)` uses `!` (part of public `MA`, matching `intro.tex:360` `"on MA"`). The analogous question on *finite* (replication-free) `MA` is not settled by `(P, Q)` (already disclosed in `TARGET.md:49`).

## 2. Independent Audit of `COUNTEREXAMPLE.md`
Counterexample: `P := in n. !in n. 0`, `Q := !in n. 0` (closed public `MA`).

- **Lemma 1 (`(Rep, Lin)` canonical form for `≡`):** Sound. Non-circular by recursion on `td`; all 7 axioms of `≡` preserve `(Rep, Lin)` and `supp(Lin) ∩ Rep = ∅`; (1)–(5) checked step by step.
- **Lemma 2 (Prime inversion for `R`):** Sound. `R` preserves `fv`, symmetry, and name-for-variable substitution; all 7 constructors checked; case `(d)` for `!A_0 R !B_0` holds cleanly via Lemma 1(4) and `(Cong)-|`; case `(f)` uses α-conversion and substitution closure without needing IH on open bodies.
  - *Typo nit (`COUNTEREXAMPLE.md:95`):* in `(Cong)-|` case (d), `(A_1 | A_2, B_1 | B_2 | B'')` should read `(A_1 | A_2, B_1 | B'_2 | B'')` (setting `B_2 := B'_2 | B''`).
- **Lemma 3 & Corollary 4 (`P ≈ Q`):** Sound. All 5 reduction cases (`Red-Open`, `Red-In`, `Red-Out`, `Red-Com`, `Red-Amb`) and barbs match strongly in 1 step; e.g., `m[P | R] | n[S] -> n[m[Q | R] | S]` and `m[Q | R] | n[S] -> n[m[Q | R] | S]` literally reach the same process modulo `≡`.
- **Section 2 (`P ≠_L Q`):** Sound. `P` is prime (hence `P |= 1comp`), while `Q ≡ in n. 0 | !in n. 0` splits into two non-`0` components (hence `Q |≠ 1comp`).
- **Lemmas 5–6 (`(H, T)` congruence):** Sound. `T(A) ≤ H(A)` holds inductively; `HT` is invariant under substitution, all 7 axioms of `≡`, `η`-law, `(1)–(3)`, and all finite capability/input distribution laws `M.(R | (M.R)^k) = (M.R)^{k+1}` and `(x)(R | ((x)R)^k) = ((x)R)^{k+1}` for all `k ≥ 1`.
- **Lemma 7 (`A =_L B ⇒ A ~_{HT} B`) & Corollary 8:** Sound.
  - Lexicographic induction on `(sd(A), size(A))` after `η`-normalization (which preserves `H`, `≃_int`, and `sd`) works for all 5 `H=0` constructors (`0`, `{m}`, `A_1 | A_2`, `!A_1`, `(x)A_1`).
  - *Proof-justification nit (`COUNTEREXAMPLE.md:171`):* in the `(x)A_1` case, `m ∉ fn(B)` alone does not imply `m ∉ fn((x)B'_2)` — counterexample: `B_1 = (y){x} | {x}` has `m ∉ fn((x)B_1)` yet `B_1{m/x} = (y){m} | {m}` has `m ∈ fn((y){m})`. Fix in 1 phrase: since `m ∉ fn(A_1) = fn((x)A_1)` (by Lemma 4.8(7)) and `B_2 = (x)B'_2 ≃_int (x)A_1` (hence `=_L`), the free-name formula `©m` (`expressiveness.tex:259–262`) forces `m ∉ fn((x)B'_2)`; substituting `x` back for `m` (capture-free since `m` cannot lie under a binder `(x)`) then gives `B_1 ≡ (x)B'_2 | {x}`, contradicting `η`-normality.
  - `T(A) = 1 ⇒ T(B) = 1` via Lemma 4.8(3),(4) and `H`-invariance is exact.
  - `(H(P), T(P)) = (1, 0) ≠ (1, 1) = (H(Q), T(Q))`, so `(P, Q) ∉ E`.
- *Minor citation nits:*
  - `COUNTEREXAMPLE.md:107,169` cites `Lemma 2.3` (`lem:basic-reduction`), which is commented out in `background.tex:346–399` of `arXiv:0806.3849` (though the 5-case reduction inversion follows immediately from Table 1 by induction on derivation depth).
  - `COUNTEREXAMPLE.md:36` parenthetical *"the single terms of Definition 2.1 together with messages"* omits `(x)` (though the definition itself lists all four prime constructors); `Definition 2.1` in `background.tex:236` is *Finite process* while `single` is prose at `background.tex:33`.

## 3. Clean-Room & Finder Verification
- **Independent zero-float clean-room verifier** (`scratch/check_hirschkoff08.py`, written before reading `verify.py`), exit `0`:
  - `LEMMA1_OK ax_checks=625` (all 7 `≡` axioms, round-trip Lemma 1(2), prime extraction Lemma 1(3)–(4), plus explicit check of `b1_nit = (x)((y){x} | {x})` confirming the missing `©m` citation nit and `α`-equivalent `η`-redex `(x)((y){y} | {x})`).
  - `HT_OK ht_P=(1, 0) ht_Q=(1, 1) h0_edges=6` (3-element algebra, all 7 `≡` axioms, `η` & substitution invariance for `(H, T)` and `sd`, `(1)–(3)`, finite `M`/input distribution laws for `k=1..5`, replicated input law `(1,0) != (1,1)`, `H=0` reduction/sd check).
  - `ONECOMP_OK P=True Q=False`.
  - `BISIM_OK contexts=15 exact=14 bounded=1` (14 exact finite-LTS greatest strong barbed bisimulations + 1 depth-3 bounded check for infinite-state `!m[_] | n[0]`).
- **Finder's [verify.py](../verify.py):**
  - AST audit: `lines=517 imports=['collections'] floats=0 divs=0 fdivs=0`.
  - `.venv/bin/python -B -W error -u targets/hirschkoff-0806.3849-al-sep-barbed/verify.py` exit `0`:
    `OK: struct_axioms=7 ht_checks=90 law_checks=161 HT(P)=(1, 0) HT(Q)=(1, 1) contexts=11 states_P=32 states_Q=31 bisim_pairs=36`.

## 4. Gate 2 Residuals
- Verify whether Hirschkoff–Pous `[22]` (`hirschkoff:pous:fossacs07`) or later work on the Ambient Logic explicitly states the replicated distribution law `M.!M.0 = !M.0` or notes incompleteness of `(1)–(3)` over `=_L` on public `MA` (note `TARGET.md` already cites `OCv2` finding 1 citer, Lozes–Villard 2010, on applied `π`-calculus).
- Note the open-question scope nuance: `(P, Q)` resolves the p. 4 question `"on MA"` negatively using replication `!`; the replication-free (*finite* `MA`) analogue remains open.
