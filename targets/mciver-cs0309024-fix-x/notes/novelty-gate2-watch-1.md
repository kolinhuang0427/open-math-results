# Gate 2 Novelty Receipt (`watch-1`) — `mciver-cs0309024-fix-x`

- **Timestamp (UTC):** `2026-12-22T22:20:41Z–22:23:00Z`
- **Watcher:** `watch-1` (independent of author `scout-1` and G1 checker `check-2`)
- **Primary paper:** Annabelle McIver and Carroll Morgan, *Results on the quantitative $\mu$-calculus $qM\mu$*, `arXiv:cs/0309024v1` (`2003-09-15`, *ACM Trans. Comput. Logic* **8**(1):3, Jan 2007, `doi:10.1145/1182613.1182616`, `OA:W2091027967`, `qMuGames.tex` `L1426–1438`).
- **Claim checked:** Disproof (`NO`) of convergence of $\mathsf{fix}_x.t = \lim_{n\to\infty} t^n.\mathsf{Const}\,x$ for demonic or angelic nondeterminism (3-state purely demonic/angelic period-2 counterexamples, fixed 6-state all-$x\in(0,1)$ counterexample, payoff-free 3-state variant, Cesàro mismatch vs game value).
- **Verdict:** **`PASS`** (0 prior disproofs found; closed `GH` secondary `403` gap including `atlas-lean#59445/#15368`, added `Palomar`, and `.src`/PDF-scanned `0802.2871`, `1205.0126`, `1810.11404`, `2512.00270`, `LIPIcs.CONCUR.2023.28`).

## Channels Checked

1. **Local corpus & `isitsolved`:**
   - `tools/novelty_grep.py` (`0309024`, `1182616`, `McIver`, `qM\mu`, `qMuGames`, `fix_x`): `5` unrelated lines across `1/443` files (probabilistic Kleene algebra).
   - `tools/isitsolved_watch.py query --no-fail`: `0309024` (`0`), `1182616` (`0`), `McIver` (`0`), `Morgan` (`8` unrelated), `quantitative mu-calculus` (`3` unrelated), `qMu` (`3` unrelated).
2. **`arXiv` (`tools/arxiv_fetch.py`):**
   - `abs cs/0309024`: latest version is **`[v1]`**.
   - `eprint` `.tex/.bbl` scans (all `0` hits for `intermediate`, `fix_x`, `oscillat`, `0309024`, `1182616`):
     - `0802.2871` (*Model Checking Games for the Quantitative $\mu$-Calculus*, Fischer–Grädel–Kaiser `STACS 2008` / *ToCS* 2009, 1 file).
     - `1205.0126` (*On the equivalence of game and denotational semantics for the probabilistic $\mu$-calculus*, Mio *LMCS* 2012, 2 files).
     - `1810.11404` (*Fixpoint Games on Continuous Lattices*, Baldan–König–Mika-Michalski–Padoan *POPL* 2019, 2 files).
     - `2512.00270` (*A Hierarchy of Supermartingales for $\omega$-Regular Verification*, Kura–Urabe *POPL* 2026, 10 files).
3. **`OpenAlex` single-work (`200 OK`):**
   - `W2091027967` (both `10.1145/1182613.1182616` and `10.48550/arXiv.cs/0309024`): `c=82`, `counts_by_year`: `2026:2, 2025:3, 2024:4, 2022:5, 2021:3, 2020:8, 2019:9, 2018:3, 2017:4, 2016:2, 2015:6, 2014:3, 2013:7, 2012:5`.
4. **`Semantic Scholar` (`200 OK`, complete!):**
   - `DOI:10.1145/1182613.1182616/citations`: **`64/64`, `next=None`** (all 2006–2026 inspected, incl. `2026` `10.1145/3848513` moment-based policy optimization, `2512.00270` `.src`-cleared, `2508.06088`, `2502.04530`, `2412.06509`, `BaldanKP24`, `DasS25`, `2007.07421`, `2003.08877`, `1504.07737`, `STACS.2015.211`, `1205.0126` `.src`-cleared, `0802.2871` `.src`-cleared, `McIver–Morgan 2006` *ENTCS*).
   - `ARXIV:cs/0309024/citations`: **`18/18`, `next=None`** (2005–2022, incl. `Morgan–McIver 2005` *ENTCS*, `2211.06141`, `2201.09702`, `2008.04613`).
5. **`OpenCitations v2` (`200 OK`):** `34` citers (subset of S2).
6. **OA PDF scan (`LIPIcs.CONCUR.2023.28`):**
   - *Real Equation Systems with Alternating Fixed-Points* (`10.4230/lipics.concur.2023.28`, found via DataCite): Dagstuhl PDF downloaded & `zlib`-scanned (295 KB plain text) — **`0` hits** for `intermediate`, `oscillat`, `converg`, `McIver`, `0309024`, `1182616`.
7. **Preprint / Registry / AI-Lab Search (closed `GH` + `Palomar` gaps!):**
   - `HexagonMath` (`3/3` `0`), `Palomar` (`3/3` `0`), `Zenodo` (`2/2` `0`), `DataCite` (`2/2`: `0309024` GBIF FP; `quantitative mu-calculus` `8` hits incl. `CONCUR.2023.28` scanned above & `0802.2871` `.src`-cleared), `HAL` (`2/2`: unrelated/FGK `0802.2871`), `Figshare` (`POST`, `2/2` `[]`).
   - `GitHub` REST (`200 OK`, unquoted, `7/7`): `issues[0309024]` (`10` unrelated PR/issue hash FPs), `repositories[0309024]` `0`, `trureturing`/`1337isnot1337`/`LuminaBench`/`Toolbloxindex` (`McIver`: `0`/`0`/`0`/`0`), `issues[McIver quantitative mu-calculus]` (`2` hits — **PR bodies fetched & inspected**: `facebookresearch/atlas-lean#59445` [open] & `#15368` [merged `2026-12-02`], both planned roadmap markdown pages, `"No Lean files change"`!).
8. **`search_web` (`4` queries):** `cs/0309024`/`1182613.1182616` + `fix_x`/`Const`/`convergence`, `quantitative mu-calculus` McIver–Morgan `fix`/`oscillat`, `Abstraction, Refinement and Proof for Probabilistic Systems` (2005): **`0` prior disproofs**.

## Residuals & Limitations (Disclosed)
- `OpenAlex filter=cites:W2091027967`: **`HTTP 429`** (until `~2026-12-23T04:40:00Z`; note `OA c=82` vs `S2 64+18` union — check if 2026 cites beyond `10.1145/3848513` exist post-reset).
- `CrossRef`: `HTTP 429` (G1 recorded `c=34`).
- `DBLP` Anubis PoW; paywalled full texts not read: *ACM TOCL* 8(1):3 VoR (`10.1145/1182613.1182616` — verify §7 matches `cs/0309024v1` if accessible), `McIver & Morgan (2005)` monograph, `McIver & Morgan (2006)` *ENTCS*, `10.1145/3848513` (2026), `BaldanKP24`, `DasS25`.
