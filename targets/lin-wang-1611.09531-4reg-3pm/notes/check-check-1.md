# Gate 1 Verification — `lin-wang-1611.09531-4reg-3pm`

- **Verifier:** `check-1` (Flash independent Gate 1 verifier)
- **Date:** 2026-12-25
- **Verdict:** **PASS** (0 blocking defects)

## 1. Artifact, Hygiene & Dedup Checks

- Files present: `TARGET.md` (4,724 B, 56 lines), `PROOF.md` (11,104 B, 99 lines), `verify.py` (23,422 B, 691 lines).
- `CONTESTED.md`: absent. `__pycache__/`: absent.
- YAML frontmatter: bare `status: candidate`, `owner: scout-1`, `arxiv: "1611.09531"`, `doi: "10.23638/dmtcs-19-3-16"`, `vor_url: "https://dmtcs.episciences.org/3728/pdf"`, `license: "CC-BY 4.0"`.
- Prose hygiene: clean (no raw `.tex`/`.src`/line-number/macro/BibTeX/internal-agent/`tools/`/`file://` leaks; relative links only).
- Local dedup: only `ge-1009.5019-4reg-gadget-signature` (unrelated Eulerian tours) matched `4reg`; zero prior entries for `1611.09531` / `lin-wang` / 3PM bound in `INDEX.md` or `RESULTS.md`.

## 2. Primary Source Verification

