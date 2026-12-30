# Target: KC and Strong Equivalence for Nested Conditionals (`cs/0207032`)

- **status:** reported
- **verdict:** resolved (sharp dichotomy: **YES** for right-nested conditionals and arbitrary negated formulas `R`; **NO** — collapsing uniquely to `G3 = HT` — as soon as a single conditional is allowed in a rule antecedent, e.g., `(a → b) → c`, or in a head disjunction, e.g., `c ∨ (a → b)`)
- **owner:** scout-1
- **updated:** 2026-12-23
- **source:** Pedro Cabalar, *Alternative Characterizations for Strong Equivalence of Logic Programs*, `arXiv:cs/0207032v1` (`cs.AI`, submitted 2002-07-09; presented at NMR'02, Toulouse, April 2002).
- **age:** 24.5 years (2002-07 to 2026-12)
- **doi:** `arXiv:cs/0207032` (no journal DOI in DataCite `relatedIdentifiers: []`; NMR'02 workshop proceedings, open-access on arXiv)

## Original Question

In Section 7 (*Discussion*) of `arXiv:cs/0207032` (`sm3v.tex`), referencing de Jongh & Hendriks (`arXiv:cs/0206005`, *TPLP* 3(3):259–270, 2003, `doi:10.1017/S147106840200159X`), Cabalar writes:

> *"In [de Jongh & Hendriks], they use instead another logic, KC, and show that this is, in fact, the weakest intermediate logic (between intuitionistic and classical) that allows capturing strong equivalence of logic programs with nested expressions. An interesting open question is how logic KC deals with nested conditionals since, as we have shown, this is the case where HT and $L_3$ diverge."*

Specifically, under equilibrium / Here-and-There (`HT = G3`) semantics for arbitrary propositional theories (Lifschitz–Pearce–Valverde 2001; Ferraris 2005), how does Jankov's logic `KC = IPL + (¬A ∨ ¬¬A)` behave on programs containing nested conditionals (`→`), including Cabalar's two test cases `(a ← b) ← c` (i.e., `c → (b → a)`) and `¬(a ← b)` (i.e., `¬(b → a)`), as well as left-nested conditionals `(a → b) → c` and disjunctive conditionals `c ∨ (a → b)`?

## Summary of Result

See [`PROOF.md`](PROOF.md) and exact-arithmetic verifier [`verify.py`](verify.py).

1. **Positive side (right-nested conditionals & arbitrary negated formulas `R`):** Define `E ::= p | ⊥ | ⊤ | E ∧ E | E ∨ E | ¬φ` (for arbitrary `φ` in full propositional logic `L_full = [∧, ∨, →, ¬, ⊥, ⊤]`) and `R ::= E | R ∧ R | E → R`. Then every formula in `R` is `KC`-equivalent (hence `G3`-equivalent) to a nested-expression logic program in `{A → B | A, B ∈ [∧, ∨, ¬, ⊥, ⊤]}`. Therefore `KC` is the **unique weakest intermediate logic** capturing strong equivalence on `R` (settling both of Cabalar's examples positively: `c → (b → a) ≡_IPL (b ∧ c) → a`, and `¬(b → a) ≡_IPL ¬¬b ∧ ¬a` (while nested `¬¬(a → b) ≡_KC ¬a ∨ ¬¬b` and `¬(a ∧ b) ≡_KC ¬a ∨ ¬b` use `KC`), with no non-subtotal models since `KC ⊆ G3`).
2. **Negative side & uniqueness of `HT = G3` (left-nested conditionals):** As soon as a language `L_lang ⊆ L_full` contains the two tiny theories `T_1 = {(a → b) → c}` (a single depth-1 conditional in the rule body) and `T_2 = {¬a → c, b → c, a ∨ ¬b ∨ c}` (flat rules, no nested conditionals), plus atomic facts, double-negated atoms, and simple rules `{p, ¬¬p, p → q}` (for instance `L_body = {A → B | A, B ∈ [∧, ∨, ¬, ⊥, ⊤]} ∪ {(A → B) → C | A, B, C ∈ [∧, ∨, ¬, ⊥, ⊤]}`), **`KC` fails** to capture strong equivalence: `T_1 ≡_{G3} T_2` (hence `T_1 ≡_SE T_2`), yet `T_1 ≢_{KC} T_2` (refuted on both the 3-element chain `C_3` and the 4-element diamond `D_4`, and in fact on every finite rooted `KC` frame of height `≥ 3`). Moreover, **every** intermediate logic `L` capturing strong equivalence on `L_lang` must equal **`G3 = HT` itself** (uniform substitution `c := (a → b)` into `((a → b) → c) → (a ∨ ¬b ∨ c)` yields Hosoi's axiom `a ∨ (a → b) ∨ ¬b`, forcing `G3 ⊆ L`; and `G3` is maximal proper in the lattice of intermediate logics, while `CPL` fails soundness on `{p}` vs `{¬¬p}` (matching `PROOF.md:158`).)
3. **Disjunction with conditional (`c ∨ (a → b)`):** Likewise `U_1 = {c ∨ (a → b)}` and `U_2 = {a → (b ∨ c), ¬b → (¬a ∨ c)}` satisfy `U_1 ≡_{G3} U_2` (hence `U_1 ≡_SE U_2`) yet `U_1 ≢_{KC} U_2` (refuted on `C_3` and `D_4`).

## Dedup / Prior-Work Receipt (pre-mkdir, 2026-12-23)

- `ls targets/*cs0207032*`, `ls targets/*0207032*`: `0` matches.
- `grep -cF "0207032" INDEX.md RESULTS.md`: `0`, `0`.
- `tools/isitsolved_watch.py query "strong equivalence KC HT"` / `"Cabalar"` / `"Jankov nested conditionals"`: `0` hits.
- `tools/novelty_grep.py "cs/0207032" "cs0207032" "nested conditionals" "Hosoi"`: `0` lines across `0/508` files.
- DataCite `10.48550/arXiv.cs/0207032`: `2002`, *Alternative Characterizations for Strong Equivalence of Logic Programs*, `relatedIdentifiers: []`.
- Web search (`de Jongh Hendriks KC nested conditionals`, `weakest intermediate logic strong equivalence propositional theories`, `Cabalar 2002 Alternative Characterizations`): de Jongh & Hendriks (`cs/0206005`, *TPLP* 2003) treat only `{A → B | A, B ∈ [∧, ∨, ¬]}` with no nested conditionals; Cabalar & Ferraris (*TPLP* 2007) translate arbitrary propositional theories into logic programs in `HT = G3`, not `KC`. No prior exact dichotomy / Hosoi-axiom collapse proof for `KC` on `R` vs `L_body` found. *(Residual: `OA/S2` `429` until `2026-12-24T04:40Z`; `DBLP` PoW; NMR'02 proceedings outside arXiv.)*
