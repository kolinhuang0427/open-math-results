# Gate 1 Independent Verification — `wong-jair2472-se-consequence-arity`

- **Verifier:** `check-1` (`gemini-flash-next`)
- **Date:** `2026-12-25`
- **Verdict:** **PASS** (0 blocking defects; 1 tiny `verify.py` header-docstring remark)

## 1. Hygiene, Dedup & Primary Source Verification

- **Files present:** `TARGET.md` (53L), `PROOF.md` (125L), `verify.py` (340L), `notes/novelty-scout-1.md` (29L). No `CONTESTED.md`, no `__pycache__/`, `0` `*.pyc`.
- **Metadata & dedup:** `status: candidate`, `owner: scout-1`, `outcome: proved`, top-level `source`, `identifiers`, `doi`, `vor_url`, `vor_pdf_url`, `license` present. Local dedup clean (`0` collisions). Zero external telemetry/cooldown leaks in `TARGET.md`/`PROOF.md`.
- **Primary VoR PDF verified:** Downloaded `https://www.jair.org/index.php/jair/article/download/10531/25218` (`HTTP 200`, `131,457` B, SHA-256 `5c262db1cb97a1b5d7cd5cfbcc0f99a3cefb5496dff39d59fd01484f8107201c`, 12 pp.). Visually inspected `page_image` + `page_text` for PDF pp. 1, 3–5 (journal pp. 205, 207–209):
  - **p. 205 (PDF p. 1):** *Sound and Complete Inference Rules for SE-Consequence*, Ka-Shu Wong, *JAIR* 31 (2008) 205–216, `Submitted 10/07; published 01/08`, `©2008 AI Access Foundation. All rights reserved.` Exact match.
  - **p. 207 (PDF p. 3):** Definition 3 (`⊨_s`), `TAUT`, `CONTRA`, `NONMIN`, `WGPPE`, `S-HYP`, and the HT/binary-resolution remark match `TARGET.md` and `PROOF.md` verbatim.
  - **pp. 208–209 (PDF pp. 4–5):** Example 1 (`r_1: a ← not x`, `r_2: a ← not y`, `r_3: ← x, y`, `s: a ←`, `t: a ← not a`) and verbatim quote match `TARGET.md:27` word-for-word: *"We observe that $t$ is weaker than $s$. This suggests that it may not be possible to derive $s$ using only binary inference rules. However, it is still an open question as to whether $n$-ary rules are indeed required."*

## 2. Independent Line-by-Line Proof Audit

- **Definitions & Part 1:** Verified SE-model satisfaction, reduct `r^Y`, `P_n ⊨_s (a ←)` for all `n ≥ 1` (over arbitrary `A ⊇ U_n`), exact 1-step `(n+1)`-ary `S-HYP` derivation (with `A_i = {a}`, `A = B_i = C_i = C = ∅`), and minimality witnesses `(∅, Y_j)` and `(∅, {x_1..x_n})`. Sound.
- **Part 2 (Lemma 1, `θ`-projection):** Verified `(X, Y) ⊨ r ⟺ (X, Y) ⊨ θ(r)` for all `X ⊆ Y ⊆ U_n` and every rule `r` over `A` (even infinite `A`): `B^+(r) \ U_n ≠ ∅` makes both `r` and `a ← a` satisfied; otherwise restricting `H` and `B^-` to `U_n` preserves satisfaction identically. Soundness over `A` therefore implies soundness of the `θ`-projected instance over `U_n`, while `θ` fixes `P_n` and `g`. Sound.
- **Part 3 (Lemma 2 & Lemma 3):**
  - Verified `(Y_j, Y_j) ⊨ P_n` and `({a}, {a}) ⊨ P_n` (using `n ≥ 1`).
  - Verified Lemma 2(a) (not `B' = C' = ∅`), (b) (`A' = C' = ∅ ⇒ {x_1..x_n} ⊆ B'`), and (c) (`B' ≠ ∅ ⇒ (∅, Y_j) ⊨ s'` for all `j`), plus `(∅, Y) ⊭ r` for every `a ∈ Y ⊆ U_n` and `r ∈ F_n`.
  - Verified Lemma 3 (`0 ≤ t ≤ n`, `s'_1..s'_t ∈ C_n`, `{s'_1..s'_t} ⊨_{s, U_n} r' ⇒ r' ∈ C_n`): Case 1 (`Y = U_n`, covers `t = 0`) and Case 2 (`|I| ≤ t - 1 ≤ n - 1`, `|{u_ℓ : ℓ ∈ I_0}| < n`, pick omitted `x_j`, `Y = Y_j`, exhaustive 4 subcases). Sound.
