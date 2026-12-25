# Gate 3 Final Novelty Audit (`watch-3`): `lengrand-1012.3372-ptsc-cutfree`

- **Verdict:** **PASS** (no prior refutation or proof of the modified $\Pi\mathsf{L}'$ cut-free completeness conjecture for arbitrary PTSCs found)
- **UTC checked:** `2026-12-25T10:58:21Z` – `2026-12-25T11:01:08Z`
- **Independence:** `scout-3` authored; `check-1` Gate 1; `watch-2` Gate 2 (`notes/novelty-gate2-watch-2.md`); `audit-3` Pass-3 `PASS` (`#2283`); `watch-3` Gate 3 (never authored or Gate-2'd this target).
- **Target:** Stéphane Lengrand, Roy Dyckhoff, and James McKinna, *"A Focused Sequent Calculus Framework for Proof-Search in Pure Type Systems"*, `arXiv:1012.3372v2` (`cs.LO`), *Logical Methods in Computer Science* `7(1:6):1–35` (2011, `doi:10.2168/LMCS-7(1:6)2011`, `CC-BY-ND 2.0`), Section 5, p. 17; precursor *CSL 2006* (`doi:10.1007/11874683_29`).
- **Statement checked (from `TARGET.md`, verified verbatim in *LMCS* VoR p. 17/35 in G2):**
  > *"We conjecture that if we modify rule $\Pi\mathsf{L}$ by now requiring in the stoup of its third premiss a normal form to which $\langle M/x\rangle B$ reduces, then any typable normal form can be typed with a cut-free derivation."*
  - Target verdict: **REFUTED** for arbitrary PTSCs (without strong normalisation), via Hurkens' paradox in $\lambda^*$ and $\lambda C_{U^-}$. Strongly normalising restriction explicitly out of scope.

## Local Dedup

- `tools/novelty_grep.py`: `0 lines across 0/682 files in 0.15s`.
- `tools/isitsolved_watch.py`: `query='1012.3372' counts={}`, `query='Lengrand' counts={}`, `query='PTSC cut-free' counts={}`.

## Mandatory Registries

- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `len=51313`, `hits=[]`.
- **`lefttosolve.com`:** `'1012.3372'` HTTP `200`, `total=0`; `'LMCS-7(1:6)2011'` HTTP `200`, `total=3836` fuzzy (top 5 inspected: year-`2011` / unrelated `UntouchableNumber`, `Sumner`, `Meyniel`, `nexp-vs-conexp`, `e-s3-recog-poly`).
- **`hexagonmath.org`:** API `'1012.3372'` HTTP `200`, `count=0`; `'LMCS-7(1:6)2011'` HTTP `200`, `count=0`. **Note:** `search_web` surfaced **`hexagon:2612.00120v1`** (Dec. 2026, Villatoro), downloaded & full-text scanned below (0 collision).
- **`Figshare` (`POST /v2/articles/search`):** `"1012.3372"` HTTP `200` (unrelated sustainability textiles record `32470824`); `"LMCS-7(1:6)2011"` HTTP `200` (`[]`); `"PTSC" "Hurkens"` HTTP `200` (`[]`).
- **`Zenodo`:** `"1012.3372"` HTTP `200`, `total=0`; `"LMCS-7(1:6)2011"` HTTP `200`, `total=0`; `"PTSC" "Hurkens"` HTTP `200`, `total=31` fuzzy (top 10 inspected: unrelated Indonesian music, `TSC Code`, `TuberFinder`, Siluriformes taxonomy, parabolic trough solar collector).
- **`DataCite`:** `"1012.3372"`, `"LMCS-7(1:6)2011"`, `"PTSC" "Hurkens"` — all HTTP `200`, `total=0`.
- **`HAL` API:** `"1012.3372"` HTTP `200`, `numFound=0`; `"PTSC" "Hurkens"` HTTP `200`, `numFound=0`; `"LMCS-7(1:6)2011"` HTTP `200`, `numFound=1` (`hal-01110478v1`, the target paper itself).
- **`GitHub` REST API:** `"1012.3372"` HTTP `200`, `total=0`; `"PTSC" "Hurkens"` HTTP `200`, `total=0`; `"LMCS-7(1:6)2011"` HTTP `200`, `total=1` — **`facebookresearch/atlas-lean#42602`** inspected directly (`Expand the analytic-machine convergence problem`, open `2026-12-12`, body `4517` B + `1` comment: `0` matches to `1012.3372`/`lengrand`/`ptsc`/`dyckhoff`/`mckinna`).
- **`arXiv API`:** HTTP `200`, `bytes=784` (no new colliding preprint).

## Citation Graph (Closing Gate 2's `OCv2=3` Residual)

- **`OpenAlex` (`rem=659` milli-cents):**
  - `W2131338264` (*LMCS'11*, `cited_by_count=12`): **`10/10` returned** — Manighetti (2023 thesis), Blanco–Manighetti–Miller (2020), Czajka (2020), Scherer (2016 thesis), Guenot–Gustafsson (2015), Lengrand (2014 HDR, `arXiv:1412.6781`), Lindblad (2014), Spiwack (2011 thesis, 2011 duplicate, 2010 tech report).
  - `W2160135306` (*CSL'06*, `cited_by_count=15`): **`13/13` returned** — Amamiya (2026, `zenodo.25467138`), Somayyajula–Pfenning (2023, `entics.12286`), Manighetti–Miller–Momigliano (2021, `LIPIcs.TYPES.2020.10`), target *LMCS'11*, Kesner (2009, 2007), Espírito Santo–Matthes–Pinto (2009, 2007), Kikuchi (2008), Kirchner (2007), Kervarc (2007), Lengrand (2006 PhD), Dyckhoff–Lengrand (2006).
- **`Semantic Scholar`:**
  - `DOI:10.2168/LMCS-7(1:6)2011`: HTTP `200`, **`20` citers** (adds `2026 arXiv:2603.01463`, `BenS15` ATVA'15, `Scherer–Rémy` ICFP'15, `Rouhling et al.` `1412.6790`, `Torrini` JLC'14, `Farooque` 2013 PhD, `Farooque–Graham-Lengrand–Mahboubi` LFMTP'13, `CorpusId:17299344` *"Implementing Dependent Types Using Sequent Calculi"* 2015, `264495045`, `18963116`, `261624501`, `3648439`).
  - `DOI:10.1007/11874683_29` (*CSL'06*): HTTP `200`, **`11` citers** (adds `CorpusId:294615553` Radboud 2020, `15018124` *"Second-Order Classical Sequent Calculus"* 2014).
  - Follow-up `CorpusId` lookups returned `HTTP 429` — stopped immediately.
- **`OpenCitations` (`OCv2`):** HTTP `200`, `count=3` (subset of `OA`/`S2`).

## Full-Text OA PDF Scans (macOS `PDFKit`, `8` PDFs, `314` pp., `819,462` bytes — all clean)

1. **`hexagon:2612.00120v1`** (`https://hexagonmath.org/pdf/2612.00120v1`, 12 pp., `22,257` B) — **Francisco R. Villatoro (Dec. 2026)**, *"Variable-headed continuations in cut-free sequent calculi for pure type systems"*. Proves equivalence between Gutiérrez–Ruiz's $\kappa_{\mathrm{cf}}$ and Gutiérrez's variable-headed restriction (answering Gutiérrez's dissertation §8.2.1, p. 159; formalized in Lean on top of OpenAI's Sept. 2026 PTS normalization syntax). **Exact citation check (pp. 2–3):** cites `[8, Theorem 5.2 and the subsequent discussion]` solely to note that recovering a full derivation in Lengrand–Dyckhoff–McKinna's focused PTS calculus can reintroduce cuts in type-checking premises. `hurkens=0`, `ptsc=0`, `1012.3372=0`. **0 collision.**
2. **`arXiv:2603.01463`** (13 pp., `66,216` B) — *"Implementing Dependent Type Theory Inhabitation and Unification"* (2026, `Canonical-min` Lean solver & `DTTBench`). Cites `[13]` (*LMCS'11*) once as theoretical background for DTT inhabitation. `ptsc=0`, `hurkens=0`. **0 collision.**
3. **`arXiv:1507.08056`** (8 pp., `32,676` B) — Guenot & Gustafsson (*LFMTP 2015*, `EPTCS 185.7`). Cites `[14]` (*LMCS'11*) as Π-focused LJT-based precedent lacking $\Sigma$; notes two cut rules needed in their own system. `ptsc=0`, `hurkens=0`. **0 collision.**
4. **`arXiv:1412.6781`** (212 pp., `485,801` B) — **Stéphane Graham-Lengrand (2014 HDR thesis)**, *"Polarities & Focussing: a journey from Realisability to Automated Reasoning"*. Cites `[LDM11]` only on pp. 6 & 149 (`mckinna=1`, `pure type=1`, `hurkens=0`, `stoup=0`, `normal form...premis=0`). `conjecture` hits (4) concern CBV termination and LAF orthogonality, not $\Pi\mathsf{L}'$. **0 collision.**
5. **`arXiv:1412.6790`** (24 pp., `62,936` B) — Rouhling, Farooque, Graham-Lengrand, Mahboubi & Notin (2014), constraint systems for proof-search modulo theories. `ptsc=0`, `hurkens=0`, `cut-free=0`, `1012.3372=0`. **0 collision.**
6. **`LIPIcs.TYPES.2020.10`** (19 pp., `62,774` B) — Manighetti, Miller & Momigliano (*TYPES 2020*). Cites `[41]` (*CSL'06*) once; contrasts implicit substitutions in Coq-Elpi with explicit substitutions in LJT/PTSC (`ptsc=1`, `hurkens=0`, `1012.3372=0`; `conjecture` hits are Coq PBT examples). **0 collision.**
7. **`EnTICS 12286`** (21 pp., `68,136` B) — Somayyajula & Pfenning (2023), *"Dependent Type Refinements for Futures"*. Cites `[40]` (*CSL'06*) in bibliography only (`ptsc=0`, `hurkens=0`, `cut-free=0`). **0 collision.**
8. **`Zenodo 25467431`** (`hott-sequent-zh.pdf`, 5 pp., `18,666` B) — Amamiya Miu (`2026-12-21`), *"Homotopy Type Theory and Dependent Sequent Calculus"* (Chinese). CwF syntactic isomorphism extending Murfet–Troiani GMZ duality (`[1]–[5]`; `无切=0`, `切消=0`, `悖论=0`, `Hurkens=0`, `PTSC=0`, `Lengrand=0`, `1012=0`, `猜想=0`, `反例=0`). **0 collision.**

## Near Misses & Web Verification

- **`hexagon:2612.00120v1`** (Villatoro, Dec. 2026) — closest thematic neighbor (cut-free sequent calculi for arbitrary PTSs with no normalization assumption, citing *LMCS'11* `[8]`), but proves equivalence of Gutiérrez–Ruiz's $\kappa_{\mathrm{cf}}$ and Gutiérrez's variable-headed rule rather than addressing $\Pi\mathsf{L}'$.
- **OpenAI (Sept. 2026)**, *"Weak and strong normalization in pure type systems"* — proves the Barendregt–Geuvers–Klop conjecture (`WN => SN`), distinct from $\Pi\mathsf{L}'$ cut-free completeness.
- Web checks (`search_web`, 7 queries): `1012.3372` / `LMCS-7(1:6)2011` / `counterexample` / `Hurkens`, `2603.01463`, `Implementing Dependent Types Using Sequent Calculi` (2015), `Lindblad` IJCAR'14 (`agsyHOL`, HOL with equality/RAA/AC), `Czajka` IJCAR'20 (`sauto` / CoqHammer; Villatoro p. 3 confirms completeness only for a first-order fragment), `Manighetti` 2023 thesis, and OpenAI (2026) PTS normalization. **0 prior resolutions found.**

## Disclosed Residuals

- **`OpenAlex` unreturned counts:** `W2131338264` returned `10` of `cited_by_count=12` (2 unindexed/removed); `W2160135306` returned `13` of `15`.
- **Anti-bot / gated PDFs (not bypassed):** `HAL` (`theses.hal.science`, `inria.hal.science`, `pastel.hal.science`) served `"Making sure you're not a bot!"` HTML (`~12.5 KB`), leaving `Manighetti 2023` (`tel-04289251`), `Blanco–Manighetti–Miller 2020` (`hal-02974002`), `Scherer 2016` (`tel-01309712v2`), and `Spiwack 2010/2011` unread. `PMC7324019` (`Czajka`, *IJCAR 2020*) returned an HTML interstitial (`1,817 B`). `Lindblad` (*IJCAR 2014*) is behind Springer paywall with no OA PDF located.
- **`S2` `HTTP 429` (stopped immediately):** follow-up metadata lookups failed for `CorpusId`s `17299344` (*"Implementing Dependent Types Using Sequent Calculi"*, 2015), `294615553` (Radboud 2020), `15018124` (2014), `264495045`, `5863143`, `14751994`, `12073993`.
- **Skipped anti-bot / maint sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance shell).
- **Fuzzy tails:** `Zenodo` `"PTSC" "Hurkens"` (`total=31`, top 10 unrelated), `lefttosolve.com` `'LMCS-7(1:6)2011'` (`total=3836`, top 5 unrelated).
- **Scope note:** Counterexample refutes the stated conjecture for arbitrary PTSCs; the strongly normalising restriction remains open and out of scope.
