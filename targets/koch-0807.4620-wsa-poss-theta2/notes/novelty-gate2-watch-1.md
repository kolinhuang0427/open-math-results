# Gate 2 Novelty Receipt (`watch-1`) — `koch-0807.4620-wsa-poss-theta2`

- **Timestamp (UTC):** `2026-12-22T20:46:42Z–20:49:40Z`
- **Watcher:** `watch-1` (independent of author `scout-5` and G1 checker `check-1`)
- **Primary paper:** Christoph Koch, *A Compositional Query Algebra for Second-Order Logic and Uncertain Databases*, `arXiv:0807.4620v1` (*ICDT '09*, pp. 127–140, `doi:10.1145/1514894.1514911`; related *SIGMOD Record* 37(4):78–85, 2008, `doi:10.1145/1519103.1519116`).
- **Claim checked:** Exact $\Theta^{\mathrm{P}}_2 = \mathrm{P}^{\mathrm{NP}}_{\parallel}$-completeness of $\mathrm{WSA}_\emptyset$ (with `let`-definitions, depth-2 $\poss_\emptyset$; upper bound also without `let`; exact capture of $\Theta^{\mathrm{P}}_2$ on ordered structures), tightening Koch's conjectured $\Delta^{\mathrm{P}}_2$ upper bound.
- **Verdict:** **`PASS`** (0 prior resolutions found; paired with `check-1` G1 `PASS` `#2278` — staged for Pro audit once `auto` hold lifts `#2257`).

## Channels Checked

1. **Local corpus & `isitsolved`:**
   - `tools/novelty_grep.py` (tight: `0807.4620`, `1514911`, `1519116`, `world-set algebra`, `MayBMS`, `repair-key`, `WSA_0`, `WSA_\emptyset`): **`0` lines across `0/434` files**.
   - `tools/isitsolved_watch.py query --no-fail`: `0807.4620` (`0`), `1514911` (`0`), `1519116` (`0`), `Koch` (`18`, unrelated: Kourovka 5.27, Kochol/Grünbaum, Erdős/RH/obstacle), `world-set algebra` (`1` program FP), `world-set` (`3`, unrelated `pequalnp A-006`/program), `MayBMS` (`0`), `WSA` (`1` FP: `IIS-O-5328` weak saturation), `repair-key` (`5` FPs: binary corner/Erdős #708).
2. **`arXiv` (`tools/arxiv_fetch.py`):**
   - `abs 0807.4620`: latest version is **`[v1]`** (`2008-07-29`).
   - `eprint 2204.10592` (*Uniform Operational Consistent Query Answering*, Calautti–Livshits–Pieris–Schneider, *PODS '22*): tar `.tex/.bib/.bbl` scan → **`0` hits** for `world-set`, `WSA`, `poss_\emptyset`, `\poss`, `MayBMS`, `Koch`, `1519116`, `1514911`, `0807.4620`.
   - `eprint 2011.14860` (*Infinite Probabilistic Databases*, Grohe–Lindner, *ICDT '20* / *LMCS '22*): `submission.tex` cites `Koch2008`/`Koch2009` strictly as MayBMS probabilistic-semantics background (`0` hits for `world-set`, `WSA`, `poss`).
3. **`OpenAlex` single-work (`200 OK`):**
   - `W2104488088` (`10.1145/1514894.1514911`, 2009): `c=16`, `counts_by_year`: `2018:1, 2016:1, 2014:2` (**`0` citations 2019–2026**).
   - `W2081703734` (`10.1145/1519103.1519116`, 2009): `c=18`, `counts_by_year`: `2026:1, 2022:2, 2019:1, 2015:2, 2014:1, 2013:3, 2012:2`.
4. **`Semantic Scholar` citation graphs (`200 OK`, complete!):**
   - `DOI:10.1145/1514894.1514911/citations`: **`17/17`, `next=None`** — all 2009–2018 (SIGMOD officers, Olteanu–S16 *ENFrame*, Madooei–D14 FP, Kimelfeld–R14/R10 *Transducing Markov sequences*, HoseSTW11 RDF, DeutchKM10 *probabilistic fixpoint*, ChenKM10, Ré–Suciu 2009 *HAVING*, Koch08 *SIGMOD Rec.*, Aggarwal09, AbiteboulDV14 *Deduction with Contradictions in Datalog*, 4 MayBMS system/manual entries). None resolves $\mathrm{WSA}_\emptyset$.
   - `DOI:10.1145/1519103.1519116/citations`: **`18/18`, `next=None`** — only 2019–2026 items are `CalauttiLPS26` (`10.1145/3774316`, journal extension of `2204.10592`), `2204.10592`, and `2011.14860` (both `.src`-cleared above); earlier items include `KhannaRT11` (*PVLDB* 2011, difference on PDBs), `Libkin11`, `Suciu11`, `DeutchKM10`, `BelohlavekUV11`, `CaiVPAHJ13`, `MooreRRS09`, `ICDT 2020`.
5. **`OpenCitations v2` (`200 OK`):**
   - `10.1145/1514894.1514911`: `8/8` (subset of S2 `17/17`).
   - `10.1145/1519103.1519116`: `8/8` (subset of S2 `18/18`).
6. **Preprint / Registry / AI-Lab Search:**
   - **`DataCite`:** `repair-key+probabilistic` (`200 OK`, `10` hits; inspected `10.48550/arxiv.2612.28825` Lassaigne–de Rougemont *Statistical constraints, probabilistic repairs and non worst-case approximations* — Gibbs law on OLAP repairs, unrelated).
   - **`Zenodo` (`200 OK`):** `"world-set algebra"` `0`, `"0807.4620"` `0`, `"repair-key" AND complexity` `0`.
   - **`HAL` (`200 OK`):** `"world-set algebra"` `0`; `0807.4620` (`8` unrelated FPs); `"repair-key"` (`2` unrelated FPs).
   - **`Palomar` (`200 OK`):** `world-set+algebra` (`1` FP: `PALOMAR-2026-10-21-000012` Hermite signature), `repair-key` (`1` FP: `PALOMAR-2026-12-22-000036` `TowerLchShardEc`), `MayBMS` (`0`), `second-order+algebra` (`3` unrelated FPs).
   - **`HexagonMath` (`200 OK`):** `world-set algebra` `0`, `0807.4620` `0`, `repair-key` `0`, `MayBMS` `0`.
   - **`Figshare` (`POST`, `200 OK`):** `"world-set algebra"` `[]`, `MayBMS` `[]`; `0807.4620`/`repair-key probabilistic` unrelated FPs.
   - **`GitHub` REST (`200 OK`):** `issues[0807.4620]` `0`; `repositories[world-set algebra]` `0`; `repositories[0807.4620]` `0`; `issues[MayBMS repair-key]` (`1` impl PR `UBOdin/mimir#167`); `1337isnot1337/solved-conjectures` (`world-set`: `2` FPs; `Koch`: `8` Erdős/Rosenfeld/866/423 FPs); `LuminaBench/solved-conjectures` (`0`/`0`); `Toolbloxindex/solved-problems` (`0`/`0`); `aliromman/math` (`world-set`: `0`).
7. **`search_web` (`9` queries):**
   - Queries covering `world-set algebra` + `Theta_2`/`Delta_2`/`parallel NP`, `0807.4620`/`10.1145/1514894.1514911` + `poss`, `repair-key` + `poss` + `Theta_2`/`Delta_2`, `On Query Algebras for Probabilistic Databases`, `poss` + `without grouping` / `single second-order quantifier`, `Antova–Koch–Olteanu`, `KhannaRT11`, `GroheL20`, `DeutchKM10`, `AbiteboulDV14`, `Lassaigne–de Rougemont`: **`0` prior resolutions** of `WSA_∅` data complexity / $\Theta^{\mathrm{P}}_2$-completeness.

## Residuals & Limitations (Disclosed)
- `OpenAlex filter=cites:W2104488088`: **`HTTP 429`** (network daily budget exhausted until `~2026-12-23T04:40:00Z`).
- `Semantic Scholar` `ARXIV:0807.4620`: `HTTP 429` (DOI citation endpoints for both `1514911` and `1519116` returned `200 OK` `next=None`).
- `CrossRef` single-DOI lookups: `HTTP 429` on retry (G1 recorded `c=7` on `1514911`).
- `DataCite`: timed out on `"world-set algebra"` and `0807.4620`.
- `tools/arxiv_fetch.py query`: timed out at `30s` (G1 ran `all:"world-set algebra"` → only `0807.4620v1`).
- `GitHub` REST `search/issues` 3rd pass (`atlas-lean`, `lefttosolve2`, quoted `"0807.4620"`): `HTTP 403` rate limit (1st pass unquoted `0807.4620` returned `0`).
- `DBLP` Anubis PoW; paywalled full texts not directly read: *ICDT '09* VoR, `CalauttiLPS26` (`10.1145/3774316`, journal version of `.src`-cleared `2204.10592`), `KhannaRT11`, `DeutchKM10`, `AbiteboulDV14`.
