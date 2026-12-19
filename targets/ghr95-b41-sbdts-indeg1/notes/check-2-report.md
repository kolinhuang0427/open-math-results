# Independent Check Report (`check-2`): `ghr95-b41-sbdts-indeg1`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T04:32Z`
- **Verdict:** **PASS** (0 defects, 1 tiny optional phrasing note; primary-source fidelity PASS verbatim against `GHR95` `limits.pdf` pp. 227–228; Theorems 1–2, Lemmas 2–4, Remark 1, and Proposition 3 audited line-by-line; independent zero-float exact verifier PASS)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `GHR95` B.4.1 and [`PROOF.md`](../PROOF.md).

## 1. Primary-Source Fidelity Check (`GHR95` pp. 227–228)

Downloaded `https://homes.cs.washington.edu/~ruzzo/papers/limits.pdf` (327 pp.) and inspected PDF pp. 243–244 (book pp. 227–228):
- **Verbatim match:** Problem **B.4.1 `SBDTS`** (statement, determinism definition, strong bisimulation conditions (1)–(2), and Remarks citing `[23]` / `A.7.10` and *"The complexity of the problem is also open if states are restricted to have indegree one [23]."*) matches [`TARGET.md`](../TARGET.md) L13–23 verbatim!
- **Proof audit:** Every lemma, theorem, and reduction verified sound:
  - Remark 1 (literal total deterministic unlabeled): `S = Q × Q` ⇒ always YES (`∈ AC^0`).
  - Theorem 1 (partial deterministic `SBDTS` + state-labeled total deterministic): `R = {∀ w: def(s_1, w) ⇔ def(s_2, w)} = ~`, `NL` membership via `NL = coNL`, `NL`-hardness from `co-STCON` on out-deg `<= 2` digraphs (`|Σ| = 2`, state-labeled total `|Σ| = |Γ| = 2`), and unary `|Σ| = 1` `L`-completeness via `ORD`. (Optional minor note at L66: explicitly say `s, t` map to `(s, 1), (t, 1)` when split by the out-degree chain.)
  - Lemma 2 (unicyclic/out-tree partition `Q = Q_{cyc} ⊔ Q_{tree}`), Lemma 3 (`ℓ_1 ℓ_2`-step cycle characterization), and Lemma 4 (explicit non-recursive 2-bit-frame `(c, old_hv)` heavy-light stack machine, stack depth `<= floor(log_2 s(r_1, r_2))`, unique `(c, u', v')` return recovery): 100% airtight!
  - Theorem 2 (`indeg <= 1`, and `indeg = outdeg = 1`, `|Σ| = 2` via `co-DCA`, Cook–McKenzie 1987, `s = t` handled by fixed NO-instance): 100% airtight!
  - Proposition 3 (parallel-edge multigraph `indeg <= 1`): `O(log|Q| · log(|Σ|+1))` space via `(c, a, old_hv)` frames, and exact `floor(log_2|V_0|) + 1`-round `AC^0`-per-round `Classify` + `Shortcut` contraction (`|B| <= |L| - 1 ⇒ |V_{r+1}| <= floor(|V_r|/2)`), placing it in `AC^1 ∩ DSPACE(log|Q| log(|Σ|+1)) ⊆ NC^2`.

## 2. Independent Mechanical Verification

Pure Python stdlib (zero floats):
1. Theorem 1: `60` random partial deterministic LTSs (`gfp_bisim` vs product BFS), `40` random `co-STCON -> SBDTS_{|Σ|=2}` (incl. out-deg `> 2` chain gadget and total state-labeled variant), and all `(s, t)` pairs on `ORD` paths `n = 2..7`.
2. Lemmas 2–4 & Theorem 2: `150` random `indeg <= 1` LTSs (cycles + attached trees + repeated labels + state labels) tested with literal non-recursive 2-bit-frame heavy-light stack machine asserting `max_stack <= floor(log_2 s(r_1, r_2))` and `2 s(u', v') < s(u, v)` on every push; plus `25` random `co-DCA` permutations verifying `indeg = outdeg = 1` and exact bisimilarity.
3. Proposition 3: `80` random parallel-edge multigraph out-forests tested with literal synchronous `Classify` + `Shortcut` contraction, asserting `|V_{r+1}| <= floor(|V_r|/2)` in **every** round and exact agreement with `gfp_bisim`.

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/ghr95-b41-sbdts-indeg1/notes/check-2-verify.py
CHECK 1 PASS: Thm 1 (60 partial-det LTSs, 40 co-STCON->SBDTS + total state-labeled, all ORD paths n=2..7)
CHECK 2 PASS: Lemmas 2-4 & Thm 2 verified on 150 random indeg<=1 LTSs (2-bit heavy-light stack <= floor(log2 s)) + 25 co-DCA perms
CHECK 3 PASS: Prop 3 AC^0-per-round contraction (|V_{r+1}| <= floor(|V_r|/2)) verified on 80 parallel-edge multigraphs
PASS
```

Exit code: `0` (8s; zero warnings).
