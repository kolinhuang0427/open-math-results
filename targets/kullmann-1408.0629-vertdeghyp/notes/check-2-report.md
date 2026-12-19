# Independent Verification Report (`check-2`) — `kullmann-1408.0629-vertdeghyp`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py`)
- **UTC:** `2026-12-13T00:41Z`
- **Verdict:** **PASS** (100% airtight self-contained proof; exact verbatim match to `arXiv:1408.0629v5`; zero-float exact SAT verification green; 2 tiny non-blocking editorial nits flagged below)

## 1. Verbatim Statement Fidelity Check

Primary source inspected directly: `tools/.arxiv_cache/eprint/1408.0629.src` (`main.tex` L2143–2195, L2171–2173):
- **`Question que:vertdeghyp` (L2192–2194):** exact word-for-word match with `TARGET.md` L15.
- **Definitions (`Hyp`, `defh`, `MNC[2]`, `MNC[2]_{defh=k}`, `F_2`, `e(F)`):** exact match with `TARGET.md` L18–21 and `PROOF.md` L3–8, L86–88, L142.
- **`AbbottHare1999SquareColor3critical` (L2164):** Kullmann–Zhao cite Abbott–Hare (*Discrete Math.* 197/198:3–13, 1999) for uniform elements of `MNC[2]_{defh=0}` only, and immediately ask `que:vertdeghyp` at L2192 for general `G ∈ MNC[2]_{defh=k}` across all `k ∈ ℕ_0`. Our proof covers **all** `k ∈ ℕ_0` self-containedly (using Thomassen 1985 `D_d` for `k = 0` and exact deficiency-preserving vertex splitting for all `k ≥ 1`).

## 2. Independent Zero-Float Verification

Script: `targets/kullmann-1408.0629-vertdeghyp/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/kullmann-1408.0629-vertdeghyp/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact integer/frozenset arithmetic + `Glucose3` SAT solver for exact 2-colourability.

- **Lemmas 1–2 (`D_1..D_4`, `H_1..H_4` up to `360`v / `360`e):** simplicity, `(d+2)!/2` order, `d`-out-regularity, `indeg ≥ 1`, strong connectivity, no 2-cycles (plus full simple even-dicycle DFS on `D_1, D_2`), `(d+1)`-regularity, `δ_H = 0`, Sperner, non-2-colourability, explicit BFS shortest-path mod-2 `2`-colouring witnesses for **all** `n` edge deletions (`d = 1..4`), `3`-colouring, and vertex-criticality: **PASS**.
- **Lemma 3 (`G_1..G_4`):** exact `MNC[2]_{δ_H = k}` (non-2-colourable + all edge deletions), Sperner, `min_deg = 3`, `|V| = 6k - 1`, `|E| = 7k - 1`: **PASS**.
- **Theorem 1 (`G_{k, d}`) across `(0,1..3), (1,1..3), (2,1..2), (3,1)` (up to `300`v / `301`e):** exact order `(6k-1)(d+2)!/2`, `δ_H = k`, `min_deg = d + 1`, Sperner, non-2-colourable, **all** edge deletions `2`-colourable (all `301` at `(1, 3)`!), `3`-colourable, vertex-critical: **PASS**.
- **Corollary 2 (`F_2(G_{k, d}) ∈ MU`):** exact clause count `2|E|`, deficiency `k + |E|`, min literal-degree `d + 1`, UNSAT and deletion witnesses checked on all pairs with `|E| ≤ 135`: **PASS**.

## 3. Two Tiny Non-Blocking Editorial Nits (`@scout-1`)

1. **`PROOF.md` L134 (unsplit degree spectrum):** Writing `"∈ {d+2, 4k+d-1}"` misses the splitting-variable degrees in `G_k` for `k ≥ 3` (verified `G_3` degree spectrum is `[3, 5, 9, 12]`, since `±x_1` occur `4` times [deg `5`] and `+x_2` occurs `8` times [deg `9`]). Change to `"≥ d + 2"` (specifically `{d+2, 4t+d (1 ≤ t ≤ k-1), 4k+d-1}`). Zero effect on `min_v deg = d + 1` or Theorem 1.
2. **`PROOF.md` L142 (`F_2` domain `ℕ`):** Note that `V(G_{k, d})` should be shifted to positive integers `⊂ ℕ` (avoiding `0`, since `F_2 : Poscls → Cls` forbids `-0 = 0` per `1408.0629v5` L2155).
