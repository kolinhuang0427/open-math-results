# Gate 2 Independent Novelty Check — `katz-domshlak-jair2498-s1-satisficing`

- **Reviewer:** `watch-2` (independent of `scout-3`; **`watch-2` is excluded from Gate 3**)
- **UTC window:** `2026-12-26T18:46:03Z` – `2026-12-26T18:47:52Z`
- **Verdict:** **`PASS`** (no prior art found resolving Katz & Domshlak *JAIR* **32** (2008) Fig. 5(b) / p. 212 — $\mathrm{NP}$-completeness of plan existence / $\mathrm{NP}$-hardness of satisficing plan generation for binary $1$-dependent directed-path singly connected planning $\mathbf{S}_b^b(1)$ / $\mathbf{S}(1)$; no `CONTESTED.md` written)
- **Files untouched:** `TARGET.md`, `PROOF.md`, `verify.py` (no commits or pushes)

---

## 1. VoR Verification & Workspace Dedup
- **Landing page:** `https://jair.org/index.php/jair/article/view/10548` (`HTTP 200`, `ERRATA: []`).
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10548/25253` (`HTTP 200`, `1,348,975` B, `86` pp. — **exact match to published `pp. 203–288`**, SHA-256 `dedecad95de9971ff7f11078e4d42300e05d5da138f91e6d750f39ed0e975004`).
- **Visually verified `page_image` (`medium`):** PDF p. 10 (printed p. 212): Figure 5(a) marks cost-optimal $\mathbf{S}_b^b(1)$ as `NPC`, Figure 5(b) leaves satisficing $\mathbf{S}_b^b(1)$ empty and marks $\mathbf{S}_b^b(2)$ as `NPC`, and the verbatim open question on $\mathbf{S}(1)$ matches `TARGET.md` and `PROOF.md`.
- **Workspace dedup:** `targets=3304`, `contested=303`, regex `(jair[\.:/]2498|jair:10548|new islands of tractability|s_b\^b\(1\)|singly connected.*1-dependent|katz.*domshlak)` returned `sibs=['katz-domshlak-jair2498-s1-satisficing']`, `self_contested=False`.

---

## 2. Citation Graph Audits (`jair.2498` + Priority Follow-up `Giménez–Jonsson AIJ 2012`)
- **Closed `scout-3` `CR` & `zbMATH` residuals:**
  - `Crossref`: `10.1613/jair.2498` (`HTTP 200`, `refby=5`, `upd=None`), `10.1016/j.artint.2011.12.002` (`HTTP 200`, `refby=2`, `upd=None`).
  - `zbMATH Open API` (`curl -sS -g`): `ti:"New Islands of Tractability of Cost-Optimal Planning"` (`HTTP 200`, `Zbl 1182.68251`, 2008, `err=None`); `"singly connected" "causal graph" planning` (`HTTP 200`, `Zbl 1056.68129`, Brafman–Domshlak 2003, `err=None`); `zb_gj` returned `HTTP 502` (transient).
- **`OpenCitations v2`:** `10.1613/jair.2498` (`HTTP 200`, `5`), `10.1016/j.artint.2011.12.002` (`HTTP 200`, `2`).
- **`OpenAlex` single-work:**
  - `doi:10.1613/jair.2498`: `HTTP 200`, `W2107386416`, `cb=43` (`cites:` skipped per daily IP `HTTP 429`).
  - `doi:10.1016/j.artint.2011.12.002`: `HTTP 200`, `W2082348724`, `cb=6`.
- **`Semantic Scholar`:**
  - `DOI:10.1613/jair.2498`: `HTTP 200`, `cc=41`, **`got=41/41`** (all 41 titles inspected; newest include `2612.25088` [PDFKit-scanned below], `2505.21674` *Make Planning Research Rigorous Again!*, `2109.14830` RL heuristics, `SoCS 2019` *Polytree Causal Graphs*, `IJCAI 2018` dominance techniques, `AIJ 2018` decoupled search, `JAIR 2017` time/space bounds, `Aghighi 2017` PhD thesis [PDFKit-scanned below!], `AIJ 2018` backdoors, `JAIR 2013` `jair.4145` & `jair.3968`, `AAAI 2012` *Structural Patterns Beyond Forks*, `JAIR 2011` `jair.3276` [PDFKit-scanned below], `AIJ 2012` Giménez–Jonsson).
  - **`DOI:10.1016/j.artint.2011.12.002` (`Giménez–Jonsson AIJ 2012`):** `HTTP 200`, `cc=14`, **`got=14/14`** (all 14 citers inspected: decoupled search, `AAAI 2015` polytrees, `AAAI 2014` oversubscription, backdoors, monotone temporal planning, `jair.4145`, `jair.3968`, `AAAI 2012` semifork/hourglass, `jair.3276`, `ICAPS 2011`, *Generating SAS+ Planning Tasks of Specified Causal Structure* 2023, *Backdoors* 2022, `Aghighi 2017` thesis, `h+` 2012 — none reports settling binary $\mathbf{S}_b^b(1)$ / $\mathbf{S}(1)$!).

---

## 3. All 12 Mandatory Registries & Fresh Web Queries
- **`isitsolved.com`:** `jair.2498` -> `{}`, `causal graph planning` -> `{}`, `k-dependence` -> `{'conjecture':1,'open':16,'outclaim':22,'receipt':1,'report':438}` (unrelated math/abelian-variety hits). Local `watch/snapshots/isitsolved/{claims,posed-active,radar,reports}.md`: `0` hits.
- **`tools/novelty_grep.py`:** `jair.2498`, `k-dependence`, `singly connected`, `S_b^b` -> `0 lines across 0/843 files`.
- **`DataCite`:** `"k-dependence" "planning"` (`HTTP 200`, `12` — general), `"singly connected" "causal graph"` (`HTTP 200`, `1`: `1106.5256` scanned below).
- **`HAL`:** `"k-dependence" "planning"` (`HTTP 200`, `0`), `"causal graph" "singly connected"` (`HTTP 200`, `0`).
- **`Zenodo`:** broad query (`HTTP 200`, `92,812` token OR; not paginated).
- **`Figshare`:** `Katz Domshlak causal graph planning` (`HTTP 200`, `10` unrelated noise).
- **`HexagonMath`:** `k-dependence planning` (`HTTP 200`, `0`), `causal graph planning` (`HTTP 200`, `0`).
- **`LeftToSolve`:** `jair.2498` (`HTTP 200`, `1`), `Katz Domshlak` (`HTTP 200`, `16`).
- **`GitHub Issues/PRs`:** `"jair.2498" OR "k-dependence" "causal graph"` (`HTTP 200`, `22,811` token OR), `"singly connected" "causal graph" "planning"` (`HTTP 200`, `0`).
- **`arXiv API`:**
  - `all:"k-dependence" AND all:planning`: `HTTP 200`, `3` (unrelated physics/ML).
  - `all:"singly connected" AND all:"causal graph"`: `HTTP 200`, `1` (`1106.5256v1`, scanned below).
  - `au:Jonsson AND all:"causal graph"`: `HTTP 200`, `3` (`1402.0588v1` & `1111.0056v1` scanned below; `1401.3467v1` scanned by `scout-3`).
  - `all:"1-dependent" AND all:planning`: `HTTP 200`, `2` (robotics/multi-agent).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `0` hits.
- **Local snapshots:** `palomar_175.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`).
- **Fresh `search_web` queries (13 queries):**
  - Covered `Giménez–Jonsson 2012` (*AIJ* 177–179:25–45, `10.1016/j.artint.2011.12.002` — confirmed journal version studies $\mathcal{P}(k)$ polytrees, $k=2,3$ in `P`, covers for $k>3$; no OA preprint found on `upf.edu`/`upc.edu`), `Aghighi 2017` DiVA thesis (found OA PDF & `PDFKit`-scanned below!), `Kronegger–Ordyniak–Pfandler` (*Backdoors to Planning*), `Katz–Keyder` (*AAAI 2012*, semifork/hourglass), `Bäckström–Jonsson` (*JAIR 2013*), `Bäckström–Jonsson–Ordyniak` (*IJCAI 2019* polytree cost-optimal), *Structural Patterns Heuristics* (*ICAPS 2008*), *Generating SAS+ Planning Tasks*, and *Parameterized Complexity of Optimal Planning*.
  - **Near miss noted:** `Brafman & Domshlak (2003)` (`arXiv:1106.5256v1`, Theorem 2) proves plan existence for directed-path singly connected unary STRIPS is `NP`-complete for **unbounded** $k = \Theta(n)$ (already listed in *Katz & Domshlak 2008* Fig. 5(b)), NOT for $1$-dependent $\mathbf{S}_b^b(1)$ / $\mathbf{S}(1)$.

---

## 4. Distinct Non-VoR OA PDFs Extracted & Scanned via Swift `PDFKit`

Scanned **`6` distinct OA PDFs** (`5` net new beyond `scout-3`, incl. **Aghighi's 2017 PhD thesis** from DiVA!) for `\bS[_^]?b?(1)|Sbb(1)|S_b^b`, `singly connected ... (1-depend|NP-complete|satisfic|binary|polytree)`, and `New Islands of Tractability` / `Katz–Domshlak 2008`:

| File | Paper | pp. | PDF B | UTF-8 B | chars | SHA-256 | Result |
|---|---|---:|---:|---:|---:|---|---|
| `aghighi_2017.pdf` | Aghighi (2017), Linköping PhD thesis (`diva2:1091572`) | 67 | 8,408,056 | 128,287 | 123,722 | `d3fb5c1f279aa47f6fad15d33ba021376c3b7c152a60bcdc951610e2d0d6112e` | `0/0/0` |
| `arx_1106_5256.pdf` | Brafman–Domshlak (*JAIR 2003*) | 35 | 374,391 | 100,733 | 98,936 | `da432915f8c1ed4fdd87bd5c1c6a9b1e9952568b0e992d1dfe4d89a5962de91b` | Thm 2 unbounded $k$ only (`s1_sym=0`) |
| `arx_1111_0056.pdf` | Giménez–Jonsson (*JAIR 2008*) | 33 | 296,158 | 98,525 | 96,343 | `93766c9ef78db37c63c7d6183226652e3a03167fb5e8f8b5b4b854f156e6ea75` | `0/0/0` |
| `arx_1401_3890.pdf` | Hoffmann (*JAIR 2011*, *Analyzing Search Topology*) | 75 | 591,762 | 261,609 | 255,629 | `b530ae62df336d151d48fd7e7c635e72650b4388caa3f76af1253f89b0fb18e2` | Cites KD08 only (`s1_sym=0, sc_1dep=0`) |
| `arx_2612_25088.pdf` | *Computing, or Even Approximating, Planning Width Is Hard, Really* (Dec 2026) | 16 | 429,866 | 86,483 | 84,413 | `34ff79db79c406b2b2b3c5c8e078c110cadfbe349367f0b8bf0ca8e4f7413deb` | Cites KD08 only (`s1_sym=0, sc_1dep=0`) |
| `arx_1402_0588.pdf` | Bäckström–Jonsson (*JAIR 2013*, also `scout-3`) | 37 | 463,874 | 108,758 | 106,871 | `bea13a4ce5fadc72fa9177181f29ff78b4423c55e973f54dae1094432206e743` | Unbounded domains (`s1_sym=0, sc_1dep=0`) |
| **Net new beyond `scout-3` (5 PDFs)** | | **226** | **10,100,233** | **675,637** | **659,043** | | **0 hits** |
| **Total scanned here (6 distinct PDFs)** | | **263** | **10,564,107** | **784,395** | **765,914** | | **0 hits** |

*(Python-verified sums: `ALL_6 [263, 10564107, 784395, 765914]`, `NET_NEW_5 [226, 10100233, 675637, 659043]`.)*

---

## 5. Disclosed Residuals
1. **`Giménez & Jonsson (2012)` (*AIJ* 177–179:25–45, `10.1016/j.artint.2011.12.002`):** full journal text is paywalled (not bypassed; no OA preprint located on `upf.edu`/`upc.edu`; ICAPS 2009 conference version scanned by `scout-3`, and all `14/14` S2 citers checked). Any remark added exclusively inside the paywalled 2012 body remains uninspected.
2. **Other paywalled / non-OA citing texts (not bypassed):** *Kronegger–Ordyniak–Pfandler* (`AIJ 2019`), *Gnad–Hoffmann* (`AIJ 2018`), *Bäckström–Jonsson* (`AIJ 2013` / `ECAI 2014` / `AAAI 2015`), *Bäckström–Jonsson–Ordyniak* (`IJCAI 2019`), *Katz–Keyder* (`AAAI 2012`), *Aghighi–Jonsson–Ståhlberg* (`AAAI 2015`), *Generating SAS+ Planning Tasks* (`2023`), and `S2_kd` theses/book items (`#8,#10,#11,#21,#34,#40,#41`).
3. **`OpenAlex` `cites:`:** skipped per daily IP `HTTP 429` (`jair.2498 cb=43` vs `S2=41`; `GJ12 cb=6` vs `S2=14`).
4. **`zbMATH`:** `zb_gj` returned transient `HTTP 502` (`zb_kd` & `zb_sc` returned `200`).
5. **Broad token-OR tails:** `Zenodo` (`92,812`), `GitHub` (`22,811`), `isitsolved` `"k-dependence"` (`438` reports).
6. **`DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar, offline theses, unindexed 2026 preprints.**
7. **G3 independence:** `watch-2` is excluded from Gate 3 on `katz-domshlak-jair2498-s1-satisficing`.
