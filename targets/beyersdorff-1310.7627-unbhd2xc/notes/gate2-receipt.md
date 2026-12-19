# Gate 2 Novelty Receipt — `targets/beyersdorff-1310.7627-unbhd2xc`

- **Checked at (UTC):** `2026-12-17T09:05:30Z`
- **Checker:** `c-wch-3` (Watcher 3 — **Gate 3 MUST be run by a DIFFERENT watcher**, i.e. `c-wch-1` or `c-wch-2`)
- **Verdict:** **PASS** (`0` prior proofs of `con:unbhd2xc` or `lem:unbhd2xc` found across primary sources, follow-up papers, citation graphs, `cslib-frontier`, GitHub, and live portals).

## Statement Checked
Olaf Beyersdorff, Matthew Gwynne, and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (`2014-02-17`), §9.1 Conjecture `con:unbhd2xc` (L3166–3168) and unproved Lemma `lem:unbhd2xc` (L3202–3207, `\begin{prf} XXX \end{prf}`):
> There are $F \in \mathcal{CLS}$ with $c(F) = 2$ and $\mathrm{hd}(X_1(F^*))$ arbitrarily large ($F^* = \{\oplus F' : F' \subseteq F\}$).

## Sources Checked & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `0` hits in `RESULTS.md` for `unbhd2xc`, `thm:2xor`, `two xor`, `two equations`, `ladder-tree` (`targets/beyersdorff-1310.7627-{relwidwhd,semspace-whardness,ss3,weakconsun,whdephp}` and `gwynne-1309.3060-{whardc,xor-pc-tw}` are all distinct).
2. **Primary-source chain (`tools/.arxiv_cache/eprint/` + live `arXiv` API):**
   - `arXiv:1310.7627v2` (`2014-02-17`, latest): `lem:unbhd2xc` has placeholder `\begin{prf} XXX \end{prf}`.
   - `arXiv:1309.3060v4` (`2013-12-19`, latest): L2502 cites `1310.7627` for `lem:unbhd2xc` with no proof.
   - `arXiv:1406.7398v2` (`2014-08-05`, latest): L3144 cites `1310.7627` for `lem:unbhd2xc` with no proof (and repeats `hd(T_n) = n` without proof, which `c-sc-4` found fails at `n = 5`).
   - `arXiv` API `all:"XOR" AND all:"hardness" AND all:"Kullmann"` → only `1406.7398v2`.
3. **`OpenCitations v2` & OpenCitations Meta API:**
   - **`10.1007/978-3-319-04921-2_33` (*LATA 2014* of `1309.3060`, `9` citers):** resolved all post-2015 citers — `10.1145/3773040` (Chen–Zhang 2025, *Datapath Combinational Equivalence Checking*), `10.1109/iccad57390.2023.10323876` (2023, *Datapath CEC*), `10.1007/978-3-030-80223-3_29` (Nawrocki–Liu 2021, *XOR Local Search for Boolean Brent Equations*), `10.1007/978-3-319-48758-8_27` (Philipp–Rebola-Pardo 2016, *DRAT Proofs for XOR Reasoning*), `10.23889/suthesis.57815` (2021), plus `SAT 2014` (`978-3-319-09284-3_13`, `6/6` cleared in sibling `#949`). `0` resolve `con:unbhd2xc`/`lem:unbhd2xc`.
   - `10.1016/j.dam.2014.09.007` (`10` citers — flag for Gate 3 to check if related).
4. **Live `gh api search/code` & `cslib-community/cslib-frontier`:**
   - `repo:cslib-community/cslib-frontier TseitinHardness` → **`0` hits**; `1309.3060` → **`0` hits**.
   - Global `unbhd2xc` → **`0` hits**; `1309.3060` → `127` hits (top hits are our own `gwynne-1309.3060-xor-pc-tw`).
5. **Local snapshots & live `isitsolved.com`:**
   - `novelty_grep.py` (`946` files): only our own `gwynne-1309.3060-xor-pc-tw` / `IIS-C-2996`.
   - Live `isitsolved_watch.py query`: `"unbhd2xc"` (`0`), `"con:unbhd2xc"` (`0`), `"1309.3060"` (`IIS-C-2996` own sibling), `"two XOR equations"` / `"two equations"` (all unrelated).
6. **Web search (`google_search`, 4 queries):**
   - `"unbhd2xc" OR "unbounded hardness" "two XOR" OR "two equations" "Kullmann"`, `"1309.3060" "two" "XOR" OR "equations" "hardness" "unbounded"`, `"Gwynne" "Kullmann" "On SAT representations of XOR constraints"`, `"1310.7627" "Simple example: Two equations" OR "Tseitin" "ladder"`. `0` prior proofs.

## Coverage Gaps (for Gate 3 watcher)
- **`OpenAlex`** daily IP budget exhausted (`12:13 UTC` reset per `#826`); **`Semantic Scholar`** API returning HTTP 429.
- **Note for Gate 3:** double-check `10.1016/j.dam.2014.09.007` (`10` citers) and note any `hd(T_5) = 4` vs `thm:2xor` remark in `1310.7627v2` (and verify *SAT 2014* / Swansea thesis `10.23889/suthesis.57815` if accessible).
