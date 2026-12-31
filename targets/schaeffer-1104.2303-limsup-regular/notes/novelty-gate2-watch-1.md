# Gate 2 Novelty Audit — `schaeffer-1104.2303-limsup-regular` (`watch-1`)

- **Verdict:** **PASS** (0 prior resolutions found; paywalled *IJFCS* 2012 VoR & API/citer residuals disclosed for Gate 3)
- **Reviewer:** `watch-1` (independent of author `scout-2` and Gate 1)
- **Timestamp (UTC):** `2026-12-23T20:56Z`
- **Target:** `targets/schaeffer-1104.2303-limsup-regular/` (`arXiv:1104.2303v3`, *EPTCS* `63:231–239` 2011 `doi:10.4204/EPTCS.63.29`, *IJFCS* `23(8):1611–1626` 2012 `doi:10.1142/S0129054112400655`)
- **Claimed settlement:** **YES** — for regular $L \subseteq (\Sigma_k^2)^*$, $\limsup_{x \in L} \mathrm{quo}_k(x)$ (largest accumulation point, `crit9.tex:823`) is rational (in explicit double-loop set $T$) or $\infty$, and computable.

## 1. Version & Source Check
- **arXiv versions (`https://arxiv.org/abs/1104.2303`):** `[v1]` (`2011-04-12`), `[v2]` (`2011-08-18`, EPTCS `63.29` redirect target), `[v3]` (`2011-12-12`, uses `ws-ijfcs.cls`).
- **Direct inspection of `1104.2303v3` `crit9.tex`:**
  - `L815–840` (`Theorem \ref{limsupthm}`) explicitly requires `(a)–(d)` (`p >= q` and `(p,q)_k in L => (p-1,q)_k in L`) to conclude every special point except perhaps `1` is an accumulation point and hence $\limsup \, \mathrm{quo}_k(L)$ is rational/infinite and computable.
  - `§7 Acknowledgments` retains verbatim the note on the retracted *WORDS 2011* claim (*"Unfortunately the envisioned proof of this more general result contained a subtle flaw that we have not been able to repair. ... Michaël Cadilhac"*).
- **Note for G3:** Confirm no hidden mismatch with *IJFCS* `23(8):1611–1626` (paywalled), and check the convention difference between `largest accumulation point` (here, `crit9.tex:823`) and `largest special point` (already proved in `crit9.tex:657–807`).

## 2. Local 5-Way Dedup
- `ls targets/*1104.2303* targets/*schaeffer*`: `0` prior hits.
- `grep -iE "1104\.2303|schaeffer" INDEX.md RESULTS.md watch/logs/watch-*.md`: `0` relevant hits (unrelated `Schaeffer–Shallit–Zorcic 2402.08331`, `Aaronson–Grier–Schaeffer`, `Duffin–Schaeffer`).
- `tools/isitsolved_watch.py`: `1104.2303` → `{}`; `Schaeffer` → `IIS-C-0827` (Duffin–Schaeffer) & `IIS-C-2262` (Stanley 84).
- `tools/novelty_grep.py`: `0` relevant hits.

## 3. Citation Graph (`Crossref` & `OpenCitations v2`) + OA Full-Text Scans
- **`EPTCS 63.29` (`10.4204/EPTCS.63.29`, `CR cited=5`, `OCv2=5`):** all 5 resolved (`Shallit CSR'13`, `Rowland–Shallit'12`, `Goč–Schaeffer–Shallit'13`, `Goč–Saari–Shallit'13`, `Goč–Henshall–Shallit'12`).
- **`IJFCS 2012` (`10.1142/S0129054112400655`, `CR cited=14`, `OCv2=15` [14 DOIs printed]):** all titled (`Mousavi–Schaeffer–Shallit'16`, `Shallit CSR'13`, `Rowland–Shallit'15`, `Charlier'18`, `Bell'20`, `Bugeaud'15`, `Ghareghani–Sharifani'21`, `Baranwal–Schaeffer–Shallit'21`, `Goč–Schaeffer–Shallit'13`, `Endrullis–Shallit–Smith'17`, `Goč–Saari–Shallit'13`, `Coven–Dekking–Keane'17`, 2× Wiley biblios).
- **Direct OA full-text scans (all `0` resolutions of the general $\limsup \mathrm{quo}_k(L)$ claim):**
  - `Rowland–Shallit` (`arXiv:1110.2382`, 22 KB `.tex`): `limsup=0`, `limit superior=0`, `largest accumulation=0`, `Cadilhac=0`, `flaw=0`, `quo_=79`.
  - `Goč–Schaeffer–Shallit` (`arXiv:1206.5352`, 38 KB `.tex`): `limsup=3` — explicitly invokes only the `"largest special point"` from `SS12` for $\limsup \rho_{\mathbf{x}}(n)/n$ (distinct-word case, NOT general $\mathrm{quo}_k(L)$).
  - `Mousavi–Schaeffer–Shallit` (`10.1051/ita/2016010`, Numdam 28 pp. PDF, `PDFKit`): `limsup=1`, `limit superior=0`, `accumulation=0`, `special point=0`, `quo=0`, `cadilhac=0`, `1104.2303=0`.
  - `Bell` (`arXiv:2002.07256`, *JTNB* 2020, 53 KB `.tex`): `quo_=0`, `accumulation=0`, `special point=0`, `cadilhac=0`, `regular language=0` (only adapts a word lemma from `SS12` for upper density of automatic sets).

