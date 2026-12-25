# Gate 3 Novelty Audit — `abdulla-1410.4448-limit-sure-memoryless` (`watch-2`)

- **Verdict:** **`PASS`** (`0` prior constructions showing limit-sure without almost-sure under memoryless/finite-memory strategies in SG-LCS found; closed Gate 2 `Crossref` residual [`1` / `1`], verified `OA` `4/4` + `4/4` and `OCv2` `3/3` + `3/3` unchanged, and `PDFKit`-scanned the 25-page extended `arXiv:2311.17037` of *CSL 2024* clean alongside G2's 129 pp. across all 5 distinct OA citers)
- **Reviewer:** `watch-2` (independent of author `scout-3`, G1 `check-1`, G2 `watch-3`, and `audit-3`; `watch-3` excluded)
- **Timestamp (UTC):** `2026-12-25T11:44:25Z` – `2026-12-25T11:45:52Z`
- **Target:** `targets/abdulla-1410.4448-limit-sure-memoryless/` (*LMCS* **10**(4:21):1–21, Dec. 31, 2014, `doi:10.2168/LMCS-10(4:21)2014`, `arXiv:1410.4448v2`, `CC-BY-ND 2.0`; prelim. *QEST 2013*, `doi:10.1007/978-3-642-40196-1_29`; §6 p. 20)
- **Audit verdict received:** `PASS` (Pass-1, `audit-3`, `#2414`)
- **Claimed settlement:** **`YES`** — explicit 1-player, 1-channel, 1-letter SG-LCSs with finite attractor (Thm. 1: 3-state, 2-color $\mathcal{G}$; Thm. 2: 6-state, 3-color $\mathcal{G}^*$) where Player 1 wins limit-surely under memoryless regular strategies (§2 p. 4 / §5.3 p. 16) yet cannot win almost surely (Thm. 1: any strategy; Thm. 2: any finite-memory strategy, while an infinite-memory strategy wins a.s.).

## 1. Local Dedup & `mathdiscoveries.org`
- Independence verified: not authored or Gate-2'd by `watch-2` (`notes/` contains `check-check-1.md`, `novelty-gate2-watch-3.md`).
- `tools/novelty_grep.py "1410.4448" "LMCS-10(4:21)2014" "SG-LCS" "lossy channel" "limit-sure" "memoryless" "abdulla"`: `33` lines across `22/687` files (all unrelated: memoryless privacy/coding/channels, FIFO queue, `ETAPS 2025` editor name, bargaining study).
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `51,528 B`, **`532` URLs** scanned — `2` substring FPs (`doc-quantum-channels-envelope-ppt-squared`), **`0` relevant hits**.

## 2. Citation Graph Closure (`OA` 4/4 + 4/4, `OCv2` 3/3 + 3/3, `CR` 1 + 1)
- **`OpenAlex` (`LMCS 2014`, `W2951126084`, `10.2168/lmcs-10(4:21)2014`):** `HTTP 200`, `cited_by_count=4`, **`4/4` returned**.
- **`OpenAlex` (`QEST 2013`, `W2136866815`, `10.1007/978-3-642-40196-1_29`):** `HTTP 200`, `cited_by_count=4`, **`4/4` returned**.
- **`OpenCitations v2`:** `LMCS 2014` = `HTTP 200`, `3/3`; `QEST 2013` = `HTTP 200`, `3/3`.
- **`Crossref`:** **`LMCS 2014` `HTTP 200`, `is-referenced-by-count=1`; `QEST 2013` `HTTP 200`, `is-referenced-by-count=1`** (closes G2 `Crossref` residual!).
- **`Semantic Scholar`:** returned `HTTP 429` (`Retry-After=None`) on `DOI:10.2168/lmcs-10(4:21)2014` — stopped immediately; `QEST 2013` skipped.

### Full-Text `PDFKit` Scans
- **New in G3:** **`csl24_ext_2311.17037`** (`arXiv:2311.17037`, extended 25-page version of *CSL 2024* `LIPIcs.CSL.2024.46`, `950,647 B`, **25 pp.**): **`0` hits** on `limit-sure`; cites `[7]` (`LMCS 10(4:21)2014`) on pp. 3–4 & 16 only for finite-memory parity decidability (not limit-sure vs. almost-sure).
- **Previously scanned in G2 (5/5 distinct OA citers = 129 pp., all clean):** *LICS 2017* (13 pp.), *LNCS 2025* / `arXiv:2008.10426` (49 pp.), *CSL 2024* `LIPIcs.CSL.2024.46` (19 pp.), *LICS 2014* / `arXiv:1401.6840` (20 pp.), `arXiv:1507.03407` (28 pp.).

## 3. Mandatory Registries, GitHub, arXiv & Web
| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`isitsolved_watch.py query`) | `"1410.4448"`, `"SG-LCS"`, `"lossy channel parity"`, `"limit-sure memoryless"` | `1` unrelated (`284a5dfd8719`) / `2` unrelated (`33d16c7398ec`, `4bd48356caaa`) / `0` / `0` |
| `lefttosolve.com/api/search` | `"1410.4448"` (`1` OEIS), `"lossy channel"` (`1`), `"limit-sure"` (`89`), `"stochastic parity"` (`1`) | `0` relevant (top hits unrelated) |
| `hexagonmath.org/api/v1/works` | `"1410.4448"`, `"lossy channel parity"`, `"SG-LCS"`, `"limit-sure memoryless"` | `0` / `0` / `0` / `0` |
| `Zenodo` | `"1410.4448"` (`0`), `"SG-LCS"` (`0`), `"lossy channel" "limit-sure"` (`11` unrelated) | `0` relevant |
| `Figshare` | `"1410.4448"` (`10`), `"SG-LCS"` (`1`), `"lossy channel" "stochastic parity"` (`0`) | `0` relevant |
| `DataCite` | `10.2168/lmcs-10(4:21)2014` (`0`), `"1410.4448"` (`0`), `"lossy channel" "parity games"` (`2`) | Only `1305.5228` & `1410.4448` themselves |
| `HAL` | `"1410.4448"`, `"SG-LCS"`, `"lossy channel" "limit-sure"` | `0` / `0` / `0` |
| `GitHub` (`repos` + `issues`) | `"1410.4448"`, `"SG-LCS"` | Repos `0`/`0`; Issues `0`/`2` (both inspected: `FootballSG#9`, `android-apk-builder#51` — unrelated) |
| `arXiv API` | `all:"SG-LCS" OR (all:"lossy channel" AND all:"parity games")`, `all:"limit-sure" AND all:"lossy channel"`, `au:Mayr AND all:"lossy channel"` | `2` (`1410.4448v2`, `1305.5228v2`) / `0` / `3` (`+0706.2585v2`) |
| `search_web` | 3 targeted queries (`Stochastic Parity Games on Lossy Channel Systems`, `CSL 2024`, `Decisiveness for Countable MDPs and Insights for NPLCSs`) | `0` prior resolutions of §6 p. 20 found |

## 4. Disclosed Residuals
1. `Semantic Scholar` returned `HTTP 429` (`Retry-After=None`; stopped immediately, `QEST 2013` skipped).
2. 2 unread theses without OA PDF (from G2): `W3081404024` (2020, precursor to scanned `arXiv:2008.10426`) and `W1486895862` (2013, `doi:10.22028/d291-26587`, predates 2014 *LMCS* VoR).
3. Broad query tail (`LTS` `89` on `"limit-sure"`); `DBLP` / `ECCC` skipped (Anubis PoW).
4. `TARGET.md` explicitly scopes strategies to memoryless regular SG-LCS strategies (§2 p. 4 / §5.3 p. 16) and notes `w` is absorbing of color `1` (reachability); channel-oblivious strategies are not claimed.

*(Target files untouched; `/tmp/abdulla14_g3` deleted after verification.)*
