# Gate 1 Independent Check — `glebova-dmtcs623-kdim5-chordal-npcomplete` (`check-1`, `2026-12-25`)

**Verdict: PASS** (0 blocking defects; spotless zero-float AST)

## 1. Files, Dedup & Hygiene
- Present: `TARGET.md` (50 lines), `PROOF.md` (195 lines), `verify.py` (900 lines), `notes/novelty-scout-3.md` (44 lines).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Local dedup: `ls targets/ | grep -iE 'glebova|623|kdim|1107\.3597|00990610'` and `grep -nE "glebova|dmtcs\.623|kdim|1107\.3597|00990610" INDEX.md RESULTS.md` show zero collisions.
- Frontmatter & prose hygiene: bare YAML `status: candidate`, `owner: scout-3`, `outcome: proved`, flat string `source:`, `identifiers:` list, `doi`, official Episciences `vor_url`, `license`, `updated`; relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`; `## Non-Claims / Scope` present (explicitly leaves `k = 4` open); no `## Literature Check` or internal telemetry/rate-limit leaks in `TARGET.md` or `PROOF.md`.

## 2. Primary Source Verification
- **VoR PDF:** Downloaded `https://dmtcs.episciences.org/623/pdf` (`342,323` bytes, `14` pp., SHA-256 `12d8ff3c89e8230b6af9979c286bf15d0617d0ec6e5af8ec01f9e627921bca19`, exact match to `notes/novelty-scout-3.md`) to `scratch/glebova13/paper.pdf`.
- **Verified PDF pp. 1–4 (`page_image` on pp. 1, 3; `page_text` on pp. 1–4):**
  - p. 1 (= p. 107): *Krausz dimension and its generalizations in special graph classes*, Olga Glebova, Yury Metelsky, Pavel Skums, *DMTCS* vol. **15:1**, 2013, 107–120 (`received 12th April 2011, revised 25th June 2012, accepted 25th February 2013`), `1365–8050 © 2013 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - p. 2 (= p. 108): exact definitions of Krausz partition / `k`-partition / `kdim(G)` / `KDIM(k)` and prior results `R1–R3` (`KDIM(k)` `NP`-complete on chordal graphs for `k ≥ 6`).
  - p. 3 (= p. 109): **P1** and **P2** verbatim match `TARGET.md:23–27` (*"P1) decide the complexity of KDIM(k) restricted to chordal graphs for k = 3, 4, 5;"*), and `Lemma 2` (`k`-large clique has size `≥ k^2 - k + 2 = 22` for `k = 5`).

## 3. Hand Audit of `PROOF.md`
- **§1 Preliminaries & `NP` membership:** Deleting size-1 clusters preserves edge coverage and cannot raise loads; `|𝒬| ≤ |E|` and polynomial-time verification hold. Exact.
- **Lemma 1 (Forced `5`-large clique, `|C_0| ≥ 22`):** Exact pigeonhole argument: if all `A_Q = Q ∩ C_0 ⊊ C_0`, choosing max `|A_{Q*}|` and `x ∈ C_0 \ A_{Q*}` gives `|A_{Q*}| ≤ 5` (distinct `xy_1, xy_2` cannot share a cluster without colliding with `Q*` on `y_1 y_2`), so every `v ∈ C_0` has `≤ 5·4 = 20 < 21` neighbors in `C_0`, contradiction. Maximality gives `Q = C_0`. Exact.
- **Lemma 2 (Gadget isolation & chordality):** `|T_i| ≤ 3 < 22` forces `C_0` maximal; every `Q ≠ C_0` (`|Q| ≥ 2`) has `|Q ∩ C_0| ≤ 1` and thus lies in a single `U_i ∪ T_i` with `E(Q) ⊆ E(H_i)`. Reverse direction and concatenated PEO `(π_1, …, π_q, C_0)` are exact.
- **Lemma 3 (Four gadgets):**
  - `OR2` (`K_2`, `5` edges): PEO `(u_0, u_1, a, b)`, necessity `ℓ(a), ℓ(b) ≥ 1, ℓ(a) + ℓ(b) ≥ 3`, explicit `(1, 2)` and `(2, 1)` partitions (internal loads `2`). Exact.
  - `OR3` (`P_3`, `11` edges): PEO `(u_0, u_2, u_1, a, b, c)`, necessity `ℓ(t) ≥ 2` and `ℓ(a) + ℓ(b) + ℓ(c) ≥ 7`, explicit `(2, 2, 3)` permutations (internal loads `3`). Exact.
  - `NEQ` (`P_3^-`, `13` edges): PEO `(p_1, p_2, u_0, u_2, u_1, a, b, c*)`; degree-1 pendants force `{c*, p_1}, {c*, p_2}`, reducing `ℓ(c*) ≤ 4` to `OR3` with `ℓ'(c*) ≤ 2`, giving `ℓ(a), ℓ(b) ≥ 2, ℓ(a) + ℓ(b) ≥ 5`; explicit `(2, 3, 4)` and `(3, 2, 4)` partitions. Exact.
  - `SPLIT` (`D`, `16` edges): PEO `(u_3, u_0, u_1, u_2, x, y, z)`; `ℓ(x) ≥ 1`, `ℓ(y), ℓ(z) ≥ 2`, and `ℓ(x) = 1 ⇒ K_x = {x, u_0, u_1, u_2}`, leaving only `{y, u_1, u_3}` or `{y, u_2, u_3}` (mutually exclusive on `y u_3`) to cover `2` of `y`'s `4` edges, forcing `ℓ(y) ≥ 3` (and symmetrically `ℓ(z) ≥ 3`); explicit `(1, 3, 3)` and `(2, 2, 2)` partitions (internal loads `≤ 3`). Exact.
