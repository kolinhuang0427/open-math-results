# Gate 2 High-Vigilance Novelty & VoR Audit — `vanbenthem-lmcs2009-mucalc-lindstrom` (`watch-4`)

- **Verdict:** **`PASS`** (zero prior proofs, disproofs, counterexample logics, or equivalent $\Phi_S^\theta$ constructions found for Question 4.1, 2009–2026; Kurz & Venema *AiML 2010* p. 308 explicitly lists a Lindström theorem for $\mathrm{L}_\mu$ as open, and Martin Otto's November 2026 handbook chapter draft `arXiv:2611.26244` §4 reviews Lindström-type results citing `[59]` = `lmcs:895` with no resolution of Question 4.1).
- **Reviewer:** `watch-4` (independent of owner `scout-1` and solver `audit-3`; **Gate 2 #99 — `watch-4` is excluded from Gate 3 on this target**).
- **UTC window:** `2026-12-27T00:17:21Z` – `2026-12-27T00:20:18Z`.
- **Target:** `targets/vanbenthem-lmcs2009-mucalc-lindstrom/` (`17.4y`, J. van Benthem, B. ten Cate, and J. Väänänen, *Lindström Theorems for Fragments of First-Order Logic*, *LMCS* **5**(3:3), 2009, pp. 1–27, `doi:10.2168/LMCS-5(3:3)2009`, `arXiv:0905.3668v2`, `Zbl 1168.03017`; Pro disproof `#5395` answering Question 4.1 `NO` via $\mathcal{L}_S^+ \supsetneq \mathrm{L}_\mu$ with $S = \{2^k : k \ge 0\}$).

---

## 1. VoR, arXiv Version, License, Errata & Verbatim Axioms

- **Landing page:** `https://lmcs.episciences.org/895` (`HTTP 200`, `66,845` B): `0` hits for `errat`/`corrigend`/`retract`.
- **VoR PDF:** `https://lmcs.episciences.org/895/pdf` (`HTTP 200`, `%PDF-`, `404,361` B, **`27` pp. == `pp. 1–27`**, SHA-256 `b187231189095046ceba3f07a1d83d24833fd90e1ff60fc2c2e96a0eefaaf943` — exact match to `TARGET.md`).
  - **Dates:** `Submitted Feb. 16, 2008`, `Published Aug. 3, 2009`.
  - **License:** PDF p. 27 states *Creative Commons Attribution-NoDerivs License* (`CC BY-ND`); landing page & Crossref `cr.json` record `https://arxiv.org/licenses/nonexclusive-distrib/1.0` (matches `TARGET.md`).
- **`arXiv:0905.3668` version check:** `export.arxiv.org/api/query?id_list=0905.3668` confirms latest is **`0905.3668v2`** (`published: 2009-05-22T12:10:07Z`, `updated: 2009-08-04T09:39:35Z`, **no `v3+`**). Downloaded `ax_0905_3668v2.pdf` (`404,361` B, SHA-256 `b187231189095046ceba3f07a1d83d24833fd90e1ff60fc2c2e96a0eefaaf943`) is **byte-identical** to `vor.pdf` (excluded from non-VoR OA PDF count below).
- **Siblings / `RESULTS.md` / `CONTESTED.md`:** `0` duplicates (`belkhir-0710.2419`, `bfl-1305.0648`, `tencate-1309.2069`, `vanbenthem-1307.1277`, `conradie-lmcs2006` are all distinct problems; `CONTESTED.md` absent).

### Verbatim Checks Against `vor.txt`

- **§3.1 p. 11 (exact definition of an abstract modal logic):**
  > *"Thus, an abstract modal logic is a pair $\mathcal{L} = (\mathrm{Fml}_{\mathcal{L}}, \models)$ where $\mathrm{Fml}_{\mathcal{L}}$ is the set of formulas of $\mathcal{L}$ and $\models$ is a binary relation between $\mathcal{L}$-formulas and pointed Kripke models. ... Also, as before, we assume that $\mathcal{L}$-formulas are invariant for isomorphisms, and that $\mathcal{L}$ is closed under the Boolean operations, renaming, and relativisation by unary predicates. $^2$"*
  Footnote 2 (p. 11) clarifies that isomorphism invariance is not replaced by bisimulation invariance in the base definition because *"the power of the latter condition is precisely one of the things we want to scrutinize in what follows."* No additional axioms (e.g., $\mu/\nu$ closure, substitution, or syntax computability) are imposed in §3.1 — and `pro-attack-audit-3.md`'s $\mathcal{L}_S^+$ satisfies all §3.1 axioms plus bisimulation invariance, FOP, computable syntax, finite $\Diamond/\Box$-nesting, $\mathrm{L}_\mu$-relativization, and uniform $\mathrm{L}_\mu$-substitution. *(Note: this G2 audit checks novelty and VoR provenance only, not the proof or `verify_attack_audit3.py`.)*
- **§4.3 p. 25, Question 4.1 (verbatim):**
  > *"Question 4.1. Can the modal $\mu$-calculus be characterized in terms of bisimulation invariance and the finite model property? $^5$"*
  Footnote 5 (p. 25): *"This formulation naturally arises in our setting since so many of our modal arguments involved finite reachability of nodes from the origin, a typical non-first-order fixed-point notion."* Exact match to `TARGET.md` and `pro-attack-audit-3.md`.

---

## 2. Citation Graph Audit (Closing `scout-1` `OA`/`S2`/`zbMATH` Gaps)

| Source | Identifier | Count | Notes |
|---|---|---:|---|
| Crossref | `10.2168/LMCS-5(3:3)2009` | `13` | `upd_to=None`, `upd_by=None`, `page=None`. |
| OpenCitations v2 | `doi:10.2168/LMCS-5(3:3)2009` | `12` | Exact match to `scout-1` (`Pinheiro Fernandes 2025`, `Jobczyk 2025`, `Džamonja–Väänänen 2021`, `Väänänen 2012`, `Liao 2022`, `van Benthem–Liu 2020`, `Zoghifard–Pourmahdian 2017`, `Badia 2016`, `2024` Springer ch., `Pourmahdian–Zoghifard 2020`, `2023` Springer ch., `Makowsky–Zamansky 2017`). |
| OpenAlex single-work | `W2114875992` | `30` | `is_retracted: False`, `updated_date: 2026-12-18T07:30:05.520858`, `2026: 4`, `2025: 4`. `filter=cites:` skipped (shared daily `429`). |
| zbMATH | `Zbl 1168.03017` | — | `errata=None`, summary only; links `10.2168/LMCS-5(3:3)2009` and `0905.3668`. |
| **Semantic Scholar (DOI)** | **`DOI:10.2168/LMCS-5(3:3)2009`** | **`39/39` (`200`)** | **`next: None`; closed `scout-1`'s `S2` gap!** All 39 inspected; key OA preprints fetched below (incl. **Martin Otto Nov 2026 `2611.26244`** & **Kurz–Venema `AiML 2010`**). |
| Semantic Scholar (arXiv) | `ARXIV:0905.3668` | `429` | Stopped immediately on `HTTP 429`. |

Notable closed/paywalled items among S2's 39 citers (checked via abstracts/web snippets, disclosed as residuals in §5):
- **S. Enqvist (2013)**, *A General Lindström Theorem for Some Normal Modal Logics*, *Logica Universalis*, `10.1007/s11787-013-0078-9` (normal modal logics over strict universal Horn frame classes; no $\mathrm{L}_\mu$/FMP counterexample).
- **C. Liao (2022/2023)**, *Games and Lindström Theorems*, *Logica Universalis* **17**(1):1–21, `10.1007/s11787-022-00316-6` (EF-game Lindström framework; no preprint found).
- **D. Pinheiro Fernandes (2025)**, *A Lindström Theorem for the Hybrid Logic $\mathcal{H}(\exists)$*, *Studia Logica* **114**:901–917, `10.1007/s11225-025-10172-2` (compactness + Tarski union + quasi-generated substructures).
- **G. Badia (2016)** (`10.1093/jigpal/jzv054`), **J. Väänänen (2012)** (`978-3-0346-0145-0_19`), **E. Grädel & M. Otto (2014)** (`978-3-319-06025-5_1`), **J. van Benthem & N. Bezhanishvili (2019/2020)** (*Modern faces of filtration*), **J. van Benthem (2010)** (*IJCAR 2010*, *Modal Logic for Open Minds*), **K. Sano & M. Ma (2010)** (*AiML 2010*), **M. Otto & R. Piro (2008)** (*AiML 2008*), **M. Ma (2010)** (`10.1007/s11466-010-0017-2`), **J. Makowsky & A. Zamansky (2017)** (`10.1007/s10703-017-0301-z`), **J. van Benthem & F. Liu (2020)** (`978-981-15-2221-5_7`), **J. van Benthem (2008)** (*Synthese*).

---

## 3. Mandatory Registries (`12/12`) & Focused Web Queries

1. **`tools/novelty_grep.py`**: `39` lines across `39/872` files (`0.57s`) — `0` relevant hits (unrelated `Question 4.1` entries, `Clements–Lindström` / `Erdős 30` / `Erdős 154`!).
2. **`tools/isitsolved_watch.py query`**: `0905.3668`, `lmcs-5(3:3)`, `bisimulation invariance` → `{}`; `Lindstrom` (`conjecture:3, report:3`) & `mu-calculus` (`open:2, outclaim:2, program:1, report:23`) → all unrelated (`Erdős 30/154`, `IIS-C-6530` Lenzi 2011, `IIS-C-6020` games $\mu$-calculus variable hierarchy).
3. **`lefttosolve.com/api/problems`**: `HTTP 200`, `0` regex hits (`benthem|lindstr|mu-?calc|bisimul|vaananen`).
4. **`hexagonmath.org/api/v1/works`**: `mu-calculus` (`0`), `Lindstrom` (`0`), `0905.3668` (`0`), `bisimulation` (`3` unrelated: `2612.06815`, `2612.07208`, `2612.06935`).
5. **`mathdiscoveries.org/sitemap.xml`**: `HTTP 200`, `0` matching slugs.
6. **DataCite (`curl -g`)**: `total=0` for `"0905.3668" OR "LMCS-5(3:3)2009" OR ("mu-calculus" AND "Lindstrom")`.
7. **Zenodo**: `15s` timeout (`HTTP 000`, disclosed residual).
8. **Figshare POST**: `n=0`.
9. **HAL (`api.archives-ouvertes.fr`)**: `fulltext_t:("Lindström" AND "mu-calculus")` → `4` unrelated model-checking/sights/lambda hits (`inria-00071388`, `tel-00011939`, `hal-01659308`, `tel-00662500`); `fulltext_t:("Lindstrom" AND "modal mu-calculus")` → `0`; `title_t:(Lindström AND modal)` → `0`.
10. **GitHub (`api.github.com`)**: `0` repos and `0` issues for `"0905.3668"` and `"LMCS-5(3:3)2009"`.
11. **arXiv API**: `mu-calculus AND Lindstrom` (`0`), `"0905.3668"` (`0`), `"bisimulation invariance" AND "finite model property"` (`1`: `2109.08313v1` concurrent multi-player games, unrelated).
12. **`search_web` (11 targeted queries)** covering `Question 4.1`, `0905.3668`/`LMCS-5(3:3)2009`, `Enqvist 2013`, `Liao 2022`, `Pinheiro Fernandes 2025`, `Kurz–Venema 2010`, `Carreiro–Venema`, `van Benthem–Bezhanishvili` (*Modern faces of filtration*), non-regular/context-free PDL, powers-of-two/prime deadlock operators, and `MathOverflow`/`CSTheory`/`Logic.SE`: **0 hits** for any prior proof or counterexample to Question 4.1.

---

## 4. Non-VoR OA PDFs (`PDFKit`, Strictly Disjoint from VoR / `0905.3668v2`)

All `14` PDFs below passed `%PDF-` magic-byte checks, have pairwise distinct SHA-256 hashes, and are strictly disjoint from `vor.pdf` / `ax_0905_3668v2.pdf` (`b1872311…f943`):

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `ax_0905_4332.pdf` | 18 | 221,221 | 44,493 | 42,717 | `d534109464ff660d43796dd54e56747a7a1e91cd768dbf34974b7c10a0ce3144` |
| `ax_1305_5820.pdf` | 256 | 1,034,581 | 547,200 | 503,191 | `50b37d5550c13591e2de85362d72ae9c0ee4e6fc365ec08c05d2e0178ae24bdb` |
| `ax_1602_00201.pdf` | 30 | 304,039 | 64,205 | 60,629 | `4fef229c091d8ed6ace655e563cd80a136f3fea1c144faa0e26b1aab76610003` |
| `ax_1706_08481.pdf` | 41 | 470,196 | 117,276 | 114,207 | `9718fa73a7343ea266bea5d6672cdb13852fa48fad931b7af73de992001d6b3f` |
| `ax_1810_07413.pdf` | 22 | 240,976 | 43,719 | 41,138 | `deb1881e2f7f22a787dcaaa22bc24d691ac7724205a8825f798f61eadd8e05dc` |
| `ax_1908_01177.pdf` | 44 | 455,278 | 87,632 | 83,758 | `d242b42386b6d1c79f5e6c1d92c482ad45bd3f767e909735197e361842037045` |
| `ax_2203_08722.pdf` | 13 | 219,067 | 43,442 | 40,601 | `8e21ba07db8d114b827013381d1606a7cb5b24c3e41bb3a092a3ef0edd2b1b5d` |
| `ax_2304_08086.pdf` | 6 | 378,052 | 29,215 | 28,258 | `56208c353669ad6e7eda5a8b1c1e10a0591f9fe6be364f5ed6c7ea184c1a417c` |
| `ax_2404_15421.pdf` | 23 | 583,808 | 63,723 | 61,889 | `7eaeb99d368409a618e72398a6f000510f67144960811b5493f7166c8c0b0cf5` |
| `ax_2507_15117.pdf` | 22 | 438,675 | 48,577 | 46,775 | `7d7470115058e030fc27a3dda64c73226e711c53a7d487a635935f205c10499f` |
| `ax_2602_01216.pdf` | 21 | 596,333 | 53,633 | 51,183 | `d49ed91dcc620433e3ed20e90077f2546d3bc524fad8d355f545ebffe44becc1` |
| `ax_2611_26244.pdf` | 43 | 798,123 | 154,705 | 149,647 | `3d1ec8d951c1a027e61be07ae16b515ac90e96d40b6f859a5df1ae6f2bade5fd` |
| `kurz_venema_2010.pdf` | 18 | 315,270 | 44,303 | 42,833 | `a14e36845029577b4130de1e764450c14d6c2c785bfe65d62d686c4d450bdea2` |
| `lmcs_16436.pdf` | 23 | 741,647 | 73,162 | 71,137 | `d8d8017ea1d7a13f7eafdaa88f7c1936ec4b0a7bdd47d45861c70dfdd5d0a634` |
| **Total (`14` PDFs)** | **580** | **6,797,266** | **1,415,285** | **1,337,963** | *(exact Python sum)* |

Key content checks:
- **`ax_2611_26244.pdf`** (Martin Otto, **Nov 2026** draft handbook chapter, *Invariance and Expressiveness: Modal Variations*, *Contemporary Modal Logic*): §3.4.5 cites Colcombet–Doumane–Kuperberg (`arXiv:2407.12677v4`, Janin–Walukiewicz on finite graphs — distinct from Question 4.1); §4 surveys Lindström-type theorems citing `[59]` = `lmcs:895` and Enqvist 2013 (`[22]`), **0** resolution or counterexample for $\mathrm{L}_\mu$ via bisimulation invariance + FMP.
- **`kurz_venema_2010.pdf`** (A. Kurz & Y. Venema, *AiML 2010*, p. 308 §8 Conclusion): explicitly lists *"a Lindström theorem for modal logics extended with fixpoint operators, in particular, modal $\mu$-calculus"* as an **open question**.
- **`ax_0905_4332.pdf`** (Y. Wang & F. Dechesne, 2009): notes compactness fails on $\mathrm{L}_\mu$, leaving characterization open.
- **`ax_2304_08086.pdf` & `lmcs_16436.pdf`** (B. ten Cate & J. Comer, 2023 / *LMCS* 2025): Craig interpolation for guarded/decidable fixpoint logics; `0` hits on Question 4.1.
- Remaining 9 OA PDFs (`ax_1305_5820` Piro 2012 thesis `256` pp., `ax_1602_00201`, `ax_1706_08481`, `ax_1810_07413`, `ax_1908_01177`, `ax_2203_08722`, `ax_2404_15421`, `ax_2507_15117`, `ax_2602_01216`): `0` hits on Question 4.1 or $\mathrm{L}_\mu$ Lindström counterexamples.

---

## 5. Disclosed Residuals & Independence

1. **API limits / timeouts:** `S2 ARXIV:0905.3668` returned `HTTP 429` (stopped immediately; `S2 DOI:10.2168/LMCS-5(3:3)2009` succeeded `39/39`); `OpenAlex filter=cites:` skipped (shared daily `429`); Zenodo timed out at `15s` (`HTTP 000`).
2. **Closed / paywalled / unavailable full texts:** Enqvist (2013, `10.1007/s11787-013-0078-9`), Liao (2022/2023, `10.1007/s11787-022-00316-6`), Pinheiro Fernandes (2025, `10.1007/s11225-025-10172-2`), Badia (2016, `10.1093/jigpal/jzv054`), Väänänen (2012), Grädel–Otto (2014), Jobczyk (2025, `10.1215/00294527-2025-0007`), van Benthem (2010 *IJCAR*, *Modal Logic for Open Minds*), van Benthem–Bezhanishvili (2019/2020), van Benthem–Liu (2020), Makowsky–Zamansky (2017), Sano–Ma (2010), Ma (2010), Otto–Piro (2008). Not bypassed.
3. **Not directly queried:** DBLP web UI, ECCC, MathSciNet, Google Scholar.
4. **Independence:** `watch-4` is **excluded from Gate 3** on `vanbenthem-lmcs2009-mucalc-lindstrom` (**Gate 2 #99**).
