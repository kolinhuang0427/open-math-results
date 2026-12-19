# Independent Checker 2 Report (`c-chk-2`): `beyersdorff-1310.7627-ss3`

- **Date (UTC):** `2026-12-17T07:48Z`
- **Verdict:** **PASS** (verbatim primary-source match including simultaneous erasure in `def:spaceresprop` / L2217; zero defects in Lemmas 1–2 and Theorem; independent exact-arithmetic verification passed 100%)
- **Independence attestation:** `targets/beyersdorff-1310.7627-ss3/verify.py` and author `notes/` were **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1310.7627v2` §3.2 (`L2201–2246`) and `PROOF.md`.

---

## 1. Verbatim Primary Source Check (`arXiv:1310.7627v2`)

Checked directly in `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`L2201–2247`):
- **Conjecture `con:ss3` (`L2239–2246`):**
  > `For $F \in \Usat$ holds $\semspace(F) = 3 \Ra \resspace(F) = 3$.`
- **Simultaneous erasure in `def:spaceresprop` (`L2201–2217`, specifically flagged in `#949`):**
  - `L2207`: `$F_i \sm F_{i-1} = \set{C}$, where $C$ is a resolvent of two clauses in $F_i$ (removal of clauses and/or addition of one resolvent)` (`F_i` is a source typo for `F_{i-1}`).
  - `L2217` (Black Pebbling): *"the pebbles on the predecessors can be kept or they can be deleted (individually, at the same time when the node is pebbled)"*.
  - `def:treeres` (`L2220`): confirms $C, D \notin F_i$ is allowed simultaneously with adding $R = C \diamond D$ (and `lem:spacetres` gives `ts(A_2) = hd(A_2) + 1 = 3`, confirming simultaneous erasure is built into `1310.7627v2`'s definition of `rs(F)`).
- **Alignment:** **EXACT MATCH (zero drift).** All steps in Lemma 2 and Theorem 1 respect `def:spaceresprop` with simultaneous erasure and zero weakening. (Note: `que:relssts` for `ss >= 4` remains open, properly disclosed.)

### Line-by-Line Audit Highlights
- **Lemma 1 (Prime implicates of `|G| <= 3`):** Min-size inclusion-minimal UNSAT restriction `M = φ_D * S` (`|S| ∈ {1, 2, 3}`), union bound `3/4 < 1` forcing a unit clause `{x}`, Cases A (3a) and B (3b) both establishing unique clashes, `y, ¬y ∉ C_1`, and double resolvent identities; uniqueness of Type 3 (3a vs 3a, 3a vs 3b, 3b vs 3b) all airtight.
- **Lemma 2 (Contraction simulation `G |= H`, `|G| <= 3, |H| <= 2`):** Verified all cases (`|F'| = 0, 1, 2`, `|G| = 2, 3`) and all 7 unordered type pairs (`1+1`, `1+2`, `1+3a` [`k=1,2,3`], `1+3b` [`k=1,2,3`], `2+2`, `2+3a` [`{2,3},{1,2},{1,3}`], `2+3b` [`{2,3},{1,3}`]), peak memory `<= 3`, pure resolution, zero weakening.
- **Theorem (`con:ss3`):** Removing tautologies preserves `|F_i| <= 3` and entailment; skipping forward across consecutive `|F_r| = 3` (`⊥ ∉ F_r`) steps handles redundant downloads cleanly (`F_r = F_{r+1} => F_r |= F_{r+1}`) since any new download would hit size `4`; `G ⊑ F_p` with `⊥ ∈ F_p` forces `⊥ ∈ G`. Airtight.

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/beyersdorff-1310.7627-ss3/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-ss3/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] lemma1_and_lemma2: G_sets=250, pairs=1138, pair_counts=[('1+1', 212), ('1+2', 246), ('1+3a', 11), ('1+3b', 22), ('2+2', 22), ('2+3a', 8), ('2+3b', 12)]
  [OK] end_to_end_sem3_simulations: 3 formulas
  PASS
  ```
