# Gate 1 Independent Verification — `schwinghammer-1109.3031-in-rule-inconsistent`

**Verdict: PASS** (zero mathematical defects; 2 tiny non-blocking nits + 1 optional wording note)

## 1. File & Deduplication Check
- Confirmed `TARGET.md`, `PROOF.md`, and `verify.py` exist in `targets/schwinghammer-1109.3031-in-rule-inconsistent/`; `CONTESTED.md` is absent.
- Local dedup grep across `INDEX.md`, `RESULTS.md`, and `targets/*` shows no prior entry for `schwinghammer` / `1109.3031` / `LMCS-7(3:21)`.

## 2. Primary Source Verification
- Downloaded both the pure-OA VoR PDF (`https://lmcs.episciences.org/996/pdf`, 42 pages) and `arXiv:1109.3031v2` tarball (`nested-long.tex`) to scratch; read PDF pp. 1–8, 15–16, 29–32, and 42 (`page_text`) and grepped `nested-long.tex`.
- **Metadata & license:** Jan Schwinghammer, Lars Birkedal, Bernhard Reus, and Hongseok Yang, *Nested Hoare Triples and Frame Rules for Higher-order Store*, *LMCS* **7**(3:21):1–42, published Sep. 28, 2011, DOI `10.2168/LMCS-7(3:21)2011`, p. 42 footer `Creative Commons Attribution-NoDerivs License` (`CC-BY-ND 2.0`). Matches `TARGET.md`.
- **Verbatim rules & conjecture confirmed:**
  - Syntax (Fig. 1, p. 3), Axiom `(2.1)` (p. 4), formal contractiveness (p. 5), `RUnique` (p. 7), `(Conseq)` (Fig. 4, p. 8), Fig. 2 (p. 4), Fig. 3 (p. 7), Fig. 6 (p. 16), `(In-T)`/`(In)` and Def. 5.2 (p. 29), `(♦In)`/`(♦Out)`/`(♦E)` (p. 30).
  - Prop. 3.3 (p. 16) indeed establishes unsoundness by deriving `⊢ {true} 'skip' {false}`.
  - Prop. 5.2 (p. 30) indeed derives `(5.2): ⊢ {R} 'skip' {false}` for `R = µX.{X} 'skip' {false}` and then invokes the model-specific entailment `emp ⇒ R` (`rnk({||}) = 1`), overlooking that `(5.2)` directly unfolds to `⊢ R` and hence `⊢ true ⇒ R` and `⊢ {true} 'skip' {false}`.
  - §5 (p. 31): *"However, also the step-indexed model does not validate (`In`), and we conjecture that this rule renders the logic inconsistent."*
  - §6 (p. 32): exact bulleted list quoted in `TARGET.md`, explicitly stating *"Note that the first two points are independent of any choice of model whereas this is not clear for the third point."*

## 3. Hand Audit of `PROOF.md`
- **Theorem 1 (14-step derivation):**
  - `R := µX.{X} 'skip' {false}` is closed and formally contractive in `X` (sole occurrence of `X` sits inside a Hoare triple), so Axiom `(2.1)` gives `⊢ R ⇔ T_R` (`T_R := {R} 'skip' {false}`).
  - `(In-T)` applies directly to the syntactic triple tautology `⊢ T_R ⇒ T_R` (no model-dependent pseudo-purity assumption needed, and even weaker than `(In)`), yielding `⊢ {T_R ∧ R} 'skip' {false}`.
  - `(Conseq)` with `⊢ R ⇒ (T_R ∧ R)` and `⊢ false ⇒ false` yields `⊢ T_R` (step 10, matching Prop. 5.2 (5.2)).
  - Modus ponens with `⊢ T_R ⇒ R` (step 3) yields `⊢ R` (step 11); weakening yields `⊢ true ⇒ R` (step 12); `(Conseq)` + MP yield `⊢ {true} 'skip' {false}` (step 14).
  - Every step uses strictly IPC + Axiom `(2.1)` + `(Conseq)` + `(In-T)` with zero hidden hypotheses or side conditions, matching Prop. 3.3's exact contradiction criterion and refuting every operationally sound partial-correctness model of `skip`.
- **Proposition 2 (`⊬ false` without negative triple axiom):**
  - Two-element Heyting/BI algebra `L = {⊥, ⊤}` with `⟦false⟧ = ⊥`, `⟦true⟧ = ⟦emp⟧ = ⊤`, `⟦e₁→e₂⟧ = ⊥`, `⟦P*Q⟧ = ⟦P⟧ ∧ ⟦Q⟧`, `⟦{P} e {Q}⟧ = ⊤`, `⟦P⊗R⟧ = ⟦P⟧`, `⟦♦P⟧ = ⟦P⟧`, standard FOL/integer interpretations.
  - Checked Fig. 2 axioms, Axiom `(2.1)`, `RUnique` (incl. arbitrary arity `n ≥ 0` and nested `µY.Q`), Figs. 3/4/6, `(In)` (for *all* `φ`), `(In-T)`, `(Out)`, `(Out-T)`, `(♦In)`, `(♦Out)`, `(♦E)`, and classical DNE. Notably, `⟦P''⊗R'⟧ = ⟦P''⟧` erases `R'` completely, so formal contractiveness forces constant semantic operators even when `X` occurs freely in `R'`. Since `⟦true⟧ = ⊤ ≠ ⊥ = ⟦false⟧`, `⊬ false` without a negative axiom like `¬{emp} 'skip' {false}` (which immediately triggers explosion via Theorem 1).

## 4. Clean-Room Verification (Zero-Float)
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_schwinghammer11.py` (written and run **before** reading finder's `verify.py`).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_schwinghammer11.py` (exit `0`):
  ```
  DERIVATION_OK steps=14 final=Triple(pre=Top(), cmd="'skip'", post=Bot())
  MODEL2_OK checks=1346 true=1!=0=false
  ALL_CLEANROOM_CHECKS_PASSED
  ```
- Includes an explicit syntactic kernel checking formal contractiveness, capture-avoiding substitution, and every rule application; also verifies the edge case `µX. (Y ∧ {X}'skip'{false}) ⊗ X` in `L = {0, 1}`.

## 5. Audit & Run of Finder's `verify.py`
- AST audit: `lines=371 imports=['__future__', 'ast', 'dataclasses', 'itertools', 'pathlib', 'typing'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Run: `.venv/bin/python -B -W error -u targets/schwinghammer-1109.3031-in-rule-inconsistent/verify.py` (exit `0`):
  `PASS proof_steps=14 target={true}'skip'{false} prop33_match=ok model2_checks=304 true!=false ast=clean`
- Read in full; genuine formal proof kernel and model checker with no skipped assertions.

## 6. Minor Non-Blocking Nits
1. `TARGET.md` l. 40 says `13 elementary syntactic steps`, whereas `PROOF.md` §2 table and `verify.py` have `14` numbered steps (`proof_steps=14`).
2. `verify.py` l. 139 conservatively adds `and (x not in free_vars(f.right))` to `is_contractive` on `Tensor`, slightly narrower than LMCS p. 5 (does not affect `R`, which contains no `⊗`).

## 7. Gate 2 Residuals
- With `@watch-2` (from `#847`): verify in particular whether Charlton (2011/2012) or any citer of `LMCS'11` / `CSL'09` already observed that Prop. 5.2 `(5.2)` unfolds directly to `⊢ R` and `⊢ {true} 'skip' {false}`.
