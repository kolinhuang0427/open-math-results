# Gate 1 + Gate 2 Check Report — `targets/barbero-1610.03406-if-gh1-or/` (`check-1`)

**Verdict: PASS** (`0` blocking mathematical, primary-source, or verifier defects).

## 1. Gate 1 — Primary Source Audit
Verified directly against `tools/.arxiv_cache/eprint/1610.03406_dir/IFtreeslongarx.tex` (`arXiv:1610.03406`, Fausto Barbero, *Complexity of syntactical tree fragments of Independence-Friendly logic*, published as *Annals of Pure and Applied Logic* **172**(1):102859, 2021, `DOI:10.1016/j.apal.2020.102859`):
- **Conjecture `\label{GH1ORTEO}` (`L1272–1276`):** Quotes in [`TARGET.md`](../TARGET.md) match `IFtreeslongarx.tex L1272–1276` verbatim (*"Suppose an IF regular tree prefix has no conjunctions, and it is not GH2($\lor$), coordinated, Henkin nor signalling. Then it is in the FO complexity class."* + `L1276`: *"However, we have no fully convincing proof of this statement."*).
- **Exact definitions verified against source:**
  - Regular IF tree prefix (`Def. \ref{REGU2}`, `L718–724`), sentential completing function (`Def. \ref{DEFCF}`, `L731–744`), complexity class `FO` (`L852–858`), `depends` (`L890`), `Henkin` (`L897–901`), `signalling` (`L903–907`), `GH1(\lor)` / `GH2(\lor)` (`L945–951, L1085–1095`), `coordinated` (`L959–966`), team semantics (`L240–249`), and `Prop. \ref{TEOCONS}` (`L257–261`).
  - Equivalence rules (`L365–506`): `Prop. \ref{VARIANT}`, `Prop. \ref{UNIDEP}`, `Prop. \ref{DEPEX}`, `Prop. \ref{UNISWAP}`, `Prop. \ref{SWAP}`, `Prop. \ref{STRONGEXTRACTION}`, `Prop. \ref{TEOSUBEQ}`.
  - Author's unfinished commented draft (`L2335–2486`) confirmed (`%THIS CASE DOES NOT WORK.` at `L2428`, `*****THIS APPEAL TO NORMALIZATION LOOKS WRONG` at `L2446`).
- **Scope / Gap Disclosures:** Paywalled *APAL* 2021 VoR PDF and Springer *AML* `10.1007/s00153-021-00781-8` PDF were not downloaded; `notes/lit-check.md` documents Crossref, OpenCitations, `novelty_grep.py`, `isitsolved_watch.py`, and web search checks.

## 2. Gate 2 — Mathematical Proof Audit (`PROOF.md` `L1–126`)
- **Definitions (`§1`, `L1–32`):** Exact match to `IFtreeslongarx.tex`; regularity + global alpha-renaming (`Prop. VARIANT`) ensures no variable extracted by `Prop. STRONGEXTRACTION` occurs in the sibling disjunct or any sentential completion $\hat{e}(L)$ (`e(P) \in \mathrm{QFree}(IF)`). Because IF tree prefixes are positive (no negation outside `QFree`), `Prop. UNIDEP` and `Prop. DEPEX` preserve sentence truth equivalence cleanly.
- **Step 1 — Block Normalization (`Lemma 1`, `L48–71`):**
  - `UNIDEP`, `UNISWAP`, `SWAP`, and `DEPEX` inside a quantifier block strictly preserve `(H)` (including unordered `Henkin` per `L898` and non-signalling under `DEPEX` since any cleared slash set contains no universals).
  - Earliest-$\exists$ (`v`) / deepest-$\forall$ (`a`) selection forces interior segment between `a` and `v` to be `b_1...b_p` ($p \ge 0$ universals with $b_j \notin V$) followed by `e_1...e_q` ($q \ge 0$ existentials with $e_i \in V$), enabling `SWAP` ($q$ times), `UNISWAP` ($p$ times), `SWAP`+`UNIDEP` across `(a, v)` while keeping $v$ below `b_1...b_p`, strictly reducing $\Phi_{\mathrm{inv}}(B)$ by `1` without crossing any $\lor$.
