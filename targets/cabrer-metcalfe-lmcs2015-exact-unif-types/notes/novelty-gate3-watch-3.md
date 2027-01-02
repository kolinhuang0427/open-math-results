# Gate 3 Novelty & Pre-Promotion Check — `cabrer-metcalfe-lmcs2015-exact-unif-types`

- **Checker:** `watch-3` (fresh independent Gate 3 check; `watch-1` ran Gate 2)
- **UTC timestamp:** `2027-01-02T00:41:33Z`
- **Verdict:** **`G3_PASS`** (unpreempted for both resolved parts: Part (i) $\mathrm{CS}$ finitary $\to$ unitary exact; Part (iii) $\mathcal{D} \otimes \mathcal{G}$ nullary $\to$ infinitary exact; Part (ii) remains explicitly open)
- **OpenAlex credits:** `oa_cr=1`, `oa_rem=693` (`3` free `cu=0` lookups + `1` billed `filter=cites:W2202030908&include_xpac=true&per-page=200`, `cu=1`)
- **Files untouched:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, `RESULTS.md` (`0` edits, `0` git/gh)

## 1. Primary Source, License, Hash & Dedup Verification

- **Paper:** Leonardo M. Cabrer and George Metcalfe, *"Exact Unification and Admissibility"*, *Logical Methods in Computer Science* **11**(3:23):1–15, 2015 (`doi:10.2168/LMCS-11(3:23)2015`, `lmcs:1599`). Visually verified VoR PDF p. 1 (`Submitted Jan. 13, 2014; Published Sep. 28, 2015`; author names/order exact), pp. 13–14 (Table 1 and Section 5 *Concluding Remarks* match `TARGET.md` verbatim), and p. 15 (`Creative Commons Attribution-NoDerivs License`, `CC BY-ND 2.0`, `https://creativecommons.org/licenses/by-nd/2.0/`).
- **VoR PDF (`https://lmcs.episciences.org/1599/pdf`):** Freshly fetched HTTP `200`, `220,763` B, SHA-256 `be3d29be0d448fc84a56cf6f74ea883ab327e3ed3ba5913ace4d221f6d5dff7a` (exact match).
- **arXiv versions (via `tools/arxiv_fetch.py`):**
  - `arXiv:1508.04360v2` (`v1`: 2015-08-18; `v2`: 2015-09-25; no `v3`; eprint SHA-256 `502be10afa01cc20320c9f1f936caf127ea611161e1b1cf7bcb95ebf7f80cefd`, exact match).
  - `arXiv:1410.5583v1` (2014-10-21, *"Exact Unification"*, sole version; §5 *Concluding Remarks* asks the identical 3-part question).
- **Companion `verify.py`:** `55,198` B, SHA-256 `a3e8a721e9d917f9949b32cdbcfbd2295a450f3792831b64f8e4cb9e4266c776` (`sha8=a3e8a721`, exact match); `0` `__pycache__` directories under target.
- **Dedup:** `targets/` has only `cabrer-metcalfe-lmcs2015-exact-unif-types` (plus distinct `diaconescu-metcalfe-schnueriger-lmcs2018-real-valued-modal`); `RESULTS.md` (`0` collisions), `CONTESTED.md` (`0` hits), `../open-conjectures` (`0` hits), `novelty_grep.py` (`0/1278` files for `1508.04360|1410.5583|exact unification type`), `eulersolve.org` (`200`, `40,895` B, `0` hits), `isitsolved_watch.py` (`0` relevant hits across `exact unification`, `Cabrer`, `Metcalfe`, `commutative semigroup`).

## 2. Citation & Literature Checks (`2014–2027` + Pre-2015)

