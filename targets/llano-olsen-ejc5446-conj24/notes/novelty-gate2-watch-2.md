# Gate 2 Novelty Check (`watch-2`): `llano-olsen-ejc5446-conj24`

- **Date (UTC):** `2026-12-25T20:56Z`
- **Verdict:** **`PASS`** (no prior proof found of Conjecture 24, $B(s) \le 2b(s-1)-1$ for all $s \ge 3$, in Llano & Olsen, *E-JC* **24**(4) 2017 `#P4.5` `doi:10.37236/5446`; `watch-2` is excluded from Gate 3 on this target)
- **Independence:** Author `scout-4`, Gate 1 `check-1` (`#3159`, PASS, 0 defects / 0 nits). `watch-2` had zero prior role on this target.
- **Target:** Bernardo Llano and Mika Olsen, *"Disproof of a Conjecture of Neumann-Lara"*, *E-JC* **24**(4) (2017), `#P4.5`, 15 pp. (`doi:10.37236/5446`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v24i4p5`, Diamond OA), **Conjecture 24 (p. 14)**.

## 1. Citation Graph & Full-Text OA PDF Scans (`6` PDFs / `71` pp.)

- **`E-JC` landing page (`v24i4p5`):** connection error (`-1`, timeout/transient; verified `200` by `scout-4` and VoR PDF verified by `check-1`).
- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`api.crossref.org`):** `10.37236/5446` returned `HTTP 429` -> **stopped immediately** (`scout-4` had `CR 200`, `ref_by=2, update_to=None`).
- **`OpenCitations v2` (`HTTP 200` on all 4 DOIs):** `10.37236/5446 = 2` (`10.1007/s40590-024-00687-4` Balbuena–González-Moreno–Olsen 2024; `10.1016/j.dam.2022.04.005` Araujo-Pardo–Montellano-Ballesteros–Olsen–Rubio-Montiel 2022); hop-2 `Balb24 = 0`, `DAM22 = 1` (`10.1016/j.dam.2024.0...`); `10.48550/arXiv.1507.03623 = 0`.
- **`Semantic Scholar` (`DOI:10.37236/5446` `HTTP 200`, `cc=6, got=6` — caught `4` extra arXiv citers beyond `OCv2`/`scout-4`! `Balb24` `HTTP 429` stopped):**
  1. `arXiv:2508.16043` (2025, *Acyclic and complete coloring of digraphs...*) — **scanned clean**.
  2. `10.1007/s40590-024-00687-4` (2024, *Bounds on the acyclic disconnection of a digraph*) — closed publisher PDF; checked via web search.
  3. `arXiv:2201.12410` (`10.47443/dml.2023.214`, 2022, *Zykov sums of digraphs...*) — **scanned clean**.
  4. `arXiv:2103.11917` (`10.1016/j.dam.2022.04.005`, 2021, *The digrundy number of digraphs*) — **scanned clean**.
  5. `arXiv:1712.00495` (`10.37236/7807`, 2017, *The Diachromatic Number of Digraphs*) — **scanned clean**.
  6. Unlinked duplicate entry for `Zykov sums of digraphs...` (`2022`, same as #3).
- **`PDFKit` full-text scans (`6` OA PDFs / `71` pp. / `186,681` Swift chars / `196,522` B UTF-8; `/tmp/llano_g2` deleted):**
  - `arXiv:1507.03623v1` (Llano 2015, *Two characterizations of simple circulant tournaments*, `10` pp., `24,042` chars / `25,496` B): confirms Thms. 17–19 & Cor. 22 cited in `TARGET.md`; `0` hits on `conjecture 24`/`b(s)`/`2b(s`.
  - `arXiv:2508.16043` (`9` pp., `19,587` chars / `20,364` B): bib ref `[14]` only; `0` hits on `conjecture 24`/`b(s)`/`2b(s`/`acyclic disconnection`/`f_{r,s}`.
  - `arXiv:2201.12410` (`10` pp., `27,703` chars / `28,727` B): bib ref `[19]` only; `0` hits on `conjecture 24`/`b(s)`/`2b(s`/`acyclic disconnection`/`f_{r,s}`.
  - `arXiv:2103.11917` (`9` pp., `26,658` chars / `27,814` B): bib ref `[18]` only; `0` hits on `conjecture 24`/`b(s)`/`2b(s`/`acyclic disconnection`/`f_{r,s}`.
  - `arXiv:1712.00495` (`12` pp., `36,938` chars / `38,327` B): bib ref `[19]` only; `0` hits on `conjecture 24`/`b(s)`/`2b(s`/`acyclic disconnection`/`f_{r,s}`.
  - `arXiv:2510.04990` (Cordero-Michel & Olsen Oct. 2025, *Redicoloring some classes of circulant tournaments*, `21` pp., `51,753` chars / `55,794` B): dicoloring graph connectivity only; `0` hits on `llano`/`conjecture 24`/`b(s)`/`acyclic disconnection`.

## 2. Exact Queries & Mandatory Registries

- **`tools/novelty_grep.py` (`8` terms: `"ejc5446"`, `"37236/5446"`, `"1507.03623"`, `"Llano"`, `"Olsen"`, `"Conjecture 24"`, `"B(s)"`, `"b(s-1)"`):** `22` lines across `18/732` files (truncated) — all unrelated (`B(s)`/`b(s)`/`Olsen` collisions in physics/Riemann/Pedersen/Montellano-Ballesteros).
- **`arXiv API` (`HTTP 200` on all 6):** `id_list=1507.03623` (still `v1`), `circ_ad=1` (`1507.03623v1`), `dc_ad=0`, `llano_olsen=0`, `balbuena_ad=0`, `digrundy=2` (`2103.11917v1` scanned, `2307.06700v2` redicolouring digraphs).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `538` `<loc>` entries, `0` hits.
- **`watch/snapshots/watch-2/palomar_153.xml`:** `0` hits.
- **`watch/snapshots/isitsolved/`:** `0` hits across `reports.md`, `radar.md`, `posed-active.md`, `state.json`.
- **`lefttosolve.com/?q=` (`4` queries: `10.37236/5446`, `1507.03623`, `circulant tournament acyclic disconnection`, `Disproof of a Conjecture of Neumann-Lara`):** `HTTP 200`, all `False`.
- **`hexagonmath.org/api/v1/works?q=` (`4` queries):** `HTTP 200`, `0/0/0/0`.
- **`Zenodo` (`4` queries):** `HTTP 200`, `0/0/0/0`.
- **`Figshare` (`POST`, titles checked):** `10.37236/5446` (`-1`), `1507.03623` (`n=5` unrelated noise), other `2` = `0`.
- **`DataCite` (`4` queries):** `10.37236/5446` timeout (`-1`); `1507.03623=0`, `"circulant tournament acyclic disconnection"=0`, `"Disproof of a Conjecture of Neumann-Lara"=0` (all `HTTP 200`).
- **`HAL API` (`4` queries):** `HTTP 200`, `0/0/0/0`.
- **`GitHub Issues` (`4` queries):** `HTTP 200`, `0/0/0/0`.

## 3. Web Searches (`6` queries)

1. `"Disproof of a Conjecture of Neumann-Lara" "Llano" "Olsen" OR "10.37236/5446"` -> *E-JC* 2017 only.
2. `"Conjecture 24" "Llano" "Olsen" OR "B(s)" "2b(s" "circulant"` -> states Conjecture 24 only; no resolution found.
3. `"Bounds on the acyclic disconnection of a digraph" Balbuena Olsen "circulant" OR "Conjecture 24" OR "B(s)"` -> general digraph bounds (*Bol. Soc. Mat. Mex.* 2024); no resolution of Conj. 24.
4. `"The digrundy number of digraphs" Araujo-Pardo Olsen "circulant" OR "Conjecture 24" OR "B(s)"` -> `arXiv:2103.11917` (scanned clean above).
5. `"circulant tournament" "acyclic disconnection" "dichromatic" (2018..2026)` -> surfaced `arXiv:2510.04990` (scanned clean above) and Goldfeder–Nahid–Tey 2022 (bipartite circulant tournaments with $\vec{\omega} = 3$).
6. `"Two characterizations of simple circulant tournaments" OR "Redicoloring some classes of circulant tournaments" "Llano" OR "Olsen" OR "Conjecture 24" OR "B(s)"` -> confirms `1507.03623` & `2510.04990` (both scanned clean above).

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`** (`429` cooldown until `~2026-12-26T04:40Z`), **`Crossref`** (`429`), **`S2 Balb24`** (`429`; `S2 EJC` succeeded `6/6`).
- **Closed / transient items:** `Balbuena–González-Moreno–Olsen 2024` (`10.1007/s40590-024-00687-4`, paywalled), hop-2 `DAM22` citer (`10.1016/j.dam.2024.0...`, check full DOI in G3), `E-JC` landing HTML transient `-1`, `DC` `10.37236/5446` timeout, `FIG` `10.37236/5446` `-1`, and `Goldfeder–Nahid–Tey 2022` (bipartite circulant tournaments, check if unrelated).
- **Not queried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
