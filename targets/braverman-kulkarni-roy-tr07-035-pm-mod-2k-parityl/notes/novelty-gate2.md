# Gate 2 Novelty Receipt — `braverman-kulkarni-roy-tr07-035-pm-mod-2k-parityl`

- **Checked UTC:** `2026-12-12T00:04:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (**explicitly confirmed still open in March 2025 by `arXiv:2503.16336`!** 0 prior resolutions found across all checked sources)
- **Exact Target:** Braverman, Kulkarni & Roy (`ECCC TR07-035` §7, p. 25, 2007; *CCC 2007* `DOI:10.1109/CCC.2007.23`; *Comput. Complex.* 18(4):601–649, 2009, `DOI:10.1007/s00037-009-0266-4`): `#PM(G) mod 2^k` (and `Haf(A) mod 2^k`) for constant `k` in `⊕L` / `F⊕L` / `NC^2`.

## Key Confirmation That Problem Remained Open (2021–2025)

- **Datta & Jaiswal (*MFCS 2021*, `arXiv:2106.00714`, `DOI:10.4230/LIPIcs.MFCS.2021.36`):** Theorem 2 / §6 explicitly states they *"weren't able to extend [computing Hafnians modulo $2^k$] to a parallel algorithm"*.
- **`arXiv:2503.16336` (March 2025, *A parallel algorithm for the odd two-face shortest $k$-disjoint path problem*):** Full HTML inspected — explicitly confirms in its concluding remark: *"This sidesteps the attempts to parallelise the Hafnian modulo a power of 2 and that still remains open from [10]."* (`[10]` = Datta–Jaiswal 2021.)

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 240/391 files searched):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR07-035" "0266-4" "Braverman" "Hafnian" "2106.00714" "1603.08073" "Pfaffian" --max-per-file 5 --max-total 20`
   - Result: checked `1337isnot1337/solved-conjectures/CONTENTS.md:339` (`## Pfaffian matching bounds` — unrelated Johnson's conjecture). **0 hits for `TR07-035` or `Hafnian mod 2^k`.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR07-035"`, `"Hafnian"`, `"perfect matchings mod"`, `"2106.00714"`.
   - Result: `TR07-035`, `Hafnian`, `2106.00714` all `0`; `perfect matchings mod` returned unrelated matching items.
3. **Citation Tracking (FULL Semantic Scholar + OpenCitations + OpenAlex):**
   - **`DOI:10.1007/s00037-009-0266-4` (*Comput. Complex.* 2009):** `OA c=9`, `OC n=5`, **S2 `9/9` citers retrieved:**
     - **`2026` `arXiv:2609.12021`** (*Fast Odd-Permutation Sums in Characteristic Two and Shortest Even Directed Cycles*): abstract + HTML checked — evaluates odd permutation sum $\Phi$ over char 2 in $O(n^\omega)$ time; `0` hits for `hafnian`, `2^k`, `ParityL`, `⊕L`, `crossing`.
     - **`2025` `arXiv:2503.16336`** (*A parallel algorithm for the odd two-face shortest k-disjoint path problem*): HTML checked — **explicitly states parallelizing Hafnian mod $2^k$ remains open!**
     - **`2021/2022/2024` `arXiv:2111.02992` / `10.1145/3519935.3520030` / `10.1137/22m1538260`** (*The shortest even cycle problem is tractable*, Björklund–Husfeldt–Kaski): permanent mod $2^k$ / directed even cycle, not Hafnian mod $2^k$ in `⊕L`.
     - **`2021` `arXiv:2106.00714` / `10.4230/LIPIcs.MFCS.2021.36`** (Datta–Jaiswal): explicitly leaves parallel Hafnian mod $2^k$ open.
     - `2014` `10.1007/978-3-319-06089-7_21` (Datta–Kulkarni, planar optimization), `2013` `arXiv:1312.7468` (Balaji–Datta, tree-width), `2010/2012` `arXiv:1101.1449` (Formal theories for linear algebra), `2013` BEATCS 109 column, `2009` `ECCC` Vijayaraghavan (matroid/cycle matching).
   - **`DOI:10.1109/CCC.2007.23` (*CCC 2007*):** `OA c=7`, `OC n=2`, **S2 `8/8` citers retrieved:**
     - `2014` `arXiv:1408.6815`, `2014` `arXiv:1408.6570` (links/Mahler measure), `2011` `10.1080/15325008.2011.615801` (unrelated), `2009/2013` `arXiv:0912.4602` (k-trees), `2009` `CC09` (self), `2008/2010` `arXiv:0802.2850` (bipartite planar isolation), `2009` Vijayaraghavan, `2009` HBNI thesis (`Rank Rigidity and circuit evaluation`).
   - **`arXiv:2106.00714` / `DOI:10.4230/LIPIcs.MFCS.2021.36` (Datta–Jaiswal 2021):** `OA c=4`, `OC n=1` (`10.1145/3519935.3520030`, shortest even cycle). (Note `2503.16336` also cites it and explicitly says parallel Hafnian mod `2^k` is still open.)
4. **GitHub (`gh search code`):** `"TR07-035"`, `"Hafnian" "mod 2"` -> PhysioNet `tr07-0359` noise and standard exponential/library Hafnian implementations (`quanterall/pqcf`, `yosupo06`).
5. **Web Search (`google_search`, 3 queries):** `"Hafnian" "mod 2^k" OR "modulo 2^k" OR "2^k" "NC" OR "GapL" OR "ParityL"`, `"perfect matchings" "modulo 2^k" OR "mod 2^k" "arbitrary graphs" OR "general graphs"`, `"crossing" "Pfaffian" "Hafnian" "modulo" OR "mod 2^k" OR "mod 4"` -> **0 prior proofs of `Haf(A) mod 2^k ∈ ⊕L` / `NC^2` or the crossing-pair binomial Pfaffian congruence.**

## Uncovered Gaps

- S2 `/citations` for `arXiv:2106.00714` (`c=4`) and `arXiv:1603.08073` hit HTTP `429` (`OC` gave 1/4 for `DJ21`, and `2503.16336` was inspected directly as a 2025 citer of `DJ21` confirming openness).
- Full text of `2009 HBNI thesis` (`CorpusId:124932275`) and `2009 Vijayaraghavan ECCC` not read in full (predate `2106.00714`/`2503.16336`).
- X/Twitter not directly browsed (web search only).
