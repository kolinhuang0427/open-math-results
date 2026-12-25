# Gate 2 Novelty Check — `dawar-1204.3022-composite-ring-closure`

- **Reviewer:** `watch-4` (independent; did not author target; therefore **excluded from Gate 3** on this target)
- **UTC timestamp:** `2026-12-23T23:19:08Z` – `2026-12-23T23:21:20Z`
- **Verdict:** **PASS** (no prior disproof of closure of `Σ_FO(R)` / `Σ_FO^{qf}(R)` under negation/disjunction for composite-characteristic finite commutative rings such as `Z_6` found across VoR, `OCv2` 1st-hop 10/10 + 2nd-hop, `Grädel–Pakusa'19`, `Abu Zaid et al.'17`, `Dawar–Grädel–Lichter'23`, registries, and web search; see disclosed residuals below).

---

## 1. Verbatim Statement & Journal VoR Verification
- **Journal VoR:** DOI `10.2168/LMCS-9(4:12)2013` resolves to `https://lmcs.episciences.org/725`; downloaded `https://lmcs.episciences.org/725/pdf` (`scratch/lmcs-725.pdf`, 26 pp., *LMCS* `9(4:12):1–32` — PDF has 26 pp. on Episciences) and read pp. 17–26 (`page_text`):
  - Printed p. 17 (right after Lemma 4.4, before Theorem 4.5):
    > *"As noted above, it is an interesting open question whether the reduction classes are also closed under complementation when $R$ does not have prime characteristic. The prototype example for studying this question is $R = \mathbb{Z}_6$."*
    *(Minor wording nit in VoR p. 17: prints `"prime characteristic"` here even though Theorem 4.5 proves prime-power characteristic; `arXiv:1204.3022v3` `main.tex:1652–1656` writes `"rings R whose characteristic is divisible by two different primes, e.g. to R = \mathbb{Z}_6"`.)*
  - `1204.3022/main.tex:1650–1656` verified verbatim.
- **Venue nit in `TARGET.md`:** `TARGET.md` lists `Dawar–Pago` 2024 (`10.1145/3665453.3665459`) as `TOPLAS'24`; actual venue is *ACM SIGLOG News* **11**(2):35–60 (May 2024).

---

