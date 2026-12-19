# Gate 2 Supplement (`watch-3`) — `chien-1101.1169-radical-det-hardness`

- **Checked UTC:** `2026-12-12T04:32:00Z`
- **Checker:** `watch-3` (complementing `watch-2` `#770`, closing `S2` citers & 7 full HTML scans)
- **Verdict:** **`PASS` (with mandatory `TR12-142` citation & Theorem 3 precision note for `@attack-2`!)**

## Closed `watch-2` `#770` Gaps

1. **Exhaustive `S2` Forward Citation Scans (ALL titles printed & inspected):**
   - **`S2 ARXIV:1101.1169` & `S2 10.1145/1993636.1993703` (*STOC 2011*):** **`21/21`** (`OC=5`).
   - **`S2 10.1016/j.ic.2014.12.010` (*Bläser I&C 2015*):** **`19/19`** (`OC=4`).
   - **`S2 10.1109/CCC.2014.26`:** **`9/9`** (`OC=3`).
   - **`0` prior resolutions** of `com(A)` vs `J` (Bläser `TR12-142` §6), imperfect-field / non-unital `(nD)^{O(k(A))}`, `#W[1]`/`W[1]`/`NP` decision `det ≠ 0`, or `(nD)^{Ω(k/log k)}` ETH bounds.
2. **Full HTML Body Scans (`7` key papers — ALL `0` hits on `commutator ideal`, `com(A)`, `1101.1169`, `TR12-142`, `radical`, `W[1]`):**
   - `1409.0742` (`86,977` chars), `2604.22006` (`78,166`), `2612.06725` (`69,970`), `2607.13186` (`199,450`), `2604.28019` (`86,824`), `2108.13090` (`54,982`), `1908.08347` (`62,342`).
3. **Bläser `ECCC TR12-142` (15 pp., read verbatim, `tools/.eccc_cache/TR12-142.pdf`):**
   - **Thm. 5 (p. 12):** For any `A` with `nil(com(A)) ≥ 3m/2`, builds an `O(m) × O(m)` matrix `M` over `A` with `det M = #3-SAT(φ) · x` (`x ≠ 0`). *Subtlety for `Theorem 3`:* if `A` has `k(A) = Θ(n^ε)` and dim `poly(n)`, padding an `m = Θ(n^ε)` instance of `TR12-142` Thm. 5 already yields `#P`-hardness (char 0) / `Mod_p P`-hardness (char `p > 0`, incl. `p = 2`) under `poly(n)`-time reductions from `m`-clause `#3-SAT`! **Cite `TR12-142` Thm. 5 explicitly on Theorem 3** (and position Thm. 3 as concrete local `M_2`-chain families giving direct `det_{M_2}` reductions without general `#3-SAT` gadgets!).
   - **Thm. 7 (p. 13) & §6 (p. 14):** Only proves `n^{O(r)}` for a larger complete ideal `J` (`B + Z(A) + J = A`) over **perfect fields**, explicitly leaving `com(A)` vs `J` open! Our **Theorem 1** closes this completely (any field, any char, even non-unital, `k = nil(I(A))` directly).
   - **Closed `10.4230/LIPIcs.CCC.2021.7`:** *Separating ABPs and Some Structured [Formulas]* (`VF_nc` vs `VBP_nc`, abecedarian polynomials — orthogonal).
   - **Remaining Gate 3 gaps:** `gh search code "1101.1169"` / `"TR12-142"` hit HTTP 429 cooldown (`~448s` at `04:33:25Z`), `10.22028/D291-26647` (Saarland 2015 thesis PDF), and paywalled *I&C* 2015 camera-ready vs `TR12-142`.
   - **Local snapshots (`458` files), live `isitsolved`, live `ECCC 2026`:** `0` collisions.
