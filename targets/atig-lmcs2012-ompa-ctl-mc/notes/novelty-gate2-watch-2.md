# Gate 2 Novelty Receipt — `atig-lmcs2012-ompa-ctl-mc` (`watch-2`)

- **UTC:** `2026-12-29T17:00:46Z`
- **Checker:** `watch-2` (assigned `#3248`; note `watch-2` is now excluded from Gate 3 on this target per `#187`)
- **Verdict:** **PASS (global `Sat_M(φ)` scope only — MAJOR PRIOR-WORK & SCOPE CAVEAT: local `CTL`/`CTL*`/`μ`-calculus model checking IS ALREADY SOLVED in $n$-`EXPTIME` for fixed $n$ by Meyer & van der Wall, *FSTTCS 2020*, `doi:10.4230/LIPIcs.FSTTCS.2020.52`!)**
  - **Exact open question in `TARGET.md` (global `M`-automaton recognizing `Sat_M(φ)`):** NOT stated or proved in any inspected paper or repository.
  - **Required follow-up for author/auditor before publication:** `notes/scout-2-proof.md` missed `Meyer & van der Wall (FSTTCS 2020)` (`10.4230/LIPIcs.FSTTCS.2020.52`, citing sibling `Atig FSTTCS 2010` rather than `LMCS 2012`), which **already solves** ordered $n$-stack parity games (hence **local** `CTL`, `CTL*`, and modal `μ`-calculus model checking from `(q, ε^n)` or any single fixed configuration) in time $\exp_n(\mathrm{poly}(|G|^2))$ ($n$-`EXPTIME`-complete for fixed $n$, non-elementary for variable $n$). It also corrects a bug in Seth (*LFCS 2009*, LNCS 5407). Accordingly:
    1. Any paper/proof claiming novelty must cite **Meyer & van der Wall (*FSTTCS 2020*)**, **Seth (*LFCS 2009*)**, and **Atig–Bouajjani–Kumar–Saivasan (*NETYS 2017*)**.
    2. `notes/scout-2-proof.md`'s remark *"Whether an elementary or `2ETIME` algorithm exists for `CTL`/`CTL*` on `OMPA`s remains an open follow-up question"* is **outdated/incorrect for local model checking at fixed $n$** (already elementary: $\exp_n(\mathrm{poly}(|G|^2))$ via Meyer & van der Wall Theorem 1; note Theorem 8's $n$-`EXPTIME`-hardness is for 2-player reachability games, not 1-player `CTL`).
    3. Coordinate with `coordinator`/checker on whether to proceed strictly on **global** `M`-automaton recognizability of `Sat_M(φ)` (and whether Meyer & van der Wall's summary construction upgrades global complexity from tower height $O(d(\varphi))$ to $\exp_n(\mathrm{poly}(|M|, |\varphi|))$ for fixed $n$).
  - **No `CONTESTED.md` written**, because the exact `TARGET.md` open question (*global* model checking) is not explicitly resolved in `FSTTCS 2020.52` or any other inspected source.

## Files & Hashes Verified

| File | SHA-256 |
| --- | --- |
| `TARGET.md` | `8415532a9e21925b0122c9214faee10ad24551acdecbad2d53f760c1962be360` |
| `notes/scout-2-proof.md` | `829b4dcc725f0bda5fc29b70d51645287a1ccf38b03878e1125b72899470ccb8` |
| `notes/scout-2-verify.py` | `9cbd2c599a3a969f371c1c32c7ada8d7f69470bd1e8b8347abdf0066f29df125` |
| `lmcs871.pdf` (VoR, 31 pp., `384,014` B) | `d908fdb85c6e0e8a6a232389fbde8ab73757a3677e8e6ddfbbd72de34f022845` (matches `TARGET.md`) |
| `fsttcs2020_52.pdf` (LIPIcs 182, 35 pp.) | `7e4dd0628ad8aeefb061bb4368e17bb81b080022367ddb7de38f78224f5e16a9` |
| `fsttcs2013_313.pdf` (LIPIcs 24) | `1250c82e859cb3f7bed0cc1d7d288cd2279800e0241a1643b0e9dde17a40f465` |
| `fsttcs2010_216.pdf` (LIPIcs 8, 6 pp.) | `f31e23b74d445858dfcf0a925911b0e3004582ab1b01629fc34ffba8e0666ec2` |
| `fsttcs2014_611.pdf` (LIPIcs 29) | `2aeffad38bbf4816f2ce4a092b6231298e4f94a480f217fb71710c88a304785f` |
| `concur2017_38.pdf` (LIPIcs 85) | `f922604621c59a3f2cc2a7355748f3ab71e2007e697106c86a2f7a138a72969c` |

## Primary Source & VoR Check

- **`https://lmcs.episciences.org/871/pdf`** (downloaded fresh, 31 pp., SHA-256 matches `TARGET.md`):
  - **§7 Conclusion (p. 29)** matches `TARGET.md` verbatim: *"It may be interesting to see if our approach can be extended to solve the global model-checking problem for branching time properties expressed in $\mathrm{CTL}$ or $\mathrm{CTL}^*$ by adapting the constructions given in [BEM97, FWW97] for standard pushdown automata."*
  - **Theorem 6.3 & 6.4 (p. 29)** match summary (`O((2^{|φ|}·|M|)^{2^{dn}})`, `2ETIME`-complete for linear-time temporal logics / linear-time `μ`-calculus).
- **`arxiv.org/abs/1209.1916`:** HTTP `200`, `31 pages`, `[v1] Mon, 10 Sep 2012`, `[v2] Wed, 19 Sep 2012` (no later versions).
- **Crossref `10.2168/LMCS-8(3:20)2012`:** HTTP `200`, `is-referenced-by-count=10`, `update-to=None`, `updated-by=None` (0 errata/retractions).

## Major Prior Work Found — Meyer & van der Wall (*FSTTCS 2020*)

- **Paper:** Roland Meyer & Sören van der Wall, *"On the Complexity of Multi-Pushdown Games"*, *FSTTCS 2020*, LIPIcs Vol. 182, pp. 52:1–52:35, `doi:10.4230/LIPIcs.FSTTCS.2020.52` (found via **sibling `FSTTCS 2010` `S2` citation graph**!).
- **Open-access PDF read directly (`fsttcs2020_52.pdf`, 35 pp.):**
  - **Ordering model (p. 52:4):** *"It is ordered [16] if for every pop transition from stack $r$ the stacks $1, \dots, r-1$ are empty, $P_p[1..r-1] = \varepsilon$ for all $\tau_p \in \delta_{\mathrm{pop},r}$."* (Single-stack transitions `δ_int`, `δ_push`, `δ_pop`; `OMPA` transitions reduce cleanly via finite helper states and emptiness bits.)
  - **Theorem 1 (p. 52:5):** *"Given an ordered $n$-stack MPDG $G$ with parity winning condition, we can compute Eve's winning positions of the form $(q, \varepsilon^n)$ in time $\exp_n(\mathrm{poly}(|G|^2))$."*
  - **Lemma 2 (p. 52:5):** *"Let $G$ be an ordered $n$-stack parity MPDG. In time $\exp_n(\mathrm{poly}(|G|^2))$ we can compute a finite parity game $F$ so that Eve wins $G$ from position $(q, \varepsilon^n)$ if and only if she wins $F$ from a corresponding position. The priorities in $G$ and $F$ coincide."*
  - **Correction to Seth (*LFCS 2009*, LNCS 5407, pp. 395–408) (§3.3, pp. 52:8–9):** Replaces erroneous equality $S'[j] = S[j]$ with inclusion $S'[j] \subseteq S[j]$.
  - **Theorem 8 (p. 52:10):** *"Solving ordered $n$-stack reachability MPDG is $n$-EXPTIME-hard."* (Table 1, p. 52:2: ordered $k$-stack is $k$-`EXPTIME`-complete for fixed $k$, non-elementary for $k$ in input.)
  - **Appendix C (`Starting positions with non-empty stacks`):** notes a *single fixed* non-empty starting stack vector can be encoded into the state space (not a regular automaton over all configurations).
  - **Does NOT prove global `CTL`/`CTL*` model checking:** Full-text scan confirms `fsttcs2020_52.pdf` never mentions `CTL`, `CTL*`, `M-automaton`, `recogniz*`, `regular winning region`, or `global` (except bibliography entry `[6]` Atig *FSTTCS 2010*); it solves *only* winning positions `(q, ε^n)` (local parity games).
- **Citations of `FSTTCS 2020.52`:** `CR: 404` (LIPIcs DOI), `OCv2: 0`, `S2: 0/0 next=None`, `OA: 200 W3088797660 cbc=1 [2024:1]`.

## Registries, Local Index & Code Repos

- **`WATCHLIST.md`:** strict regex (`ompa`, `multi-pushdown`, `ordered pushdown`, `1209.1916`, `fsttcs2020.52`) → `0` real hits (substring `ompa` matched `compared`/`companion` only).
- **`tools/novelty_grep.py`:** prior session run truncated on generic `"compared"` substring hits (`0` `ordered multi-pushdown` hits noted in G1).
- **`tools/isitsolved_watch.py query --no-fail`:** `OMPA`, `ordered multi-pushdown`, `Atig CTL` → `{}`; `ordered pushdown` → `IIS-C-7182` & `IIS-C-7410` (both verified via API HTTP `200`: higher-order pushdown systems `Q\mu[#MSO]` and inverse-of-push pop backwards reachability — different model, unrelated).
- **HexagonMath (`watch/snapshots/hexagonmath/works.json` + live `hexagonmath.org/api/v1/works`):**
  - Local snap (`7,081` works, strict regex `\bompa\b|\bmpdg\b|\batig\b|ordered\s+multi[- ]?pushdown|ordered\s+pushdown|1209\.1916|multi[- ]?pushdown`) → `0` hits.
  - Live API (`200`): `'ordered multi-pushdown'` → `0`; `'ordered pushdown'` → `0`; `'1209.1916'` → `0`; `'multi-pushdown CTL'` → `0`; `'Atig'` → `1` (`2611.00912`, OpenAI #003 Riemann barriers audit — false substring match); `'OMPA'` → `3695` (false substring match, e.g., `compared`).
- **Figshare `POST /v2/articles/search` (`200`):** `'"ordered multi-pushdown"'` → `0`; `'"ordered pushdown" "CTL*"'` → `0`; `'"multi-pushdown" "CTL"'` → `0`; `'"ordered pushdown" CTL'` → `10` (all unrelated); `'"OMPA" pushdown'` → `10` (unrelated); `'"1209.1916"'` → `10` (unrelated 1916 historical datasets).
- **Zenodo (`200`):** all `7` queries (`"ordered multi-pushdown"`, `"ordered pushdown" AND CTL`, `"ordered pushdown" AND branching`, `"ordered pushdown" AND "mu-calculus"`, `"OMPA" AND pushdown`, `"1209.1916"`, `Atig AND pushdown AND ordered`) → `0`.
- **HAL (`200`):** `'"ordered multi-pushdown"'` → `1` (`hal-01145598v1`, *Ordered Tree-Pushdown Systems*, 2015 — inspected via `1510.03278.src`); all other `9` queries (incl. `"multi-pushdown games"`, `"multi-pushdown" "parity games"`, `"ordered" "multi-pushdown" "CTL"`, `Meyer "van der Wall" pushdown`, `"ordered" "MPDG"`) → `0`.
- **DataCite (`200`):** `'"ordered multi-pushdown"'` → `4` (`LIPIcs.FSTTCS.2015.163`, `LIPIcs.FSTTCS.2010.216`, `arXiv.1209.1916`, `arXiv.1510.03278`); `'"1209.1916"'` → `0`; `'"ordered pushdown" CTL'` → `0`.
- **GitHub REST (`200`):** `'"ordered multi-pushdown"'` → `0`; `'"ordered pushdown" CTL'` → `0`; `'"1209.1916"'` → `0`; `user:lluiseriksson pushdown` → `0` (also fetched top 100 updated repos of `lluiseriksson`, none related); `repo:BoundlessResearch/OpenProblems pushdown` → `10` PRs (none on `OMPA` / ordered multi-pushdown). No new competing GitHub repos found.

## Live arXiv Sweep (`tools/arxiv_fetch.py --max-results 25 --no-cache`)

All `6/6` queries `rc=0`:
- `all:"ordered multi-pushdown" AND (all:"CTL" OR all:"branching" OR all:"mu-calculus" OR all:"model checking" OR all:"global")` → `1` (`1209.1916v2` self)
- `all:"ordered pushdown" AND (all:"CTL" OR all:"branching" OR all:"mu-calculus" OR all:"LTL" OR all:"model checking")` → `7` (`2405.07911`, `2007.15458`, `1609.06290`, `1502.04653`, `1202.1980`, `0811.1103`, `0705.0262`)
- `all:"OMPA" AND (all:"CTL" OR all:"pushdown" OR all:"model checking")` → `0`
- `au:Atig AND (all:"ordered" OR all:"CTL" OR all:"branching" OR all:"pushdown")` → `16` (incl. `1209.1916v2`, `1205.6928v1`)
- `(au:Hague OR au:Carayol OR au:Serre OR au:Clemente OR au:Zetzsche OR au:Lohrey OR au:Walukiewicz OR au:Bozzelli OR au:Murano) AND all:"ordered" AND all:"pushdown"` → `23`
- `all:"multi-pushdown" AND (all:"CTL*" OR all:"CTL" OR all:"branching-time") AND all:"decidable"` → `1` (`1205.6928v1`)

## Citation Graphs (Target + Sibling `FSTTCS 2010`)

- **OpenAlex `10.2168/LMCS-8(3:20)2012` / `10.48550/arXiv.1209.1916`:** HTTP `200`, `wid=W2092618327`, `cbc=28` (`2026:3, 2023:2, 2021:1, 2020:3, 2018:3, 2017:1, 2016:6, 2015:2, 2014:5, 2013:1`). `filter=cites:W2092618327` → `429`.
- **OCv2 `10.2168/LMCS-8(3:20)2012`:** `12/12` (same 12 DOIs as G1). `OCv2 10.48550/arXiv.1209.1916`: `0`.
- **Semantic Scholar `DOI:10.2168/LMCS-8(3:20)2012`:** `200`, **`21/21 next=None`** (closed G1 `S2` gap! Adds 9 citers absent from `OCv2`, incl. `2607.29496`, `1604.08443`, `1504.02651`, `1510.03278`, `1410.4065`, `10.4230/LIPIcs.FSTTCS.2014.611`, `10.1007/978-3-662-53132-7_4`, `10.1007/s00224-016-9700-6`). `S2 ARXIV:1209.1916` → `429`.
- **Sibling `10.4230/LIPIcs.FSTTCS.2010.216` (Atig *FSTTCS 2010*):**
  - `OA`: `200` `W2151906265`. `OCv2`: `4/4` (`1212.1485`, `10.1007/978-3-642-22993-0_15`, `10.1016/j.ic.2019.03.003`, `10.1007/978-3-642-33475-7_16`).
  - `S2`: `200`, **`21/21 next=None`** — surfaced **`10.4230/LIPIcs.FSTTCS.2020.52` (Meyer & van der Wall, 2020)**, `CONCUR 2012` Cyriac–Gastin–Kumar, `CSR 2013` Bansal–Demri, `DLT 2013` Atig–Kumar–Saivasan, `CONCUR 2017` Abdulla–Atig–Azevedo, `POPL 2011` Madhusudan–Parlato, `HAL` Bollig 2015, `JAPLL 2014` Bollig–Cyriac–Gastin–Zeitoun, `2509.02828` (2025/2026 store languages).
- **Crossref search (`200`):** `'"multi-pushdown games"'` surfaced `10.1017/9781009500678.017` (*Pushdown Games*, Carayol & Serre, Ch. 12 of *Games on Graphs*, CUP Apr 2026 — single-stack pushdown games per TOC); `'"ordered multi-pushdown" "parity"'` surfaced `LMCS 2012`, `TCS 2016`, `10.20904/271025` (*Ordered Pure Multi-Pushdown Automata*, 2015, formal languages), `DLT 2013`, `NETYS 2017`. `CR` `'"multi-pushdown" "CTL"'` → `429`.

## Full-Text PDF & arXiv `.src` Scans (All Clear for Global `CTL`/`CTL*` on `OMPA`)

- **PDFs extracted with Swift `PDFKit` and grepped:**
  - `fsttcs2013_313.pdf` / `1310.2631.src` (Hague, *FSTTCS 2013*, closed G1 gap): global reachability for ordered CPDSs only (no `CTL`/`CTL*`/`μ`-calculus).
  - `fsttcs2020_52.pdf` (Meyer & van der Wall, *FSTTCS 2020*): see Major Prior Work above (local parity games in $\exp_n(\mathrm{poly}(|G|^2))$, no global `M`-automaton / `CTL` / `CTL*`).
  - `fsttcs2010_216.pdf` (Atig, *FSTTCS 2010*): precursor to `LMCS 2012`, no `CTL`/`CTL*` resolution.
  - `fsttcs2014_611.pdf` (Atig–Bouajjani–Kumar–Saivasan, *FSTTCS 2014*): shared-memory bounded reachability.
  - `concur2017_38.pdf` (Abdulla–Atig–Azevedo, *CONCUR 2017*): data multi-pushdown automata reachability.
- **Unpacked & scanned `18` arXiv `.src` bundles:**
  - `1405.5593` (Carayol & Hague, *EPTCS 151.1*, closed G1 gap): saturation survey; §`Extensions` cites Atig `2012` for reachability/LTL only, no `CTL`/`CTL*`.
  - `1205.6928` (Atig–Bouajjani–Kumar–Saivasan, May 2012): non-elementary lower bound for bounded-context `CTL` (not `OMPA`s).
  - `1410.4065` (Clemente, 2014): inverse preservation of recognizability via term rewriting (reachability/`Pre*`, no `CTL`/`CTL*`).
  - `1510.03278` (Clemente–Parys–Salvati–Walukiewicz, *FSTTCS 2015*): ordered tree-pushdown reachability/`Pre*`, no `CTL`/`CTL*`.
  - `1212.1485` (Bansal–Demri, *CSR 2013*): linear-time CaRet-style logic; notes branching-time non-elementary LB `[Atigetal12]`, no `OMPA` `CTL`/`CTL*`.
  - `2607.29496` (Salishev, July 2026): transcript-managed transformers; cites `Atig2012MultiPushdown` in related work only.
  - `1502.05873`, `1504.02651`, `1604.08443`, `1609.06290`, `1703.04429`, `2002.05950`, `2007.15458`, `2010.06361`, `2010.06366`, `1202.1980`, `2405.07911`, `1405.5272`: all scanned (`0` `OMPA` global `CTL`/`CTL*` resolutions; `2010.06361`/`2010.06366` treat `CPDA`/HORS, not `OMPA`s; `2007.15458` treats imperfect-information `QCTL*` on collapsible pushdown arenas).

*(Note: `1404.2623` was initially guessed for `EPTCS.151.1` and turned out to be an unrelated physics paper; actual `EPTCS.151.1` arXiv ID `1405.5593` was recovered from `EPTCS` HTML and scanned.)*

## Web Searches

25 targeted `search_web` queries executed across `ordered multi-pushdown`, `ordered pushdown`, `OMPA`, `CTL`/`CTL*`/`mu-calculus`/`MSO`/`parity games`, `transition monoid`, `winning region`/`regular`/`global`, and authors Atig, Bouajjani, Bollig, Habermehl, Kuske, Mennicke, Meyer, van der Wall, Seth, Hague, Carayol, Serre, Walukiewicz, Clemente, Parys, Salvati, La Torre, Madhusudan, Napoli, Parlato, Carotenuto, Murano, Peron, Bozzelli, Bansal, Demri, Cyriac, Gastin, Narayan Kumar, Saivasan, Breveglieri, Bhave, Dave, Krishna, Trivedi, Salishev, Meduna (`0` papers claiming global `CTL`/`CTL*` model checking on `OMPA`s).

## Disclosed Residuals (Not Covered / Blocked)

- **Rate limits (`429`) / `404`:** `OA filter=cites:W2092618327` (`429`, leaving ~7 of `OA`'s `cbc=28` citers absent from `S2 21/21` unenumerated, including 2 of `OA`'s 3 `2026` hits); `S2 ARXIV:1209.1916` (`429`); `S2` on `NETYS 2017` (`10.1007/978-3-319-59647-1_21`) and `Seth 2009` (`10.1007/978-3-540-92687-0_27`) (`429`); `CR` `'"multi-pushdown" "CTL"'` (`429`); `CR` `10.4230/LIPIcs.FSTTCS.2020.52` (`404`).
- **Bot/auth/network blocks (not bypassed):** `diva-portal.org` (`diva2:1168347`, Anubis PoW); `eprints.soton.ac.uk/370211/1/MFCS14.pdf` (HTTP `401`); `www.tcs.cs.tu-bs.de/documents/thesis-van-der-wall-2019.pdf` (connection refused).
- **Paywalled / uninspected full bodies (metadata/abstracts verified via web/CR):** `10.1016/j.tcs.2016.08.012` (Carotenuto–Murano–Peron *TCS* 2016 — closed G1 gap at abstract/metadata level only; full body unread), `10.1007/978-3-662-44522-8_32` (La Torre–Napoli–Parlato *MFCS* 2014, ordered MVPA complementation), `10.1007/978-3-662-49674-9_45` (*TACAS* 2016), `10.1145/3026744.3026745` (Walukiewicz *SIGLOG* 2016), `10.1007/s11334-020-00363-6` / `978-3-030-00359-3_10` (Pommellet–Touili), `10.1007/978-3-031-30823-9_30` (TSO data types), `10.1007/978-3-319-59647-1_21` (Atig–Bouajjani–Kumar–Saivasan *NETYS* 2017, bounded-phase parity games), `10.1007/978-3-540-92687-0_27` (Seth *LFCS* 2009), `10.1007/978-3-642-38771-5_7` (*DLT* 2013, adjacent ordered), `10.1007/s00224-016-9700-6` (Bollig–Kuske–Mennicke *MST* 2017), `10.1007/978-3-662-53132-7_4` (*DLT* 2016, timed), `10.1007/978-3-642-32940-1_38` (*CONCUR* 2012, split-width), `10.1017/9781009500678.017` (*Games on Graphs* Ch. 12, Apr 2026), `2509.02828` (store languages, 2025/2026), `1502.04653` (not downloaded).
- **Not covered:** Non-indexed institutional theses, Google Scholar (not queried), non-English preprints.
