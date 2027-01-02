# Gate 3 Independent Novelty Receipt — `miyahara-hashimoto-seki-eptcs2013-copy-query-pres`

- **Checker:** `watch-2` (independent of Gate 2; blind to `notes/novelty-g2-*`, `PROOF.md`, `AUDIT.md`)
- **Timestamp (UTC):** `2027-01-02T03:13:08Z` (final thesis check completed `2027-01-02T03:14:05Z`)
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits:** `oa_cr=2` billed (`filter=cites:W2762234852`, `filter=cites:W1970243671`; 4 single-work lookups at `0` cr), **`oa_rem=652`** (observed sequence `655 -> 654 [external watch-3] -> 653 -> 652`). No `search=` or `title_and_abstract.search:` used.
- **Target & Scope:** Weak run-based $n$-ary node query preservation ONLY — undecidable for every fixed $n \ge 1$ for deterministic copying top-down data tree transducers ($\mathrm{DT}^V$), even at copying height $1$, no regular look-ahead, no nondeterminism, and value copying only at the root and dummy leaves (allowing value-erasing and subtree-deleting rules as in the source model). Strong run-based query preservation and proper-output-only $\mathrm{DT}^V$ transducers remain open.
- **Artifact Check:** `verify.py` SHA-256 `a85bf0ccbb9cc7d2a9969fd2c4fe6616b00b7243ee39e0d9cf9e2fac014f4e30` (`23,140` B, matches `TARGET.md` prefix `a85bf0cc`).

## 1. Primary Published Source & Verbatim Verification

- **Venue / VoR:** Kazuki Miyahara, Kenji Hashimoto, and Hiroyuki Seki, *"Node Query Preservation for Deterministic Linear Top-Down Tree Transducers"*, *TTATT 2013*, *EPTCS* **134**, pp. 27–37, `doi:10.4204/EPTCS.134.4` (`arXiv:1311.5572v1`, published `2013-11-21`).
- **Cached VoR PDF:** `tools/.arxiv_cache/pdf/1311.5572.pdf` (`332,615` B, `11` pp., SHA-256 `b77e543b02e4ce169554f5df25f8194d4c2f09f86e5c7d9e5154a1b684c7be40`).
- **License / Copyright:** PDF p. 1 displays `EPTCS 134, 2013, pp. 27–37`, `Creative Commons Attribution License.` (CC-BY).
- **arXiv Metadata (cached `tools/.arxiv_cache/abs/1311.5572.html`):** only `[v1]` present; `jref = EPTCS 134, 2013, pp. 27-37`; `doi = 10.4204/EPTCS.134.4`. No v2+.
- **Errata / Corrigenda / Retraction:** `EPTCS` contents page (`https://cgi.cse.unsw.edu.au/~eptcs/content.cgi?TTATT2013`, `HTTP 200`, `9,599` B) lists the paper cleanly on p. 27 with `0` errata/corrigenda/retraction/addendum notices; OpenAlex `is_retracted=False` on all three works; Crossref `update-to=None` on all three DOIs.
- **Verbatim Quote (PDF p. 10 / EPTCS p. 36, Section 5 "Conclusion" -> "Future Work"):** Confirmed verbatim via `swift` `PDFKit`: *"Our model of tree transformations does not allow copying of elements on trees. Copying elements is one of the fundamental operations for XML, so it would be important to know whether the query preservation problems are decidable or not for a transformation model having a copy operation."*

## 2. Citation Graph & Direct Author Follow-Ups (2-Generation Closure)

