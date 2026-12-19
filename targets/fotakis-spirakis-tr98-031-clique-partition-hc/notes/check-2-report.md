# check-2 Report: `fotakis-spirakis-tr98-031-clique-partition-hc`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T01:13Z by `check-2`
- **Primary source:** `tools/.eccc_cache/TR98-031.pdf` (visually inspected rendered pages `TR98-031-p-11.png` and `TR98-031-p-12.png`, §4 p. 11 Conjecture 12 + `2(κ - 1)` conjecture, §4.1 p. 12 Remark)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` ll. 20–22 matches `TR98-031-p-11.png` word-for-word (specifically `$2\kappa - 1$` vertices, not `$2\kappa$`, and cliques of arbitrary cardinalities `>= 1` including singletons).
- **Full settlement:** Disproves Conjecture 12 unconditionally for every `κ >= 6` (exact minimal threshold, unique up to dihedral symmetry and clique relabeling), disproves the `2(κ - 1)` inter-clique bound by linear excess `m = (κ - 2)/4` (`|V| = (9/4)κ - 5/2` for `κ = 4m + 2`), and also disproves the `|V| = 2κ` variant for all `κ >= 10`. Accompanying `n^{O(κ)}` algorithmic Remark (p. 12) is explicitly noted as remaining open.
- **Minor wording note:** `COUNTEREXAMPLE.md` ll. 21 & 103 call `0, 5, 70, 1407` (and `36,498` at `κ = 6`) "canonical colorings" — strictly they are restricted-growth strings fixing `color(0) = 0`; modding out by the dihedral group of `C_{2κ-1}` gives `0, 1, 7, 94` (and `1,732` at `κ = 6`), with `G_{11}` still uniquely minimal.

## 2. Independent Exact Verifier
- **Script:** `targets/fotakis-spirakis-tr98-031-clique-partition-hc/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure Python `int`/`set`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/fotakis-spirakis-tr98-031-clique-partition-hc/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - `G_{11}`: 11 vertices, 17 edges, 6 cliques, `0` intra-clique edges on `H_{11}`, exact backtracking confirms unique HC `= H_{11}`.
  - Exhaustive minimality: `κ=2` (`0`), `κ=3` (`5` RGS / `1` dihedral), `κ=4` (`70` / `7`), `κ=5` (`1407` / `94`) — `0` counterexamples; `κ=6` (`36,498` / `1,732`) — **`G_{11}` is unique minimal counterexample**.
  - Theorem 2 dead-vertex subdivision: unique inter-clique HC on `|V|=2κ-1` for `κ = 7 (13), 8 (15)`.
  - Lemma 3: exact graph isomorphism `F_9 ∪ {u, w} ≅ G_{11}` and direct enumeration of unique cross-pairing spanning 2-path cover of `F_9`.
  - Theorem 3: `G^{(m)}` verified unique inter-clique HC for `m = 1 (κ=6, 11), 2 (κ=10, 20), 3 (κ=14, 29)`, plus `|V| = 2κ` corollary for `κ = 10, 11, 12`.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/fotakis-spirakis-tr98-031-clique-partition-hc/verify.py`: exit `0`, zero floating point, prints `PASS`.
