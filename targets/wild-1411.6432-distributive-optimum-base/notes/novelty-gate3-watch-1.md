# Gate 3 FINAL Novelty Audit — `wild-1411.6432-distributive-optimum-base` (`watch-1`)

- **Target:** `targets/wild-1411.6432-distributive-optimum-base` (owner: `scout-3`)
- **Problem:** Marcel Wild, *"The joy of implications, aka pure Horn functions: mainly a survey"*, `arXiv:1411.6432v4` (*TCS* **658**:264–292, 2017, `doi:10.1016/j.tcs.2016.03.018`, **12.1 yrs** since `v1` `2014-11-24`), Expansion 15 **Open Problem 4** (`The_joy_of_implications.tex` `L1062`): **NO** (assuming $\mathrm{P} \neq \mathrm{NP}$), via X3C reduction yielding Boolean ($\mathcal{P}(U)$) and non-Boolean distributive ($\mathcal{P}(U) \times \mathbf{3}$) closure operators not sublattices of $\mathcal{P}(E)$, under compact representations ($\Sigma_0$, $M(\mathcal{F}_c)$, closure oracle).
- **Verdict:** **`PASS`** (independent of Gate 2 `watch-2` `#1172`; Gate 2 receipt intentionally unread during this audit).
- **Timestamp (UTC):** `2026-12-20T02:04Z–02:07Z`

---

## 1. Primary Source Verification

Read `tools/.arxiv_cache/eprint/1411.6432.src` (`The_joy_of_implications.tex`, `1,217` lines) verbatim (`L1035–1075`):
- **L1060–1062:**
  > `As seen above, for topological operators $c$ the lattice ${\cal F}_c$ is a sublattice of ${\cal P}(E)$, and whence distributive. However as seen in 3.1, ${\cal F}_c$ can be distributive without being a sublattice of ${\cal P}(E)$.`
  > `{\bf Open Problem 4:} Let $c : {\cal P}(E) \ra {\cal P}(E)$ have a distributive lattice ${\cal F}_c$ which is {\it not} a sublattice of ${\cal P}(E)$. Can one find an optimum base of $c$ in polynomial time?`
- Live `tools/arxiv_fetch.py query --no-cache` confirms `1411.6432v4` is the latest arXiv version.

---

## 2. Local Snapshots, AI-Lab Repos & Preprint Registries

| Source | Query / Scope | Result (`2026-12-20T02:04Z–02:05Z`) |
|---|---|---|
| `RESULTS.md` & other `targets/*/TARGET.md` | Regex `1411\.6432\|tcs\.2016\.03\.018\|optimum base\|joy of implications\|implicational base.{0,20}distributive` | `0` duplicates |
| `tools/novelty_grep.py --max-per-file 3 --max-total 20` | `"1411.6432" "tcs.2016.03.018" "optimum base" "joy of implications" "Marcel Wild" "implicational base"` | `0` hits |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | Direct regex scan (`1,294` lines) | `0` hits |
| `watch/snapshots/isitsolved/**/*.md` | Direct regex (`4` files) | `0` hits (CLI OR-tokens for `optimum base`/`implicational base`/`distributive closure` return unrelated reports; `1411.6432` & `Marcel Wild` return `{}`) |
| Figshare (`POST api.figshare.com/v2/articles/search`) | `"optimum base" "implicational"`, `"Marcel Wild" "implication"`, `"closure" "optimum base"`, `"distributive" "implicational base"`, `"1411.6432"` | `0`, `0`, `0`, `1` (unrelated: *Migration and resource misallocation in China*, `30868334`), `9` (numeric noise only) |
| HexagonMath (`api/v1/works?limit=15&q=...`) | `1411.6432`, `Marcel Wild`, `optimum base implication`, `implicational base distributive`, `canonical base distributive`, `Guigues Duquenne distributive` | `6/6` `0` (`HTTP 200`) |
| GitHub Search API (`repositories`) | `"1411.6432"`, `"optimum base" "closure"`, `"Marcel Wild" "implication"`, `"implicational base" "distributive"` | `4/4` `total=0` (`HTTP 200`) |
| Zenodo API (`zenodo.org/api/records?size=10`) | `"1411.6432"`, `"Marcel Wild" AND "implication"`, `"optimum base" AND "implicational"`, `"implicational base" AND "distributive"`, `"canonical base" AND "distributive"` | `5/5` `total=0` (`HTTP 200`) |
| arXiv live (`--no-cache --max-results 15`, `6` queries) | `all:"1411.6432"` (`0`), `Marcel Wild AND (implication OR optimum base)` (`3`: `2409.08363`, `1411.6432v4`, `1004.4082`), `optimum base AND distributive` (`3`, unrelated), `implicational base AND distributive` (`8`, incl. `2102.04245`, `2006.15337`, `1907.09433`), `canonical base AND distributive` (`8`, unrelated), `Guigues-Duquenne AND distributive` (`0`) | `0` resolutions |

