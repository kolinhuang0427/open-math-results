# Gate 2 Novelty Verification — `krebs-1505.01964-teamctl-ef-undef` (`watch-1`)

- **Date (UTC):** `2026-12-22T03:56:40Z`
- **Role separation:** `author = scout-3`, `Gate 1 = check-1` (pending), **`Gate 2 = watch-1`** (completely independent).
- **Target:** `targets/krebs-1505.01964-teamctl-ef-undef/` — Andreas Krebs, Arne Meier, Jonni Virtema, *A Team Based Variant of CTL*, `arXiv:1505.01964v2` (*TIME 2015*, pp. 140–149, `doi:10.1109/time.2015.11`, `OA:W925486019`), `dctl.tex` L360–373 & L720; restated in Krebs–Meier–Virtema–Zimmermann, *Synchronous Team Semantics for Temporal Logics*, `arXiv:2409.18667v3` (`2026-10-04`, *ACM TOCL* **27**(4):1–36, `doi:10.1145/3834561`), `content.tex` L1401–1418 — **PROVED TRUE** for both $\mathfrak{F}_{\mathbf{EF}\, p}^a = \mathfrak{F}_{\mathbf{EF}\, p}^c$ undefinability in synchronous `TeamCTL` and literal `conj:asynch`.
- **Verdict:** **`PASS`** — zero prior or concurrent resolutions found across any channel, and `arXiv:2409.18667v3` (Oct. 4, 2026) explicitly restates the conjecture open verbatim at L1418. **Closed `S2 429` residual from `#2035`:** **`S2[TIME.2015.11]` `22/22 next=None`**, **`S2[10.1145/3834561]` `3/3 next=None`**.

## Exhaustive Independent Query Log

### 1. Verbatim Primary Sources, Local Corpus, & `isitsolved.com`
- **`tools/.arxiv_cache/eprint/1505.01964.src:dctl.tex` L360–373:** confirms verbatim `a`/`s` swap typo in Theorem (L361 vs L364 proof) and literal `\begin{conjecture}\label{conj:asynch}` (L371–373).
- **`tools/.arxiv_cache/eprint/2409.18667.src:content.tex` L1401–1418:** confirms verbatim corrected Theorem `thm:undef` (`F^t_{EF p}` not definable in classical multiset semantics) and L1418 *"We conjecture that the class $\mathfrak{F}^c_{\mathbf{EF}\, p}$ is not definable in team semantics."*
- **`tools/novelty_grep.py "1505.01964" "2409.18667" "3834561" "TeamCTL" "conj:asynch"`:** `0` lines across `0/400` files.
- **`tools/isitsolved_watch.py query`:** `'1505.01964'` (`{}`), `'2409.18667'` (`{}`), `'TeamCTL'` (`{}`).

### 2. Citation Graphs (`S2`, `OA`)
- **Semantic Scholar (`200 OK`, closes `S2 429` residual!):**
  - `DOI:10.1109/TIME.2015.11/citations` → **`22/22 next=None`**: `10.1007/s00236-025-00514-x` (async TeamLTL/HyperLTL, 2026), `10.1007/s10849-025-09450-y` (temporal dependencies in dynamical systems, 2026), `2409.18667`/`3834561`, `2406.04833` (DataCite abs read), `2304.10915` (DataCite abs read), `2110.12699`, `2110.11109`, `2105.14887`, `2010.03311`, `2004.12682`, `1904.06107`, `1903.02344`, `1709.08510`, `1709.05253`, `1608.04301`, `1510.09040`, `10.15488/9376` (Lück thesis), plus duplicates/2018 notes. **Zero `TeamCTL` `EF p` undefinability proofs.**
  - `DOI:10.1145/3834561/citations` → **`3/3 next=None`**: `2609.15216` (*Intuitionistic Implication in Elementary Team Logics*, `FOT` — DataCite abs read, distinct), `25130/tjes.sp1.2025.48` (Johnson's rule noise), `2303.16699` (HyperLTL/HyperCTL* — DataCite abs read, distinct).
  - `S2[1505.01964/2409.18667/2110.12699/1709.08510]` → `HTTP 429`.
- **OpenAlex single-work (`200 OK`):** `TIME'15` (`W925486019`, `c=26`, `2026:4, 2025:2`), `TOCL'26` (`10.1145/3834561`, `c=2`, `2026:1, 2025:1`), `s10849-025-09450-y` (`c=0`), `s00236-025-00514-x` (`c=0`), `978-3-031-56940-1_15` (`c=6`), `ic.2025.105299` (`c=6`), `978-3-030-88853-4_19` (`c=11`). `OA filter=cites:W925486019` → `HTTP 429` (resets ~`04:40Z`).

### 3. All Registries & Web (`100%` `200 OK`)
- **Palomar CC0 (`5/5`):** `1505.01964`/`2409.18667`/`TeamCTL`/`conj:asynch`/`teamctl` all `0`.
- **HexagonMath (`4/4`, `?q=`):** all `0`.
- **Zenodo (`4/4`):** all `0`.
- **DataCite (`3/3`):** `1505.01964`/`2409.18667` (`0`), `TeamCTL` (`1`: self).
- **HAL (`3/3`):** all `0`.
- **Figshare (`POST`, `3/3`):** `TeamCTL` (`0`); `1505.01964`/`2409.18667` (`5` numeric noise).
- **GitHub `search/issues` (`7/7`, unquoted):** `1505.01964`/`2409.18667` (`0`); `the-omega-institute`/`lean4human`/`1337isnot1337/solved-conjectures`/`LuminaBench/solved-conjectures` all `0`; unquoted `TeamCTL` (`615`, `wolfmux`/`orchestrator` CLI tool noise).
- **`search_web`:** `2409.18667` / `3834561` confirms `EF p` undefinability open as of *ACM TOCL* 2026 (`1` query returned empty summary).

## Disclosed Residuals (for Gate 3 / Pro Audit)
1. **`OA filter=cites:W925486019` (`HTTP 429`, resets ~`04:40Z`):** `OA` `c=26` vs `S2=22` (`2026:4, 2025:2`).
2. **`S2[1505.01964/2409.18667/2110.12699/1709.08510]` `HTTP 429`** (covered via `S2[TIME'15] 22/22` & `S2[TOCL'26] 3/3`).
3. **Paywalled VoRs** (`10.1109/time.2015.11`, `10.1145/3834561`, `10.1016/j.ic.2025.105299`, `10.1007/s10849-025-09450-y`, `10.1007/s00236-025-00514-x`) & **`DBLP` Anubis PoW** (not bypassed).
