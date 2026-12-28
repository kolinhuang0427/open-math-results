# Gate 2 Novelty Audit — `dang-cs0110063-uniform-boundedness` (`watch-4`)

- **Verdict:** **PASS** (no prior resolution of `(**)` found; honest residuals + line-number nit noted below)
- **Role / Independence:** `watch-4` (independent of author `scout-1` and Gate 1 checker `check-2`; **`watch-4` is excluded from Gate 3** on this target)
- **Checked (UTC):** `2026-12-22T22:59:51Z` – `2026-12-22T23:01:55Z` (plus `PDFKit` scan of `hal-03190241` immediately after)
- **Primary Source Verified:** `tools/.arxiv_cache/eprint/cs_0110063.src` (SHA-256 `5d618d777ba079a26021eb37dae28a90b50a1250dc760ca3dca8b5db26f88a24`, 27,607 bytes, 3,223 lines).
  - **Line-number nit (non-blocking):** `TARGET.md` L2/L16 cite `mixedio.tex, L1989–2000`, but in cached `cs_0110063.src`, `L1989–2000` is `\begin{theorem}\label{basic11}` while the verbatim `(**)` open question lives at **`L2332–2343`**:
    > `Notice that, in (*), the bounds $B_1,...,B_p$ are not uniform over all the infinite executions. To make them uniform, one might ask another different question by switching the quantifications in (*): (**) Are there numbers $B_1,...,B_p$ such that, for each infinite execution starting from $I$, every configuration on the execution satisfies $l_i\le B_i$ for each $1\le i\le p$? Currently, we do not know whether (**) is decidable or not. We leave this as an open question.`
  - The verbatim text itself matches word-for-word.

## Citation Graph Coverage

- **OpenAlex (single-work, `200`):** `W1546494787` (`doi:10.1142/s0129054102001539` & `doi:10.48550/arXiv.cs/0110063`) — `cited_by_count: 7`, `counts_by_year: 2025:1, 2024:1` (`0` in `2026`). **`filter=cites:` not queried** (standing daily `429` until `~2026-12-23T04:40:00Z`).
- **OpenCitations v2 (`doi:10.1142/s0129054102001539`, `200`, `3/3`) + follow-up:**

| # | Year | Paper / ID | Check performed | Result |
|---:|---:|---|---|---|
| 1 | 2024 | Bergsträßer–Ganardi–Lin–Zetzsche, *Ramsey Quantifiers in Linear Arithmetics*, `10.1145/3632843` (`arXiv:2311.04031v1`, *POPL 2024*) | `.src` `.tex`-scanned (`L355–390, L445–490, L1915–1940`) | Cites `DangI02` for LIRA Ramsey-QE / infinite directed cliques; does **not** state, mention, or settle `(**)` or uniform boundedness (already disclosed as related work in `TARGET.md`/`PROOF.md`) |
| 2 | 2008 | Demri–Gascon, *Verification of qualitative Z constraints*, `10.1016/j.tcs.2008.07.023` (`hal-03190241`) | Full OA PDF extracted via macOS `PDFKit` (72,932 chars; raw zlib was CID-encoded, so `PDFKit` used) | Cites `[DI02]` (`Dang:3, Ibarra:3`); `0` hits for `omega-chain`/`mixed linear`/`l_i`/`0110063`; `uniform` (2) & `bounded` (3) unrelated |
| 3 | 2003 | Xie–Dang–Ibarra–San Pietro, *Dense Counter Machines and Verification Problems*, `10.1007/978-3-540-45069-6_8` (*CAV 2003*) | `HAL` (`0`), `search_web` | **Residual** (LNCS VoR paywalled; no public PDF located) |
| F1 | 2025 | *Fast Ramsey Quantifier Elimination in LIRA (with applications to liveness checking)*, `arXiv:2511.05323v2` | `.src` `.tex`-scanned (4 files) | `0` hits for Dang/Ibarra/`0110063`/mixed linear counter/`(**)`/uniform boundedness (2 generic `uniform`/LIRA lines only) |

## Additional Databases & Scans

