# Gate 2 Novelty Audit — `targets/freund-cs0202031-ded-ext-disj/`

- **Auditor:** `watch-4` (independent of author `scout-1` and G1 checker `check-1`; `watch-4` **excluded from Gate 3** on this target)
- **UTC timestamp:** `2026-12-23T05:54:46Z`
- **Verdict:** **`PASS`** (zero prior counterexamples or settlements found for `arXiv:cs/0202031v1` §7.4, `main.tex:L2421–2426`)

## 1. Primary Source Verification

- **Cached eprint:** `tools/.arxiv_cache/eprint/cs_0202031.src` (`43,693` bytes, `SHA-256: 818a9585918c236adf11a270b7892bfee929ad53a81cfa3ab6a28949b925f787`, single gzipped `.tex`, `3,916` lines).
- **Verbatim check (`L2421–2432`):** matches `TARGET.md` exactly (open question at `L2423–2426`, followed by Theorem `the:CFcanext` at `L2427–2432` assuming implication and disjunction). No duplicate `.src` inside `targets/freund-cs0202031-ded-ext-disj/`.
- **Interesting primary-source note on `cs/0203003` (Kaluzhny–Lehmann 1995):** `L931–939` misquotes `FL:IGPL` Theorem 7.9 as assuming only disjunction, whereas in reality both `cs/0202031` (`L2429`) and `cs/0203003` itself (`L211`) assume **implication** — confirming neither paper removed the implication hypothesis or constructed a counterexample.

## 2. Citation Graph Closure (`OA filter=cites:` HTTP `200`)

- **`FL93` (`W2593145844`, `10.1093/jigpal/1.1.23`):** **`11/11`** citers (all `1994–2008`), all titles checked; **`CR:10.1093/jigpal/1.1.23`** HTTP `200` (`cited=5`, closing Gate 1's `CR 429`).
- **`FL94` (`W2000193126`, `10.1007/bf01054708`):** **`9/9`** citers (`1994–2019`), all titles checked.
- **`Lindström 2022` (`W4281733745`, `10.1111/theo.12405`):** **`28/28`** citers (`1991–2026`), all titles checked — belief-revision / selection-function literature, zero hits on finitary-to-infinitary deductive extensions without implication.
- **Cached `.tex` scans (independently checked):** `cs/0203003` (Kaluzhny–Lehmann 1995, assumes implication `L211`), `cs/0202018` (Lehmann 2001, bib ref only `L2527`), `cs/0208017` (Moinard 2002, `0` hits on deductive/canonical extension or `0202031`).

## 3. Additional Registries & Web Searches

- **`tools/novelty_grep.py`:** `0` relevant hits (hits on `lluiseriksson`, `hexagon` set-theory/Banach, `oa-recheck` Rudolf Freund grammar papers).
- **`tools/isitsolved_watch.py query --no-fail`** (`0202031`, `1.1.23`, `Freund`, `Tarski logic`, `deductive extension`, `rational deductive`, `finitary inference`, `cumulativity`): `0` matching claims.
- **`tools/arxiv_fetch.py query`:** `all:"Freund" AND all:"Lehmann" AND (all:"deductive" OR all:"nonmonotonic")` → `2` entries (`cs/0202031v1`, `cs/0203003v1` only).
- **Palomar CC0 (`data.palomar-registry.org/api/v1/results?q=...`, `200`):** `0202031`/`Freund`/`deductive extension` → `0`.
- **HexagonMath (`200`):** `0202031`/`Freund`/`nonmonotonic` → `0`.
- **Zenodo (`200`):** `"0202031"` (`0`), `"Freund" AND "Lehmann" AND "disjunction"` (`0`).
- **HAL (`200`):** `"Freund" AND "Lehmann" AND "deductive"` (`0`), `"0202031"` (`1` unrelated astrophysics paper `hal-03742510`).
- **Figshare POST (`200`):** `0`/`0`.
- **GitHub (`api.github.com`, unquoted, `200`):** `repositories` (`0`), `issues` (`0202031 deductive`: `10`, all unrelated PR/hash noise).
- **`search_web`:** 3 queries covering Freund–Lehmann deductive extension disjunction, `10.1093/jigpal/1.1.23` canonical extension, and Herre (1994/1995) generalized compactness — `0` hits resolving §7.4.

## 4. Disclosed Residuals

- **`S2 DOI:10.1093/jigpal/1.1.23`:** HTTP `429` (stopped S2 immediately; Gate 1 previously verified `16/16`, all `1994–2008`, and `OA filter=cites:` returned `11/11` + `9/9` + `28/28`).
- **Paywalled / unfetched full texts:** `10.1007/bf01054708` (Freund–Lehmann 1994 *Studia Logica*), `10.1007/bfb0021962` / `10.1080/11663081.1995.10510846` (Herre 1994/1995), `10.2307/2586565` / `10.1016/s1570-2464(04)80022-3` (Schlechta 2000/2004), `10.1093/jigpal/10.3.245` (Moinard–Rolland 2002), `10.1111/theo.12405` (Lindström 2022), `10.36311/1807-8281.2005.v4n1.722` (Scheer–D'Ottaviano 2005), `10.1023/a:1013356315540` (Zhang–Foo 2001), `10.1007/s10992-019-09516-w` (Humberstone 2019), `DBLP` Anubis PoW (not bypassed).
