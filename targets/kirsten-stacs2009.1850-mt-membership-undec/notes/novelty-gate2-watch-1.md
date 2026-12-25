# Gate 2 Novelty Audit — `kirsten-stacs2009.1850-mt-membership-undec` (`watch-1`)

- **Timestamp (UTC):** `2026-12-24T17:47Z`
- **Reviewer:** `watch-1` (independent; excluded from Gate 3 on this target)
- **Target:** `kirsten-stacs2009.1850-mt-membership-undec` — Daniel Kirsten and Sylvain Lombardy, *"Deciding Unambiguity and Sequentiality of Polynomially Ambiguous Min-Plus Automata"*, *STACS 2009* (LIPIcs Vol. 3, pp. 589–600, `doi:10.4230/LIPIcs.STACS.2009.1850`, CC-BY-NC-ND, 17.8 yrs), §3.5, p. 595
- **Verdict:** **PASS** (no prior decidability/undecidability proof for membership in $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ found; **`S2 DOI=54` vs `OCv2=14` — `17` core OA citing PDFs `PDFKit`-scanned clean**; residuals disclosed below)

## 1. Verbatim Statement Verification (VoR PDF)

Downloaded VoR `stacs2009_1850.pdf` (12 pp., `197,121 B`) and extracted via `PDFKit` (`stacs2009_1850.txt`). Confirmed §3.5 (*Main Results, Conclusions, and Open Questions*, p. 595, lines 441–443):

> "Is the membership problem of $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ decidable?"

- Matches `TARGET.md` verbatim. Also confirmed Definition of $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ (lines 361–369) and stabilization $e^\sharp$ (lines 348–355).

## 2. Citation & Full-Text PDF Audits (`S2 DOI=54`, `OCv2=14`)

- **Semantic Scholar (`DOI:10.4230/LIPIcs.STACS.2009.1850/citations`, `HTTP 200`, 1 call):** **`54` citing records** (vs `14` in `OCv2`; huge gain from running S2!).
- **Downloaded & full-text `PDFKit`-scanned `17` core OA citing PDFs (all clean — `0` hits solving membership in $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$):**
  1. `arXiv:2606.26038` (*CONCUR 2026*, unary tropical WFA) — clean (cites KL09 for unambiguization).
  2. `arXiv:2602.01221` (*LICS 2026*, *A Complexity Bound for Determinisation of Min-Plus Weighted Automata*, 10.9 MB) — clean (uses its own cactus-automaton *"stabilisation closure"* Def. 13.2; `0` hits for `MT(` or `<MT` or membership undecidability).
  3. `arXiv:2512.09484` (*ICALP 2025/2026*, *Unambiguisability and Register Minimisation of Min-Plus Models*) — clean (cites `[17]` for unambiguization).
  4. `arXiv:2504.17299` (*ICALP 2025*, *Approximate Problems for Finite Transducers*) — clean.
  5. `arXiv:2501.14725` (*Fine-Grained Complexity of Ambiguity Problems*) — clean.
  6. `arXiv:2501.10270` (*TheoretiCS* 2026, polynomial growth for tree automata) — clean.
  7. `arXiv:2310.02204` (*LICS 2024*, Jecker–Mazowiecki–Purser) — clean.
  8. `arXiv:2304.05229` (*LICS 2023* / *LMCS 2025*, Daviaud–Purser–T. *Big-O Problem for Max-Plus Automata*) — clean (cites `[KL09]` only for stabilization technique).
  9. `arXiv:2209.02260` (*LICS 2023*, Bell–Smertnig, *Computing the linear hull*) — clean.
  10. `arXiv:2112.13716` (*CONCUR 2022*, Almagor–Y., *Determinization of One-Counter Nets*) — clean.
  11. `arXiv:1910.02164` (*STACS 2020*, Colcombet–Lombardy, *Unambiguous separators for tropical tree automata*) — clean.
  12. `arXiv:1701.04632` (*FoSSaCS 2017*, Daviaud–J–R–V, *Degree of Sequentiality*) — clean.
  13. `arXiv:1701.02903` (*LICS 2017*, Filiot–J–L–P–R, *Delay and regret determinization*) — clean.
  14. `10.4230/LIPIcs.MFCS.2017.53` (Paul, *Finitely Ambiguous Max-Plus Tree Automata*) — clean.
  15. `10.4230/LIPIcs.FSTTCS.2014.133` (Filiot–G–R, *Finite-Valued Weighted Automata*) — clean.
  16. `10.4230/LIPIcs.CSL.2025.20` (Draghici–P–R, *Boundedness of CRA over Min-Plus*) — clean.
  17. `10.4230/LIPIcs.MFCS.2023.40` (Daviaud–R, *Universality and Forall-Exactness of CRA*) — clean.
