# Gate 1 Independent Check — `lehmann-cs0202018-conser-ext`

- **Checker:** `check-2`
- **Verdict:** **PASS** (R1; zero fixes, zero nits)
- **Checked at:** `2026-12-23T01:18:17Z`

## 1. Primary-Source Statement & Metadata Match
- **Primary source:** `tools/.arxiv_cache/eprint/cs_0202018.src` (`arXiv:cs/0202018v2`, single gzipped LaTeX file, `2,717` lines, extracted to scratch).
- **Verbatim statements & axioms verified:**
  - Section 11 open problem (`L2417–2420`): exact verbatim match to `TARGET.md` L23–26.
  - Theorem 7 `the:conser` (`L2032–2047`): exact verbatim match to `TARGET.md` L32–47.
  - Inclusion (`L379–380`), Idempotence (`L383–384`), CM (`L399–401`), CondM (`L425–426`), TM (`L470–472`), Cumulativity `le:cum` (`L484–503`), `the:main` (`L1222–1243`), `eq:orleftintro` (`L1637`), `eq:orrightintro` (`L1651–1652`, both left and right disjuncts), Weak Compactness (`L1735–1737`), `the:propcalc` (`L1862–1877`), `the:pref1` (`L2079–2083`), and the erroneous proof line `L2049–2053` — all match verbatim.
- **CrossRef:** `10.1093/logcom/11.2.229` — *Journal of Logic and Computation* `11(2):229-256`, `2001-04-01`, `['Lehmann']`, `cites=30` — exact match.
- **`isitsolved_watch.py query --no-fail`:** `cs/0202018` (`0`), `0202018` (`0`), `Lehmann` (`1` unrelated outclaim), `conservative extension` (`0`), `KLM` (`1` unrelated report).
- **`CHARTER.md` L15/L48 compliance:** Full refutation of **both** parts of the Section 11 open problem (arbitrary infinite `R`, weakly compact `C`) **and** Theorem 7 (`the:conser`) itself (finite `|P| = 4`, `R = {p_3}`).

## 2. Proof Audit (`COUNTEREXAMPLE.md`)
- **Choice-function & direct axiom proofs (1)–(2):** Airtight for every `P = {p_0, p_1, p_2} ⊔ R` with `R ≠ ∅` (note `R ≠ ∅` genuinely prevents `∅ ⊆ {p_0} ⊆ {p_0, p_2}` from breaking TM). `D_M` has exact size `9`; `f_0` satisfies DP, Contraction, Coherence, and Local Monotonicity; `C(A) = overline(f_0(hat(A)))` matches all 5 cases; Inclusion, Idempotence, CM, CondM, TM, Weak Compactness (finite witness size `≤ 3`), and singleton consistency (`C(∅) = R ≠ P`, `C({x}) ≠ P`) all hold.
- **Non-existence of `C'` (3):** Airtight. Uses only Inclusion, Idempotence, CM (via `le:cum` → `(*)`), `eq:orleftintro` (at `A = ∅`), `eq:orrightintro` (both sides), and conservativity on `{p_0}, {p_1}, {p_2}`. Every syntactic term (`p_1 ∨ p_2`, `p_0 ∨ p_2`, `φ = p_0 ∨ (p_1 ∨ p_2)`) is tracked with zero associativity/commutativity assumptions; Steps 2–6 derive `p_2 ∈ C'({p_0})`, contradicting `p_2 ∉ C({p_0}) = {p_0, p_1}`.
- **Root-cause diagnosis (`L2049–2053`):** Airtight (`the:propcalc` requires closure under negation, inapplicable to bare `P`; `{a, b, c} ∉ D_M` admits no valid extension of `f_0`).

## 3. Clean-Room & Author Verification
- **Clean-room script (written & run before reading author `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_lehmann_0202.py`
  - AST check: `CLEANROOM_AST: CLEAN` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
  - Run (`.venv/bin/python -B -W error -u`): exit `0`, printed `CLEANROOM_LEHMANN_0202_PASS` (verifies `D_M`, `f_0`, zero extension to `{a,b,c}`, all 5 axioms + WC + singleton consistency + exact `f_0` correspondence on `|P|=4` and `|P|=5`, and full syntactic proof check of Steps 2–6).
- **Author `verify.py` (read all `324` lines & run only after clean-room PASS):**
  - External AST check: `IMPORTS: []`, `BAD: []` (zero `float`, `complex`, `eval`, `exec`, `open`, `Div`, `Pow`, `Mod`, `FloorDiv`).
  - Run (`.venv/bin/python -B -W error -u targets/lehmann-cs0202018-conser-ext/verify.py`): exit `0`, printed `PASS (f0 DP/Cont/Coh/LM on 9-set D_M; C4 and C6 exact+5 axioms+WC+singleton-cons; no ext to {a,b,c}; 3-loop violation; formal proof checked: p2 derived in C'({p0}) contradicting C4({p0}) = {p0, p1})`.
  - No `__pycache__/` or stray `.src` files in `targets/lehmann-cs0202018-conser-ext/`.
