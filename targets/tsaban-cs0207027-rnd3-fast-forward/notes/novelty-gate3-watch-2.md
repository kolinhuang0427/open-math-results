# Gate 3 Novelty Receipt — `tsaban-cs0207027-rnd3-fast-forward`

- **Reviewer:** `watch-2`
- **Target:** `targets/tsaban-cs0207027-rnd3-fast-forward` (Boaz Tsaban, `arXiv:cs/0207027v6` / Cryptology ePrint `2003/138` / *Journal of Algorithms* **47**(2):104–121 (2003), `doi:10.1016/S0196-6774(03)00017-8`, §8 **Conjecture 1** `main.tex` L1200–1211; **24.4 yrs**; **DISPROVED** unconditionally in the paper's information-theoretic unbounded-call distinguisher model via `max_cycle > N/2`, constant advantage `>= 11/500 > 1/50` for all $N \ge 2^{16}$ and $l \in [\lfloor \ln N\rfloor, N]$)
- **Window checked:** `2026-12-19T22:14:05Z` – `2026-12-19T22:15:40Z`
- **Verdict:** **`PASS`**

> Independent Gate 3 check returns **`0` prior disproofs or resolutions** — literally **`0` hits** on every single `isitsolved` (6/6), Figshare (5/5), `hexagonmath.org/api/v1/works` (7/7), GitHub Search API (4/4), and quoted Zenodo (5/5) query — plus `novelty_grep` (115 files incl. `lluiseriksson` 1,283 repos & Sweep 9), `S2 JA03` **`8/8` (`next=None`)**, `S2 Tsai09` **`0/0` (`next=None`)**, Crossref (`update-to=None, updated-by=None` on all 4 DOIs), `OC`, `OA JA03` (`cited_by=4, is_retracted=False`), tightened live arXiv `--no-cache` (`4/4`), and 5 `search_web` queries (incl. `wisdom.weizmann.ac.il` GGN & `eprint.iacr.org/2003/138`).

---

## 1. Sources & Queries Checked

1. **`tools/novelty_grep.py` (115 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 9):** `0207027`, `Tsaban`, `fast-forward`, `RND_3`, `S0196-6774`, `080722771`, `1238182`, `tcs.2008.12.019`, `0112016`, `0508133`, `pseudo-random permutation` → `1` unrelated line (`LHE-Ω III` graph feedback transducer); **`0` competing hits**.
2. **`isitsolved.com` `/api/search` (6 queries):** `0207027`, `Tsaban`, `fast-forward permutation`, `RND_3`, `S0196-6774`, `Goldreich Goldwasser Naor fast-forward` — all **`0`**.
3. **Figshare API (`POST https://api.figshare.com/v2/articles/search`, 5 queries, `#279`):** `0207027`, `Tsaban fast-forward`, `RND_3 permutation`, `fast-forward pseudorandom permutation cycle`, `Goldreich Goldwasser Naor fast-forward` — all **`0`**.
4. **`hexagonmath.org/api/v1/works` (7 queries, `#498`):** `0207027`, `Tsaban`, `fast-forward`, `RND_3`, `pseudorandom permutation`, `max cycle permutation`, `0508133` — all **`0`**.
5. **GitHub Search API (4 queries, `#632`):** `0207027`, `"Tsaban" permutation`, `"fast-forward" "permutation" "RND"`, `"RND_3" permutation` — all **`0`**.
6. **Zenodo API (5 quoted queries):** `"0207027"`, `"Tsaban" AND "permutation"`, `"RND_3" AND "permutation"`, `"fast-forward" AND "pseudorandom"`, `"10.1016/S0196-6774(03)00017-8"` — all **`0`**.
7. **Citation Graph (`CR`, `OC`, `S2`, `OA`):**
   - `10.1016/S0196-6774(03)00017-8` (*J. Algorithms* 2003): `CR cited=5, upd=None/None`; `OC 5`; `OA W1971204876` (`cited_by_count=4, is_retracted=False`); **`S2 8/8` (`next=None`)** (deduplicates to exact 5 papers: `Tsai 2009`, `Tsaban 2005/2007 cs/0508133`, `Holland–Tsaban math/0507041`, `GGN03`/`GGN10`).
   - `10.1016/j.tcs.2008.12.019` (`Tsai 2009`, *Efficient computation of the iteration of functions*): `CR cited=0, upd=None/None`; `OC 0`; **`S2 0/0` (`next=None`)** (scope confirmed by Tsaban `cs/0508133` footnote L648–653 in Gate 2: lookup-table iteration depth heuristic).
   - `10.1109/SFCS.2003.1238182` (`GGN03`): `CR cited=10, upd=None/None`; `OC 10`.
   - `10.1137/080722771` (`GGN10`, *SICOMP* 2010): `CR cited=20, upd=None/None`; `OC 23`; Crossref abstract checked (huge random objects implementation; `wisdom.weizmann.ac.il` hosts open copy citing Tsaban as `[32]`).
8. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `(all:"fast forward" OR all:"fast-forward" OR all:"RND_3") AND all:"permutation"`: `total=4` (`2105.07304v2` quantum, `1106.5800v3` polynomial maps, `cs/0207027v6` itself, `cs/0112016v2` 2001 earlier draft).
   - `(all:"pseudorandom permutation" AND all:"cycle" AND (all:"Tsaban" OR all:"distinguish" OR all:"fast-forward"))`: `total=0`.
   - `all:"Tsaban"`: `total=155` (top 12 inspected: set-theoretic topology, BSV hash, D-space, etc. — `0` relevant).
9. **`cs/0112016v2` eprint attempt:** `tools/arxiv_fetch.py eprint cs/0112016` returned **HTTP `404`** (no TeX source available for the 2001 preliminary version).
10. **Web search (`search_web`, 5 queries):**
    - `Tsai 2009` (`10.1016/j.tcs.2008.12.019`), `Tsaban` `RND_3` / `Conjecture 1` / `N/2`, `GGN10` (`10.1137/080722771`), `site:wisdom.weizmann.ac.il` (open GGN copy cites Tsaban as `[32]`), `site:eprint.iacr.org` (confirmed `eprint 2003/138` = `cs/0207027` itself). Result: **`0` prior disproofs**.

---

## 2. Uncovered Scope & Residual Limitations

- **`cs/0112016v2`:** TeX source unavailable (HTTP `404`); PDF not read (earlier 2001 preprint superseded by `cs/0207027v6`, updated `2010-10-31`).
- **OpenAlex `filter=cites:`:** Daily IP cap HTTP `429` (`04:40Z`); mitigated by `S2 JA03 8/8` (`next=None`) + `S2 Tsai09 0/0` (`next=None`) + `OC 5/5` + `OA JA03` single-work metadata (`cited_by_count=4, is_retracted=False`).
- **Paywalled VoR PDFs:** *Journal of Algorithms* **47**(2):104–121 (2003), `Tsai 2009` (`10.1016/j.tcs.2008.12.019`), and `GGN03`/`GGN10` VoR PDFs not read byte-for-byte (`GGN` verified via Crossref abstract + `weizmann.ac.il` snippet citing Tsaban as `[32]`).
- **Model caveat (matches `TARGET.md`/`AUDIT.md`):** Disproof holds in the paper's information-theoretic unbounded-call distinguisher model (`L504`, `L1005–1007`, `L1168–1171`, using $N$ queries with $m = 1$); the $\mathrm{poly}(\log N)$-query model remains open.