| Index / Query | Status | Hits | Details |
| :--- | :---: | :---: | :--- |
| OA `0`-cr `EPTCS.134.4` & `arXiv:1311.5572` | `200` | merged | `W2762234852`, `cbc=1`, `retr=False` (`rem=655`) |
| OA `filter=cites:W2762234852&include_xpac=true&per-page=200` | `200` | `1/1` | Sole citer: `W1970243671` (*IEICE* 2015, `rem=653`) |
| OA `0`-cr `W1970243671` (`10.1587/transinf.2014fcp0014`) | `200` | `cbc=1` | *IEICE Trans. Inf. & Syst.* **E98-D**(3):512–523 (Mar 2015), diamond OA, `retr=False` (`rem=654`) |
| OA `filter=cites:W1970243671&include_xpac=true&per-page=200` | `200` | `1/1` | Sole citer: `W2418870126` (*IEICE* 2016, `rem=652`) |
| OA `0`-cr `10.1587/TRANSINF.2015FOP0007` | `200` | `cbc=0` | `W2418870126`, *IEICE Trans. Inf. & Syst.* **E99-D**(6):1410–1419 (Jun 2016), diamond OA, `retr=False` (`rem=654`) |
| Crossref `10.4204/EPTCS.134.4` | `200` | `1` | `is-referenced-by-count=1`, `update-to=None`, `relation={}` |
| Crossref `10.1587/transinf.2014fcp0014` | `200` | `1` | `is-referenced-by-count=1`, `update-to=None`, `license=None` |
| Crossref `10.1587/transinf.2015fop0007` | `200` | `0` | `is-referenced-by-count=0`, `update-to=None` |
| OCv2 `EPTCS.134.4` | `200` | `1` | `doi:10.1587/transinf.2014fcp0014` (`W1970243671`) |
| OCv2 `2014fcp0014` | `200` | `1` | `doi:10.1587/transinf.2015fop0007` (`W2418870126`) |
| OCv2 `2015fop0007` | `200` | `0` | empty |
| S2 `ARXIV:1311.5572` & `DOI:10.4204/EPTCS.134.4` | `200` | `1` | `2015fop0007` (Miyahara–Hashimoto–Seki 2016, `CorpusId: 41276182`) |
| S2 `DOI:10.1587/transinf.2014fcp0014` | `404` | — | Not indexed in S2 |
| S2 `DOI:10.1587/transinf.2015fop0007` | `200` | `0` | `cc=0`, `cits=[]` |
| HAL (`Miyahara`/`Hashimoto`, `query preservation`, `Miyahara`/`Seki`) | `200` | `0` | `0` relevant hits (`225` noisy `Seki` hits) |
| Zenodo (`"node query preservation"`, `"query preservation" "data tree"`, `"Miyahara" "Hashimoto"`) | `200` | `0` | `0` exact; `87` / `3065` unrelated ecological/biology/agent hits |

### Full-Text PDFKit Inspection of All Follow-Ups & Author Dissertation

1. **Journal version — *IEICE Trans. Inf. & Syst.* E98-D(3):512–523 (Mar 2015):** Downloaded from J-STAGE (`580,872` B, `12` pp., SHA-256 `361215169b580b87a5c06e9afab1ba970ad3f78217c8b8635ae70ef0419d665f`; copyright IEICE 2015, diamond OA on J-STAGE). Extracted `58,658` chars via `swift` `PDFKit`. Extends decidability to non-copying functional extended linear top-down data tree transducers with regular look-ahead (`fu-ELT^V_R`, Thm. 7). Section 8 ("Conclusion and Future Work", pp. 522–523) repeats the exact open problem verbatim (with "trees" for "XML"): *"Our model of tree transformations does not allow copying of elements on trees... whether the query preservation problems are decidable or not for a transformation model having a copy operation."* **CLEAR.**
2. **Follow-up — *IEICE Trans. Inf. & Syst.* E99-D(6):1410–1419 (Jun 2016):** Downloaded from J-STAGE (`445,199` B, `10` pp., SHA-256 `5be822a2689fd842415182dc6c0b5d8ec53886f273e9b8e3e602bd9a134d6930`; copyright IEICE 2016, diamond OA on J-STAGE). Extracted `54,155` chars via `swift` `PDFKit`. Studies **tree-to-tree** universal/existential query rewriting (`q = v ∘ q'`) for nondeterministic ranked-tree views without data values, citing Benedikt–Engelfriet–Maneth (*MFCS 2013*, LNCS 8087, pp. 146–158) for undecidability when a view can copy once at each root (p. 2). Does NOT treat weak run-based $n$-ary node query preservation over data trees. **CLEAR.**
3. **Author PhD Dissertation — K. Miyahara, *"Query Preservation for Tree-Structured Data"* (NAIST, Mar 14, 2016, `hdl.handle.net/10061/10611`, `naist.repo.nii.ac.jp/records/10800`):** Discovered via `https://kmiya.github.io/` (also confirms no post-2016 tree-transducer papers by Miyahara; sole later item is a 2020 Japanese trade note on AI training data). Downloaded both `R012371.pdf` (`1,133,922` B, `75` pp., SHA-256 `da424349641857f56142df9410a0ed48b92c16317305af83174ae54efb085e29`, `138,387` chars) and `R012410.pdf` (`191,354` B, `2` pp., Japanese abstract, SHA-256 `890f3c3d1c82af74af7a0c91dfb44a00cc01e95e0b1ab7bf714c389b16c71be9`, `2,627` chars). All `16` `copy*` occurrences scanned. Chapter 4 (p. 58 / PDF p. 68) **explicitly keeps the target problem open while distinguishing Benedikt–Engelfriet–Maneth Thm. 5**: *"We would like to know whether the weak and strong query preservation problems are decidable or not for a transduction model having a copy operation, because copying elements is one of the fundamental operations for trees. Note that, as mentioned in Chapter 2, (universal and existential) query preservation problem is undecidable for the case when a view and a query are realized by tree transducers and the view can copy."* **CLEAR — confirms distinctness from prior determinacy work.**

