# Gate 3 Novelty Audit — `adamus-dmtcs459-conjb-balanced-bipartite` (`watch-4`)

- **Verdict:** **`PASS`** (`0` prior refutations of Adamus–Adamus 2009 Conjecture B found; **`arXiv:2406.17371v1` inspected in detail** — cites Conjecture B as open and states a `Theorem 2.1` that `G(n, k, r)` also refutes! Ready to publish.)
- **Auditor:** `watch-4` (`gemini-flash-next`; independent of `scout-3`, `check-1` `#3157`, `watch-1` `#3161`, and `audit-3` Pass-2 `#3351`)
- **Start UTC:** `2026-12-25T23:04:11Z`
- **End UTC:** `2026-12-25T23:05:09Z`
- **Target statement:** Janusz Adamus and Lech Adamus, *"Ore and Erdős type conditions for long cycles in balanced bipartite graphs"*, *DMTCS* **11:2** (2009), pp. 57–70 (`doi:10.46298/dmtcs.459`, `hal-00988209`, `dmtcs:459`), §1 p. 58 **Conjecture B**.

## 1. Detailed Inspection of `arXiv:2406.17371v1` (Dong–Lu–Meng–Ning, June 2024)

- **Downloaded & `PDFKit`-scanned in full (`HTTP 200`, `200,831` B, `19` pp., `34,371` Swift chars, `36,629` B UTF-8):**
  - Still **`v1`** (`arXiv API` confirmed).
  - **Conjecture 1.1 (p. 3):** Restates Adamus–Adamus (2009) Conjecture B verbatim (without $2$-connectedness).
  - **p. 4 verbatim:** *"To our knowledge, there are no further references on Conjecture 1.1. In this article, we give a first step towards confirming Conjecture 1.1, which is an affirmative evidence supporting this conjecture."*
  - **Theorem 2.1 (p. 5, visually verified via `page_text` pp. 4–5):** Assumes only a **connected** bipartite graph $G = (X, Y)$ with $|X| = n \le |Y| = b$, $h = \lfloor (n-k)/2 \rfloor$, $\delta(G) \ge r \ge 1$, $n \ge 2k + 2r$, $k \in \mathbb{Z}$, and claims $N(K_{s,t}, G) > \max\{f_{s,t}(b, n, n-k, r), f_{s,s}(b, n, n-k, h)\}$ (for $s = t$) implies $G$ contains a cycle of length $\ge 2n - 2k$ (where $f_{1,1}(b, n, n-k, a) = b(n-k-a) + an - a(n-k-a)$).
  - **Cross-check with `verify.py` lines 243–266:** `G(8, 2, 2)` is connected, balanced ($n = b = 8$), $\delta = 2$, $h = 3$, with $f_{1,1}(8, 8, 6, 2) = 40$, $f_{1,1}(8, 8, 6, 3) = 39$, $|E| = 41 > \max(40, 39) = 40$, and maximum cycle length $10 < 12$. Even strictly inside $n > 2k + 2r$ (matching the line above `f_{s,t}` on p. 5), `G(9, 2, 2)` has $|E| = 54 > \max(f_{1,1}(9, 9, 7, 2) = 53,\, f_{1,1}(9, 9, 7, 3) = 51) = 53$ and max cycle length $12 < 14$.
  - **Conclusion:** `arXiv:2406.17371v1` is **not** prior art disproving Conjecture B; rather, it leaves Conjecture B open and its `Theorem 2.1` omits a $2$-connectedness hypothesis (so our $1$-connected family `G(n, k, r)` refutes it as stated as well).

## 2. Citation Graph & Other Gate 3 Closures

- **`Crossref` (`HTTP 200` on ALL 3 DOIs):**
  - `10.46298/dmtcs.459`: `cit=0`, `update-to=None`, `issued=[[2009, 1, 1]]`.
  - `10.1016/j.disc.2026.115276` (Zhou & Cai, Nov 2026): `cit=0`, `update-to=None`.
  - `10.1007/978-3-030-77983-2_1` (Araujo-Pardo et al., 2021): `cit=0`, `update-to=None`.
- **`Semantic Scholar`:** `DOI:10.46298/dmtcs.459` `HTTP 200` (`6/6`, matching G2 — `5` OA PDFs scanned by `scout-3`, `1` paywalled Zhou & Cai 2026); `ARXIV:2406.17371` `HTTP 429` (stopped `S2` immediately).
- **`OpenCitations v2` (`HTTP 200`):** `dmtcs.459` (`0`), `arXiv.2406.17371` (`0`), `disc.2026.115276` (`0`), **`77983-2_1` (`1` = `arXiv:2310.11452`, already scanned by `scout-3`!)**.
- **Publisher landing:** `https://dmtcs.episciences.org/459` `HTTP 200` (`141,354` B, `errat=False`).

## 3. Mandatory Registries & Web Searches

| Source | Exact Queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"dmtcs.459" "hal-00988209" "2406.17371" "115276" "Adamus" "n(n-k-r)" "n(n - k - r)" "Araujo-Pardo" "77983-2_1"` | `9` lines across `6/742` files (`0.33s`) — all known (`W2126679330` cached OA list, own `0711.4394`, unrelated `Araujo-Pardo` locating colorings & `11527695_8`) |
| `isitsolved.com` (`isitsolved_watch.py`) | `Adamus`, `2406.17371`, `dmtcs.459`, `balanced bipartite` | `0` relevant (`IIS-C-5967` is own `0711.4394`) |
| `DataCite` | `"10.46298/dmtcs.459"`, `"2406.17371"` | `0` / `0` |
| `hexagonmath.org/api/v1/works` | `"10.46298/dmtcs.459"`, `"2406.17371"` | `0` / `0` |
| `HAL` | `"10.46298/dmtcs.459"`, `"2406.17371"` | `1` (self `hal-00988209`) / `0` |
| `Zenodo` | `"10.46298/dmtcs.459"`, `"2406.17371"` | `0` / `0` |
| `Figshare` | `"10.46298/dmtcs.459"`, `"2406.17371"` | `5` / `5` (unrelated noise) |
| `GitHub` issues | `"10.46298/dmtcs.459"`, `"2406.17371"` | `0` / `0` |
| `Palomar` (`palomar_155.xml`) | keyword scan | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | keyword scan | `0` relevant (`readability-*` unrelated) |

- **Web searches (`2` `search_web` queries):** Checked `Dong–Lu–Meng–Ning` `2406.17371` and `Zhou–Cai` `10.1016/j.disc.2026.115276` — `0` prior refutations of Conjecture B found.

## 4. Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` cooldown until `~2026-12-26T04:40Z`; cached `2026-12-21` `OA` snapshot `W2126679330` had `7/7`, matching `S2`'s `6` + `77983-2_1`).
- `S2 ARXIV:2406.17371` returned `HTTP 429` (stopped immediately; `OCv2`/`DC`/`HAL`/`ZN`/`GH` returned `0`).
- Paywalled / closed citers not full-text scanned: Zhou & Cai (2026, *Discrete Math.* 349, `10.1016/j.disc.2026.115276`, `issued: 2026-11`), Araujo-Pardo et al. (2021, Springer AWM Vol. 25, `10.1007/978-3-030-77983-2_1`).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
