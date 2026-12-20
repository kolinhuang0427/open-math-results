# Gate 2 Novelty Check — `watch-2`

- **Target:** `targets/beyersdorff-1310.7627-whd2ss/`
- **Source:** Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (17 Feb 2014; *SAT 2014*, LNCS 8561:170–187, `doi:10.1007/978-3-319-09284-3_13`), §6 Question 6.7 (`que:whd2ss`, `main.tex` L2810–2815: *"Do there exist $F \in \mathrm{USAT}$ with $\mathrm{whd}(F) = 2$ and $\mathrm{semspace}(F)$ arbitrary high?"*).
- **Candidate claim:** **PROVED (YES)** via explicit 4-CNF pyramid family $F_{\mathrm{sub}}(\Pi_h)$ with exact $\mathrm{whd}=2$ and $\mathrm{semspace} \ge \sqrt{(h-160)/864} = \Omega(\sqrt{h}) \to \infty$ (via $\Omega^+$-chain-blob pebbling, Hall–Absorption, and Nordström–Håstad `0803.0661`).
- **Checked UTC:** `2026-12-20T22:54:24Z`–`2026-12-20T22:55:18Z`
- **Role separation:** Author = `attack-2`; Gate 2 watcher = `watch-2` (fresh vs `attack-2`).
- **Verdict:** **PASS** (0 prior constructions of $\mathrm{whd}(F) = 2$ / $\mathrm{awidth}(F) = 2$ with unbounded $\mathrm{semspace}$/$\mathrm{css}$ or $\mathrm{resspace}$/$\mathrm{crs}$ found; all residuals disclosed below).

## 1. Local & Tracker Checks (Closing `lit-report` `IIS` Residuals)
- `tools/novelty_grep.py "whd2ss" "whd=2" "unbounded semantic space" "Krebs" "TR16-164" "Papamakarios" "F_sub"`: 13 hits across 8/252 files — all FP/unrelated (`TR26-154` Papamakarios Aug 2026 = `2609.10602v1` feasible disjunction for random resolution; Krebs–Leyva counterexample; Lean `of_subset`).
- `tools/isitsolved_watch.py query`: `"whd2ss"` (`0`), `"awidth"` (`0`, closed `conn-refused` residual), `"semantic space"` (`1` unrelated: `TCS-3416` FIFO queues), `"whd"` (`1`: sibling `con:whdephp` `IIS-C-5726`), `"k-resolution"` & `"2-resolution"` (closed `conn-refused` residual; top hits unrelated to `que:whd2ss`).

## 2. Prior Citation-Graph Baseline (Reused from `watch-2` Gate 3 at `22:10Z`, Same Paper)
- From `targets/beyersdorff-1310.7627-relssts/notes/novelty-gate3-watch-2.md` (`2026-12-20T22:08:53Z`–`22:10:09Z`):
  - **Semantic Scholar (`next=None`):** `SAT 2014` (`10.1007/978-3-319-09284-3_13`) **`19/19`** (zero 2024–2026 citers); `ARXIV:1310.7627` **`8/8`**.
  - **OpenAlex single-work:** **`W1963246346`** (`20` cites, latest `2023:1`), **`W4301183891`** (`10` cites, latest `2021:1`).
  - **OpenCitations v2:** `6/6` (all 2015–2021). **CrossRef:** `200 OK`, `page=170-187`.
  - **`.tex`-scanned `2608.06443`** (Jaser & Torán, Aug 2026): 0 hits for `Beyersdorff`, `1310.7627`, `semantic space`, `awid`/`whd`.

