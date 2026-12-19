# Independent Check Report (`check-2`): `chakrabarti-1712.01330-memory-rand-eq`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T02:58Z`
- **Verdict:** **PASS** (0 defects, 0 nits; primary-source fidelity PASS; Lemma 3, Steps 1–5, Theorem 1, and Corollary 2 audited line-by-line; independent zero-float exact verifier PASS)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `arXiv:1712.01330v2` and [`PROOF.md`](../PROOF.md).

## 1. Primary-Source Fidelity Check (`arXiv:1712.01330v2`)

Fetched `arXiv:1712.01330` eprint via `tools/arxiv_fetch.py` and inspected `blind.tex` and `concl.tex`:
- **Verbatim match:** `thm:blind` (`blind.tex` L10–12), blind-player card-examination reduction (`s = floor(S / log n)`, `blind.tex` L4), bipartite promise `L = [n], R = [2n] \ [n]` (`blind.tex` L8), and conjecture (`concl.tex` L11) all match [`TARGET.md`](../TARGET.md) and [`PROOF.md`](../PROOF.md) verbatim.
- **Scope note:** Settles `concl.tex` L11 in optimal `Ω(n^2)` (and blind-player `ST = Ω(n^2 log n)`) form without polylogarithmic loss; general branching-program conjecture (`concl.tex` L9) explicitly left open.
- **Proof audit:** Every step verified sound with zero defects:
  - Lemma 3: `m > 2d` ⇒ `m - 1 - 2d >= 0`; distinct `(u, v)` give distinct `M'`; inverse uniquely reconstructs `M`; `M(H) != ∅` gives `|M_1(e)|/|M(H)| <= 1/(m-2d)` and `1/|M(H)| <= 1/(m-2d)`.
  - Steps 1–2: `τ = ceil(n/8)`, `d = floor(n/8)` satisfy `τ - 1 <= d` for all `n >= 1`; rule 2 never collides on `u, v, i, j` since `π(i) != j`.
  - Step 3: Invariants 1–4 airtight (threshold-set bound `|B_L|τ <= t <= n^2/64 => |B_L| <= n/8`; pair-removal induction gives `m_{end} > n/2` on `Y < n/4`; conditional uniformity holds because revealing `π(i_t)` / `π^{-1}(j_t)` depends only on `("No", c^{(t)} = τ)` and `H_{t-1}`).
  - Steps 4–5 & Corollary 2: Markov on `Y >= n/4`, termination bound `<= 4/n`, `Q = 0` valid, truncation bounds (`n >= 9` for `2/3`, `n >= 11` for `1/2`, `n >= 16` for Las Vegas `n^2/128` and expected `2/3`-success `n^2/384`), and `ST >= sT log_2 n >= n^2 log_2 n / 384`.

## 2. Independent Mechanical Verification

Pure exact-integer / `Fraction` script (zero floats):
1. Lemma 3 verified via exact permanent DP across `60` random almost-complete bipartite graphs (`m = 3..9`, `d = 0..(m-1)//2`, `2,259` edges), plus direct `|S|` double-count verification on all `m <= 5` graphs.
2. Full threshold-reveal oracle `A'` simulated on ALL `6! = 720` permutations with forced `τ = 2, q_max = 4` (`255` reachable histories, `144` double-trigger histories), confirming Invariants 1, 2, and exact uniformity over `M(H_t)` (Invariant 4) at every single reachable history.
3. Exact Steps 1–5 arithmetic verified for all `n = 1..500`.

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/chakrabarti-1712.01330-memory-rand-eq/notes/check-2-verify.py
CHECK 1 PASS: Lemma 3 verified across 60 graphs (2259 edges) + exact |S| double-count for m<=5
CHECK 2 PASS: Exact conditional uniformity verified over ALL 6!=720 perms (255 reachable histories, 144 double-trigger histories); Steps 1-5 exact for n=1..500
PASS
```

Exit code: `0` (2s; zero warnings).
