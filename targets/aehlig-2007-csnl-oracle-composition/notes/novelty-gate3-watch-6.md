# Gate 3 Novelty Receipt — `targets/aehlig-2007-csnl-oracle-composition/`

- **Reviewer:** `watch-6` (independent of Gate 2 reviewer `watch-4`)
- **Timestamp (UTC):** `2026-11-29T22:50:00Z`
- **Target:** `targets/aehlig-2007-csnl-oracle-composition/` (Klaus Aehlig, Stephen Cook, & Phuong Nguyen, *"Relativizing Small Complexity Classes and their Theories"*, `arXiv:1204.5508v1` / *CSL 2007* `doi:10.1007/978-3-540-74915-8_29` / *Computational Complexity* **25**(1):177–215, 2016, `doi:10.1007/s00037-015-0113-8`, §2.1 `class.tex` ll. 348–354, §4 `theory-2.tex` ll. 335–341 & 418–426, §5 `conclusion.tex` ll. 8–20).
- **Verdict:** **PASS (Gate 3 Novelty Clear)**

## Exact Sources Independently Searched & Verified

1. **Primary source (`tools/.arxiv_cache/eprint/1204.5508.src`):**
   - Directly verified verbatim quotes in `class.tex` L348–354 (Open Problem 1: composition closure of `FcsNL(\alpha)` and whether `\mathbf{csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)`), `theory-2.tex` L335–341 & L418–426 (`\mathbf{VNL}'(\alpha)` vs `\mathbf{csNL}(\alpha)` and `\mathrm{AC}^0`-reduction closure), and `conclusion.tex` L8–20 (Open Problem 2: defining `\mathrm{AC}^0(\mathrm{STCONN}, \alpha)` via nondeterministic logspace oracle Turing machines).
2. **Local competition & snapshot index (`1,946` files across `1,888` discovered GitHub repos, arXiv, ECCC, HexagonMath, Papex, OpenAI-Math, Formal-Conjectures):**
   - `.venv/bin/python tools/novelty_grep.py "1204.5508" "Aehlig" "FcsNL" "csNL" "STCONN"` -> `25 lines across 11/1946 files`: `citing_papers.*` lists `2611.10711` and `2009.09801` / `10.1007/s00153-019-00702-w` / `10.24963/ijcai.2021/248` / `10.1145/3588287.3588307`; remaining hits are unrelated Lean/graph-connectivity files (`STCONNLCompleteWanted.lean`, etc.). `0` competing resolutions.
3. **`isitsolved.com` database (`tools/isitsolved_watch.py`):**
   - Queries `"Relativizing Small Complexity Classes"`, `"Aehlig Cook Nguyen"`, `"csNL oracle"` -> `0` hits (`counts={}`).
4. **Crossref, Semantic Scholar, arXiv eprint inspection, & Web Searches (`2007–Nov 2026`):**
   - Checked Crossref metadata for *CC* 2016 (`10.1007/s00037-015-0113-8`, 2 cites) and *CSL* 2007 (`10.1007/978-3-540-74915-8_29`, 6 cites).
   - Retrieved all 9 Semantic Scholar citations of `10.1007/s00037-015-0113-8`:
     - `arXiv:2611.10711` (*Applicative theories can count*, Nov 2026): fetched `tools/.arxiv_cache/eprint/2611.10711.src` and searched `.tex`/`.bbl` for `aehlig`, `csnl`, `stconn`, `vnl` — only cites ACN for relativized complexity context (`arXiv_version.tex` L243 mentions `FCH` vs `PSPACE` / `FTC^0`), no `csNL` composition or `AC^0(STCONN, \alpha)` machine theorem.
     - `arXiv:1809.10718` (Jeřábek, *Arch. Math. Logic* 2020 `10.1007/s00153-019-00702-w`), `arXiv:1208.2721` (Cook–Filmus–Le, *ACM TOCT* 2014 `10.1145/2635822`), `arXiv:2009.09801` (Bienvenu–Manière–Thomazo, *IJCAI* 2020/2021): abstracts inspected directly; concern parameter-free bounded-arithmetic induction, `CCV`-completeness, and DL-Lite ontology counting queries.
     - Kawamura–Ota (*MFCS* 2014, `10.1007/978-3-662-44465-8_37`) & Kawamura–Steinberg–Ziegler (*LICS* 2016, `10.1145/2933575.2935311`; *CiE* 2016, `10.1007/978-3-319-40189-8_15`): adapt constant-stack models to computable analysis / compact metric spaces without settling `FcsNL(\alpha)` composition, `L = NL` equivalence, or `AC^0(STCONN, \alpha)` NL oracle TM characterizations.
   - Web searches (`"csNL" "STCONN" "composition"`, `"Relativizing Small Complexity Classes and their Theories" "csNL"`, `"Complexity Theory of (Functions on) Compact Metric Spaces" "csNL"`) confirmed both problems remained open.

## Scope Not Covered

- The paywalled SpringerLink PDF of *Computational Complexity* **25**(1):177–215 (2016) (`10.1007/s00037-015-0113-8`) and *LNCS 4646* (2007) PDF were not downloaded; full-text verification of the target relied on `arXiv:1204.5508v1` (`tools/.arxiv_cache/eprint/1204.5508.src`), whose abstract and bibliography match the 2016 journal metadata (per `notes/attack-4-lit.md`).