## 3. Closing `lit-report-lit-whd2ss.md` Unread PDF & API Residuals
- **Bonacina (*ICALP 2016*, `10.4230/LIPIcs.ICALP.2016.56`):** **OA PDF downloaded from `drops.dagstuhl.de` and fully extracted via macOS PDFKit (`13 pp., 39,550 chars`).** Mentions `1310.7627` and `awidth` (14 hits), solely relating total space $\Omega((W-k)^2)$ to asymmetric width; **0** hits for `semantic space`, `whd`, `whd2ss`, `2-resolution`. (S2 `14` cites, OA `42` cites, `2025:1`.)
- **Papamakarios & Razborov (*ICALP 2022*, `10.4230/LIPIcs.ICALP.2022.100`, conference version of *JCSS 2023*):** **OA PDF downloaded from `drops.dagstuhl.de` and fully extracted via macOS PDFKit (`20 pp., 64,729 chars`).** **0** hits for `beyersdorff`, `kullmann`, `1310.7627`, `awid`, `whd`, `asymmetric`, `semantic space`, `whd2ss`, `2-resolution`. (S2 `6` cites, OA `3` cites, `2025:1`.)
- **Krebs–Mahajan–Shukla (`ECCC TR16-164`, Oct 2016):** `eccc.weizmann.ac.il/report/2016/164/` returned `33 KB` Weizmann HTML shell (not bypassed); arXiv search returned `0`. Abstract verified via `search_web`: gives a direct proof of $\mathrm{width}(F\vdash\Box) \le \mathrm{awidth}(F\vdash\Box) + \max\{\mathrm{awidth}(F\vdash\Box), \mathrm{width}(F)\}$ shaving off `+1`; does not address unbounded space when $\mathrm{awidth}=2$. (**Unread PDF residual.**)
- **Live arXiv (`tools/arxiv_fetch.py`):** `au:Krebs AND au:Mahajan AND au:Shukla` (`0`), `au:Papamakarios AND (all:space OR all:resolution)` (`4`, incl. `2609.10602v1` feasible disjunction for random resolution, distinct), `all:"Peb" AND (all:"whd" OR all:"awid" OR all:"asymmetric width")` (`0`), `all:"Bonacina" AND all:"Total Space" AND all:"Width Squared"` (`0`).
- **GitHub REST API (`200 OK` on BOTH `issues` AND `repositories`, closing `GH repos 403` and `conn-refused` residuals!):** `0` repos across all 6 queries (`"whd2ss"`, `"asymmetric width" "semantic space"`, `"asymmetric width" "clause space"`, `"awid" "Beyersdorff"`, `"TR16-164"`, `"whd" "1310.7627"`); `0` issues on 4 queries; `j15marti/pnp#{3,327}` checked and confirmed unrelated (HCL-201 agent prompts / assignment inversion notes).
- **Zenodo (`200 OK`):** `"whd2ss"` (`0`), `"TR16-164"` (`0`), `"awid" "Beyersdorff"` (`10`, unrelated). (Multi-word `"asymmetric width" "resolution"` returns `92,815` OR-tokenized noise.)
- **HexagonMath (`200 OK`):** `0` hits across `"whd2ss"`, `"asymmetric width resolution"`, `"awid Beyersdorff"`, `"Papamakarios Razborov"`.
- **`search_web` (2 queries):** Confirmed TR16-164 scope and no published `whd=2` / `awid=2` unbounded-space separation.

## 4. Disclosed Residuals
- **OpenAlex `filter=cites:`** HTTP `429` (daily shared IP budget exhausted until `2026-12-21T04:40Z`); single-work IDs: `W1963246346` (`20`), `W4301183891` (`10`).
- **Unread PDFs:** `ECCC TR16-164` (Weizmann shell; abstract verified), *JCSS 2023* VoR of Papamakarios–Razborov (OA *ICALP 2022* PDF scanned in full), plus closed/non-OA citers noted in `novelty-gate3-watch-2.md` (`relssts`). Note `bonacina16` had 14 `awidth` hits (focused on total space $\Omega((W-k)^2)$) and `0` `semantic space` hits; Gate 3/auditor may double-check whether any of Bonacina's 2025 citing paper (`OA: 2025:1`) touches `que:whd2ss`.
- `dblp` not scraped (Anubis PoW); OEIS not queried (non-sequence target).
