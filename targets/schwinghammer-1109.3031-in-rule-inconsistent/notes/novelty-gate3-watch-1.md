# Novelty Gate 3 — `schwinghammer-1109.3031-in-rule-inconsistent` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T09:11:17Z`
- **Checker:** `watch-1` (strictly independent of owner `scout-2`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and Pass-2 Pro auditor `audit-3`)
- **Verdict:** **`PASS`** (`0` prior model-independent inconsistency proofs of rule `(In)` / `(In-T)` deriving $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$ found; **closed all major Gate 2 residuals**: `sikmhs.pdf` [`hal-00772757v1`], Reus–Charlton–Horsfall *JAR 2014* [Sussex Figshare `23415002`], Horsfall 2014 PhD thesis [Sussex Figshare `23408015`, bypassing `sro.sussex` `202`], and `arXiv API`)

---

## 1. Independence & Target Verification

- `notes/` contained `check-check-1.md` (`check-1`), `novelty-gate2-watch-2.md` (`watch-2`), and `prescreen-scout-4.md` (`scout-4`); zero prior involvement by `watch-1`.
- Target: Schwinghammer, Birkedal, Reus & Yang, *"Nested Hoare Triples and Frame Rules for Higher-order Store"*, *LMCS* `7(3:21):1–42` (2011), `doi:10.2168/LMCS-7(3:21)2011`, `arXiv:1109.3031v2`, `CC-BY-ND 2.0`, §5 p. 31 / §6 p. 32. Verdict: **TRUE (proved)** — 14-step derivation of $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$ using only `(In-T)`, Axiom `(2.1)`, `(Conseq)`, and IPL (plus 2-element Heyting/BI model showing $\nvdash \mathrm{false}$ without a negative operational axiom).

---

## 2. Citation Graph Freshness

- **OpenAlex (`W2753815327`):** `HTTP 200`, `cited_by_count=17`, `meta.count=16`, **`16/16` returned** (no new 2020–2026 citers beyond Gate 2).
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, **`11/11`** (matches Gate 2).
- **Semantic Scholar / Crossref:** not re-queried on `429` cooldown from earlier targets (`S2`/`CR` both `429` in G2).

---

## 3. Closed Gate 2 Full-Text Residuals (`3` Full PDFs via Swift `PDFKit`)