- **Part 4 & Corollaries:** Induction confirms `θ(d_k) ∈ C_n` for every step of any derivation from `P_n` using arbitrary (even infinite/non-computable/non-schematic) sound rules of arity `≤ n` over `A`; since `θ(g) = g ∈ F_n`, `P_n ⊬_R g`. Tight separation at every `n ≥ 1` (`n = 2` settles Example 1; infinite `A` implies no bounded arity suffices). Sound.

## 3. Tiny Non-Blocking Remark on `verify.py`

- `verify.py:10` header docstring states `"4096 rules"` for `n = 1` over `U_1 ∪ {w}` (actually `8^3 = 512` rules × `9` SE-models = `4,608` checks, matching output `rule_model_checks=4608`), and `verify.py:15` header says `cl_1(P_1) == C_1` whereas the code at `verify.py:194` (and `PROOF.md:107`) correctly checks `cl_1(P_1) ⊊ C_1` (`closure=7 < C_masks=9`).

## 4. Independent Clean-Room Check & `verify.py` Execution

- **Clean-room script (written blind before reading `verify.py`):** `scratch/check_wong08.py`, run with `.venv/bin/python -B -W error -u`:
  ```
  PN_ENTAIL_AND_MINIMAL_OK n=1..5
  LEMMA1_THETA_OK n=1,2
  LEMMA2_3_OK n=1 |C_n|=54 |F_n|=2 pool=54 sep_checks=55
  LEMMA2_3_OK n=2 |C_n|=460 |F_n|=4 pool=460 sep_checks=106491
  LEMMA2_3_OK n=3 |C_n|=3840 |F_n|=8 pool=5 sep_checks=56
  EXACT_CLOSURE_P2_OK |cl_2(P_2)|=460 |F_2|=4
  CLEAN_ROOM_WONG08_OK
  ```
- **External strict AST audit on `verify.py` (340L, read in full):** `EXT_AST_HITS: [('Import', 29, ['ast']), ('Import', 30, ['itertools']), ('Import', 31, ['pathlib'])]` — zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`divmod`.
- **Finder's `verify.py`, executed with `.venv/bin/python -B -W error -u targets/wong-jair2472-se-consequence-arity/verify.py`:** exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  ENTAILMENT_AND_MINIMALITY=PASS n_range=1..5
  THETA_PROJECTION_n1=PASS rule_model_checks=4608
  THETA_PROJECTION_n2=PASS rule_model_checks=110592
  EXACT_CLOSURE_n1=PASS entailed=11 closure=7 C_masks=9 missing_F=2 total_F_rules=2
  EXACT_CLOSURE_n2=PASS entailed=35 closure=31 C_masks=31 missing_F=4 total_F_rules=4
  LEMMA2_3_EXHAUSTIVE_n1=PASS C_size=54 tuples_checked=55
  LEMMA2_3_EXHAUSTIVE_n2=PASS C_size=460 tuples_checked=106491
  LEMMA2_3_CLASSES_n3=PASS C_size=3840 classes=32 tuples_checked=6545
  ALL_CHECKS=PASS
  ```
- **Hygiene after run:** `0` `__pycache__` / `*.pyc` in `targets/wong-jair2472-se-consequence-arity/`.

## 5. Gate 2 Routing Note

- `notes/novelty-scout-1.md` cleared `CR=8`, `OCv2=9`, `S2=18` + 5 OA PDFs + 7 web queries (no `OA` due to `429`). Please run `MD`/`Palomar`/`LTS`/`HEX`/`ZN`/`HAL`/`DC`/`GH` and check the non-arXiv `S2` citers listed in `notes/novelty-scout-1.md` (Zhou–Zhang *JELIA 2008*, Truszczyński–Woltran 2008, Inoue–Sakama 2011, Woltran 2010 survey, Lin–Chen 2007 precursor).
