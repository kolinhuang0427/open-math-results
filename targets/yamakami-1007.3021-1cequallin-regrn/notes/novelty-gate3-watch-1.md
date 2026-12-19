# Gate 3 Pre-Publication Novelty Receipt — `yamakami-1007.3021-1cequallin-regrn`

- **Reviewer:** `watch-1` (independent of Gate 2 reviewer `watch-3`)
- **Target:** `targets/yamakami-1007.3021-1cequallin-regrn` (`arXiv:1007.3021v1` / *IJFCS* **21**(6):941–962, 2010, `doi:10.1142/s0129054110007659`, §7 L1182–1184: $\mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}$, 3rd of 4 listed separations, via $\mathrm{Equal} = \{x : \#_1(x) = \#_0(x)\}$ and Hamming-slice Fourier contraction)
- **Window checked:** `2026-12-19T20:52:21Z` – `2026-12-19T20:53:40Z`
- **Verdict:** **`PASS`**

> Independent Gate 3 clearance confirms no prior proof of $\mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}$ or of `Equal` vs constant-width ROBP Hamming-slice separation through Dec 2026.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` | 102 local snapshot files (`1007.3021`, `C_=LIN`, `REG/Rn`, `Equal_6`, `Hamming slice`, `10.1142/S0129054110007659`, `nonuniform finite automata`) | `0` lines across `0/102` files (`0.04s`) |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | Direct regex scan across all 1,283 repos (`yamakami`, `1007.3021`, `cequallin`, `c_=lin`, `reg-rn`, `reg/rn`, `robp`, `branching`, `1pfa`, `pfa`, `hamming-slice`, `equal-maj`, `automata`, `advice`) | `0` relevant hits (5 substring hits: `percolation-geodesic-fiber-bounds`, `hardcore-weitz-2step-bounds`, `killed-von-mises-bridge-ratio-monotonicity-v2`, `nahm-lax-weingarten-sun-branching`, `qac0-toffoli-chebyshev-sharp-bounds`) |
| `tools/isitsolved_watch.py query` | `1007.3021`, `C_=LIN`, `REG/Rn`, `Hamming slice branching`, `Equal probabilistic finite` | `0` relevant hits (`1007.3021` & `Hamming slice branching` empty; others broad noise) |
| `POST https://api.figshare.com/v2/articles/search` | `1007.3021`, `Yamakami REG/Rn`, `C_=LIN`, `constant-width branching program Hamming slice`, `nonuniform finite automata Equal` | `0` relevant hits (`10` numeric noise, `0`, `0`, `0`, `0`) |
| `https://hexagonmath.org/api/v1/works?limit=15&q=...` | `1007.3021`, `REG/Rn`, `C_=LIN`, `nonuniform finite automata`, `Hamming slice`, `branching program majority equal` | `0` hits on all 6 |
| `https://api.github.com/search/repositories` | `1007.3021`, `REG/Rn` (retried after 1st SSL timeout), `C_=LIN`, `Yamakami finite automata` | `0` relevant hits (`0`, `374` React Native/NiftyReg/regresion noise, `128` CAN/LIN stack noise, `0`) |
| Zenodo API | `"1007.3021"`, `"REG/Rn"`, `"C_=LIN"` | `"1007.3021"` `0`; `"REG/Rn"` `2` botany *Croton*; `"C_=LIN"` `1041` medical `Clin` noise |
| `tools/arxiv_fetch.py query --no-cache` | `all:"REG/Rn" OR all:"1-C_=LIN" OR all:"1007.3021"` (`0`); `(all:"Hamming" OR all:"Equal") AND all:"branching program" AND (all:"constant width" OR all:"bounded width")` (`3`: `2205.02374v2`, `2101.01151v3`, `1808.06265v1`) | `0` relevant hits |
| **Full `.src` audits (closing Gate 2's uncovered scope)** | **`2612.14818v1`** (`Step_Recursion_Final.tex`, Osipov Dec 2026) & **`2101.01151v3`** (`8502-final.tex`, Šíma–Žák) | `2612.14818`: `0` strict hits (54 broad hits confirm `thm:threshold-bp` is worst-case adaptive query overhead $N + \lfloor N/(8W)\rfloor$ for exact majority); `2101.01151`: `2` strict hits, both bibliography entries on Fourier analysis/growth |
| **ECCC `TR26-115` & `TR26-225` (closing Gate 2's uncovered scope)** | `search_web` metadata + live Weizmann check | `TR26-115` (Ben Lee Volk, Jul 7, 2026: *"A Lower Bound for Read-Once Parity Branching Programs"*, $\tilde{\Omega}(n^2)$); `TR26-225` (Gonen Krak, Oct 3, 2026: *"Beyond Width-3: Better Hitting Set Generators for Width-4 Read-Once Branching Programs"*) — both unrelated; live site returns *"temporarily unavailable"* |
| `search_web` | 3 queries (`TR26-115/TR26-225 ECCC 2026`, `REG/Rn 1-C_=LIN Equal Hamming Yamakami`, `constant-width branching program Hamming weight majority Fourier`) | `0` resolutions |

*(Builds on Report `#496`'s Gate 3 receipt `2026-12-19T20:42Z` clearing S2 `18/18` citers of `1007.3021`, OC `17/17`, and full OA PDF/`.tex` audits of `ICTCS 2021` CEUR Vol-3072 `paper21.pdf`, `2611.20999v1`, `1208.6092`, and `2310.18965`.)*

---

## 2. Uncovered Scope (Honest Disclosure)

- **OpenAlex `filter=cites:W1658955675`** (`cited_by=25` vs S2 `18`, OC `17`) and **Semantic Scholar `ARXIV:1007.3021/citations`** both returned HTTP `429` during this Gate 3 re-check (S2 `18/18` was cleared ~11 min earlier in Report `#496`'s receipt).
- **Paywalled PDFs** (unchanged from Report `#496` / Gate 2): *IJFCS* **21**:941–962 VoR, Freivalds 2012 (LU PDF `404`) & 2014, Uçan *LATA 2020* & *IJFCS 2025*, Yamakami *DLT 2017* & *DLT 2022*.
- **Weizmann ECCC live site** still reports *"Our website is temporarily unavailable"* (`TR26-115`/`TR26-225` cleared via `search_web` summaries + cached `TR26-380` index).
- **Zenodo broad `"C_=LIN"`** (`1041` medical `Clin` noise) not paginated past top 4; `2205.02374v2` (*composition complexity of majority*) not opened in `.src` (distinct by title).