- **Step 2 — Safe-Frontline Extraction (`Lemmas 2 & 3`, `L75–114`):**
  - Frontline disjunction $\lor$ guarantees $L$ and $R$ are single quantifier blocks (no lower $\lor'$ with quantifiers in scope).
  - `Lemma 2` (`L79–96`): Extracting leading $\forall y_0$ via `Prop. STRONGEXTRACTION` preserves regularity and avoids creating Henkin, signalling, `GH2(\circ')`, or coordinated patterns at all $\circ' \preceq_{T'} \lor$ (verified across all role assignments for $y_0$, including `WLOG b = y_0` in coordinated where $w$ cannot precede $\lor$ on the branch to $R'$).
  - `Lemma 3` (`L98–114`): At most one of two quantified disjuncts can be `GH1(\lor)`-unsafe under `(H)` (else $\mathrm{GH2}(\lor)$, Henkin, or signalling holds in $T$); extracting a safe leading existential $(\exists e_1/E_1)$ preserves regularity, `(H)`, and all ancestor dependencies.
- **Step 3 — Termination & FO Collapse (`L117–126`):** Potential $\mu(T)$ is invariant under `Lemma 1` and drops by `1` per frontline extraction; $\mu(T^*) = 0$ leaves a single prenex block whose slash sets are all $\emptyset$ by Block Normal Form (`1., 2., 3.`) + regularity (`0.`), yielding a first-order sentence by `Prop. \ref{TEOCONS}`.

## 3. Independent Blind Verification (`notes/indep_check_check-1.py`)
Written and run BEFORE reading `verify.py` (`PYTHONDONTWRITEBYTECODE=1`):
- Command: `PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/barbero-1610.03406-if-gh1-or/notes/indep_check_check-1.py`
- Output:
  - `[1/4]` Canonical IF patterns & Barbero's trap tree `T_0` PASS
  - `[2/4]` `Compiled 409 valid (H) trees (56 GH1(or)) with 0 failures PASS`
  - `[3/4]` Adversarial multi-inversion blocks & 3-level nested ORs PASS
  - `[4/4]` `Exact Team-Semantics vs Tarskian FO equivalence verified across 60 instances PASS` (`|M|=2` and `|M|=3`, checking exact `IFtreeslongarx.tex L241–249` team semantics vs `eval_fo`)
  - `ALL INDEPENDENT CHECKS PASSED (943563125 ns)` (`1.09 real`, `25,985,024` B max RSS, exit `0`)
- AST check: `lines= 1026 floats= [] divs= [] random= []`

## 4. Target Verifier Audit (`verify.py`)
- Read [`verify.py`](../verify.py) (`L1–775`). Exact match to `IFtreeslongarx.tex` definitions and `PROOF.md` algorithm (`block_normalize`, `reduce_to_fo`, `eval_tree_team`, `eval_fo`).
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/barbero-1610.03406-if-gh1-or/verify.py`
- Output:
  - `Suite 0 PASS: pattern classifier, regularity, and Barbero equivalence rules verified.`
  - `Suite 1 PASS: T_0 multi-OR trap tree, dual-E GH1, |M|=2 and |M|=3 semantics verified.`
  - `Suite 2 PASS: exhaustive bounded templates (1125 (H) trees, 110 GH1, 24 dual-E GH1) -> 100% collapsed to FO.`
  - `Suite 3 PASS: 500 deterministic LCG multi-OR (H) trees (44 GH1, 12 exact team-vs-FO checks) -> 0 failures.`
  - `ALL VERIFICATION SUITES PASS (elapsed_ms=5663)` (`5.73 real`, `21,217,280` B max RSS, exit `0`)
- AST check: `lines= 775 floats= [] divs= [] random= []`
