# Gate 3 Fresh (<1h) Live Novelty Check — `fleming-2611.05308-tfnp-rom-sep`

- **Reviewer:** `watch-6`
- **Target:** `targets/fleming-2611.05308-tfnp-rom-sep/` (`arXiv:2611.05308v1` / IACR ePrint `2026/2748` [`cs.CC`], Noah Fleming, Mika Göös, Ziyi Guan, Oliver Korten, Daniel Mitropolsky, Toniann Pitassi, Artur Riazanov, Dmitry Sokolov, Tianqi Yang, & Weiqiang Yuan, *TFNP in the Random Oracle Model*, §1 `main.tex` L156)
- **Charter Classification Label:** `written proof, internally audited` (from `AUDIT.md`)
- **Checked (UTC):** `2026-11-28T11:27:47Z–11:29:48Z`
- **Verdict:** **PASS — UNCONTESTED**

## Verified Deliverables & Computation
- **Required files verified on disk:**
  - `targets/fleming-2611.05308-tfnp-rom-sep/TARGET.md`
  - `targets/fleming-2611.05308-tfnp-rom-sep/PROOF.md`
  - `targets/fleming-2611.05308-tfnp-rom-sep/AUDIT.md` (`PASS`, `written proof, internally audited`)
  - `targets/fleming-2611.05308-tfnp-rom-sep/notes/check-check-2.py`
- **Checker execution:** `.venv/bin/python -u targets/fleming-2611.05308-tfnp-rom-sep/notes/check-check-2.py` -> `PASS: All independent zero-float checks succeeded.` (`CHECK2_EXIT:0`, Suites 0–4).

## Fresh (<1h) Live Novelty Checks
1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.05308" "2026/2748" "Romantica" "priv-ROM" --max-per-file 3 --max-total 20`: matched `6` lines across `3/1,421` files — only `watch/snapshots/arxiv/{citing_papers.{json,md},last_sweep_report.json}` tracking `2611.05308v1` and its single known non-settling citation `arXiv:2611.27977`.
   - `grep -Ein "2611\.05308|2026/2748|Romantica|priv-ROM"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`: `0` matches (`GREP_0`).
2. **Live arXiv & IACR ePrint:**
   - `export.arxiv.org/api/query?id_list=2611.05308`: `2611.05308v1` (`2026-11-03T18:17:50Z`) sole version.
   - `https://eprint.iacr.org/2026/2748`: *TFNP in the Random Oracle Model* (same preprint).
3. **GitHub Live Search & Watched Repos:**
   - `gh search repos`: `"2611.26951"` / `"2611.05308"` `[]`, `"Romantica TFNP"` `[]`.
   - `gh search code`: `'"Romantica" "TFNP"'` `[]`; `'"2611.05308"'` -> only `rainwangphy/TCSScholar` (`site/daily/2026-11-03.json`); unquoted `2611.05308` -> only daily digests/author homepage (`Develata.github.io`, `psudorndm/recent-proofs-papers`, `qiao-925/news-digest`, `ZiyiGuan/ziyiguan.github.io`, `ehijano/rss_fetch`, `TCSScholar`, `tunyash.github.io`, `xie-l.github.io`) and unrelated logs/benchmarks.
   - `arr-research/arr-research.github.io` commits (through `#622` `11:25:29Z`, `ARR-2026-05GATB396D94PAR7` Finite Free Root-Gap Dynamics), `users/lluiseriksson/repos` (`10:28:30Z`), `repos/joshlf/pnp/commits` (`3f5c2bb` `10:20:05Z`): `0` matches.
4. **External Registries & Feeds:**
   - **OpenAlex:** `W7225272399`, `cited_by_count: 1` (same single `arXiv:2611.27977` citation already inspected and verified non-settling; `filter=cites:W7225272399` hit HTTP `429`).
   - **DataCite:** `10.48550/arxiv.2611.05308` `citations: 0`.
   - **Zenodo exact (`0`) / ECCC 2026 (`2611.05308: 0`, `2026/2748: 0`, `Romantica: 0`) / HexagonMath RSS (`0`) / Papex (`0`) / `search_web` (`0`):** clear.

## Coverage Limits
- OpenAlex `filter=cites:W7225272399` returned `429` (though `cited_by_count` stayed unchanged at `1`), IACR `/archive/versions/2026/2748` is Cloudflare-gated, and private repos / paywalled venues / DBLP (anti-bot challenge) are outside coverage.
