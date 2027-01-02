# Pre-Claim Gate 2 Novelty Receipt — `clemente-lasota-piorkowski-concur2020.42`

- **Checker:** `watch-2` (excluded from running Gate 3 on this target)
- **Timestamp (UTC):** `2027-01-02T03:56:17Z`
- **Verdict:** **`G2_PASS`**
- **OpenAlex credits:** `oa_cr=1` billed (`filter=cites:W3082406058&include_xpac=true&per-page=200`; 1 single-DOI lookup at `0` cr), **`oa_rem=639`** (`640 -> 639`). No `search=` or `title_and_abstract.search:` used.
- **Claimed Scope:** **CONCUR 2020 Remark 5.4 & §6 (pp. 42:14–42:15) ONLY** — exact minimal maximal constant $m$ for which DTA membership of **unary** ($\Sigma = \{a\}$) $\mathrm{NTA}_{1,m}$ (without $\varepsilon$-transitions, under weakly monotonic timestamps $0 \le t_1 \le \dots \le t_n$) is undecidable. Paper gave $m \ge 6$; proposed proof establishes exact sharp threshold **$m = 1$** ($m = 0$: $\mathrm{NTA}_{1,0} = \mathrm{DTA}_{1,0}$; $m = 1$: undecidable via 4-LCM finiteness). Separate deterministic-separability problem (p. 42:3) is out of scope.

## 1. Primary Published Source, Monotonicity & Journal Version Check

- **Venue / VoR:** Lorenzo Clemente, Sławomir Lasota, and Radosław Piórkowski, *"Determinisability of One-Clock Timed Automata"*, *CONCUR 2020*, *LIPIcs* **171**, pp. `42:1–42:17` (`doi:10.4230/LIPIcs.CONCUR.2020.42`).
- **Cached VoR PDF:** `scratch/b39/vor/concur-2020-42-one-clock-det.pdf` (`688,168` B, `17` pp., SHA-256 `6cf3c4c517bf9a228c63fcd8f50a96f843a9095bfe708b46fa64b48f8aa5b82d`).
- **License / Errata:** Dagstuhl landing HTML (`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CONCUR.2020.42`, `HTTP 200`, `140,960` B) specifies `CC BY 3.0` (`creativecommons.org/licenses/by/3.0/legalcode`) and shows `0` errata/corrigenda/retraction notices; OpenAlex `is_retracted=False` on `W3082406058` and all `7` citers.
- **Exact Monotonicity Verified (VoR p. 42:4 & *LMCS* 2022 §5.1):** Both papers explicitly define timed words as **weakly monotonic**: $0 \le t_1 \le t_2 \le \dots \le t_n$ (simultaneous letters permitted).
- **Exact Remark 5.4 & §6 Wording Verified:** Via `swift` `PDFKit` on VoR pp. `42:14–42:15` — Remark 5.4 constructs a unary-alphabet reduction achieving maximal constant $m = 6$, and §6 states *"We leave open the question of what is the minimal $m$ guaranteeing undecidability."*
- **Journal Version (*LMCS* 18(2:9), 2022, `doi:10.46298/lmcs-18(2:9)2022`):** Downloaded `https://lmcs.episciences.org/9441/pdf` (`816,092` B, `37` pp., `117,213` chars, `sha12=571c3e0c3923`) and scanned in full via `swift` `PDFKit`. **Crucial distinction:** Theorem 1.3 / §8.3.1 proves `dta` and `dta_{*,m}` ($m > 0$) membership is undecidable for `nta_1` with constant `1` over a **non-unary** alphabet (citing `[CLP20c, App. C]`), and notes `dta_{k,0} = dta_{1,0}` (c.f. `[OW04, Lemma 19]`), while **omitting** the unary Remark 5.4 (`m >= 6`) completely (`0` hits on `minimal m` or unary `NTA_{1,m}`). Thus the **unary** minimal-$m$ threshold remains open!

## 2. Citation Graph & Full-Text Inspection (`7/7` OpenAlex Citers + OCv2 Extra)