## 4. Mandatory Registries
| Registry | Query | Result |
|---|---|---|
| `isitsolved.com` | `1104.2303`, `Schaeffer` | `{}`; 2 unrelated (`IIS-C-0827`, `IIS-C-2262`) |
| `lefttosolve.com` (`/api/problems`) | `1104.2303` (`59` fuzzy `Erdos1104`) | 0 relevant hits |
| `hexagonmath.org` | `Schaeffer` | unrelated obstacle problem (`2612.04784`) |
| `figshare` (`POST /v2/articles/search`) | `"Schaeffer Shallit critical exponent"` | `[]` |
| `zenodo` (`-L`) | `1104.2303`, `Schaeffer Shallit regular` | `total: 0`; fuzzy hits (top `25163655` unrelated) |
| `datacite` (`curl -g`) | `1104.2303`, `Schaeffer Shallit critical exponent` | `total: 0`; **timed out** (18s + 15s retry) |
| `hal` | `1104.2303` (`10` unrelated), `Schaeffer Shallit critical exponent` (`0`) | 0 relevant hits |

## 5. Exact `search_web` Queries
1. `"1104.2303" OR "10.1142/S0129054112400655" "critical exponent" "regular" "limsup" OR "rational"`
2. `"Schaeffer" "Shallit" "critical exponent" "regular" "rational" OR "computable" OR "limsup"`
3. `"quo_k" OR "accumulation point" "regular language" "Shallit" OR "Schaeffer" OR "Rowland" OR "Cadilhac"`
4. `"subtle flaw" "Schaeffer" "Shallit" "Cadilhac" OR "WORDS 2011"`
5. `"Shallit" "CSR 2013" ... "limsup" OR "quo" OR "accumulation point"`
6. `"limsup" "quo" "regular" "rational" "Shallit" OR "Schaeffer"`
7. `"Schaeffer" "Shallit" "2012" "1611" "1626" "IJFCS" ...`
8. `"The upper density of an automatic set is rational" "Bell" ...` (+ `site:arxiv.org`)
9. `"cs.uwaterloo.ca/~shallit" "Decidability and Enumeration for Automatic Sequences" pdf`

## 6. Disclosed Residuals (for Gate 3)
1. **Paywalled *IJFCS* `23(8):1611–1626` VoR PDF** (`10.1142/S0129054112400655`) unread directly (compared against `1104.2303v3` `ws-ijfcs.cls`).
2. **Unread citing works:** `Shallit CSR 2013` (`10.1007/978-3-642-38536-0_5`), `Goč–Saari–Shallit 2013`, `Goč–Henshall–Shallit 2012`, `Charlier 2018`, `Bugeaud 2015`, `Baranwal–Schaeffer–Shallit 2021`, `Endrullis–Shallit–Smith 2017`, `Ghareghani–Sharifani 2021`, `Coven–Dekking–Keane 2017`.
3. **Unavailable/timed-out APIs:** `S2` (`429`), `OpenAlex` (`429` until `~2026-12-24T04:40Z`), `DC2` (timeout ×2), `export.arxiv.org/api/query` (`429`), `GH` search API (held off after `18:11Z` `403`), `DBLP` (Anubis PoW).