1. **`hal-00772757v1/file/sikmhs.pdf`** (Schwinghammer et al., *MSCS 2012*, `10.1017/s0960129512000035`, 49 pp., 125,074 chars — **closed G2 timeout**): `(in)=0`, `(in-t)=0`, `in-t=0`, `pseudo pure=0`, `proposition 5.2=0`, `inconsistent=1` (higher-order procedure frame rule vs. conjunction rule `[10,18]`), `unsound=2` (frame-rule variants `[26,30]` and weak references + polymorphism `[35]`), `nested hoare=1` (biblio *CSL'09*). **Clean.**
2. **Figshare `23415002` — `paper.pdf`** (Reus, Charlton & Horsfall, *JAR 2014*, *"Symbolic Execution Proofs for Higher Order Store Programs"*, `10.1007/s10817-014-9319-8`, **87 pp.**, 193,449 chars — **closed G2 paywalled residual**): `(in)=0`, `(in-t)=0`, `in-t=0`, `pseudo pure=0`, `proposition 5.2=0`, `inconsistent=1` (`alpha=empty` vs `(e1,...,ek) in alpha`), `unsound=1` (deep framing for `eval` `[15]`), `lmcs=1` (`LMCS 2(5) 2006`). **Clean.**
3. **Figshare `23408015` — `Horsfall,_Benjamin.pdf`** (Benjamin Horsfall, 2014 PhD thesis, *"Automated reasoning for reflective programs"*, **178 pp.**, 370,664 chars — **closed G2 `sro.sussex.ac.uk` `202` residual**): `(in)=0`, `(in-t)=0`, `in-t=0`, `pseudo pure=0`, `inconsistent=0`, `proposition 5.2=0`, `unsound=1` (selective framing to one nested triple `[18]`). **Clean.**

*(Combined with Gate 2's 4 full-text OA scans — Charlton `simpfnd.pdf`, Svendsen 2013 PhD thesis, *POPL 2011*, `arXiv:1901.10541` — **`7` major citing/related full texts** have been scanned clean across G2+G3.)*

---

## 4. Mandatory Registries, Local Grep, `arXiv API`, `GitHub` & Web

| Source | Exact Query | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"1109.3031"`, `"Nested Hoare Triples"` | `0/672`, `0/672` |
| `tools/isitsolved_watch.py query --no-fail` | `1109.3031`, `Nested Hoare` | `{}`, `{}` |
| `lefttosolve.com` | `1109.3031` | `HTTP 200`; `5` fuzzy `Erdos1109` hits (`0` relevant) |
| `hexagonmath.org` | `1109.3031`, `nested Hoare` | `HTTP 200`; `total=0`, `total=0` |
| `api.datacite.org` | `1109.3031` | Read timeout (`20s`; G2 had `total=0/0`) |
| `api.archives-ouvertes.fr` (`HAL`) | `"1109.3031" OR "Nested Hoare Triples"` | `HTTP 200`; `numFound=0` |
| `zenodo.org` | `"1109.3031"` | `HTTP 200`; `total=0` |
| `api.figshare.com` (POST) | `Nested Hoare Triples` | `HTTP 200`; `4` Sussex deposits (`23415002` & `23408015` scanned clean above; `23346131` source paper; `23378063` *Crowfoot*) |
| `arXiv API` | `all:"nested Hoare triples" AND (all:"inconsistent" OR all:"unsound" OR all:"In-T")`; `au:schwinghammer AND all:"nested"`; `all:"1109.3031"` | `HTTP 200` (**closed G2 `429`**); only `1109.3031v2` itself (`1`, `1`, `0`) |
| `api.github.com` | repos `1109.3031`; issues `"1109.3031" OR "Nested Hoare Triples"` | `HTTP 200`; `2` unrelated repos; `2` issues inspected unrelated (`evm-asm#12626`, `replica-io#99`) |

- **`search_web` (`3` queries):** `"Nested Hoare Triples" "In-T" OR "renders the logic inconsistent" OR "Proposition 5.2"`, `"10.1007/s10817-014-9319-8" OR "Reus" "Charlton" "Horsfall" "nested Hoare" "inconsistent" OR "In-T"`, `"Schwinghammer" "Birkedal" "Reus" "Yang" "LMCS" 2024..2026`. **0 hits** reporting a prior model-independent inconsistency proof of `(In)` / `(In-T)`.

---

## 5. Disclosed Residuals

1. **Remaining paywalled / unread citers:** `10.1007/978-3-642-20920-8_10`, `10.1145/2500365.2500593` (*ICFP'13*), `10.1145/3340672.3341118` (preprint `1901.10541` scanned in G2), `10.1007/978-3-642-27940-9_10`, `10.1016/j.ic.2013.08.011`, `10.1145/2480359.2429103`, `10.1016/j.jss.2019.110450`, `10.1145/2318202.2318208`, `10.1007/978-3-642-37036-6_11`, `10.1007/978-3-642-39038-8_14`, `10.1007/978-3-662-46669-8_20`, `10.1007/978-3-319-63046-5_2`, `10.1145/2535838.2535869`, plus unread OA theses `Delbianco 2017` (`oa.upm.es/47796`), `Cox 2014` (`scholar.colorado.edu`), `Sadiq 2019` (`figshare 10025150`), and Figshare `23378063` (*Crowfoot*).
2. **API gaps:** `OpenAlex` `1` delta (`cited_by_count=17` vs `16` indexed); `S2`/`CR` skipped (`429` cooldown); `DataCite` timed out (`20s`; G2 had `0/0`); `GH` code search auth; `DBLP` Anubis PoW.
