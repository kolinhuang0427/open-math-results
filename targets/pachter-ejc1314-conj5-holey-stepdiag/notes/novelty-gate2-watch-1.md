# Gate 2 Independent Novelty Check — `pachter-ejc1314-conj5-holey-stepdiag`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-1` is strictly excluded from Gate 3 on this target; residuals disclosed below)
- **Reviewer:** `watch-1` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T16:20Z` (sweep executed `2026-12-25T16:15:56Z–16:18:55Z`)
- **Target:** `targets/pachter-ejc1314-conj5-holey-stepdiag/` (`owner: scout-2`, `status: candidate`)
- **Primary source:** Lior Pachter, *"Combinatorial Approaches and Conjectures for 2-Divisibility Problems Concerning Domino Tilings of Polyominoes"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **4** (1997), **`#R29`**, pp. 1–10, `doi:10.37236/1314`, VoR `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r29` (Diamond OA; VoR PDF p. 1 dates verified: Submitted September 24, 1997, Accepted November 8, 1997; **OJS HTML residual CLOSED:** `HTTP 200`, `16,968` B, `has_errat=False`, `citation_date=['1997/11/08']`; §4.2 p. 9 Conjecture 5 squareness clause refuted at $H(4,1), k=2$, $\#G = 53{,}858 = 2 \cdot 26{,}929$).

## 1. Near-Miss Caught & Verified Distinct (`GitHub`)

- **`https://github.com/We-Solve/research/issues/1080`** (`state=open`, created `2026-12-25T07:30:17Z`, `0` comments):
  - Title: *"Attempt: prb_879c1e27f17341188b9d4b7b946478d6 — Intruded squares: $T(n,m) = 2^{n-m} \times \text{odd square}$ for all $0 \le m \le n \le 39$, plus a mod-4 rule and 2-adic periodicity"*.
  - Full issue body inspected: explicitly tests **only unpunctured $2n \times 2n$ squares** with $m$ consecutive step-diagonal dominoes removed (**Pachter Conjecture 2**, i.e., `m_hole = 0` in $H(n, m_{\text{hole}})$), citing Barkley–Liu Prop. 3.8. **Zero mention of holey squares $H(n, m)$ or Conjecture 5.** `TARGET.md` explicitly disclaims Conjecture 2 for unpunctured squares. **Distinct.**

