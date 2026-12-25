# Novelty Gate 2 — `kupferman-stacs2011.615-bounded-env-expspace` (`watch-2`)

- **Timestamp (UTC):** `2026-12-24T10:51Z`
- **Checker:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3 on this slug)
- **Verdict:** **`PASS`** (0 prior resolutions of `STACS 2011` §5 p. 624 `OPEN QUESTION`; Raju–Ehlers–Topcu `GandALF 2021` `arXiv:2109.08316` confirmed to improve only the lower bound `NP` → `PSPACE`, leaving the `2EXPTIME` upper bound unchanged)

---

## 1. Primary Paper, Verbatim Statement & License Verification

- **Paper:** Orna Kupferman, Yoad Lustig, Moshe Y. Vardi, Mihalis Yannakakis, *"Temporal Synthesis for Bounded Systems and Environments"*, *STACS 2011*, *LIPIcs* 9:615–626 (`doi:10.4230/LIPIcs.STACS.2011.615`).
- **VoR PDF fetched:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol009-stacs2011/LIPIcs.STACS.2011.615/LIPIcs.STACS.2011.615.pdf` (`HTTP 200`, 458,803 bytes, 12 pages, extracted via `PDFKit` to 48,248 chars).
- **License:** PDF confirms `Creative Commons License NC-ND` (matching `TARGET.md`'s `CC-BY-NC-ND-3.0`).
- **Verbatim §5, p. 624 (`===P10===`):**
  > `OPEN QUESTION: Is deciding s_real_{Σ_I,Σ_O,b}(A, ∞, k) 2EXPTIME-hard?`
- **Context verified (`Lemma 11`, `Theorem 12`, `Theorem 13`, pp. 624):**
  - `Lemma 11`: DFW of size $2^{k^{O(k)}}$ (summarized as $2^{2^{O(k)}}$ before Thm. 12) recognizing $L_k$ (and $\overline{L_k}$).
  - `Theorem 12`: *"Deciding $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A},\infty,k)$, for $b \in \{1,2\}$ is in `2EXPTIME`."*
  - `Theorem 13`: Any DFW recognizing $L_k$ has at least $2^{2^k}$ states.

---

## 2. Local Deduplication

- Workspace check across `targets/`: only `targets/kupferman-stacs2011.615-bounded-env-expspace` matched `kupferman|stacs2011\.615|bounded.?env|s_real`.

---

## 3. Citation Graph & Precursor / Journal Extension Check

- **OpenAlex:** **Skipped** — daily `$0` free budget exhausted (`Retry-After: 79134` at `06:41:06Z`, resets `2026-12-25T04:40Z`).
- **Semantic Scholar (`S2`):** `HTTP 200`, **`32` citing papers** enumerated (`2010–2026`, far exceeding `OCv2`'s `3` citers! Full list in `steps/2440/output.txt`). Includes 2019–2026 Kupferman follow-ups (`LIPIcs.CSL.2026.34`, `LIPIcs.MFCS.2025.64`, `arXiv:2503.10819`/`IEEE TSE'26`, `arXiv:2411.08635`/`LMCS'25`, `Raju–Bakirtzis–Topcu AAMAS'23`, `LIPIcs.CONCUR.2022.19`, `arXiv:2109.08316`/`EPTCS 346.4`, `arXiv:2109.03594`/`CAV'20`, `LIPIcs.CONCUR.2019.25`).
- **OpenCitations (`OCv2`):** `HTTP 200`, **`3` citing items**: `10.4204/eptcs.346.4`, `10.4230/lipics.csl.2012.92`, `arxiv:1108.0315v1` (all covered by `S2`).
- **Crossref:** `works/10.4230/LIPIcs.STACS.2011.615` returned `HTTP 404` (LIPIcs metadata gap).
- **Journal extension check:** `HAL` returned only the *STACS 2011* deposit (`numFound=1`); no paywalled journal version surfaced across `S2`/`HAL`/`search_web`.

---

## 4. OA Full-Text Scans (`13` / `14` Citing Papers + `arXiv API`)

### A. ArXiv `.tex`/`.bbl` scans (`8/9` retrieved; `1108.0315` returned `403`)
1. **`2109.08316`** (Raju, Ehlers & Topcu, *GandALF 2021*, `EPTCS 346.4`): explicitly confirms strengthening Kupferman et al.'s `NP` lower bound to **`PSPACE`-hard** via QBF, and leaves the `2EXPTIME` upper bound unchanged (comment: `<= 2EXPTIME`; `0` hits for `EXPSPACE`). **Clean — prior partial lower-bound follow-up.**
2. **`2503.10819`** (Kupferman & Leshkowitz, *Synthesis With Guided Environments*, *IEEE TSE'26*): `2EXPTIME`-complete LTL synthesis with guided environments; `0` hits for `EXPSPACE`/`k-generab`. **Clean.**
3. **`2411.08635`** (Kupferman, Leshkowitz & Shamash Halevy, *Synthesis with Privacy Against an Observer*, *LMCS 2025*): `EXPSPACE` hits are for LTL hiding (`\label{ltl hiding expspace}`); `0` hits for `STACS 2011`/`k-generab`/bounded transducers. **Clean.**
4. **`2109.03594`** (Almagor & Kupferman, *Good-Enough Synthesis*, *CAV'20*): `0` hits for `EXPSPACE`/`k-generab`. **Clean.**
5. **`1608.06567`** (Almagor & Kupferman, *CSL'16*, stochastic environments): `0` hits for `EXPSPACE`/`k-generab`. **Clean.**
6. **`1402.2698`** (Oliveira, 2014): cites `STACS 2011` only in bib (`0` hits for `s_real`/`EXPSPACE`/`k-generab`). **Clean.**
7. **`1106.1228`** (Lustig & Vardi, *EPTCS 54.1*, 2011, recursive components): `0` hits for `EXPSPACE`/`k-generab`. **Clean.**
8. **`2601.15756`** (Pettinau & Matheja, *TACAS'26*): `0` keyword hits. **Clean.**

### B. *LIPIcs* OA PDF scans (`5/5` retrieved via `PDFKit`)
1. **`LIPIcs.CSL.2026.34`** (Feinstein & Kupferman, *Memory Requirements in Non-Zero-Sum Games*): `0` keyword hits. **Clean.**
2. **`LIPIcs.MFCS.2025.64`** (Kupferman & Shenwald, *Positional-Player Games*): mentions bounded synthesis once in intro; `0` hits for `EXPSPACE`/`2EXPTIME`/`k-generab`. **Clean.**
3. **`LIPIcs.CONCUR.2022.19`** (Kupferman & Shamash Halevy, *Energy Games with Resource-Bounded Environments*): `2EXPTIME`-complete `Z`-reachability VASS games; `0` hits for `EXPSPACE`/`k-generab`. **Clean.**
4. **`LIPIcs.CONCUR.2019.25`** (Khalimov & Kupferman, *Register-Bounded Synthesis*): `0` hits for `EXPSPACE`/`2EXPTIME`/`k-generab`. **Clean.**
5. **`LIPIcs.CSL.2012.92`**: cites `STACS 2011` once in bib; `0` hits for `EXPSPACE`/`2EXPTIME`/`k-generab`. **Clean.**

### C. `arXiv` API topic searches (`HTTP 200`)
- `all:"k-generable" AND all:synthesis` -> `2` hits (`2205.07541v1` chemistry, `1106.0468v4` Boolean functional eqs — unrelated).
- `all:"bounded environment" AND all:synthesis AND all:EXPSPACE` -> `0`.
- `all:"bounded environments" AND all:synthesis AND all:2EXPTIME` -> `0`.
- `all:"bounded systems and environments"` -> `0`.

---

## 5. Mandatory Registries

| Registry | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `STACS.2011.615`, `s_real`, `k-generable`, `bounded environment synthesis` | `0` relevant hits (`s_real` matched Gauss real quadratic class number; `k-generable` matched Ramsey $R(5,5)$ / misc) |
| `lefttosolve.com` (`/api/problems?q=...&limit=5`) | `STACS.2011.615`, `k-generable`, `bounded environment synthesis` | `HTTP 200`; only unrelated fuzzy hits (`0` real hits) |
| `hexagonmath.org` (`/api/v1/works`) | `STACS.2011.615` | `HTTP 200`, `total=0` |
| `zenodo.org` | `"STACS.2011.615"` (`0`), `"s_real"` (`21` misc), `"Temporal Synthesis for Bounded Systems and Environments"` (`0`), `"k-generable"` (timeout) | `0` relevant hits (`1` timeout) |
| `hal.science` (`api.archives-ouvertes.fr`) | `"STACS.2011.615"` (`0`), title (`1`: original *STACS'11* deposit), `"k-generable"` (`0`) | `0` follow-up hits |
| `api.datacite.org` | `STACS.2011.615` (`0`), `"k-generable"` (timeout) | `0` hits (`1` timeout) |
| `api.figshare.com` (POST) | `STACS.2011.615` (noise), `k-generable synthesis` (catalysis noise) | `0` relevant hits |
| `api.github.com` | repos/issues `STACS.2011.615` (`0`/`0`), `k-generable` (`2114` noisy repos, `21` noisy issues) | `0` relevant hits |

---

## 6. `search_web` Queries (8 queries)

1. `"STACS.2011.615" OR ("Kupferman" "bounded" "synthesis" "STACS 2011") "EXPSPACE" OR "2EXPTIME"` — original paper only.
2. `("Orna Kupferman" OR "Kupferman" "Lustig" "Vardi") "bounded environment" OR "weakly-coordinated" OR "synthesis" "EXPSPACE" "2EXPTIME"` — original paper only.
3. `"bounded environment" "synthesis" "EXPSPACE" "2EXPTIME" "Kupferman"` — original paper only.
4. `"LIPIcs.STACS.2011.615" OR ("On the Complexity of Synthesis with Bounded" OR "Synthesis with Bounded" "Kupferman")` — original paper only.
5. `"k-generable" ("EXPSPACE" OR "2EXPTIME" OR "PSPACE" OR "Savitch" OR "synthesis")` — no `EXPSPACE` upper bound surfaced.
6. `("Adapting to the Behavior of Environments with Bounded Memory" OR "Memoryless Adversaries in Imperfect Information Games") ("EXPSPACE" OR "2EXPTIME" OR "PSPACE")` — `Raju–Ehlers–Topcu 2021` `PSPACE` lower bound only.
7. `"Synthesis with Guided Environments" OR "Energy Games with Resource-Bounded Environments" ("EXPSPACE" OR "2EXPTIME" OR "s_real" OR "STACS 2011")` — distinct models.
8. `"strong realizability" "bounded environment" OR "bounded environments" ("EXPSPACE" OR "PSPACE" OR "2EXPTIME")` — original `2EXPTIME` bound only.

---

## 7. Disclosed Residuals (Prioritized for Gate 3)

1. **`OpenAlex` `$0` exhausted until `2026-12-25T04:40Z`:** forward-citation graph relied on `S2` (`32`) + `OCv2` (`3`).
2. **Unread citing works from `S2` (paywalled / inaccessible):**
   - **Raju, Bakirtzis & Topcu (`AAMAS 2023`, *Memoryless Adversaries in Imperfect Information Games*, `10.5555/3545946.3598940`)** — direct follow-up by Raju & Topcu! Check at Gate 3 if OA copy exists.
   - **Kupferman (`SOFSEM 2012`, `softsem12.pdf`, TLS `CERTIFICATE_VERIFY_FAILED`, not bypassed)** and **Kupferman (`CSR 2016`, `10.1007/978-3-319-34171-2_1`)**.
   - **R. Ehlers (`arXiv:1108.0315`, `HTTP 403` on e-print; note `scout-3` already scanned its PDF)**.
   - PhD theses (`Neider'14`, `Oliveira'13`, `Peter'12/13`), `Almagor–Kupferman–Ringert–Velner CAV'17`, `Narodytska et al. CAV'14`, `Muscholl–Schewe MFCS'13`, `Peter–Finkbeiner FORMATS'12`, `Dimitrova–Finkbeiner–Torfah ATVA'19`/`CAV'19`, `Maoz–Ringert SoSyM'21`, `Filippidis–Murray ACC'16`, `Nishi CDC'14`, `Oliveira LATA'12`.
3. **Minor API gaps:** `Crossref 404` on `LIPIcs.STACS.2011.615`; `Zenodo` and `DataCite` timed out on `"k-generable"`.
4. **Scope check note for Gate 3:** Confirm whether `TARGET.md`'s recursion handles $k$ in **unary** vs **binary** matching `STACS 2011` Theorem 12 (`TARGET.md` notes $k$ in unary and $M_k = 2^{O(k|\Sigma_O|\log k + k\log|\Sigma_I|)}$ so $S(\mathcal{A},k)^2 \subseteq \mathbf{EXPSPACE}$; if $|\Sigma_I|, |\Sigma_O|$ grow polynomially in input size while $k$ is unary, check $k \cdot |\Sigma_O| \log k$ stays $\mathrm{poly}(n)$ — yes, exponent is $\mathrm{poly}(n)$ so $\mathbf{EXPSPACE}$!).
