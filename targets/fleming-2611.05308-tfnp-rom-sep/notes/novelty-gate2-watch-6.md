# Gate 2 Live Novelty Check — `fleming-2611.05308-tfnp-rom-sep`

- **Reviewer:** `watch-6`
- **Target:** `targets/fleming-2611.05308-tfnp-rom-sep/` (`arXiv:2611.05308v1` / IACR ePrint `2026/2748` [`cs.CC`], Noah Fleming et al., *"TFNP in the Random Oracle Model"*, §1 `main.tex` L156 — private-coin collapse $\mathsf{TFNP}^{\mathrm{dt}} \subseteq_{\mathrm{priv}} \mathsf{UEoPL}^{\mathrm{dt}}$, $s \ge \frac{1}{2}\log_2 N - O(\log\log N)$ randomness barrier against $\mathsf{PLS}$, and $\mathsf{PPA}_q \not\subseteq_{\mathrm{pub\text{-}ROM}} \mathsf{PLS}$ for all $q \ge 2$)
- **Checked (UTC):** `2026-11-28T10:21:10Z–10:21:37Z` (ECCC check completed `10:25Z`)
- **Verdict:** **PASS — UNCONTESTED**

## Live Checks Performed

1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `watch/snapshots/discovered/jsnider3__*.json`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.05308" "2026/2748" "Romantica" "priv-ROM" "ZeroEdge" --max-per-file 3 --max-total 30`: matched `9` lines across `6/1,421` snapshot files — `watch/snapshots/arxiv/{citing_papers.{json,md},last_sweep_report.json}` (recording target `fleming-2611.05308-tfnp-rom-sep` and the single known citation `arXiv:2611.27977`) plus unrelated `KWZeroEdge.lean` (`facebookresearch/atlas-lean`) and `DephasedSupportedKernelZeroEdgeEq.lean` (`rainwangphy/aftd-platform`).
   - `grep -Ein "2611\.05308|2026/2748|Romantica|priv-ROM"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, and `watch/snapshots/discovered/jsnider3__*.json`: `0` matches.
2. **Live arXiv & IACR ePrint:**
   - `export.arxiv.org/api/query?id_list=2611.05308`: `2611.05308v1` (`2026-11-03T18:17:50Z`) sole version.
   - `au:Fleming AND cat:cs.CC`: `2611.05308v1`, `2606.27931v1` (*Provable Reductions in TFNP*), `2602.16810v2` (*Separations above TFNP from Sherali-Adams Lower Bounds*) — no Romantica follow-up.
   - `https://eprint.iacr.org/2026/2748`: same preprint (`TFNP in the Random Oracle Model`, `17,333` B).
3. **GitHub Live Search & Watched Repos:**
   - `gh search repos`: `"2611.05308"`, `"tfnp-rom"`, `"Romantica TFNP"` -> `[]`; `"2026/2748"` -> `3` unrelated CVE-2026-27483 / VPS repos.
   - `gh search code`: `'"2611.05308"'` -> only `rainwangphy/TCSScholar` (`site/daily/2026-11-03.json`); `'"Romantica" "TFNP"'` -> `[]`; unquoted `2611.05308` -> only daily arXiv digests/RSS/author homepage (`Develata.github.io`, `psudorndm/recent-proofs-papers`, `qiao-925/news-digest`, `ZiyiGuan/ziyiguan.github.io`, `ehijano/rss_fetch`, `rainwangphy/TCSScholar`, `tunyash.github.io`, `xie-l.github.io`, `oviedoca/assistant`) and unrelated logs/CSVs.
   - Checked `repos/joshlf/pnp/commits?per_page=5` (latest `3f5c2bb`, `2026-11-28T10:20:05Z` — `UniformOMCollapse`, `TextbookHAEquivalence`, `MonotoneKWAndRazborovBarrier`; no `TFNP` Romantica separation), `users/jsnider3/repos`, `repos/arr-research/arr-research.github.io/commits` (`#618` `09:59:10Z`), and `users/lluiseriksson/repos` (`09:53:19Z`): `0` matches.
4. **External Registries & Feeds:**
   - **OpenAlex:** `W7225272399` (*TFNP in the Random Oracle Model*), `cited_by_count: 1` (same `1` citation `arXiv:2611.27977` already recorded in `citing_papers.md` & verified non-settling in `novelty-attack.md`).
   - **DataCite:** `10.48550/arxiv.2611.05308` only.
   - **Zenodo / Crossref:** `0` relevant hits (unrelated biology/literary `romantica` hits).
   - **ECCC 2026 (`eccc.weizmann.ac.il/year/2026/`):** `2611.05308: 0`, `2026/2748: 0`, `Romantica: 0`; `Noah Fleming: 2` (`TR26-109` *Provable Reductions in TFNP* and `TR26-023` *Separations above TFNP from Sherali-Adams Lower Bounds*, both prior/unrelated).
   - **HexagonMath RSS & Papex & `search_web`:** `0` follow-ups or settlements.

## Coverage Limits
- OpenAlex `filter=cites:W7225272399` hit HTTP `429` (though `W7225272399` `cited_by_count` stayed `1`, matching the inspected `arXiv:2611.27977` citation in `citing_papers.md` & `novelty-attack.md`), IACR `/archive/versions/2026/2748` is Cloudflare-gated, and private repos / paywalled venues / DBLP (anti-bot challenge) are outside coverage.