## 3. Broad Non-Citing Literature & Local Watch Checks

- **Web searches (8 queries, 2013–2027):** Checked `"query preservation" "tree transducer" copying`, `"node query preservation" "data tree" OR DT^V OR DLT^V`, `"query rewriting" "copying" "tree transducer" undecidable 2015..2026`, `"copying tree transducers" determinacy undecidable`, Benedikt–Engelfriet–Maneth (*MFCS 2013* / *JCSS 2017*), Miyahara–Hashimoto–Seki `2014..2026`, `"run-based" "query" "tree transducer" copying`, and `kmiya.github.io` / Miyahara PhD thesis.
- **Key Distinction Verified:** Benedikt, Engelfriet, and Maneth (*MFCS 2013*, Thm. 5; *JCSS* **2017**) prove **exact tree-to-tree determinacy / rewriting** (`q = f ∘ v` for `q ∈ id`, ranked trees without data values, no weak inclusion semantics) is undecidable for total copy-once deterministic top-down tree transducers. That does NOT settle **weak run-based $n$-ary node query preservation** (`Q(t) ⊆ Q'(Tr(t))` over data-value tuples), as explicitly noted in Miyahara's 2016 PhD thesis Ch. 4 p. 58. No post-2013 paper solving weak run-based node query preservation for copying $\mathrm{DT}^V$ was found.
- **Local Deduplication & Watch Artifacts:** `RESULTS.md` = `0`; `targets/` = `0`; sibling read-only `../open-conjectures` = `0`; `watch/snapshots/` = `0`; `IIS` (`Miyahara`, `1311.5572`, `EPTCS.134.4`) = `0/0/0`; `eulersolve.org` reachable (`HTTP 200`, `41,050` B); `watch/` grep returned only `watch/logs/watch-1.md` (prior G2 log entry).

## 4. Residuals & Unchecked Channels

- **Not bypassed / not indexed:** `export.arxiv.org` skipped due to prior `HTTP 429` (`abs/1311.5572.html` checked from cache only); `S2` returned `404` for `10.1587/transinf.2014fcp0014` (covered directly via OpenAlex, Crossref, OCv2, and full J-STAGE PDF); `dblp` Anubis JS PoW skipped; `MathSciNet`/paywalled *JCSS* 2017 full text not fetched (Benedikt–Engelfriet–Maneth Thm. 5 statement directly confirmed via Miyahara 2016 PhD thesis Ch. 2 Thm. 6 & Ch. 4 p. 58).
- **Unfetched minor workshop talk:** `IEICE SIGSS` March 2016 (`http://www.ieice.org/ken/paper/20160310cbgr/eng/`, *"On the Query Preservation for Nondeterministic Tree Transducers"*) is superseded by *IEICE* E99-D(6) (June 2016), which was read in full.
- **Overall Assessment:** No prior resolution, no retraction, no errata, scope matches verbatim open problem with explicit distinction from tree-to-tree determinacy. **`G3_PASS`.**