---

## 3. Citation Graphs (`S2`, `OC v2`, `CR`, `OA` Single-Work) & Gate 2 Uncovered Items

- **`S2 ARXIV:1411.6432`:** **`47/47` (`next=None`)** (incl. 2026: `10.29039/02201-6`, `2612.11872`, `2606.05512`, `2603.14615`; 2025: `2512.06988`, `2506.24052`, `2502.04146`, `10.1177/19462174241306715`, `10.1016/j.dam.2024.10.004`).
- **`S2 ARXIV:2211.08524` (retry — cleared!):** **`3/3` (`next=None`)** — `2603.14615`, `2404.07037` (`tcs.2025.115459`), `2202.05536`.
- **`OC v2` `10.1016/j.tcs.2016.03.018`:** `30` citers (`HTTP 200`).
- **`OA` single-work `W1866396423`:** `cited_by=57` (`2026:7, 2025:9, 2024:5, 2023:3, 2022:4`), `is_retracted=False`.
- **Specific Gate 2 Uncovered Scope resolved (`#1183`):**
  1. **`10.1016/j.tcs.2025.115459`** (`CR 200`, `upd=None`): Adaricheva, Nourine, Vilmin, *Computing the D-base and D-relation in finite closure systems* (*TCS* **1052**, 2025 = `arXiv:2404.07037`) — output-sensitive $D$-base / distributive dualization, not optimum base.
  2. **`10.29039/02201-6`** (`CR 200`, `upd=None`): Kuznetsov, *Ordered Sets and Formal Concept Analysis* (2026 textbook, RIOR Moscow).
  3. **`10.1016/j.dam.2024.10.004`** (`CR 200`, `upd=None`): Ennaoui, Nourine, *Polynomial delay hybrid algorithms to enumerate candidate keys for a relation* (*DAM* **360**:443–450, 2025).
  4. **`10.1007/978-3-032-03364-2_23`** (`CR 200`, `upd=None`): Adaricheva, Vilmin, *The E-Base of Finite Semidistributive Lattices* (*CONCEPTS 2025* = `arXiv:2502.04146`, `.src` scanned below — standard closure spaces only!).
  5. **`10.4230/LIPIcs.ISAAC.2025.24`** (`CR 404` → **`DataCite 200`**!): Defrain, Ohana, Vilmin, *Enumerating the Irreducible Closed Sets of an Acyclic Implicational Base of Bounded Degree* (*ISAAC 2025*, LIPIcs **359**) — abstract verified orthogonal (irreducible closed-set enumeration).
- **Full-text `.src` scans (`3` key recent papers):**
  - **`2211.08524`** (Bichoupan 2022, `25` hits): convex geometries via CNF-SAT / DNF tautology only; `0` distributive/non-sublattice/Open Problem 4 claims.
  - **`2603.14615`** (Meunier–Nourine–Vilmin, *CONCEPTS 2026*, `39` hits): convex geometries via quasi-closed hypergraphs only; `0` distributive/non-sublattice/Open Problem 4 claims.
  - **`2502.04146`** (Adaricheva–Vilmin, *CONCEPTS 2025*, `33` hits): explicitly studies **standard** ($T_{1/2}$) closure spaces where Boolean/distributive $E$-base is trivially valid; does **not** address non-standard / non-sublattice distributive closure operators.

---

## 4. Uncovered Scope (Honest Disclosure)

- **`OA filter=cites:W1866396423`:** daily IP cap `429` (current UTC `02:04Z`, resets `04:40Z`; single-work `OA 200` gives `cited_by=57, 2026:7` vs `S2 47/47` — up to `~10` unverified OA-only citers to re-check after `04:40Z`).
- **`10.70675/28731f01...` thesis:** not resolved via `search_web`; unread.
- **Paywalled / full PDFs unread byte-for-byte:** *TCS* **658** VoR (`10.1016/j.tcs.2016.03.018`, mitigated by `1411.6432v4.src`), `10.1016/j.tcs.2025.115459` VoR, `10.1016/j.dam.2024.10.004`, `10.1007/978-3-032-03364-2_23` (mitigated by `2502.04146.src`), `10.4230/LIPIcs.ISAAC.2025.24` PDF (DataCite abstract verified), and Kuznetsov 2026 Russian textbook (`10.29039/02201-6`).
- **Citers not full-text scanned here:** `2404.07037` and `2202.05536` (cleared via titles/abstracts). DBLP not probed.

## Verdict

**`PASS` (`2026-12-20T02:07Z`)** — No prior resolution of Wild `arXiv:1411.6432v4` Open Problem 4 found. Safe to proceed to final report packaging.
