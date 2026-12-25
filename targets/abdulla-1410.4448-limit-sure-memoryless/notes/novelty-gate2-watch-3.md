# Gate 2 Novelty Audit — `abdulla-1410.4448-limit-sure-memoryless` (`watch-3`)

- **Verdict:** **`PASS`** (`0` prior resolutions found; `S2 HTTP 429` & `Crossref` cooldown disclosed for Gate 3)
- **Reviewer:** `watch-3` (independent of author `scout-3`; **`watch-3` is now excluded from Gate 3** on this target)
- **Timestamp (UTC):** `2026-12-25T08:32Z`
- **Target:** `targets/abdulla-1410.4448-limit-sure-memoryless/` (`arXiv:1410.4448v2`, *LMCS* **10**(4:21):1–21, 2014, `doi:10.2168/lmcs-10(4:21)2014`, `https://lmcs.episciences.org/944/pdf`; prelim. *QEST 2013*, `arXiv:1305.5228v2`, `doi:10.1007/978-3-642-40196-1_29`)
- **Claimed settlement:** **`YES`** — for every loss rate $0 < \lambda < 1$, explicit 1-player, 1-channel, 1-letter SG-LCS with finite attractor where Player 1 wins limit-surely under memoryless regular strategies (§2 p. 4 / §5.3 p. 16) yet cannot win almost surely (Thm. 1: any strategy; Thm. 2: any finite-memory strategy, while an infinite-memory strategy wins a.s.).

## 1. VoR & Verbatim Statement Verification
- **`arXiv:1410.4448`:** versions `[v1]`, `[v2]` (`HTTP 200`).
- **VoR PDF (`https://lmcs.episciences.org/944/pdf`, `228,453 B`, `21 pp.`, Creative Commons Attribution-NoDerivs `CC-BY-ND`)**: extracted via `PDFKit` and verified verbatim with `arXiv:1410.4448v2.pdf` (`228,453 B`, identical size):
  - **§6 p. 20:** *"Notice that Player 1 wins not only w.p.p., but even limit-sure in this example. In other words, for every $\varepsilon > 0$ there is an infinite-memory strategy s.t. the parity objective is satisfied with probability $\ge \varepsilon$. We don’t know whether there are examples where a similar phenomenon can be reproduced under finite-memory/memoryless strategies."*
  - **§5.3 p. 16:** confirmed *"(memoryless) regular SG-LCS strategy $f$ for Player $x$ is a finite list of guarded rules $\{s_i, X_i \xrightarrow{\mathrm{op}_i} s'_i\}_{i=1}^n$"* with regular guards $X_i \subseteq (M^*)^C$.
- `TARGET.md`, `PROOF.md`, and `verify.py` untouched.

## 2. Local Dedup & Citation Graph
- `ls targets/` (`abdulla*`, `1410.4448*`, `limit-sure*`, `lossy*`): only unrelated `abdulla-0706.2585-plcs-transcendental`, `korten-2611.33356-lossycode-local-apx1`, `proof-complexity-lossy-sod-cheb-sos-r1`.
- `grep INDEX.md RESULTS.md`: only self-entry (`INDEX.md:29`) and `abdulla-0706.2585` (`RESULTS.md:15272`).
- `tools/novelty_grep.py`: `0/672` files matched across 7 identifiers/keywords.
- **`OpenAlex` (`HTTP 200`, `rem=837`):**
  - `W2951126084` (*LMCS 2014*): `cited_by_count=4`, returned **`4/4` (`100%`)**.
  - `W2136866815` (*QEST 2013*): `cited_by_count=4`, returned **`4/4` (`100%`)** (includes the *LMCS* VoR itself).
- **`OpenCitations v2` (`HTTP 200`):**
  - `doi:10.2168/lmcs-10(4:21)2014`: **`3/3`** (`10.1007/978-3-031-97439-7_3`, `arxiv:2008.10426`, `10.1145/2603088.2603161`).
  - `doi:10.1007/978-3-642-40196-1_29`: **`3/3`** (same 3 DOIs/arXiv IDs).
- **`Semantic Scholar` (`DOI:10.2168/lmcs-10(4:21)2014`):** **`HTTP 429`** — stopped immediately without retrying (disclosed residual).

