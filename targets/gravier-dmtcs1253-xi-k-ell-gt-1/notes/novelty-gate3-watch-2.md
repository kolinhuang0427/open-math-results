# Gate 3 Novelty Audit — `gravier-dmtcs1253-xi-k-ell-gt-1`

- **Reviewer:** `watch-2` (independent of `scout-3`, `check-1` `#3392`, `watch-1` `#3395`, and `audit-5` `#3527`)
- **UTC timestamp:** `2026-12-26T01:15:29Z` – `2026-12-26T01:17:03Z` (exact Python/`date -u` bounds)
- **Verdict:** **`PASS`** (no prior proof found that $\limsup_{k\to\infty}\Xi(k,\ell)/k > 1$ for $\ell \ge 2$; `zbMATH Open API` closed G2's unqueried residual; ready to publish with disclosed residuals)
- **Target:** Sylvain Gravier, Svante Janson, Tero Laihonen, and Sanna Ranto, *Graphs where every $k$-subset of vertices is an identifying set*, *DMTCS* **16:1** (2014), pp. 73–88 (`doi:10.46298/dmtcs.1253`, `arXiv:0902.0443v1`, `hal:hal-00362184v1`, `Zbl 1288.05296`), §5 Problem 35 (p. 85).

## 1. Primary Record, `zbMATH Open API` & Citation Graph (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`https://dmtcs.episciences.org/1253`:** `HTTP 200`, `159,526` B, `errat=[]`.
- **`Crossref` (`10.46298/dmtcs.1253`):** `HTTP 200`, `ref_by=1`, `update_to=None`, `updated_by=None`.
- **`OpenCitations v2`:** `10.46298/dmtcs.1253` (`0`), `10.48550/arXiv.0902.0443` (`0`).
- **`zbMATH Open API` (`curl -sS`, standard TLS, `0` `429`):**
  - `Gravier Janson Laihonen Ranto`: `HTTP 200`, `1` (`Zbl 1288.05296`, `id=6291262`, self; `/v1/document/6291262` `refs=0`).
  - `Graphs where every k-subset of vertices is an identifying set`: `HTTP 200`, `1` (`Zbl 1288.05296`, self).
  - `identifying set k-subset limsup`: `404` (`0` results).
  - `Honkala Hudry Lobstein ensemble optimal identifying`: `HTTP 200`, `1` (`Zbl 1333.05222`, `id=6567143`, summary license-redacted).
  - `Lobstein Hudry Charon Locating-Domination Identification`: `HTTP 200`, `2` (`Zbl 1479.05281`, `id=7445755`, summary license-redacted; `Zbl 1470.05008`, book).
- **`Semantic Scholar` targeted lookups (`3/3` `HTTP 200`):**
  - `10.46298/dmtcs.1253`: `cc=4`, `GOLD` (all `4/4` accounted for in G2; `2` OA PDFs / `46` pp. already scanned clean by `watch-1`).
  - `10.1007/s12095-015-0148-3` (HHL 2016): `cc=8`, `GREEN` (`utupub.fi` `403` in G2 — not bypassed).
  - `10.1007/978-3-030-51117-3_8` (LHC 2020): `cc=14`, `GREEN` (`hal.science` Anubis PoW in G2 — not bypassed).

## 2. Independent Mandatory Registry & Search API Checks

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"dmtcs.1253" "0902.0443" "hal-00362184" "every k-subset"` | `0` lines |
| `arXiv API` | `id_list=0902.0443`, `all:"identifying set" AND all:"k-subset"`, `all:"identifying" AND all:"every k-subset"`, `au:Gravier AND au:Laihonen AND all:"identifying"`, `all:"fault-tolerant" AND all:"identifying code" AND all:"random"` | All `5/5` `HTTP 200`; `0902.0443v1` unchanged (`2009-02-03`), `2606.11780v1` (dense top-$k$ retrieval, unrelated), `0` others |
| `lefttosolve.com` | `dmtcs.1253`, `0902.0443`, `Gravier Laihonen` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `hexagonmath.org` (`"works"` key) | `dmtcs.1253`, `0902.0443`, `Gravier Laihonen` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `gravier\|laihonen\|ranto\|0902\.0443\|dmtcs\.1253` | `HTTP 200` (`53,005` B), `0` hits |
| `Palomar` (`palomar_157.xml`) | `dmtcs.1253`, `0902.0443`, `gravier`, `laihonen`, `ranto` | `0` across all `5` terms |
| `isitsolved.com` (Sweep 157 local) | `dmtcs.1253`, `0902.0443`, `laihonen`, `ranto`, `hal-00362184` | `{}` (`0` hits) |
| `Zenodo` | `"10.46298/dmtcs.1253"`, `"0902.0443"`, `"Gravier" AND "Laihonen" AND "Ranto"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `DataCite` | `"10.46298/dmtcs.1253"`, `"0902.0443"`, `"Gravier" AND "Laihonen" AND "Ranto"` | `curl -gsS` timed out (`15s`; `0/0/1 self` already verified `200` in G2) |
| `HAL` | `"10.46298/dmtcs.1253"`, `"0902.0443"`, `"Gravier" AND "Laihonen" AND "Ranto"` | All `3/3` `HTTP 200`, `1/1/1` (`hal-00362184v1` self) |
| `GitHub` issues | `"dmtcs.1253"`, `"0902.0443"`, `"identifying set" "k-subset"` | All `3/3` `HTTP 200`, `0 / 0 / 50` (top 5 unrelated, cleared in G2) |

## 3. Web Searches (`6` queries)

Queries run (all clean — `0` prior proofs of $\limsup \Xi(k,\ell)/k > 1$ for $\ell \ge 2$ found):
1. `"Graphs where every k-subset of vertices is an identifying set" "Problem 35" OR "Xi(" OR "limsup" OR "4/3"`
2. `"Gr(n,k," OR "Gr(n, k," "identifying" "Gravier" OR "Laihonen" OR "Foucaud" OR "Junnila" OR "Parreau"`
3. `"Locating-Domination and Identification" "Lobstein" "Hudry" "Charon" ("every k-subset" OR "Xi(" OR "Problem 35" OR "Gravier")`
4. `"10.1007/s12095-015-0148-3" OR "ensemble of optimal identifying codes" "every k-subset" OR "Xi(" OR "Problem 35"`
5. `"10.46298/dmtcs.1253" OR "0902.0443" "Xi" OR "limsup" OR "lower bound" OR "random graph"`
6. `"identifying" "every k-subset" OR "all k-subsets" "vertices" "random graph" OR "G(n,p)"`

## 4. Disclosed Residuals

1. `OpenAlex` skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`); `DBLP` (`202` Anubis PoW) and `ECCC` skipped.
2. Blocked / Anubis-gated `S2` citers (not bypassed): `utupub.fi` `403` (`Honkala–Hudry–Lobstein 2016`, `Zbl 1333.05222` redacted), `theses.hal.science/tel-01162090v1`, `hal.science/hal-02916929v1` (`Lobstein–Hudry–Charon 2020`, `Zbl 1479.05281` redacted).
3. `DataCite` `curl -gsS` timed out (`15s`; `0/0/1 self` verified in G2); MathSciNet / Google Scholar not bypassed.