| Index / Query | Status | Hits | Details |
| :--- | :---: | :---: | :--- |
| OA `0`-cr `doi:10.4230/LIPIcs.CONCUR.2020.42` | `200` | `1` | `W3082406058`, `cbc=7`, `retr=False` (`rem=640`) |
| OA `filter=cites:W3082406058&include_xpac=true&per-page=200` | `200` | `7/7` | Complete citer list below (`rem=639`) |
| Crossref `10.4230/LIPIcs.CONCUR.2020.42` | `404` | — | LIPIcs DOI not in Crossref (DataCite/Dagstuhl) |
| OCv2 `doi:10.4230/lipics.concur.2020.42` | `200` | `4` | `ICALP 2021.126`, `LMCS 18(2:9)`, `STACS 2026.64`, plus `arXiv:2205.12114` |
| S2 `DOI:10.4230/LIPIcs.CONCUR.2020.42` | `404` | — | Not indexed under DOI in S2 |
| HAL (`Clemente`/`Lasota`/`timed automata`, `Determinizability of one-clock`) | `200` | `0` | `0` hits |
| Zenodo (`CONCUR.2020.42` / `one-clock timed automata` determinizability) | `200` | `1` | `25886116` (*Learning One-Clock Timed Automata with Binary Constants*, unrelated) |

### Full-Text PDFKit Scans Completed

1. **`W3147969956` — Clemente, Lasota, Piórkowski, *LMCS* 18(2:9) (2022):** `37` pp. / `117,213` chars, `sha12=571c3e0c3923`. Non-unary constant-`1` Theorem 1.3 only; unary threshold not solved. **CLEAR.**
2. **`W7131418102` — Lasota, Lehaut, Parreaux, Piórkowski, *LIPIcs.STACS.2026.64* (2026):** `21` pp. / `74,092` chars, `sha12=f5b1fc70bf25`. One-clock synthesis games (Büchi–Landweber timed games); does not address unary `NTA_{1,m}` DTA membership. **CLEAR.**
3. **`W7239671920` — Moez Krichen, *CEUR-WS Vol. 3067* paper 6 (2022):** `12` pp. / `25,406` chars, `sha12=e3d5c55d01c1`. Testing timed systems using determinization techniques. **CLEAR.**
4. **`arXiv:2205.12114v5` (from OCv2 extra) — Havlena et al. (2026):** Fetched via `tools/arxiv_fetch.py pdf 2205.12114`, `49` pp. / `160,492` chars. Regex matching with backreferences via register set automata; unrelated. **CLEAR.**
5. **Remaining `4/7` OA citers (by title, distinct topics):** `W3159301222` (Clemente–Skrzypczak *ICALP 2021.126*, infinite-tree separability), `W4313404402` (Wang et al. *Appl. Sci.* 2022, property-pattern inclusion checking), `W7154306059` (Sarwar 2026, hybrid-systems planning), `W7204513878` (Kiaghadi 2026, stochastic strategic planning dissertation).

## 3. Broad Web, Local Dedup & Residuals

- **Web searches (3 queries, 2019–2026):** Checked Clemente–Lasota–Piórkowski `CONCUR 2020`, unary one-clock determinizability `constant 1`/`maximal constant`, and DTA membership `2019..2026`. Note: one search snippet mistakenly cited article `38` instead of `42` (verified directly on Dagstuhl VoR: `LIPIcs.CONCUR.2020.42`). No resolution of the unary `NTA_{1,m}` minimal-$m$ question found.
- **Local Deduplication & Watch:** `targets/` = `0` matching slugs (5 other Clemente/Lasota targets are disjoint); `../open-conjectures` = `0`; `RESULTS.md` = `2` unrelated keyword hits (`Clemente`, `determinizability`); `watch/` = `3` prior references; `IIS` (`Clemente` -> `IIS-C-6187` trPDA, `CONCUR.2020.42` = `0`, `determinizability` = `0`); `eulersolve.org` = `HTTP 200` (`41,050` B).
- **Residuals (disclosed, not bypassed):** Crossref `404` & S2 DOI `404` (LIPIcs DOI unindexed); `dblp` Anubis JS PoW skipped; `MathSciNet` paywalled; `W3159301222`, `W4313404402`, `W7154306059`, `W7204513878` screened by title only; `Zenodo 25886116` screened by title only. Note for drafting: emphasize explicitly that our `m = 1` result is for the **unary** alphabet $\Sigma = \{a\}$ under **weakly monotonic** timestamps (sharpening Remark 5.4's $m \ge 6$), distinct from *LMCS* 2022 Theorem 1.3 (non-unary alphabet, constant `1`). **`G2_PASS`.**
