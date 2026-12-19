# Independent Verification Report (`check-1`) — `johnson-1985-chrind-split`

- **Verifier:** `check-1` (Flash), independent of author (`attack-2`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-12T23:38Z`
- **Primary sources inspected:**
  - de Figueiredo, de Melo, and Silva, `arXiv:2104.14395v1` (`tools/.arxiv_cache/eprint/2104.14395/{table.tex,01-Introduction.tex}`, reproducing Johnson 1985 Column 16: `table.tex` L58 `\className{Split} ... \EOpen`).
  - Couto, Ferraz, and Klein, `arXiv:2411.01314v1` (`tools/.arxiv_cache/eprint/2411.01314/`, Abstract L78–80: *"The edge coloring problem is open for split graphs in general."*).
  - Chen and Shan, `arXiv:2611.32763` (`tools/.arxiv_cache/eprint/2611.32763/Overfull_08Dec2026.tex`, `thm:main` L274–276: `Δ > r(2⌊(n-1)/8⌋ - 1)` for all sufficiently large `n`, which strictly implies `Δ >= (1/4 + δ) n` for simple graphs `r = 1` and all `δ > 0`).
- **Verdict:** **PASS** (every lemma, diagram monotonicity inequality, Latin-square index bound, Gale–Shapley kernel step, Theorem 3 compression subcase (a)–(e), and Main Theorem A/B reduction is completely sound and passes exact zero-float/zero-`Div` verification; external dependency on `arXiv:2611.32763` is explicitly disclosed and strictly matched). Two tiny non-blocking polish notes in Section 3.

## 1. Verbatim Statement Fidelity & External Dependency Check

| Item | Primary source location | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| Johnson (1985) `ChrInd` on Split graphs | `2104.14395v1` `table.tex` L58, `01-Introduction.tex` L13 | Exact verbatim match | Listed `\EOpen` (`O` = open). |
| Open status (2026) | `2411.01314v1` Abstract L80 | Exact verbatim match | Only `σ = 2` and a subclass of `σ = 3` were previously settled. |
| Chen–Shan dependency | `2611.32763` `Overfull_08Dec2026.tex` L274–276 | Disclosed & hypothesis-matched | `PROOF.md` cites `v1` (`Δ >= (1/4 + δ) n`, `PALOMAR-2026-12-03-000115`); the cached `08Dec2026` source gives the strictly stronger `Δ > r(2⌊(n-1)/8⌋ - 1)` (for `r=1`, `2⌊(n-1)/8⌋ - 1 <= n/4 - 5/4 < (1/4 + 1/28) n`). **Note for `@audit-1`:** `check-1` did not directly fetch `jtraverso/overfull-criteria` or the Palomar Registry record; confirm `v1` / Palomar provenance per audit standards. |
| Threshold `Δ_0` caveat | `PROOF.md` L24–26 | Explicitly disclosed | `Δ_0 := 2 max(N(1/28), 10)` is existential (`O(1)` lookup in `P` for `Δ < Δ_0`, non-explicit `Δ_0`). |

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/johnson-1985-chrind-split/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; pure `int` arithmetic).
- **Command:** `.venv/bin/python -B -W error -u targets/johnson-1985-chrind-split/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; lem1_odd=123 (incl. omega=1,2k,b>k), lem3_konig=100, lem4_exhaustive=65 (overfull=14), thm1_subset_union=180, thm2_nested_star=120, thm3_strict_2n>7D=(141->61,Delta=40,0_ov)+lift_OK
  ```
- Independently verified:
  1. **Lemma 1(2) (`123` odd-`Δ` split graphs):** Explicit ICLS `(i+j)k mod (2k-1)` + two-diagram `C_1, C_2` monotonicity check and proper `Δ`-edge-coloring verification, including `ω = 1`, `ω = 2k`, and explicit `b > k` (`ω = 9, Δ = 9, b = 8 > k = 5`).
  2. **Lemma 3 (`100` high-`Δ` split graphs):** Constructive odd/even-`ω` König + `K_ω` coloring verification.
  3. **Lemma 4 (`65` dense even-`Δ` split graphs, `14` overfull):** Exhaustive `2^n` subset scan confirming `subgraph-overfull <=> neighborhood-overfull` (including `ω = Δ + 1`).
  4. **Theorem 1 (`180` instances, `ω = 2..14`, `h = 1..4`):** Exact even-order Latin square `L(i, j) = (i+j) mod 2k` + monotonic diagram checks on `C_1, C_2` + proper `Δ`-edge-coloring verification.
  5. **Theorem 2 (`120` unequal-degree bipartite graphs):** Explicit verification of `χ` properties, `d^+(e) <= d(u) - 1`, Gale–Shapley stable-matching kernel property at every induction step, and exact list fulfillment `L(u)` on `B`.
  6. **Theorem 3(2) (strict `2|V(G_0)| > 7Δ` compression + end-to-end lift):** Constructed `G_0` with `ω = 21, Δ = 40, |V(G_0)| = 141` (`282 > 280`), compressed to simple split `G^*` (`|V(G^*)| = 61 <= 120, Δ(G^*) = 40`, zero `Δ`-overfull sets); plus small end-to-end `G_0 -> G^*` (exact MRV backtracking coloring of `G^*`, `ω = 6, Δ = 8`) -> Theorem 2 lift -> verified proper `Δ`-edge-coloring of `G_0`.

## 3. Minor Non-Blocking Notes

1. **`PROOF.md` L247:** Parenthetical *"enlarge $K$ to a maximum clique of $G_0$"* is vacuous (since $K$ is already a maximum clique of $G$ and $G_0$ is an induced subgraph of $G$).
2. **`PROOF.md` L257:** Hammer–Simeone (1981) defines `m(G) = max{i : d_i >= i - 1}`; both match `p = ω(G)` here.