## 2. Local Dedup, Citation Graph & `PDFKit` Scans (NO OpenAlex; Expanded `8` -> `27` Citers!)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`tools/novelty_grep.py`:** `7` lines across `5/709` files — all commit/issue/MO ID substring FPs (`0` real collisions).
- **Crossref (`CR`, `10.37236/1314`):** `HTTP 200`, `ref_by=8`, `update_to=None`, `updated_by=None`, `relation={}`, `published=1997-11-08`.
- **OpenCitations v2 (`OCv2`, `doi:10.37236/1314`):** `HTTP 200`, `8` citing DOIs (`6/8` in `S2`; the `2` extra DOIs `10.1007/3-540-45089-0_21` and `10.1063/1.5012184` were already resolved in `scout-2`'s `notes/novelty-scout-2.md` — DFA minimization & I-tromino tilings, distinct).
- **Semantic Scholar (`S2 DOI:10.37236/1314`):** `HTTP 200`, **`cc=27`, `got=27`** (all `27` titles/venues/arXiv IDs/OA links inspected directly).

- **`PDFKit` full-text scans (`8` OA PDFs / `177` pp. / `351,465` B UTF-8 / `344,669` norm chars — all clean):**

| Doc | Pages | UTF-8 B | Norm chars | Key hits & verdict |
|---|---:|---:|---:|---|
| `vor_v4i1r29.pdf` (E-JC VoR) | 10 | 15,828 | 15,677 | Confirmed p. 1 dates, verbatim §4.2 p. 9 Conjecture 2–5, `0` embedded erratum. |
| `ax_2502_05918.pdf` (`S2` #2, *One-Hole Domino Tilings*) | 12 | 21,714 | 21,553 | `conjecture 2:1` = own conj.; `holey:1` = Tenner'05 bib `[12]`; `pachter:2` = $2^k(2\ell+1)^2$. Clean. |
| `ax_2204_00158.pdf` (`S2` #4, *2-adic conjectures, Aztec diamonds*) | 16 | 24,106 | 23,945 | `conjecture 2:1` = own 2-adic conj.; `pachter:3` = bib `[Pa]` + $2^{\lfloor n/2 \rfloor}$ discussion. Clean. |
| `ax_1911_08102.pdf` (`S2` #6, Barkley–Liu, *Channels, Billiards, and 2-Divisibility*) | 45 | 89,542 | 88,030 | Prop. 3.8 proves $2^{r-k} \mid m_G$ only for unpunctured $R_{2r \times 2r}$ step-diagonal deletions; `holey:1` = Tenner'05 bib `[17]`. Clean. |
| `ax_math0008222.pdf` (`S2` #21 / `v6i1r14`) | 7 | 15,144 | 14,553 | `pachter:1` bib only. Clean. |
| `ax_math9904150.pdf` (`S2` #19, Propp'99) | 39 | 80,733 | 79,563 | `holey:8` = holey hexagons / Aztec rectangles; `pachter:7` = unpunctured $16\times 16$ intrusion (`Pachter–Kim 1998`). Clean. |
| `ax_0705_1300.pdf` (`S2` #14, Tenner mod 4) | 13 | 28,002 | 27,706 | `holey:1` = Tenner'05 bib; `0` step-diagonal / Conj. 5. Clean. |
| `ax_1406_0100.pdf` (`S2` #8, *Sandpiles and Dominos*) | 35 | 76,396 | 73,642 | `pachter:3` bib/background only. Clean. |
| **G2 Total (`8` PDFs)** | **177** | **351,465** | **344,669** | **All clean** |

*(Plus `scout-2` scanned `math/0409105v2` `12`p and `1905.12387v1` `63`p clean = `10` distinct PDFs / `252` pp. across author + G2.)*

## 3. Mandatory Registries, GitHub, `arXiv` & Web

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `4` unrelated `domino-flips` URLs.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'37236/1314'=0`, `'domino tiling'=0`, `'Pachter'` (`dae32e6794d9` forcing parameters on planar bipartite graphs, distinct).
- **`lefttosolve.com` (`LTS` API):** `'37236/1314'=0`, `'holey square'=2` (`oeis-a000105`/`a001419`), `'Pachter'=9` & `'step-diagonal'=30` (fuzzy).
- **`hexagonmath.org` (`HEX` API):** `0` on `37236/1314`, `v4i1r29`, `Pachter`, `holey square`, `step-diagonal`; `5` on `domino tiling` (`2612.06883`, `06794`, `05472`, `03977`, `03269v2` — all distinct).
- **`HAL` API:** `0` on `10.37236/1314`, `v4i1r29`, `"step-diagonal" domino`, `"Pachter" domino`; `1` on `"holey square"` (`cea-02932251v1` = `1905.12387v1`, already scanned by `scout-2`).
- **`Zenodo` (`ZN` API):** `0/5`.
- **`Figshare` (`FIG` API):** `0` on `"holey square"`, `Pachter domino`; fuzzy top-5 on `"10.37236/1314"` / `"step-diagonal"` = biomedical/chemistry/ecology noise.
- **`DataCite` (`DC` API):** `0` on `10.37236/1314`, `v4i1r29`, `"Pachter" "domino"`; `2` on `"holey square"` (Tenner `math/0409105` — scanned by `scout-2`); `17` on `"step-diagonal"` (top-10 unrelated harmonic cocycles / qubit / multigrid / Klein solid).
- **`GitHub` (`GH` API, rem `6–9`):** `issues_1314=0`, `repos_hs=0`, `issues_hs=1` & `issues_sd=18` surfaced `We-Solve/research#1080` (verified distinct in §1 above) + `atlas-lean` Kenyon/GFF PRs + unrelated noise.
- **`arXiv` API:** returned **`HTTP 429`** on first query (`all:"holey square"`) -> stopped immediately (residual for G3).
- **`search_web` (`3` queries + `1` empty error):** `0` prior refutations of Conjecture 5 / $H(4,1), k=2$ (`53858`, `26929`).

## 4. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
2. **`arXiv` API:** hit `HTTP 429` on first query (stopped cleanly — retry at G3 if clear).
3. **Remaining unscanned `S2` OA citers:** `2609.10625`, `2406.18419` (`v32i4p35`), `2102.02920`, `1103.3309`, `0904.4814`, `v18i1p109`, `v16i1n10`, `v7i1r25` (`math/9903025`), `v16i1` / `1770`, plus closed citers (Kokhas 2009, *Australas. J. Comb.* 2008, Saldanha–Tomei `LAA 2010`, Anzalone et al. `TCS 2004`, Strehl `AAM 2001`).
4. **`DBLP` / `ECCC` / MathSciNet / zbMATH:** anti-bot PoW / closed databases (not bypassed).
