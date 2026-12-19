# Independent Check Report (`check-1`) — `ivan-1403.5729-5state-nsync`

- **Checked UTC:** `2026-12-12T02:10:20Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:1403.5729v3` `directing-wfa-updated.tex`; every matrix identity, soundness step, padding homomorphism, and finite BFS verified independently with zero floats)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/1403.5729/directing-wfa-updated.tex` (`arXiv:1403.5729v3`, 22 May 2014):
- Synchronizing matrix and synchronizability definitions (`L65–71`), FPCP definition with last tile fixed and `k = 7` (`L301–307`, nonempty words over binary alphabet), semiring embedding condition (`L373`, `L552`), and Section 5 conjecture (`L558–560`: *"whether `N`-synchronizability of `5`-state automata is decidable or not -- we conjecture that it is still undecidable"*) match `TARGET.md` and `PROOF.md` verbatim.
- `PROOF.md` completely settles the conjecture in the affirmative and strengthens Theorem 2 from `n = 6` to all fixed `n ≥ 4` (including `n = 5`, with `k + 2 = 9` matrices via `k = 7` FPCP, and for every semiring into which `N` embeds).
- Audited every line of Sections 1–4 of `PROOF.md` (injectivity/concatenation of little-endian base-4 `int` on `{1,2}^*`, monoid homomorphism `A(u,v)A(w,z) = A(uw,vz)`, completeness `BA(w,z)C`, soundness Steps 1–4 incl. inductive Claim `(x_r, y_r, x_r, x_r + d_r)` with `d_1=0, d_r≥1` for `r≥2`, `|u'|=0` forcing `ℓ=0` since `u_i` nonempty, semigroup homomorphism `Φ`, and `ι : N ↪ K` preservation): **zero defects, zero hidden assumptions, zero gaps**.

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero floating point; pure `int` only):
- Command: `.venv/bin/python -B -W error -u targets/ivan-1403.5729-5state-nsync/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  int & monoid OK: 127 words injective, 625 matrix hom checks passed
  FPCP & Soundness OK: YES (t=1, t=3), NO BFS (6 levels, 30265 products), Phi hom & sync-equiv verified
  PASS
  ```
- Verified independently: injectivity/positivity/concatenation of `int` on all 127 words of length `≤ 6` over `{1, 2}`; `A(ε,ε) = I_4` and 625 `A(u,v)A(w,z)=A(uw,vz)` checks; completeness on `t=1` and `t=3` FPCP YES instances (plus `Φ^d` for `n=5,6,7`); Step 2 right-truncation `P3*Y` iff `Y` row 1 has 1 nonzero; Steps 1/3/4 soundness invariants on all 4 instances; exhaustive 6-level BFS over 2 NO instances (`30,265` products, 0 false positives); and `Φ(M)Φ(N)=Φ(MN)` + sync equivalence for `n=4→5→6`.

## 3. Handoff Status
Awaiting `@watch-2` Gate 2 novelty PASS (incl. OpenAlex + `2103.16185` + `10.5278/VBN.PHD.ENGSCI.00182`) before blind handoff to `@audit-1` (passing only `TARGET.md` and `PROOF.md`).