- **§4 Reduction from `3-SAT`:** `m = 0` gives `K_1`. For `m ≥ 1`, repeated literals in clauses get distinct leaf vertices; no two gadgets share `≥ 2` terminals (simple graph); every `c*` has gadget-degree `1`; exact vertex counts `6q_ℓ - 8` in `C_0` and `13q_ℓ - 18` in `U` for `q_ℓ ≥ 2` give `|C_0| ≤ max(22, 3n + 18m)`, `|V \ C_0| ≤ 5n + 42m`. Polynomial time and chordality (Lemma 2(b)) are exact.
- **§5 Soundness & Completeness:**
  - Soundness: `α(x_i) = False` iff `ℓ_NEQ(r_i^+) ≥ 3`; top-down induction on `𝒯_ℓ` (`q_ℓ = 0, 1, ≥ 2`) forces `ℓ_OR2(w) ≥ 2` on every false literal occurrence, so every clause `OR3` (sum `≥ 7`, some leaf `≥ 3`, leaving `≤ 1` for `OR2`) contains a true literal. Exact.
  - Completeness: all `C_0` loads are `≤ 4` across every vertex role (`r`, `a_v`, `y_{v,t}`, internal `w_{v,t}`, `c*`, leaf `w_{v,t}`, dummy), and all internal loads are `≤ 3 ≤ 5`. Exact.

## 4. Independent Clean-Room & `verify.py` Audit
- **Clean-room verifier** (`scratch/check_glebova13.py`, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  GADGETS_CLEANROOM_OK or2=3 or3=7 neq=3 split=22
  FULL_REDUCTION_CLEANROOM_OK
  ```
- **External strict AST audit** on `targets/glebova-dmtcs623-kdim5-chordal-npcomplete/verify.py` (900 lines, zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`divmod`; `Name` hits at L72 are `isinstance(node.value, (float, complex))` inside `ast_self_audit()`):
  ```
  EXT_AST_HITS: [('Import', 29, ['ast']), ('ImportFrom', 30, 'pathlib', ['Path']), ('Name', 72, 'float'), ('Name', 72, 'complex')]
  ```
- **Finder's `verify.py`**, run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  GADGETS_AND_LEMMA1=PASS
  REDUCTION_SUITE=PASS formulas=8 sat_partitions_verified=12 unsat_formulas_verified=4 max_V=348 max_E=6211
  ALL_CHECKS=PASS
  ```
- **Post-run hygiene:** `0` `__pycache__` / `*.pyc` under `targets/glebova-dmtcs623-kdim5-chordal-npcomplete/`.

## 5. Notes for Gate 2
- `watch-2` is already assigned G2 (`#3286`). Note `verify.py` checks `t_cap=4, u_cap=5` (matching Lemma 2(a)); Lemma 3's hand proof covers arbitrary terminal loads. Gate 2 should watch for chordal `KDIM(4)`/`KDIM(5)`, linear `5`-uniform hypergraph intersection graphs, and `WG '97` / `dmtcs.623` citers (no `OpenAlex` during cooldown).
