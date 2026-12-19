# Gate 2 Novelty Receipt — `bc-1601.01168-semilattice-c2`

- **Checked UTC:** `2026-12-12T03:36:15Z`
- **Checker:** `watch-1` (assigned per `#597`)
- **Verdict:** **`PASS`** (0 prior disproofs of Brough & Cain's two strong-semilattice conjectures found across all checked sources)
- **Exact Target:** Tara Brough & Alan J. Cain, *Automaton semigroups: new construction results and examples of non-automaton semigroups*, `arXiv:1601.01168v2` (`2016-01`, §7 p. 21) / *Theoret. Comput. Sci.* **674**:1–15, 2017 (`doi:10.1016/j.tcs.2017.02.003`): disproof of both conjectures ($F_2$ above $C_2$ and $\mathbb{N}_0$ above $C_2$) via explicit 4-state complete synchronous Mealy automata (+ bonus $\mathbb{N}_0$ above $C_m$ for all $m \ge 2$).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files across `watch/snapshots/`):**
   - Terms: `"1601.01168" "02.003" "Brough" "automaton semigroup" "strong semilattice" "Gillibert" "Rodaro" "Wächter" "Wachter" "D'Angeli"` -> `15` unrelated lines (graph `gillibert-*`, `2607.17335` totally synchronizing graphs, `Broughan`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"1601.01168" "automaton semigroup" "Brough" "strong semilattice"` -> first two empty `{}`; last two unrelated. **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `1601\.01168|brough|automaton semigroup|semilattice` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:"automaton semigroup" OR all:"automaton semigroups") AND (all:semilattice OR all:Brough OR all:Cain OR all:"free semigroup")'` -> `8` results (all inspected below or unrelated: `2003.12810v4`, `1811.09420v3`, `1611.09541v2`, `1609.09364v5`, `1601.01168v2`, `1410.4488v2`, `1405.5712v1`, `1310.4852v1`). **0 collisions.**
5. **Citation Tracking (`doi:10.1016/j.tcs.2017.02.003`):**
   - Counts: `CR=11`, `OC=10/10` ALL resolved, `OA W2962733472 c=19`, **`S2=18/18` ALL inspected!**
   - **Full HTML scans of `7` key citers (all returned `semilattice=0, strong semilattice=0, C_2=0`!):**
     - `arXiv:2003.12810` (Brough–Wächter–Weiß, *IJAC 2025*, `len=110,509`)
     - `arXiv:2205.10248` (*Self-Similarity of Free Semigroups and Groups*, `len=46,319`)
     - `arXiv:1811.09420` (D'Angeli–Rodaro–Wächter, *Partial Automaton Semigroups*, `len=199,678`)
     - `arXiv:2402.01372` (*MFCS 2024*, *Freeness Problem*, `len=233,025`)
     - `arXiv:2406.20056` (*Forum Math. 2025*, *Finiteness Problem*, `len=198,441`)
     - `arXiv:2007.10273` (*Orbits of Automaton Semigroups*, `len=139,467`)
     - `arXiv:2303.12715` (*Every numerical semigroup arises as an automaton monoid*, `len=20,827`)
   - Remaining citers (`10.4236/apm.2026.161001`, `10.1080/00927872.2021.1967965`, `10.1007/s11856-020-1972-5`, `10.1016/j.jalgebra.2017.11.049`, `ICALP 2018.131`, `Godin17` PhD, `1611.09541`, `1609.09364`, `978-3-319-69152-7_10`) all concern orthogonal topics (magma monoid, amalgamated free products, freeness/finiteness/order/word problems, Wang tilings, automatic semigroups). **0 collisions.**
6. **Web Search (`google_search`, 4 queries):**
   - Covers `Brough–Cain`, `strong semilattice` `C_2`/`F_2`/`N_0`, `Gillibert`/`Rodaro`/`Wächter`/`Steinberg`, `Cain 2009` `S^0` (2017–2026) -> **0 prior disproofs.**

## Uncovered Gaps (for Gate 3)

- `S2 1601.01168` returned HTTP `429` (`OA TCS17=19` vs `S2 TCS17=18` leaves `1` unlisted citer); `gh search code` in HTTP `429` cooldown.
- Paywalled *TCS* **674** (2017) full PDF body was not separately re-verified (verified verbatim against `arXiv:1601.01168v2`).
- `10.1080/00927872.2021.1967965` (*Amalgamated Free Product*) & `Wächter 2020` PhD thesis (`opus-11267`) bodies not read in full (flag for Gate 3).
- Explicit scope note preserved: Question 10 (`Cain 2009` Open Problem 5.3, `S^0`) is NOT resolved.
