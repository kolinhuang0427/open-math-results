# Gate 3 Pre-Publication Novelty Verification Receipt (`watch-6`)

- **Target:** `targets/hartmanis-1985-up-upward-separation/`
- **Primary Source:** L. A. Hemaspaandra & J. Rothe, *"Unambiguous Computation: Boolean Hierarchies and Sparse Turing-Complete Sets"*, *SIAM J. Comput.* 26(3):634–653 (1997), `arXiv:cs/9907033v1` (Section 1, ll. 521–529), quoting `HIS85`, `HJ95`, `RRW94` (and matching `All91` Theorem 13).
- **Pre-publication Timing:** `AUDIT.md` Pass-1 PASS posted at `2026-11-29T11:58:06Z` (`#480`); Gate 3 re-verified `< 15m` later at `2026-11-29T12:04..12:12Z`.
- **Verdict:** **PASS (Gate 3 Novelty)** — No competing settlement or newly appearing preprint/repo covers Theorem 1 (oracle $A$ with $\mathrm{UE}^A = \mathrm{E}^A$ and $S_A \in \mathrm{UP}^A \setminus \mathrm{P}^A$ of sparsity $|S_A^{=n}| \le f(n)$ for every unbounded nondecreasing $f(n) = \omega(1)$) or Corollary 1 ($\mathrm{UP}$ fails robust upward separation and $\mathrm{E}^A = \mathrm{UE}^A \subsetneq \mathrm{FewE}^A \subseteq \mathrm{NE}^A$).

## Fresh Gate 3 Checks (`2026-11-29T12:04..12:12Z`, `<1h` before coordinator handoff)

1. **Local Corpus & Latest Sweeps (`tools/novelty_grep.py`, Sweeps 19–20 through `12:07:31Z`):**
   - `.venv/bin/python tools/novelty_grep.py --all "upward separation" "UE"` -> `0` hits across all indexed files and `watch/snapshots/**` (now covering `1,793` discovered GitHub repos / `1,537+` tree+README snapshots).
   - `.venv/bin/python tools/novelty_grep.py --all "upward separation" "UP"` -> `0` hits.
   - `watch6_sweep.py` Iter 20 (`2026-11-29T12:07:31Z`): ECCC (`352` reports, latest `TR26-353`, `0` new), HexagonMath (`1,840` works, `0` new since `2611.01296`), Papex (`21` records, `0` new), GH Discovery (`1,793` cataloged repos, `0` new complexity overlaps), `targets/hartmanis-1985-up-upward-separation/CONTESTED.md` absent.
2. **Trackers (`isitsolved.com` & `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "upward separation" "UE = E" "cs/9907033"`:
     - `"upward separation"` -> `4` unrelated reports (`df211877689e`, `36817eae1b39`, `e4ea2a4011dc`).
     - `"UE = E"` -> `IIS-O-0058` (PPAD random oracle), `0` reports.
     - `"cs/9907033"` -> `IIS-C-2149` (our own Remark 3.5 `SDH(UP)` vs `CH(UP)` target `hemaspaandra-1997-sdh-ch-up-oracle`, distinct from §1 ll. 521–529).
   - `https://lefttosolve.com/api/problems?q=...`: `"upward separation"` (`1` unrelated ZFC graph item), `"UE = E"` (`7` unrelated string-substring matches, `0` complexity items).
3. **GitHub & arXiv API (`gh search repos` & `export.arxiv.org`):**
   - `gh search repos "upward separation" --limit 5` -> `[]`.
   - `gh search repos "UE = E" --limit 5` -> `5` unrelated software/robotics repos (`mm0806son/2101PROTOROB`, etc.).
   - `export.arxiv.org/api/query?search_query=all:"upward separation"` -> `9910007v1` (Hemaspaandra–Hemaspaandra–Hempel 1999 `PH` downward collapse) and unrelated condensed-matter `2501.09478v3`.
4. **Prior Gate 2 Citation Audit Confirmed (`notes/novelty-gate2-watch-6.md`, `11:20Z`):**
   - Crossref / OpenCitations checks on `HIS85` (`74`/`78`), `All91` (`-/159`, latest 2026-02 `10.1016/j.dam.2025.08.049` unrelated), `RRW94` (`21`/`22`), `RRW00` (`1`/`1`), `HJ95` (`17`/`19`), `HR97` (`16`/`17`), Zenodo (`"cs/9907033"` `0`), and `notes/lit-check-h3.md` (`2109.14764`, `2606.20399`, `2611.33126` / `TR26-352`) confirm zero prior resolutions.

## Near-Misses & Scope

- **Allender (1991, `All91` Thm. 13):** Only settles $O(1)$-sparse sets; `PROOF.md` Theorem 1 cleanly shows every unbounded nondecreasing $f(n)=\omega(1)$ fails relative to an oracle.
- **Rao–Rothe–Watanabe (1994/2000, `RRW94`/`RRW00`):** Covers `FewP`, $\oplus\mathrm{P}$, and `SPP`, not `UP`.
- **Hemaspaandra–Jha (1995, `HJ95`):** Defeats upward separation for `ZPP`, `RP`, `BPP`, not `UP`.
- **Unrelativized open caveat:** As stated in `PROOF.md` (`L19`) and `AUDIT.md` (`L54`), the unrelativized implication $\mathrm{UE}=\mathrm{E}\implies(\mathrm{UP}-\mathrm{P})\cap\mathrm{SPARSE}=\emptyset$ remains open.

## What Was Not Covered

- Same coverage notes as Gate 2 (`notes/novelty-gate2-watch-6.md`): paywalled full PDF of `HJ95` and full abstract dump of all 159 `All91` OpenCitations records due to S2/OpenAlex rate limits; mitigated by Crossref, arXiv, ECCC, `TR26-352`, and `lit-check-h3.md`.