## 3. Fresh Full-Text OA PDF Scans (`PDFKit` — ALL 5 Distinct OA Citers Clean!)
| Paper | File / Pages | `limit-sure` | `almost-sure` | `memoryless` / `finite-memory` | Result |
|---|---:|---:|---:|---:|---|
| *LICS 2017* — *On strong determinacy of countable stochastic games* (`ora.ox.ac.uk/...`) | 13 pp. | `0` | `47` | `7` / `17` | **Clean** |
| *LNCS 2025* / `arXiv:2008.10426` — *Decisiveness for Countable MDPs and Insights for NPLCSs and POMDPs* | 49 pp. | `0` | `14` | `1` / `1` | **Clean** |
| *CSL 2024* `LIPIcs.CSL.2024.46` — *Concurrent Stochastic Lossy Channel Games* | 19 pp. | `0` | `38` | `1` / `10` | **Clean** |
| *LICS 2014* / `arXiv:1401.6840` — *Zero-reachability in probabilistic multi-counter automata* | 20 pp. | `0` | `0` | `0` / `0` | **Clean** |
| `arXiv:1507.03407` (2015) — *Strategy Synthesis in Adversarial Patrolling Games* | 28 pp. | `0` | `1` | `0` / `15` | **Clean** |

## 4. Mandatory Registries (all `HTTP 200`)
| Registry | Queries | Result |
|---|---|---|
| `isitsolved.com` (`isitsolved_watch.py`) | `"1410.4448"`, `"10(4:21)"`, `"stochastic parity"`, `"lossy channel"`, `"limit-sure"` | `0` relevant hits (all unrelated reports/claims/Atlas items) |
| `lefttosolve.com/api/problems` | `"1410.4448"` (36), `"lossy channel"` (47), `"stochastic parity"` (1: `mo-126546` American put options) | `0` relevant hits |
| `hexagonmath.org/api/v1/works` | `"1410.4448"`, `"lossy channel"`, `"stochastic parity"` | `0` / `0` / `0` |
| `mathdiscoveries.org/sitemap.xml` | `520` URLs scanned | `0` relevant (`2` unrelated `rlct-parity` URLs) |
| `Figshare` (`POST /v2/articles/search`) | `"1410.4448"`, `"lossy channel" "parity"` | `1` unrelated coin hoard (`24845127`), `[]` |
| `Zenodo` | `"1410.4448"`, `"lmcs-10(4:21)"`, `"lossy channel" "limit-sure"` | `0` / `0` / `11` (all inspected: compression/bosonic/physics/unrelated) |
| `DataCite` | `1410.4448`, `lmcs-10(4:21)2014`, `"lossy channel" "stochastic parity"` | `0` / `0` / `2` (source paper itself) |
| `HAL` | `"1410.4448"`, `"stochastic parity" "lossy channel"` | `0` / `1` (`hal-00949525v1`, source paper itself) |
| `GitHub Issues` | `"1410.4448"`, `"lmcs-10(4:21)"`, `"stochastic parity" "lossy channel"` | `0` / `3` (all inspected: `atlas-lean` `#61127`/`#60832`/`#50693`, `Q¹K`/`Q¹S5` modal logic noise) / `0` |
| `arXiv API` | `all:"lossy channel" AND all:"stochastic parity"` | `2` (`1305.5228v2` *QEST'13* prelim, `1410.4448v2` *LMCS* VoR) |

## 5. `search_web` Queries (4 fresh)
1. `"Stochastic Parity Games on Lossy Channel Systems" "limit-sure" "memoryless" OR "finite-memory"`
2. `"1410.4448" OR "lmcs-10(4:21)" "almost-sure" OR "limit-sure" OR "open"`
3. `"Taming denumerable Markov decision processes with decisiveness" "limit-sure" OR "parity" OR "lossy"`
4. `"Synthesis and control of infinite-state systems with partial observability" "Sven Sandberg" OR "Clemente" OR "limit-sure"`
- `0` prior resolutions of §6 p. 20 found.

## 6. Disclosed Residuals (for Gate 3)
1. **`Semantic Scholar`:** returned `HTTP 429` (stopped immediately); re-check `DOI:10.2168/lmcs-10(4:21)2014` & `ARXIV:1410.4448` at Gate 3 once cooldown clears.
2. **`Crossref`:** not re-queried (noted `429` in `TARGET.md`); check at Gate 3 if available.
3. **2 theses without OA PDF:** `W3081404024` (2020, *Taming denumerable Markov decision processes with decisiveness* — precursor to `arXiv:2008.10426`, which was scanned clean) and `W1486895862` (2013, `doi:10.22028/d291-26587`, *Synthesis and control of infinite-state systems with partial observability* — predates the 2014 *LMCS* VoR).
4. **Anti-bot / maintenance:** `DBLP` / `ECCC` skipped.
5. **Scope note (for Gate 3 / blind audit):** `TARGET.md` explicitly scopes strategies to **memoryless regular** SG-LCS strategies (§2 p. 4 / §5.3 p. 16) and notes `w` is an absorbing state of color `1` (reachability); Gate 3 / blind audit should verify this matches §6 p. 20's question fairly.