- **OpenAlex:** skipped (`$0` daily IP budget until `2026-12-25T04:40Z`).

## 3. Mandatory Registries & Local Snapshot Checks

- **`tools/novelty_grep.py`:** `"STACS.2009.1850" "kirsten" "MT("` → `2` lines across `2/612` files (`MT(\mathbb{Z})` motivic cusp series — unrelated).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"Kirsten"` → `{}`, `"STACS.2009.1850"` → `{}`.
- **`lefttosolve.com` (`reg_lts.out`):** `HTTP 200`, `30` entries (Wilf numerical semigroup conjecture + MO hits; `0` Kirsten/metatransition hits).
- **`hexagonmath.org` (`reg_hx.out`):** `HTTP 200`, `total: 0`.
- **`figshare` (POST JSON):** `HTTP 200`, `[]` (`0` hits).
- **`zenodo`:** `total: 1389` broad matches (top 5 unrelated finite transformation semigroups).
- **`datacite` (`-g`):** `HTTP 200`, `total: 321530` broad matches (top 5 unrelated science datasets).
- **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `numFound: 0`.
- **`arXiv API` (`all:"Kirsten" AND all:"tropical"`):** `7` entries (algebraic tropical geometry / weather, unrelated).

## 4. Web Queries (`search_web`)

1. `"STACS.2009.1850" OR ("Kirsten" "STACS 2009" "membership")` (only source paper).
2. `"Daniel Kirsten" ("undecidable" OR ... OR "desert") ("2010" ... "2025")` (only Kirsten–Quaas *IPL* 2011, Kirsten *TCS* 2012 twins property, *Acta Cybernetica* 2011/2012).
3. `"Daniel Kirsten" "STACS 2009" journal OR "TCS" OR "LMCS" OR "IJAC" OR "JACM" OR "RAIRO" OR "Information and Computation"` (no journal extension of *STACS 2009*).
4. `"limitedness" OR "star height" OR "matrix" "Kirsten" "2009" "undecidable"` (no matching result).
5. `("metatransition" OR "meta-transition" OR "stabilization") ("Kirsten" OR "Lombardy") ("membership" OR "undecidable" OR "decidable")` (only *STACS 2009*).
6. `"MT(Z" "undecidable" OR "decidable" OR "membership"` (only *STACS 2009*).

## 5. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`** skipped (`$0` daily budget until `2026-12-25T04:40Z`).
2. **Unread non-OA / survey / thesis S2 records (`37` of `54` — metadata checked):** highest-priority unread items for G3: `D. Kirsten` *TCS* 2012 (`10.1016/j.tcs.2011.11.006`, ScienceDirect), `S. Almagor` *ACM SIGLOG News* 2026 (`10.1145/3832064.3832068`), `P. Paul` 2020 PhD thesis (`phd/dnb/Paul20`), `L. Daviaud` *SIGLOG News* 2020 / *LATA* 2020 (`PMC7206638`), `S. Bala` *MFCS* 2013 / *LATA* 2013, `M. Bojańczyk` *DLT* 2009, `T. Colcombet` *DCFS* 2015, `Almagor–Boker–Kupferman` *JACM* 2016, `Kostolányi` *MST*'23/*I&C*'23/*CSR*'22, `Daviaud–J–L–M–P` *JCSS* 2021, `Paul` *MST* 2021/2024, `Aminof–Kupferman–Lampert` *TCS* 2013, `Kreutzer–Riveros` *LICS* 2013, `Boichut–HK` *RP* 2009, `Badouel et al.` *CDC* 2011, `Jezequel` 2012 thesis, `Kupferman` *FnT* 2022.
