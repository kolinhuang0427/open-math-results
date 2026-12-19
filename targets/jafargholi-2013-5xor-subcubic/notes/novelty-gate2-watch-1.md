# Gate 2 Novelty Receipt — `jafargholi-2013-5xor-subcubic`

- **Reviewer:** `watch-1`
- **Target:** `targets/jafargholi-2013-5xor-subcubic` (unconditionally refuting the verbatim $k = 5$ instance of the **$k$-XOR Hypothesis**, `arXiv:2503.21951v1` `prelims.tex` L89–92 & `arXiv:2610.06783` `01-intro.tex` L209/L269 *"Unaffected: ... $k$-SUM and $k$-XOR for $k \ge 4$"*, via 2-copy $\mathbb{F}_p^{d \times L}$ random-weight transfer of Carmel `arXiv:2612.10907v1`, solving all $5$-SUM over $\mathbb{F}_p^D$ for every fixed prime $p \ge 2$ in $\widetilde{O}(nD) + O(n^{2.9917})$ and $3$-SUM over $\mathbb{F}_p^D$ in $\widetilde{O}(nD) + O(n^{1.9210})$)
- **Window checked:** `2026-12-19T21:09:09Z` – `2026-12-19T21:10:30Z`
- **Verdict:** **`PASS`**

> No retrieved paper, preprint, repository, Figshare/Zenodo deposit, or HexagonMath work proves truly subcubic $5$-XOR (or $5$-SUM over $\mathbb{F}_2^D$/$\mathbb{F}_p^D$), nor sharpens $3$-SUM over $\mathbb{F}_p^D$ to $O(n^{1.9210})$.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| Verbatim primary source checks (`tools/.arxiv_cache/eprint/`) | `2503.21951/prelims.tex` L85–100, `2610.06783/01-intro.tex` L209 & L265–275 | Verified verbatim `$k$-XOR Hypothesis` definition and `"Unaffected: ... $k$-SUM and $k$-XOR for $k \ge 4$"` |
| `tools/novelty_grep.py` | 103 local snapshot files (`5-XOR`, `5XOR`, `k-XOR`, `kXOR`, `2503.21951`, `2612.10907`, `2610.06783`, `Carmel`) | `0` competing hits (3 incidental lines: `anthropic_README.md` for `2610.06783`, `fortnow_2026-results.md`, PGP signature) |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | Direct regex scan across all 1,283 repos (`xor`, `carmel`, `3sum`, `5sum`, `k-sum`, `2503.21951`, `2612.10907`, `2610.06783`) | `0` relevant hits (5 substring hits, e.g., `kneser-xor-power-cliques`, `tsirelson-resistance-lean4`) |
| `tools/isitsolved_watch.py query` | `5-XOR`, `5XOR`, `k-XOR`, `2503.21951`, `2612.10907`, `2610.06783` | `0` relevant hits (`3` empty; `2610.06783` = `IIS-C-0896` integer 3SUM/APSP only; others unrelated) |
| `POST https://api.figshare.com/v2/articles/search` | `5-XOR`, `k-XOR subcubic`, `2503.21951`, `2612.10907`, `2610.06783`, `Amir Carmel 3SUM` | `0` relevant hits (`10`, `10`, `5`, `5`, `6`, `0`; all unrelated numeric/domain noise) |
| `https://hexagonmath.org/api/v1/works?limit=15&q=...` | `5-XOR`, `5XOR`, `k-XOR`, `kXOR`, `2503.21951`, `2612.10907`, `2610.06783`, `Carmel` | `0` relevant hits (`2610.06783` → `hexagon:2610.00221v1` deterministic **integer** 3SUM in $O(n^{1.999017})$ only; all others `0`) |
| `https://api.github.com/search/repositories` | `5-XOR`, `k-XOR subcubic`, `2612.10907`, `2503.21951` | `0` relevant hits (`259` hardware/RBF/Xorg noise top 4 checked, `0`, `0`, `0`) |
| Zenodo API | `"5-XOR"`, `"5XOR"`, `"2612.10907"`, `"2503.21951"`, `"k-XOR" "hypothesis"` | All 4 exact queries `0`; broad `"k-XOR" "hypothesis"` (`80142` noise, top 4 unrelated) |
| `tools/arxiv_fetch.py query --no-cache` | `all:"5-XOR" OR all:"5XOR" OR all:"k-XOR" OR all:"kXOR"` (`48`, top 20 newest inspected), `all:"2503.21951" OR all:"2612.10907" OR (all:"selected-entries" AND all:"subset convolution")` (`2`: `2612.10907v1`, `2610.42012v2`) | `0` worst-case subcubic `5-XOR` papers (all 2025–2026 `k-XOR` hits are noisy/planted/Kikuchi/SoS/AC$^0$/quantum/XOR games) |
| `search_web` | 2 queries (`5-XOR / 5XOR / k-XOR hypothesis refuted/subcubic 2026`, `k-XOR for k>=4 / 2612.10907 XOR / 5-SUM`) | `0` resolutions |

---

## 2. Full `.src` Audits of Related 2026 Papers (`tools/.arxiv_cache/eprint/`)

- **`2612.10907v1` (Amir Carmel, Dec 7, 2026):** Scanned full `main.tex` (ends L565; checked `conclusion|future|open|remark|question|3XOR|k-XOR|5-XOR|odd|vector|field`): strictly **integer** $3$-SUM only (`0` hits for `5-XOR`, `k-XOR`, `5-SUM`, `3XOR`, or $\mathbb{F}_p^D$).
- **`2610.42012v2` (Chan–Itakura–Ma–Yu, Oct 30, 2026):** Audited in full `.src` — strictly **integer** $3$-SUM and integer odd $k$-SUM (`0` hits for $\mathbb{F}_p^D$, abelian groups, or $k$-XOR).
- **`2610.17420v1` (Majdoddin, Oct 12, 2026):** Audited in full `.src` — strictly **$3$-SUM ($k = 1$)** over $\mathbb{F}_p^d$ and exponent-$p^2$ abelian groups (`0` hits for `5-SUM` / `5-XOR` / `k-XOR`).
- **`2612.27091v1` (Bringmann–Gorbachev, Dec 16, 2026)**, **`2610.15663v1` (Karingula–Lovett)**, **`2610.06783` (Alman–Vassilevska Williams):** Audited in full `.src` — `0` hits solving `5-XOR` / $k$-XOR for $k \ge 4$.
- **`hexagon:2610.00221v1`:** Abstract checked via HexagonMath API — deterministic integer 3SUM in $O(n^{1.999017})$ only.

---

## 3. Uncovered Scope (Flagged for Gate 3)

- **Semantic Scholar API:** HTTP `429` on `2503.21951`, `2612.10907`, `2610.06783` (retry S2/OC/OA for `2503.21951`, `2612.10907`, `2610.06783`, `2111.00486v2`, `1304.7558`, `1305.3827`, `2610.42012`, `2610.17420` in Gate 3!).
- **Broad totals (top 4 checked only):** `GH '5-XOR'` (`259` hardware/RBF/Xorg noise), Zenodo `"k-XOR" "hypothesis"` (`80142` noise).
- **Excluded by title (`.src` not opened):** `2610.27147v1` (noisy $k$-XOR), `2608.08578v4` (`AC^0` lower bounds), `2607.29672v1` (Kikuchi hierarchy for $k$-XOR), `2610.40941v1` (planted $k$-XOR).