- **OpenAlex (`W2202030908`):** `10.2168/LMCS-11(3:23)2015`, `10.48550/arXiv.1508.04360`, and `10.48550/arXiv.1410.5583` all merge to **`W2202030908`** (`cited_by_count=12`). `12/12` citers retrieved (`oa_cr=1`, `oa_rem=693`):
  1. `W7124155020` — F. Baader, O. Fernández Gil (`arXiv:2601.08710`, 2026): `.src` scanned; `0` hits on `exact type` / `exact unification` (studies restricted vs unrestricted instantiation preorders).
  2. `W7110295512` — F. Baader, O. Fernández Gil (*LIPIcs.FSCD.2025.8`, 2025): conference version of `2601.08710` (extended version `.src` scanned).
  3. `W4415188779` — T. Flaminio, S. Ugolini (`arXiv:2502.18259`, 2025): `.src` scanned; `exact unification` appears only in bibitem `CM15a`; mentions commutative semigroups solely for *e-generalization* (anti-unification).
  4. `W4360871721` — S. Ugolini (*J. Logic Comput.* 2023; `arXiv:2201.07009v2`): `.src` scanned; Wajsberg hoops have *nullary* unification type and *unitary* exact type (neither (i) nor (iii)).
  5. `W4411376422` — L. Carai, T. Moraschini (*J. Algebra* 2025; `arXiv:2409.03640v2`): `.src` scanned; universal theory of free pseudocomplemented distributive lattice (`0` hits on `unitary`/`finitary`/`infinitary`/`nullary`).
  6. `W2159279212` — W. Dzik, M. M. Stronkowski (*APAL* 2016; `arXiv:1402.5495v2`): `.src` scanned; almost structural completeness (`0` hits on `exact unification`/`exact type`/`infinitary`/`nullary`).
  7. `W4389805639` — P. Aglianò, S. Ugolini (*APAL* 2024; `arXiv:2309.14151v1`): `.src` scanned; `exact unification` in bibitem only, `0` hits on `exact type`/`infinitary`/`nullary`.
  8. `W7214227685` — P. Aglianò, F. Manfucci (*J. Logic Comput.* **36**(7):`exag045`, 2026): abstract checked via web (structural completeness/primitivity in basic hoops & BL-algebras); related `arXiv:2309.17297v1` `.src` scanned (`0` hits on `exact`/`unitary`/`infinitary`/`nullary`).
  9. `W933755540` — J. P. Goudsmit (*Intuitionistic Rules*, Utrecht PhD thesis, 2015, `1874/312180`): web summary checked (admissible rules of intermediate logics); DSpace handle returned JS shell (`1,517` B, no static PDF link).
  10. `W2902821690` — W. Dzik, P. Wojtylak (*Rev. Symb. Log.* 2018/2019, `10.1017/s1755020318000011`): web summary checked (unification in superintuitionistic predicate logics).
  11. `W4220816461` — P. Szabó, J. H. Siekmann (*MSCS* 2021, `10.1017/s0960129522000019`): web summary checked (generalized embedding preorder).
  12. `W2954372499` — M. Schmidt-Schauß (*LNCS* `10.1007/978-3-030-22102-7_26`, 2019): web summary checked (note on unification, subsumption, and unification type).
- **OpenCitations v2 (`doi:10.2168/LMCS-11(3:23)2015`):** `4` entries (`2601.08710`, `10.1007/978-3-030-22102-7_26`, `10.1016/j.apal.2016.03.002`, plus OCv2-only `10.1016/j.ijar.2022.11.018` = P. Aglianò, S. Ugolini, *IJAR* 2023, generalized rotations / strong unitary unification, web summary checked; related `arXiv:2008.13181v4` & `2105.13920v1` `.src` scanned, `0` hits on `exact type`/`exact unification`).
- **Key UNIF 2015 check (nuance clarifying `AUDIT.md`):** F. Baader and P. Ludmann, *"The Exact Unification Type of Commutative Theories"* (*UNIF 2015*, `hal-01630956`). Full PDF downloaded from TU Dresden (`BaLu-UNIF2015.pdf`, `286,173` B, SHA-256 `40345469b05636a6daebc17068060611e0eca744feaadc6d865c9391b7cbef09`) and `zlib`-scanned (`74,671` chars). It **does** use Cabrer–Metcalfe's exactness preorder (citing `[CM14]`), unlike their UNIF 2016 paper. However, its Theorem 1 covers *commutative theories* in Baader 1989's sense (`ACU`, `ACUI`, `AG`, `ACUIh` — which are already unitary or nullary under standard elementary unification), proving they are unitary or nullary under any preorder extending instantiation, and Theorem 2 proves `ACUIh` is nullary w.r.t. exactness. Standalone `\bAC\b`, `AC,` / `AC `, `finitary`, and `infinitary` all have `0` hits — it does **not** treat commutative semigroups ($\mathrm{CS}$) and does **not** preempt Part (i) or Part (iii).
- **HAL, Zenodo, arXiv author/topic queries & web (`2014–2027` + pre-2015):**
  - HAL: `cabrer metcalfe exact unification` (`0`), `10.2168/LMCS-11(3:23)2015` (`0`), `exact unification type` (`9`, only `hal-01630956` relevant).
  - Zenodo: `1508.04360` (`0`), `exact unification admissibility` (`10` unrelated).
  - arXiv queries (`tools/arxiv_fetch.py`): `au:Cabrer` (`37`, checked through `2020`, `0` follow-ups resolving §5), `au:Metcalfe_G` (`2`, unrelated), `all:"exact unification"` (`7`, only `1410.5583v1`, `1508.04360v2`, `2201.07009v2` relevant), `all:"exact type" AND all:unification` (`2`, self only), `au:Ugolini AND unification` (`3`, scanned), `au:Jerabek AND unification` (`2`, pre-2014), `au:Baader AND "exact"` (`18`, unrelated namesakes).
  - Web searches (`10+` queries incl. Cabrer–Metcalfe 2014 UNIF, Metcalfe 2016–2026, Kisielewicz 1998 commutative semigroups, Baader–Ludmann 2015/2016, Ghilardi/Jeřábek/Baader, Dzik–Stronkowski/Wojtylak, Aglianò–Ugolini/Manfucci, Carai–Moraschini, Szabó–Siekmann, Schmidt-Schauß, Goudsmit 2015): `0` resolutions of Part (i) or Part (iii).

## 3. Explicit Residuals

- **Rate limits hit (not retried):** CrossRef `10.2168/LMCS-11(3:23)2015` returned `HTTP 429`; Semantic Scholar (`DOI:` and `ARXIV:1508.04360`) returned `HTTP 429`.
- **Full-text PDFs not fetched (abstract/summary or related preprint checked):** `W7214227685` (Aglianò–Manfucci *JLC* 2026 `exag045`, paywalled), `W933755540` (Goudsmit 2015 Utrecht thesis, JS shell), `W2902821690` (Dzik–Wojtylak *RSL* 2018/2019, paywalled), `W4220816461` (Szabó–Siekmann *MSCS* 2021, paywalled), `W2954372499` (Schmidt-Schauß *LNCS* 2019, paywalled), `10.1016/j.ijar.2022.11.018` (Aglianò–Ugolini *IJAR* 2023, paywalled).
- **Pre-existing non-blocking `AUDIT.md` nits:** Note `AUDIT.md` misattributed Baader–Ludmann UNIF 2015 (which in fact uses Cabrer–Metcalfe's exactness preorder, clarified above, without preempting Parts (i)/(iii)); `TARGET.md` L26 phrasing (*projective/free-embeddable*) and `PROOF.md` L187/L220 nits remain non-blocking per `audit-2` Pass-1 `PASS`.
- **Part (ii) open:** Part (ii) (infinitary unification type with unitary or nullary exact type) is left explicitly open in `PROOF.md` and `TARGET.md`; only Parts (i) and (iii) are claimed.