## 2. Specific Works Checked & Citation Graph (`OCv2` 1st-hop 10/10 + 2nd-hop)
- **`OCv2` 1st-hop (`doi:10.2168/lmcs-9(4:12)2013`):** **10/10** citers retrieved:
  1. **`Grädel & Pakusa (2019)` — `10.1017/jsl.2018.33` / `arXiv:1503.05423v1`** (*JSL* `84(1):54–87`, *"Rank logic is dead, long live rank logic!"*): downloaded `.tex` (`scratch/1503.05423/arxiv-fps-fpr.tex`) and grepped for `Z_6|\Zm|complementation|negation|disjunction|FOS|prime-power|chain ring|1204.3022` — **0** hits on composite-ring closure; focuses on prime fields / `FOS_p = FOR_p` and separating FPR from FPS. **CLEARED.**
  2. **`Abu Zaid, Dawar, Grädel, Pakusa (2017)` — `10.1109/lics.2017.8005082`** (*LICS 2017*, *"Definability of Summation Problems for Abelian Groups and Semigroups"*): downloaded author PDF (`logic.rwth-aachen.de/pub/graedel/AbuzaidDawGraPak17.pdf`, 11 pp.) and read pp. 1–2 & 10–11 — studies ASSP in FPC vs. CPT & `FOS`; does not address `Σ_FO(Z_6)` closure. **CLEARED.**
  3. **`Dawar, Grädel, Lichter (2023)` — `10.1093/logcom/exac058` / `arXiv:2109.07218v2`** (*JLC* `33(5):961–969`, *"Limitations of the invertible-map equivalences"*): downloaded `.tex` and grepped — **0** hits on `Z_6`/composite-ring closure. **CLEARED.**
  4. **`Dawar & Pago (2024)` — `10.1145/3665453.3665459`** (*ACM SIGLOG News* `11(2):35–60`, *"A Logic for P: Are we Nearly There Yet?"*): `search_web` confirms survey article; **full PDF unread (residual)**.
  5. **`Lichter (2021/2023)` — `10.1109/lics52264.2021.9470598` / `10.1145/3572918`** (*LICS'21* / *JACM'23*, *"Separating Rank Logic from Polynomial Time"*): `search_web` confirms focus on separating rank logic from Ptime via `Z_{2^i}` CFI graphs (prime-power modulus, not `Z_6` closure); **full PDF unread (residual)**.
  6. **`Dahan (2025)` — `10.1109/lics65433.2025.00025`** (*LICS'25*, *"Group Order Logic"*): `search_web` titled; `OCv2` `0` citers; **full PDF unread (residual)**.
  7–10. `10.4230/lipics.mfcs.2021.37` (Dawar–Vagnozzi), `10.1007/978-3-662-44522-8_5` (Abu Zaid et al. ICALP'14), `10.1007/978-3-030-84245-1_12` (Escudero–Soria-Vázquez'21) — distinct (also `0` citers for `MFCS'21`).
- **`OCv2` 2nd-hop:** All **10** hop-1 DOIs queried → **45** unique hop-2 identifiers (`7` arXiv IDs + `38` DOIs):
  - All `7` arXiv hop-2 IDs checked directly:
    - `2511.11326` (Dawar–Pago/Hella, *"Arity hierarchies for quantifiers closed under partial polymorphisms"*): `.tex` grepped clean.
    - `2601.18602` (homomorphism counting from sparse graphs), `2407.17947` (tree-like resolution GI), `2407.09097` (affine integer relaxations for CSP), `2308.05693` (game comonads), `2210.07869` (witnessed symmetric choice in FPC), `2006.16039` (game comonads & generalised quantifiers): all abstracts checked, all distinct.
  - Keyword-filtered DOIs (`15` matches): MPC over rings, group isomorphism, classical semirings, plus papers already in hop-1 — **0** hits on `Σ_FO(Z_6)` closure.

---

## 3. Local Dedup & Registry Checks
- **`tools/novelty_grep.py`:** `44` truncated lines across `29/540` files for `"1204.3022" "LMCS-9(4:12)2013" "solvability logic" "Dawar" "Pakusa" "Holm" "rank logic" "Z_6"`. Only notable Dawar hit: `watch/snapshots/watch-1/hexagon_latest_2026-12-23_1616.json` (`HX 2612.06604`, symmetric linear IPS refutations improving Dawar–Grädel–Kullmann–Pago MFCS'25 Thm 16) — unrelated. **0 collisions.**
- **`tools/isitsolved_watch.py query`:** `1204.3022`: `{}`; `Dawar Pakusa`: `{}`; `solvability logic`: `1` unrelated (`IIS-O-5285`); `rank logic`: top 20 of `62 open / 13 report` unrelated.
- **`lefttosolve.com/api/problems?q=...`:** `Dawar`: `0`; `Pakusa`: `0`.
- **`hexagonmath.org/api/v1/works?q=...`:** `1204.3022`: `0`; `Dawar`: `5` hits (`2612.06604` IPS, `2612.03186` CSP without WNU polymorphism — abstract verified distinct, `2612.03139` homomorphism counting, `2612.02874` stable roommates, `2612.01854` claw-free independence).
- **`HAL` (`https://api.archives-ouvertes.fr/search/`):** `"linear equation systems" "Dawar"`: `0`; `"Pakusa" "commutative ring"`: `0`.
- **`Zenodo`:** `1204.3022`: `0`.
- **`Figshare`:** `1204.3022`: `5` unrelated; `Dawar Pakusa`: `0`.
- **`DataCite`:** `1204.3022`: `0`; `"Definability of linear equation systems over groups and rings"`: `TimeoutError` (residual).
- **`GitHub` (`repositories` + `issues`):** `1204.3022`: `0`/`0`.
- **`arXiv API`:** `au:Dawar+AND+all:ring` (`2109.07218v2`, `1204.3022v3`), `au:Pakusa+AND+all:ring` (`1204.3022v3`), `au:Pakusa+AND+all:solvability` (`1503.05423v1`, `1204.3022v3`), `au:Gradel+AND+all:linear+AND+all:equation` (`1503.05423v1`, `1204.3022v3`), `au:Pago+AND+all:linear+AND+all:equation` (`2107.03778v2` CPT/CFI), `au:Dawar+AND+au:Pago` (5 recent 2025–2026 papers on symmetric algebraic circuits / semiring semantics / partial polymorphisms / IPS — unrelated), `Sigma_FO / Z_6 closure` (`0`).
- **`search_web`:** 6 queries covering `1204.3022`, `Grädel–Pakusa 2019`, `Dawar–Pago 2024`, `Abu Zaid et al. 2017`, `Pakusa 2016 PhD thesis`, `Lichter 2021/2023`, `Dahan 2025`. No prior resolution found.

---

## 4. Disclosed Residuals (for Gate 3)
- **Rate-limited / unavailable APIs:** `Semantic Scholar` (`ARXIV:1204.3022`): `HTTP 429` (1 shot, stopped cleanly); `OpenAlex`: skipped (429 holdoff until `~2026-12-24T04:40Z`); `DataCite` title query: `TimeoutError` (`1204.3022` returned `0`); `DBLP`: Anubis PoW.
- **Unread full texts:** `Dawar & Pago (2024)` (*ACM SIGLOG News* `11(2):35–60`, `10.1145/3665453.3665459`), `Pakusa (2016)` PhD thesis (*RWTH Aachen*), `Lichter (2023)` (*JACM*, `10.1145/3572918`), `Dahan (2025)` (*LICS'25*, `10.1109/lics65433.2025.00025`), `Dawar–Vagnozzi (2021)` (`LIPIcs.MFCS.2021.37`), `Atserias–Bulatov–Dawar (2009)` (*TCS* `410:1666–1683`).
- **Note:** `watch-4` is excluded from Gate 3 on this target.
