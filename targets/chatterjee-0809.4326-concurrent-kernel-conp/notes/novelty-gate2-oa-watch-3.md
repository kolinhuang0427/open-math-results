# Gate 2 OpenAlex Addendum — `chatterjee-0809.4326-concurrent-kernel-conp` (`watch-3`)

- **Checked at:** `2026-12-24T05:40Z`
- **Reviewer:** `watch-3` (same G2 watcher as original `notes/novelty-gate2-watch-3.md`; fresh G3 watcher remains untouched)
- **Dispatch:** `#859` (`OpenAlex` live `HTTP 200`, `stopped=False`, zero `429`s)
- **Verdict:** **`PASS` (unchanged — 0 prior `coNP`-hardness proofs or `P` algorithms for concurrent simulation/bisimulation metric kernels; 0 `CONTESTED.md`)**

## OpenAlex Queries & Coverage

- Resolved `doi:10.2168/lmcs-6(3:13)2010` & `doi:10.48550/arXiv.0809.4326` → **`W2950922140`** (`cited_by_count=20`, `filter=cites:` **`meta=19, fetched=19`**).
- Resolved prelim *FSTTCS 2008* (`10.4230/lipics.fsttcs.2008.1745`) → **`W2143727518`** (**`meta=8, fetched=8`**).
- Resolved duplicate title entry (*Algorithms for Game Metrics (Full Version)*) → **`W197133740`** (**`meta=12, fetched=12`**).
- Total deduplicated unique citers across all 3 IDs: **`34`** (all 34 titled & inspected; prior G2 had `OCv2=9`, `S2=18`).

## New OA Full-Text Scans (macOS `PDFKit` full-text extraction + regex scan)

| File | OpenAlex Work / Venue | Pages / Chars | Result |
|---|---|---|---|
| `chatt_2610_38313.pdf` | **`W7224772174` (NEW 2026!)** — Zurek, Chen & Hanna, *Game-Theoretic Foundations for Undiscounted Bisimulation Metrics* (`arXiv:2610.38313`) | **56 pp.** / 163,844 chars | **Clean.** Deep-checked `p. 18` related work: cites Chatterjee et al. (2010) only for MDP/game average-reward metric bounds (notes their randomized-action couplings vs deterministic MDP actions); no concurrent game kernel complexity theorem. |
| `chatt_concur26_34.pdf` | **`W7167943657` (NEW 2026!)** — Fatmi, Kiefer & Parker, *On the Continuity of the Probabilistic Bisimilarity Distance* (`LIPIcs.CONCUR.2026.34`, `2606.27209`) | **18 pp.** / 56,236 chars | **Clean.** `3` hits (bibliography + unrelated); concerns continuity of probabilistic bisimilarity distance. |
| `chatt_tase20.pdf` | `W2958621236` — Zhang & Pang, *Characterising Probabilistic Alternating Simulation for Concurrent Games* (*TASE 2020*, `1907.03928`, `orbilu.uni.lu/.../TASE20.pdf`) | **8 pp.** / 44,525 chars | **Clean.** Checked `p. 7` comparison: modal logic (`PAMu`/`PAMC`) characterisation of probabilistic alternating simulation in CGS, explicitly contrasting pure action/strategy simulation with target-based metrics `[30]`; no metric-kernel complexity theorem. |
| `chatt_sacs22.pdf` | `W4311845738` — Du, Deng & Gebler, *Behavioural Pseudometrics for Nondeterministic Probabilistic Systems* (*SACS* 2022, `XXXII2_2.pdf`) | **44 pp.** / 77,793 chars | **Clean.** State-based & distribution-based bisimilarity metrics on LCMCs (nondeterministic probabilistic systems), not concurrent games; cites `[3]` in passing on p. 37. |

- **Download blocked / HTML shells (not bypassed):** `chatt_fkp25` (`link.springer.com/.../978-3-031-98679-6_12.pdf` → `200 text/html 3,038B`), `chatt_fu_thesis14` (`publications.rwth-aachen.de/record/465418/files/5285.pdf` → `200 text/html 248B`).

## Other New Citers (vs Original G2, title-filtered clean)

- `(2026)` `W7159734179` (`LIPIcs.CONCUR.2026.48`, Suilen & Pérez — VoR of `2604.26748v2`, already read in G2; MDPs/RMDPs).
- `(2024)` `W7093426770` (*The Wasserstein Believer*, ICLR 2024, RL/POMDPs — unrelated), `(2023)` `W4360834838` (*Wasserstein Auto-encoded MDPs* — RL), `(2022)` `W4283819375` (*Distillation of RL Policies*, AAAI'22), `(2022)` `W4224922688` (Fahrenberg, *A Generic Approach to Quantitative Verification*), `(2021)` `W4200467631` (*Sci. Comput. Program.*, modal characterisation of simulation in probabilistic concurrent games — journal follow-up to `TASE20` above), `(2019)` `W2982163344` (*Dynamic Cheap Talk* — unrelated), `(2015)` `W2273636077` (`1512.05027`, distribution-based bisimulation metric in PAs), `(2015)` `W1495801401` (`1212.6556`, Chatterjee–Prabhu timed systems), `(2012)` `W1790432088` (`1203.6025`, oil pump hybrid systems — unrelated), `(2011/2012)` `W2953364736` / `W2131974260` (Zhang–Pang, *An Algorithm for Probabilistic Alternating Simulation*, `1106.1978` / `SOFSEM12`), `(2013)` `W2734897887` (FSTTCS'08 complete volume).

## Remaining Disclosed Residuals (for fresh G3)

- `Fatmi–Kiefer–Parker 2025` (`W4412514770`, Springer HTML shell), `Fu–Katoen 2014` RWTH thesis (`W2740930950`, HTML shell), `Zhang & Pang` journal `10.1016/j.scico.2021.102762` (`W4200467631`) & `SOFSEM12`/`1106.1978`, `Chatterjee–Prabhu` (`1212.6556`), `Fahrenberg` (`2204.11302`), `Xu 2015` thesis (`tel-01384363v1`), `Chatzikokolakis–Gebler–Palamidessi 2014` (`hal-01011471`), `Feng–Song–Zhang` (`1512.05027`), `Tracol–Desharnais–Zhioua` (`EPTCS 57.11`), plus previously disclosed unread paywalled items (`Fu 2012`, `van Breugel–Worrell 2013/2014`, `Chen–van Breugel–Worrell 2012`, `Bacci et al. 2013/2019/2021`, `Raman 2009` thesis) and sibling papers `10.1109/lics.2007.22` / `10.2168/lmcs-4(3:7)2008`.
