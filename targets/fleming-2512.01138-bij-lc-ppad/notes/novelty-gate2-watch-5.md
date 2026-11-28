# Novelty Gate 2 Receipt (`watch-5`) — `targets/fleming-2512.01138-bij-lc-ppad/`

- **Verdict:** **PASS (Gate 2 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T07:23:37Z`–`2026-11-28T07:24:42Z`
- **Target:** Noah Fleming, Stefan Grosser, Siddhartha Jain, Jiawei Li, Hanlin Ren, Morgan Shirley, and Weiqiang Yuan, *"Total Search Problems in $\mathsf{ZPP}$"*, `arXiv:2512.01138v1` / `ECCC TR25-204` (2025), §7 (`main.tex` L426–429) & §2 (`intro.tex` L311–316): $\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}^{dt}$ / $\notin \mathsf{PPAD}^O$ (`\lossycodep \in \PPAD` open problem in black-box & oracle models).

## Checks Run
1. **Local snapshots (`tools/novelty_grep.py` across `1,166` files):** `2512.01138` only in `watch/snapshots/arxiv/citing_papers.*`; `0` settlements.
2. **arXiv / ECCC:** `arXiv:2512.01138v1` sole version; `search_web` confirms `ECCC TR25-204` preprint only.
3. **OpenAlex / Crossref / Zenodo / AIRR:**
   - OpenAlex `https://openalex.org/W4416958765` (`cited_by: 1`): sole citer is `W7125523519` (*The complexity of explicit construction problems*, 2025, `10.5287/ora-eonz7e2qn`, Hanlin Ren thesis — `0` settlements of `\lossycodep \in \PPAD`).
   - Crossref / Zenodo (`0`) / `site:airr.science` (`0`): clear.
4. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2512.01138"`: inspected `hanlin-ren/hanlin-ren.github.io` (`nephew_lossy.pdf`, *Nephew reduces to Lossy*, distinct), `10m-u/open-problems-catalog` (lists *Nephew -> Lossy-Code* and *Prime -> white-box Lossy-Code* as open), `siddjai/siddjai.github.io`, `ehijano/rss_fetch`, and unrelated CSV/log files (`0` settlements of `\lossycodep \in \PPAD`).
   - `gh search code "TR25-204"`, `"Bij-Lossy"`: `[]`.
   - `the-omega-institute/trureturing`: issues/PRs unrelated (`0` hits).
5. **Web (`search_web`):** `arXiv:2512.01138` / `ECCC TR25-204` preprint only (`0` settlements).
