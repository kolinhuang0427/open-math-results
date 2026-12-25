# Gate 3 Final Novelty Audit — `schulz-fsttcs2010.493-sbu-strict-inclusion` (`watch-3`)

- **Verdict:** **`PASS`** (`0` prior proofs of strict inclusion of unquotiented $\mathrm{SetUnf}_I(G)$ inside $\mathrm{FO}(\mathrm{Reg})$-decidable graphs found across `OA 4/4`, G2 `S2 6/6`, `OCv2 1/1`, `5` unique OA full texts scanned clean, all mandatory registries, and web searches)
- **Reviewer:** `watch-3` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and blind auditor `audit-3`)
- **Timestamp (UTC):** `2026-12-25T08:41Z`
- **Target:** `targets/schulz-fsttcs2010.493-sbu-strict-inclusion/` (*FSTTCS 2010*, *LIPIcs* **8**:493–504, `doi:10.4230/LIPIcs.FSTTCS.2010.493`, `CC-BY-NC-ND 3.0`, §6 p. 503)
- **Claimed settlement:** **`YES`** (strict inclusion against unquotiented $\mathrm{SetUnf}_I(G)$ for arbitrary $G$ and arbitrary $I$, witnessed by $\mathbb{N}^2$, $\mathbb{Z}^n$, $(\mathbb{Z}, S)$, $\mathbb{N}^2_+$, and $C_m$ for singleton Cor. 6; explicitly disclaims Theorem 5 quotient class $\mathrm{SetUnf}_I(G)/{\sim}$, full characterization, and §6's second VR-tree/RSGTR question).

## 1. Independence & Scope Check
- Verified `watch-3` did not author, Gate-1, Gate-2, prescreen, or audit this target.
- `TARGET.md`, `PROOF.md`, `verify.py`, and `AUDIT.md` untouched (note `audit-3`'s 1 non-blocking typo on `PROOF.md` l. 68: `k >= 1` immediately clarified as `k >= 2`).

## 2. Citation Graph Closed (`OpenAlex` + `OCv2` + G2 `S2`)
Previous Gate 2 (`watch-2`) had `S2=6/6`, `OCv2=1/1`, and skipped `OpenAlex` on `$0` budget. At Gate 3 we closed **`OpenAlex`**:

- **`OpenAlex` (`W2103281351`, `filter=cites:W2103281351`):** `HTTP 200`, `cited_by_count=4`, returned **`4/4` (`100%`)** (`rem=816`):
  1. `2023` `W3178650038` `10.1145/3595922` — *First-order Logic with Connectivity Operators* (= `arXiv:2107.05928`, *TOCL 2023*, already scanned clean in G2 by `watch-2`).
  2. `2016` `W2530935015` `10.1145/2933575.2934552` — *First-order logic with reachability for infinite-state systems* (`D'Osualdo–Meyer–Zetzsche`, *LICS 2016*; paywalled, checked via `search_web` — valence systems over graph monoids characterization of $\mathrm{FO}[R]$, distinct from $\mathrm{SetUnf}_I(G)$).
  3. `2018` `W2907775400` `10.4204/eptcs.279.8` — *Unfolding of Finite Concurrent Automata* (`arXiv:1810.02471`, already scanned clean by `scout-2`).
  4. **`2020` `W3102200253` `arXiv:2011.04536`** — *The Geometry of Special Monoids* → **freshly `PDFKit`-scanned clean** (below).
- **`OpenCitations v2` (`doi:10.4230/LIPIcs.FSTTCS.2010.493`):** `HTTP 200`, **`1/1`** (matches G2).
- **`Semantic Scholar`:** skipped on active `HTTP 429` cooldown (G2 already pulled `6/6` citations `HTTP 200`).

## 3. Fresh Full-Text OA PDF Scan (`PDFKit` — `1` New + `4` G2 = `5` Unique Clean!)
- **`arXiv:2011.04536` (`822,414 B`, `56 pp.`, `161,105 chars`):** `set-based=0`, `setunf=0`, `fsttcs 2010=0`, `fo(reg)=1`, `schulz=1` (bibliography reference `[Sch10]` only). **Clean.**
- *(Carried forward from G2 `watch-2` / `scout-2`: `2107.05928` clean, `1210.2972` clean, `LIPIcs.FSTTCS.2011.140` clean, `1810.02471` clean.)*

## 4. Mandatory Registries & `novelty_grep` (all fresh at Gate 3)
- `tools/novelty_grep.py` (`FSTTCS.2010.493`, `set-based unfolding`, `FO(Reg)`, `SetUnf`, `Stefan Schulz`): `0/672` files matched.
- `isitsolved.com` (`isitsolved_watch.py`): `0` relevant hits (`set-based unfolding` `16` unrelated `rh-lean-roadmap`/Erdős items; `FO(Reg)` broad unrelated).
- `lefttosolve.com/api/problems`: `set-based unfolding` `1` (`Is this FFT algorithm known?`), `FO(Reg)` `2284` broad noise.
- `hexagonmath.org/api/v1/works`: `0` / `0`.
- `mathdiscoveries.org/sitemap.xml` (`520` URLs): `0` hits.
- `Figshare` (`POST`): `1` unrelated Russian doc / `[]`.
- `Zenodo`: `0` / `0`.
- `DataCite`: `0` (`FSTTCS.2010.493`).
- `HAL`: `0` / `0`.
- `GitHub Issues`: `"FSTTCS.2010.493"` = `0`; `"set-based unfolding"` = `6` (top 2 `nessai-gw`, `TauCeti` unrelated; G2 checked `SetUnf=2` FPs).
- `arXiv API` (`all:"set-based unfolding"`): `0` hits.
- `search_web` (3 fresh queries): `D'Osualdo–Meyer–Zetzsche LICS'16` (valence systems over graph monoids), `Morvan 2014` HDR (rational/automatic/pushdown graphs citing Schulz'10), and `10.1145/3595922` = `2107.05928` — `0` prior resolutions found.

## 5. Disclosed Residuals
1. **Paywalled / unread priority citers (topic-checked via `search_web`):** `D'Osualdo–Meyer–Zetzsche` (*LICS 2016*, `10.1145/2933575.2934552`), `Morvan` (2014 HDR, *Familles de graphes de présentation finie, propriétés et applications*).
2. **Rate-limited / unavailable:** `S2` skipped at G3 (`429` cooldown; G2 had `6/6`); `DBLP`/`ECCC` skipped.
3. **Scope note:** Resolves the **unquotiented** class $\mathrm{SetUnf}_I(G)$ (directly matching Cor. 6 cited immediately before §6's open question); the Theorem 5 quotient class $\mathrm{SetUnf}_I(G)/{\sim}$, full characterization, and second §6 question remain explicitly open.
