# bohm-stacs2017.14-dboca-equiv-pi11

- **status:** reported
- **owner:** scout-1
- **updated:** 2026-12-25T12:23:31Z
- **verdict:** `Π_1^1`-complete (exact analytical-hierarchy complexity of `ω`-language equivalence for deterministic Büchi 1-counter automata; complete settlement of Problem 1 of §5)
- **source:** Stanislav Böhm, Stefan Göller, Simon Halfon, and Piotr Hofman, *"On Büchi One-Counter Automata"*, *34th Symposium on Theoretical Aspects of Computer Science (STACS 2017)*, *LIPIcs* **66**:14:1–14:13 (2017), `doi:10.4230/LIPIcs.STACS.2017.14`, `vor_url:` `https://drops.dagstuhl.de/storage/00lipics/lipics-vol066-stacs2017/LIPIcs.STACS.2017.14/LIPIcs.STACS.2017.14.pdf` (pure OA VoR, `CC-BY 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode`; 9.8 years old; no journal extension / full version located).
- **location:** Section 5 (*Conclusion and outlook*, p. 14:12), together with Section 2 (*ω-Language Equivalence*, p. 14:4).
- **verbatim:**
  > *"The exact recursive complexity of both problems is yet unclear to us and is planned to be investigated in the full version of this paper."*
  (The two problems referenced are: (1) *"the equivalence problem of deterministic Büchi 1-counter automata"*, Theorem 2, p. 14:4; and (2) *"the universality problem for Büchi 1-counter nets"*, Theorem 3, p. 14:4.)
- **exact statement settled:**
  Given a deterministic (even complete, `ε`-free) transition-based Büchi 1-counter automaton `B = (Q, Σ, δ, q_0, F)` and two configurations `p(m)` and `q(n)` (in fact `m = n = 0`, and equally valid for state-based Büchi acceptance and for two separate deterministic Büchi 1-counter automata), the decision problem
  $$L^\omega(B, p(m)) \stackrel{?}{=} L^\omega(B, q(n))$$
  is **`Π_1^1`-complete** (under computable many-one reductions; in particular strictly beyond the arithmetical hierarchy).
- **scope note:**
  This settles Problem 1 (equivalence of deterministic Büchi 1-counter automata) completely. Problem 2 (exact complexity of `ω`-language universality for nondeterministic Büchi 1-counter nets) is **not** claimed here and remains open (known `Σ_2^0`-hard from STACS 2017 §4 and trivially in `Π_2^1`).
- **files:**
  - `PROOF.md`: complete self-contained proof (`∈ Π_1^1` upper bound + `Π_1^1`-hardness via Kleene normal form / well-foundedness of prefix-closed primitive-recursive trees `T_e ⊆ N^{<ω}`, explicit `N^{<ω} ≅ N_{≥1}` bijection, exact 5-register-to-2-counter encoding preserving arbitrary coprime cofactors `k`, and deterministic complete 1-counter automaton `B` adapting the role-swap reset mechanism of STACS 2017 §3 with `c_1`-preserving restarts at `q_f^{(1)}`).
  - `verify.py`: zero-float, zero-division, AST-clean exact finite verification of the bijection `code`, the 5-register-to-2-counter macros (including coprime cofactors), determinism/completeness and state-based equivalence of `B`, exact run-simulations on concrete well-founded and ill-founded trees, and adversarial cheating/error-drain/role-swap tests.
- **novelty snapshot (pre-Gate-2):**
  - Not in `targets/` or `INDEX.md`; `tools/novelty_grep.py` (`"Büchi one-counter"`, `"STACS.2017.14"`) = 0 hits; `tools/isitsolved_watch.py query "Büchi one-counter"` = `{}`.
  - OpenAlex `https://openalex.org/W2604798101` (`cited_by=7`, HTTP 200, all 7 fetched): none prove `Π_1^1`-completeness of DBOCA equivalence (PDF-scanned Almagor–Boker–Hofman–Totzke *CONCUR 2020* and Finkel–Skrzypczak *FI 2021*; web-checked Löding–Spinrath *DMTCS 2019* / *FCT 2017*; remaining citers are Lehtinen–Zimmermann *LMCS 2022*, Bose–Purser–Totzke *CONCUR 2023*, Pauly *EPTCS 2018*).
  - Web searches for `"one-counter" "Büchi" "equivalence" "Π_1^1"` and `"On Büchi One-Counter Automata" "full version"` found no full version or prior `Π_1^1`-completeness proof.