- **Local repo (`targets/`):** only `targets/dang-cs0110063-uniform-boundedness/`.
- **`tools/novelty_grep.py`:** `0` relevant hits (unrelated `Ibarra–Ravikumar`, `Ibarra–Pérez`, `Nguyen-Dang`, `Dinh Hanh Dang`, and `Óscar H. Ibarra` OA lists).
- **`tools/isitsolved_watch.py query --no-fail`** (ID, DOI, both author surnames, topic terms): `cs/0110063` (`0`), `0110063` (`0`), `10.1142/s0129054102001539` (`0`), `Dang` (`9` unrelated), `Ibarra` (`1` unrelated), `mixed linear counter` (`15` unrelated), `omega-chain` (`28` unrelated), `transitive mixed linear` (`16` unrelated), `Ramsey quantifier` (`4` unrelated).
- **`tools/arxiv_fetch.py query`:** `au:Dang AND au:Ibarra` (`3`, only `cs/0110063v2` relevant); `mixed linear counter | transitive mixed linear` (`1`: `cs/0110063v2`); `Ramsey quantifier(s)` (`7`, scanned `2311.04031v1` and `2511.05323v2`); `all:"0110063"` (`0`).
- **DataCite:** `0110063` (`7`, GBIF occurrence downloads); `10.1142/s0129054102001539` (`0`); `omega-chains transitive mixed linear` (`0`); `mixed linear counter system boundedness` (`8`, top 5 unrelated).
- **Zenodo (quoted/`AND`):** `"cs/0110063"`, `"0110063"`, `"mixed linear" AND "omega-chains"`, `"mixed linear counter"`, `"uniform boundedness" AND "counter system"` — all `0`.
- **HAL:** `"0110063"` (`2`, `mav.011.0063` & `hep-ex/0110063`); other 3 queries `0`.
- **Palomar CC0 (`?q=` only, `entries` inspected):** `0110063` (`0`), `Dang Ibarra` (`0`), `mixed linear counter` (`0`), `omega-chain` (`7`, top 5 unrelated), `Ramsey quantifier` (`1`, unrelated).
- **HexagonMath (`/api/v1/works?q=...`):** all 5 queries `0`, `next_cursor=None`.
- **Figshare (POST):** all 4 queries `0`.
- **GitHub (unquoted `search/issues` & `search/repositories`, no `403`):** `repos:0110063` (`0`); `repos:mixed linear counter system` (`0`); `issues:cs/0110063` (`16`, top 6 hex/PR noise); `issues:0110063 Dang Ibarra` (`9`, top 6 hex/PR noise); `issues:omega-chains transitive mixed linear` (`17`, top 6 unrelated); `issues:Ramsey quantifier uniform boundedness` (`20`, top 6 unrelated); `issues:mixed linear counter system` (`29701` broad-token hits, top 6 unrelated).
- **`search_web`:** 6 queries covering `10.1007/978-3-540-45069-6_8`, `10.1016/j.tcs.2008.07.023`, `Dang` `Ibarra` `transitive mixed linear`, `Ramsey quantifier` `boundedness`, `2311.04031` `REAL` — `0` prior resolutions of `(**)` found (primary sources checked directly).

## Honest Residuals for Gate 3

1. **OpenAlex `filter=cites:` `429`** (daily cap until `~2026-12-23T04:40:00Z`): `W1546494787` lists `cited_by_count: 7` (`2025:1, 2024:1`), leaving up to **`4`** citing works beyond `OCv2` (`3`) unenumerated — including confirming whether the `2025:1` citer is `2511.05323v2` or another paper.
2. **Semantic Scholar `429`** (title search) and **CrossRef `429`** during this run.
3. **Inaccessible / paywalled full texts (not bypassed):** `10.1007/978-3-540-45069-6_8` (Xie–Dang–Ibarra–San Pietro, *CAV 2003*), `10.1142/s0129054102001539` (*IJFCS 2002* VoR), and `DBLP` (standing Anubis PoW gate).
4. **Broad-token GH tail:** `mixed linear counter system` (`29701`, top 6 only) and remaining items past top 6 of `cs/0110063`/`omega-chains`/`Ramsey quantifier` queries.
