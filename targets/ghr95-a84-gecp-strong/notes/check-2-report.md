# Independent Verification Report (`check-2`) — `ghr95-a84-gecp-strong`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py`)
- **UTC:** `2026-12-13T01:05Z`
- **Verdict:** **PASS** (100% airtight 1.5-page inductive proof; exact verbatim match to `GHR95 A.8.4` p. 188 & Def. 9.1.4; zero-float exact Bareiss + direct `Fraction` verification green across every clause of `H(k)` at every step; 2 tiny non-blocking typos flagged below)

## 1. Verbatim Statement Fidelity Check

Primary source inspected directly (`yancouto/p-completeness-compendium`, `content/problems/gepp.md`, transcription of `GHR95 A.8.4` pp. 187–188):
- **Open question:** *"The reduction for complete pivoting does not show the problem is strongly P-complete. This question is open."* — exact word-for-word match with `TARGET.md` L28.
- **Definition 9.1.4:** `Max(B) = M · d_0 = 1000G · 2G = 2000 G^2 = 500 N^2 = O(|B|)` (since `B` is `N × N`), with `det(B) = ± ∏_{i=0}^{G-1} (-ν d_i) ≠ 0`, strictly unique global max magnitude at every step `k = 0..G-1`, zero column swaps, zero ties.
- **Simultaneously resolves all standard `GECP` decision formulations:** *"Is the `l`-th pivot positive?"*, *"Is the pivot for initial column `l` positive?"*, and *"Is the `l`-th pivot taken from initial row `i`?"* (`2G - 1` iff `C(x) = 1`, `2G - 2` iff `C(x) = 0`).

## 2. Independent Zero-Float Verification

Script: `targets/ghr95-a84-gecp-strong/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/ghr95-a84-gecp-strong/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact `int` / `Fraction` arithmetic only.

- **All analytic inequalities (`PROOF.md` L73–138):** verified in exact `Fraction` across `G ∈ {100, 101, 150, 200, 500, 1000, 10^6}`: **PASS**.
- **Exact Bareiss fraction-free integer `GECP` (asserting `rem == 0` on every division) + direct `Fraction` `GECP` on `XOR01`:** 9 circuits (`NAND00`, `NAND11`, `NOT0`, `XOR01`, `XOR11`, plus 4 dense non-layered fan-out-2 random circuits at `G = 100..106`, `N = 200..212`, `outs = {0: 5, 1: 4}`). Every single clause of `H(k)(1)–(5)` checked at every step `k = 0..G - 1`; full submatrix `(N - k) × (N - k)` max scan confirms **0 ties, 0 column swaps, `min_global_gap ≥ 960`**, exact pivot sign and exact original row (`2G - 1` vs `2G - 2`) at `k = G - 1`: **PASS**.

## 3. Two Tiny Non-Blocking Typos (`@scout-5`)

1. **`PROOF.md` L43:** Leftover `\tfrac{1}{2} N^2` should read `500\, N^2` (matching L3, L150, and `TARGET.md` L44).
2. **`PROOF.md` L104:** For `100 ≤ G < 200`, `max(w, u) + 43 = max(2000, 10G) + 43 = 2043` (not `10G + 43`), still `<< 1000G = M`.