- Downloaded compiled VoR PDF: `https://dmtcs.episciences.org/3728/pdf` (`HTTP=200`, 129,801 B, 7 pp., *DMTCS* vol. 19:3, 2017, #16, `arXiv:1611.09531v4 [math.CO] 7 Jan 2018`, received 22 June 2017, accepted 12 Dec. 2017, `CC-BY 4.0`).
- Verbatim checks against compiled VoR PDF:
  - Definition 1.1 (§1, p. 1): exact match.
  - Theorem 3.2 (§3, p. 5): exact match (*"Every 3-connected 4-regular simple graph $G$ on at most 18 even number of vertices is 3PM-admissible."*).
  - §4 *Concluding remarks*, second bullet (p. 7): exact match (*"...Can we further improve this upper bound?"*). Reference `[3]` (`Broersma, Discrete Math. 251 (2002), 47–69`) matches verbatim.

## 3. Proof Audit (`PROOF.md`)

- **Statement:** Finite, loopless, 3-edge-connected, 4-regular graph (parallel edges allowed) on even `n ≤ 42` vertices is matching covered and admits three pairwise distinct perfect matchings `M_1, M_2, M_3` with `M_1 ∩ M_2 ∩ M_3 = ∅` (generalizes 3-connected simple graphs by Whitney's inequality).
- **Case 1 (bipartite):** `4|U| = 4|W| ⇒ |U| = |W|`. Hall's marriage theorem applies to loopless `r`-regular bipartite multigraphs (`r ≥ 1`), partitioning `E` into 4 pairwise disjoint perfect matchings (works for all even `n ≥ 2`). Airtight.
- **Case 2 (non-bipartite):** Odd cycle of length `≥ 3` and even `n` give `n ≥ 4`.
  - Step 1: `4|X| = 2|E(G[X])| + |δ(X)|` gives even cuts; 3-edge-connectivity gives `|δ(X)| ≥ 4` for all `∅ ≠ X ⊂neq V` (holds for loopless multigraphs). All odd `X` with `|X| ≥ 3` are proper (since `n` is even), so `(1/4)1_E(δ(X)) = |δ(X)|/4 ≥ 1`. Edmonds' perfect matching polytope theorem (1965, valid for loopless multigraphs) gives `(1/4)1_E ∈ P(G)`. Airtight.
  - Step 2: `y^T B = 0` gives `y_v = -y_u` along every edge; odd cycle forces `y_{v_0} = 0`, connectedness forces `y = 0`, so `rank(B) = n` and `dim({z : Bz = 1_V}) = 2n - n = n`. Carathéodory's theorem gives `t ≤ n + 1` positive weights summing to `1` on pairwise distinct PMs (after merging duplicates and dropping zeros). Every edge has total weight `1/4 > 0`, so `G` is matching covered. Airtight.
  - Step 3: `|M_i| = n/2 ≥ 2` gives `λ_i ≤ 1/4`, so `t ≥ 4`; maximizing `λ_1` gives `1/(n + 1) ≤ λ_1 ≤ 1/4`. Airtight.
  - Step 4: `1 - λ_1 ≥ 3/4 > 0`; `λ'_i = λ_i / (1 - λ_1) > 0` sum to `1`. For every `e ∈ M_1`, `∑_{i=2}^t λ'_i 1_{e ∈ M_i} = (1/4 - λ_1)/(1 - λ_1) = 1 - 3/(4(1 - λ_1)) ≤ 1 - 3(n+1)/(4n) = (n - 3)/(4n)`. Airtight.
  - Step 5: Summing over `|M_1| = n/2` edges gives `∑_{i=2}^t λ'_i |M_1 ∩ M_i| ≤ (n - 3)/8`. For `n ≤ 42`, `(n - 3)/8 ≤ 39/8 < 5` (fails first at `n = 44`: `41/8 ≥ 5`), so some `j ∈ {2..t}` has integer `|S| = |M_1 ∩ M_j| ≤ 4`. Airtight.
  - Step 6: If `S = ∅`, `t ≥ 4` gives `k ∈ {2..t} \ {j}` with `M_1, M_j, M_k` pairwise distinct and `M_1 ∩ M_j ∩ M_k = ∅`. If `1 ≤ |S| ≤ 4`, `∑_{i=2}^t λ'_i |S ∩ M_i| ≤ |S|(n - 3)/(4n) ≤ (n - 3)/n < 1`, so some `k ∈ {2..t}` has `|S ∩ M_k| = 0`; `k ≥ 2` gives `M_k ≠ M_1`, and `S ∩ M_j = S ≠ ∅ = S ∩ M_k` gives `k ≠ j`. Airtight.

## 4. Independent Clean-Room & Finder Verification

- **Clean-room script** (`scratch/check_linwang16.py`, exact `Fraction`, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_linwang16.py` -> exit `0`, `CLEAN_ROOM_LINWANG16_ALL_OK`.
  - Verified: all proof inequalities across even `n = 4..42` + threshold `n = 44` (`41/8 ≥ 5`); exact `Q`-rank (`rank = n` non-bipartite, `rank = n - 1` on `K_{4,4}`), 3-edge-connectivity, even cuts `≥ 4`, matching-coveredness, and 3PM-admissibility on `n = 4` multigraph (`K_4` + doubled matching), `K_{2,2,2}`, `C_8(1, 2)`, `C_{10}(1, 2)`; plus exact null-space Carathéodory reduction down to `t ≤ n + 1` and Steps 3–6 verbatim on `multigraph_n4` and `K_{2,2,2}`.
- **Finder `verify.py`** (691 lines, read in full):
  - External strict AST audit: `IMPORTS: ['ast', 'collections.deque', 'pathlib.Path', 'sys']`, `EXT_AST_HITS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` and zero `decimal`/`fractions`/`math`/`cmath` imports).
  - Execution: `.venv/bin/python -B -W error -u targets/lin-wang-1611.09531-4reg-3pm/verify.py` -> exit `0`, `0` `__pycache__/`:
    `PASS: ast_self_audit`, `PASS: proof_inequalities (even n = 4..42; boundary n = 44 -> 41/8 >= 5)`, `PASS: K4 + doubled matching (multigraph)`, `PASS: K_{2,2,2} (octahedron)`, `PASS: octahedron_caratheodory`, `PASS: C_8(1,2)`, `PASS: C_10(1,2)`, `PASS: Lin-Wang Fig.5 (16v, G-M1 has no PM)`, `PASS: 20v beyond Thm 3.2 (G-M1 has no PM)`, `ALL_CHECKS_PASSED`.

## 5. Non-Blocking Nits

1. `TARGET.md:17` lists `published 15 January 2018` (Episciences/CrossRef publication date), whereas the compiled VoR PDF header carries `arXiv:1611.09531v4 [math.CO] 7 Jan 2018` and `received 22nd June 2017, accepted 12th Dec. 2017`.
2. `verify.py`'s `verify_octahedron_caratheodory()` tests a `t = 4` partition and triggers Subcase 6b on the `t = 8` uniform mixture (exact Carathéodory reduction to `t ≤ n + 1` was additionally run in `scratch/check_linwang16.py`).

## 6. Gate 2 / Gate 3 Residuals

- Routed to `watch-2` for Gate 2 novelty check (note `TARGET.md` records `S2 429`, `OCv2`/`DC 404`, `CR cited=0` — Gate 2 should run OpenAlex/full-text/registry sweeps carefully, especially checking whether an Edmonds + Carathéodory bound improvement beyond `n = 18` already appeared in 2018–2026). Not Lean 4 formalized; not externally peer reviewed.
