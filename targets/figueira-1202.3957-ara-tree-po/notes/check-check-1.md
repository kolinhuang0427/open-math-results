# Gate 1 Independent Verification — `figueira-1202.3957-ara-tree-po`

**Verdict: PASS** (0 blocking defects; 3 minor non-blocking nits)
**Verifier:** `check-1` (independent Flash Gate 1 check)
**Target:** `targets/figueira-1202.3957-ara-tree-po/` (`owner: scout-3`)
**Primary Source:** Diego Figueira, *"Alternating register automata on finite data words and trees"*, *Logical Methods in Computer Science* (**LMCS**), Vol. **8**(1:22), pp. 1–43, 2012, `doi:10.2168/lmcs-8(1:22)2012`, `https://lmcs.episciences.org/907/pdf`, `CC-BY-ND 2.0`.

## 1. Structural, Hygiene, and Dedup Checks

- Files present: `TARGET.md` (5,728 B), `PROOF.md` (34,213 B), `verify.py` (35,229 B). No `CONTESTED.md`, no `__pycache__/`.
- Local dedup: 0 prior entries in `targets/`, `INDEX.md`, or `RESULTS.md` for Figueira 2012 Open question 3.24.
- Metadata & prose hygiene: bare YAML `status: candidate` and `owner: scout-3`, `vor_url`, `license`, `## Scope and Non-Claims` present in both `TARGET.md` and `PROOF.md`, relative links only. Hygiene grep matched only `TARGET.md:3:owner: scout-3` (zero `.tex`/`.src`/`tools/`/`file://`/internal-agent leaks).

## 2. Primary Source Verification (Compiled OA VoR PDF)

Downloaded `https://lmcs.episciences.org/907/pdf` (`HTTP 200`, 1,211,452 B, 43 pp.) and verified pp. 1, 7–12, 17–20, 43:
- Header & license: *LMCS* Vol. 8 (1:22) 2012, submitted Nov. 5, 2010, published Mar. 10, 2012, `doi:10.2168/LMCS-8(1:22)2012`, `CC-BY-ND 2.0` (p. 43).
- Open question 3.24 (p. 19), Proposition 2.7 / Lemma 2.8 (p. 8), Definition 3.1 / eqs. (3.1)–(3.16), and Remark 3.23 (p. 19) match `TARGET.md` and `PROOF.md` verbatim with no quantifier or hypothesis drift.

## 3. Mathematical Audit & Clean-Room Check

Line-by-line audit of `PROOF.md`:
- **Lemma 1 (Meet Stabilization):** sound.
- **Definition 1 (`(b, c)`-tree-like domain) & examples:** sound.
- **Lemma 2 (Meet-Closure, $|cl(S)| \le 2|S| - 1$, membership in $\mathcal{F}_{b,c}$):** sound.
- **Lemma 3 (WQO via Kruskal's tree theorem on $\Sigma' = \Sigma \cup \{\mathrm{ROOT}\}$ + bottom-up DP matching):** sound.
- **Lemma 4 (4-case / 7-subcase Extension Lemma `1`, `2a`, `2b`, `3a`, `3b`, `4a`, `4b`):** sound.
- **Lemma 5 (Effectiveness & Colimit Realization $G_1 \subseteq \cdots \subseteq G_k$):** sound, including dead-child subdivision in Case 4a and dead-component reuse in Case 3b.
- **Lemma 6 (`rdc`):** sound across non-data rules, `spread`, `guess`, and moving steps.
- **Theorem 1 & Corollary 1:** sound (decidability and domain blindness depending only on $(b, c)$ via Proposition 2.7 / Lemma 2.8).

Independent zero-float clean-room verifier (`scratch/check_figueira12.py`, written before reading `verify.py`) ran with `.venv/bin/python -B -W error -u`:
- Verified Lemma 1 meet stabilization on a finite ternary tree of depth 3 (40 nodes), Lemma 2 closure & $|cl(S)| \le 2|S| - 1$ + branching/Steiner bounds (200 random subsets), all 7 subcases `{1, 2a, 2b, 3a, 3b, 4a, 4b}` of Lemma 4 (including `4b` on `F1_gap = {(0, ()), (0, (0, 0))}` with `d = (0, (0, 1))`), and the Case 4a dead-child subdivision identity.
- Result: exit `0`, `CLEAN_ROOM_FIGUEIRA12_ALL_OK`.

## 4. Audit & Execution of `verify.py`

Read `targets/figueira-1202.3957-ara-tree-po/verify.py` (996 lines) in full:
- `kruskal_embeds` DP recurrence (Option 1 subtree descent, Option 2 `u -> v` with injective bipartite matching of children, plus root matching), `lemma4_extend`, `colimit_insert`, `stretch`, `step_forest_cfg` (incl. `spread` removal before broadcast and `guess` deletion-before-insertion), `decide_emptiness`, and `verify_rdc_on_automaton` are exact.
- External AST audit: `EXT_IMPORTS: ['ast']`, `EXT_AST_HITS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` and zero `decimal`/`fractions`/`math`/`cmath` imports).
- Executed `.venv/bin/python -B -W error -u targets/figueira-1202.3957-ara-tree-po/verify.py` (exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `KRUSKAL_EMBED_DP_OK pairs=49`
  - `LEMMA4_ALL_7_SUBCASES_OK checks=49`
  - `LEMMA5_COLIMIT_OK checks=10`
  - `STRETCH_EMBED_OK words=10`
  - `ARA_WSTS_OK star3_steps(2,1/3,1/w,1)=(367/371/371) gs_steps(unsat/sat)=(600/697) rdc_checks=(160/228)`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__/` check: 0 directories.

## 5. Non-Blocking Nits

1. **Docstring typo in `verify.py` (lines 275, 390, 467):** says `8 subcases` while there are 7 named subcases (`1`, `2a`, `2b`, `3a`, `3b`, `4a`, `4b`), matching `verify.py:984` (`LEMMA4_ALL_7_SUBCASES_OK`) and `PROOF.md:182`.
2. **Lemma 5(2) empty-$F_0$ edge case (`PROOF.md:124–140`):** when a moving step $\triangleleft$ has $\Delta_1 = \emptyset$, $F_0 = \emptyset$; noting that reusing any node of $G_j$ as $e_1$ gives $G_{j+1} = G_j$ makes the induction explicitly complete (already handled safely in `verify.py:794`).
3. **Lemma 6 `spread` wording (`PROOF.md:166`):** writes `f(e'') ≠ d' for all e'' ≠ e`, omitting the case `e'' = e, q_2 ≠ q` which likewise lies in `Δ(ρ) \ {(q, d')}` (already handled accurately in `verify.py:785`).
