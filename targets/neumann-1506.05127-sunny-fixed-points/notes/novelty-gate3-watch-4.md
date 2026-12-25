# Gate 3 Novelty Check — `targets/neumann-1506.05127-sunny-fixed-points/`

- **Watcher:** `watch-4` (strictly independent: author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, Pass-2 blind Pro `PASS` by `audit-5`; `watch-2` excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T12:01:19Z`
- **Target:** Eike Neumann, *"Computational Problems in Metric Fixed Point Theory and their Weihrauch Degrees"*, *LMCS* **11**(4:20):1–44 (Dec. 29, 2015), `doi:10.2168/LMCS-11(4:20)2015`, `arXiv:1506.05127` (`https://lmcs.episciences.org/1621/pdf`, `CC-BY-ND 2.0`), §6 pp. 38–39: **Conjecture 6.5** (`Fix(P ∘ f) = Fix(f)` for sunny nonexpansive retraction $P$ and nonexpansive $f : K \to E$ with $\mathrm{Fix}(f) \neq \emptyset$, proved in arbitrary strictly convex Banach spaces) and **Conjecture 6.1** (computability of $\mathrm{Fix}^{-1} : \mathcal{K}^{\mathrm{co}}(K)\setminus\{\emptyset\} \rightrightarrows \mathcal{N}(K)$ in 2D smooth uniformly convex computable Banach spaces).
- **Verdict:** **PASS** — 0 prior resolutions of Conjecture 6.1 or verified prior statement of Conjecture 6.5 without `weakly inward` found; closed Gate 2's **`OpenAlex` gap** (`W2278644336`, **`51/51`** of `cited_by_count=55`), confirmed `S2 DOI` (`52`) and `OCv2` (`19`) unchanged, checked classical Banach-space SNR literature (`thai_fpt.pdf` Lemma 2.4 citing Takahashi 2000 & `jnsa_2008_1472.pdf` & `Song–Chen 2006` all require **`weakly inward`**), verified `Eike Neumann 2019` PhD thesis is on an unrelated topic (*Universal Envelopes of Discontinuous Functions*, Aston Univ.), **`PDFKit`-scanned 12 OA PDFs (314 pages / 760,048 chars)** clean, and cleared `novelty_grep`, `isitsolved`, `lefttosolve`, `mathdiscoveries.org/sitemap.xml`, `HexagonMath`, `Palomar`, `Zenodo`, `DataCite`, `HAL`, `Figshare`, `GitHub`, `arXiv API`, and 13 `search_web` queries.

## 1. Internal Watchlist & Mandatory Registries
- **`tools/novelty_grep.py`** (`"1506.05127" "LMCS-11(4:20)2015" "sunny nonexpansive" "Conjecture 6.5" "Conjecture 6.1" "Neumann" "Karlovitz"`): `100` truncated lines across `74/452` files — sampled hits are unrelated (von Neumann algebras, Dirichlet-to-Neumann maps, unrelated Conjecture 6.1 papers, Neumann–Pólya).
- **`tools/isitsolved_watch.py`:** `1506.05127`, `LMCS-11(4:20)2015`, `sunny nonexpansive`, `Eike Neumann` all `{}`; `sunny` (`1` unrelated), `Bruck` (`5` unrelated), `nonexpansive retraction` (`1` unrelated `IIS-C-3403` uniformly Lipschitzian threshold).
- **`lefttosolve.com`:** `1506.05127` (`200`, `total=17`, `rel=[]`); `sunny+nonexpansive` (`200`, `total=8` — all titles inspected: `mo-312279` Hilbert retract closed/convex, `1909.08195` Nivat, `mo-506354` PFA, `mo-453148` averaged nonexpansiveness, `mo-47105` multivalued $\ell^2$, `mo-421379`, `mo-210404`, `mo-414748` — all distinct).
- **`mathdiscoveries.org/sitemap.xml`:** `200` (`51,528` B, `532` URLs), `0` relevant hits (`arxiv-1701-04472-fixed-points-morphisms` and `microtransitive-banach-spaces-are-hilbert` unrelated).
- **`hexagonmath.org/api/v1/works`:** `200` on all 3 queries (`1506.05127`, `sunny nonexpansive`, `Eike Neumann fixed point`) — all `0`.
- **`data.palomar-registry.org/api/v1/results`:** `200` on all 3 queries (`1506.05127`, `sunny nonexpansive`, `Eike Neumann`) — all `0`.
- **`zenodo.org/api/records`:** `200` — `"1506.05127"` (`0`), `"sunny nonexpansive" AND "Fix"` (`0`).
- **`api.datacite.org/dois`:** `200` — `"1506.05127"` (`0`), `"sunny nonexpansive" AND "retraction"` (`5`, unrelated/prior-art proof-mining entries).
- **`api.archives-ouvertes.fr/search/`** (`fl=halId_s,title_s,producedDateY_i`): `200` on `"1506.05127"` (`0`), `"sunny nonexpansive"` (`0`).
- **`api.figshare.com/v2/articles/search`:** `200` — `1506.05127` (`10` unrelated hits), `sunny nonexpansive retraction` (`0`).
- **GitHub (`api.github.com/search/`):** `200` on all 4 queries — repos (`1506.05127`, `sunny+nonexpansive`) `0`/`0`; issues (`1506.05127`, `sunny+nonexpansive+retraction`) `0`/`0`.
- **arXiv API:** `200` — `id_list=1506.05127` still **`1506.05127v2`** (no `v3`); `"sunny nonexpansive" AND "strictly convex"` (`0`).

## 2. Citation Graphs & Closed Gate 2 Gaps
- **OpenAlex (closed Gate 2 `$0` skip):**
  - `W2278644336` (`10.2168/LMCS-11(4:20)2015`, `cited_by_count=55`): **`51/51`** citers fetched (`4` internal OA count-vs-query gap). All 2020–2026 and keyword-matching citers inspected (`2026`: `jca33005`, `2605.06129`, `2602.22741`, `2603.23708`, `zenodo.25166306`; `2025`: `s10589-025-00744-2`, `S0960129525000167`; `2024`: `02331934.2024.2390114`, `fpt-ro.2024.1.05`, `zaa/1741`; `2023`: `s10957-023-02192-6`, `2112.14525`, `jca30016`, `dm/924`; `2022`: `2108.13994`, `j.tcs.2022.09.001`).
  - OpenAlex classical SNR searches (`sunny nonexpansive retraction fixed point`, `nonself nonexpansive sunny retraction strictly convex`) surfaced the 2002–2024 classical papers scanned below.
- **Semantic Scholar:** `DOI:10.2168/LMCS-11(4:20)2015` HTTP `200`, `citationCount=52` (unchanged from Gate 2's `52/52`).
- **OpenCitations v2:** `10.2168/lmcs-11(4:20)2015` HTTP `200`, `19` (unchanged).
- **CrossRef:** `429` (stopped immediately, not retried).

## 3. `PDFKit` Full-Text Scans (12 OA PDFs, 314 pages, 760,048 chars)

| File / Source | Pages | Chars | Result |
|---|---:|---:|---|
| `thai_fpt.pdf` (Gunduz & Akbulut, *Thai J. Math.* 13(2):465–480, 2015) | 16 | 28,666 | Lemma 2.4 (`[15]` = Takahashi 2000) gives $F(PT) = F(T)$ **under `weakly inward`**, not mere $\mathrm{Fix}(T)\neq\emptyset$ |
| `jnsa_2008_1472.pdf` (*JNSA* 1(3), 2008) | 10 | 19,064 | Clean (`weakly inward`: 5 hits) |
| `namc_2024_35559.pdf` (*NAMC* 29, 2024) | 12 | 23,748 | Clean (`0` hits) |
| `aims_2023_361.pdf` (*AIMS Math.* 8(3), 2023) | 33 | 65,700 | Clean |
| `cambridge_2002.pdf` (*Bull. Austral. Math. Soc.* 2002) | 8 | 13,978 | Clean (`0` hits) |
| `arxiv_2603.23708.pdf` (2026 OA citer) | 54 | 148,770 | Clean (quasi-Fejér dynamical systems; 1 passing retraction ref) |
| `jca33005_2026.pdf` (*J. Convex Anal.* 33, 2026 OA citer) | 16 | 34,811 | Clean (retractive iterations) |
| `zenodo_25166306.pdf` (2026 quantum memory) | 34 | 113,545 | Clean (bib cite `[49]` only) |
| `dm_924_2023.pdf` (*Documenta Math.* 2023 OA citer) | 40 | 88,447 | Clean (2 passing `Neumann` refs only) |
| `zaa_1741_2024.pdf` (Sipoş, *ZAA* 2024 OA citer) | 17 | 36,885 | Clean (resolvent SNR onto `zer A`; notes Pinto forthcoming nonlinear SNR paper) |
| `arxiv_1206.4809.pdf` (Brattka–Le Roux–Miller–Pauly 2019) | 36 | 117,345 | Clean |
| `fpt_ro_2024.pdf` (Dinis–Pinto, *FPT* 2024) | 38 | 69,089 | Clean |

*(Note: harmless `CoreGraphics PDF has logged an error` emitted on `thai_fpt.pdf` and `arxiv_1206.4809.pdf`; full text extracted at `28,666` and `117,345` chars.)*

## 4. Web Searches (13 `search_web` queries; 1 transient `GenerateContent` error on `site:projecteuclid.org`)
- Checked classical `F(PT) = F(T)` / `F(QT) = F(T)` / `Fix(P ∘ f) = Fix(f)` across `strictly convex`, `sunny nonexpansive retraction`, `weakly inward`, `Reich`, `Bruck`, `Goebel`, `Takahashi`, `Kohlenbach`, `Song–Chen 2006`, `Matsushita`, `Saejung`, `Plubtieng`, `Shahzad`, `Pinto`, `Kopecká–Reich 2007`, and `Eike Neumann 2019` PhD thesis (*Universal Envelopes of Discontinuous Functions*, Aston Univ., unrelated topic).

## 5. Disclosed Residuals
1. **Priority classical Banach-space check (unread PDFs / `503` / HTML shell):**
   - `10.1155/2013/574215` (Yaqin Wang, *J. Appl. Math.* 2013, `projecteuclid.org` returned `1,157` B HTML shell, deleted; a `search_web` summary claimed `F(T) = F(QT)` in real smooth strictly convex Banach spaces, unverified in primary PDF — note Wang's paper may assume `weakly inward` like `thai_fpt.pdf` Lemma 2.4 and `Song–Chen 2006`, or could contain the 5-line lemma!).
   - `10.1155/FPTA.2005.233` (`503`), `10.1155/2007/59262` (`503`), Song & Chen (*J. Math. Anal. Appl.* 321:316–326, 2006, paywalled), `Takahashi (2000)` monograph, `Goebel–Reich (1984)` monograph, `Kopecká–Reich (2007)` *Banach Center Publ.* 77, and `Pinto` *"The finitary content of sunny nonexpansive retractions in nonlinear spaces"*.
   - **Note:** None of the above address **Conjecture 6.1** (computability of $\mathrm{Fix}^{-1}$ in 2D smooth uniformly convex computable Banach spaces).
2. **Other residuals:** `koernlein_diss_2016.pdf` (`tuprints` returned `7,470` B HTML shell, deleted); `OA` `4/55` internal gap; `CrossRef 429`; paywalled `j.tcs.2022.09.001` (*Realizing semicomputable simplices*), `s10589-025-00744-2`, `s10957-023-02192-6`, `02331934.2024.2390114`, `jca30016`, `j.na.2012.04.048`, `10.7858/eamj.2010.26.3.337`, `10.2996/kmj/1138043939`; `DBLP`/`ECCC` PoW (not bypassed).

## 6. Follow-Up Addendum (`2026-12-25T12:05Z`, per `#2460`) — **PRIOR LEMMA FOUND FOR CONJECTURE 6.5 ONLY**

- **Status change:**
  - **Conjecture 6.5 (Theorem 1, `Fix(P ∘ f) = Fix(f)`): `PRIOR ART FOUND` (partial collision / `CONTESTED.md` written)** — already proved **9 years before *LMCS* 2015** in full strictly convex generality (no smoothness, no boundedness of $K$, no 2D, **no `weakly inward` / boundary condition**!).
  - **Conjecture 6.1 (Theorem 2, computability of $\mathrm{Fix}^{-1} : \mathcal{K}^{\mathrm{co}}(K)\setminus\{\emptyset\} \rightrightarrows \mathcal{N}(K)$): `PASS` (unaffected, 100% novel)** — uses Conjecture 6.5 only as a helper lemma.
- **Primary prior-art citation (verified via `Crossref` & `S2`):**
  - **Shin-ya Matsushita and Wataru Takahashi**, *"Strong convergence theorems for nonexpansive nonself-mappings without boundary conditions"*, *Nonlinear Analysis: Theory, Methods & Applications*, Vol. **68**, Issue **2**, pp. **412–419** (Jan. 2008; online Dec. 13, 2006), `doi:10.1016/j.na.2006.11.007` (closed-access Elsevier VoR; `Lemma 3.1` & `Lemma 3.3`).
- **Verbatim secondary OA PDF verification (`PDFKit`-read directly):**
  - **Rabian Wangkeeree and Pramote Markshoe**, *"Viscosity Approximative Methods for Nonexpansive Nonself-Mappings without Boundary Conditions in Banach Spaces"*, *Applied Mathematical Sciences*, Vol. **2**, no. **22**, pp. **1053–1062** (2008), `https://www.m-hikari.com/ams/ams-password-2008/ams-password21-24-2008/wangkeereeAMS21-24-2008.pdf` (`122,453` B PDF, citing `[3]` = Matsushita & Takahashi `doi:10.1016/j.na.2006.11.007`):
    - Condition `(2.2.5)` (pp. 1055–1056): $Tx \in S_x^c$ for all $x \in C$, where $S_x = \{y \in C : y \neq x,\, Py = x\}$ *(typo in Wangkeeree for $y \in E$, since $T: C \to E$ and $P: E \to C$)* — i.e., $PTx = x \implies Tx = x$, equivalently $F(PT) = F(T)$.
    - **Lemma 2.2 (`[3, Lemma 3.1]`):** *"Let $C$ be a closed convex subset of a smooth Banach space $E$ and let $T$ be a mapping form [sic] $C$ into $E$. Suppose that $C$ is a sunny nonexpansive retract of $E$. If $T$ satisfies the condition (2.2.5), then $F(T) = F(PT)$, where $P$ is a sunny nonexpansive retraction from $E$ onto $C$."*
    - **Lemma 2.4 (`[3, Lemma 3.3]`):** *"Let $C$ be a closed convex subset of a strictly convex Banach space $E$ and let $T$ be a nonexpansive mapping from $C$ into $E$. Suppose that $C$ is a sunny nonexpansive retract of $E$. If $F(T) \neq \emptyset$ then $T$ satisfies the condition (2.2.5)."*
    - **Theorem 3.1 proof (p. 1057):** *"Since $F(T) \neq \emptyset$, using Lemma 2.2 and 2.4, we obtain $F(T) = F(PT)$."*
- **Additional checked OA PDFs & HTTP statuses in follow-up:**
  - `m-hikari.com` `chenrudongIJMA5-8-2007.pdf` (8 pp., `14,351` chars): requires `weakly inward` (Lemma 2.2).
  - `core.ac.uk/download/205384626.pdf`, `downloads.hindawi.com/journals/jam/2013/574215.{pdf,xml}`, `onlinelibrary.wiley.com/.../574215`, `downloads.hindawi.com/journals/fpta/{2005/233,2007/59262}.pdf`: all HTTP `403` (not bypassed); `europepmc` `hitCount=0`; `oa_song06` HTTP `429` (stopped immediately).
  - **Minor caveat:** Primary Elsevier VoR PDF of Matsushita & Takahashi (`10.1016/j.na.2006.11.007`) is closed-access and was not opened directly; exact statement confirmed verbatim via Wangkeeree & Markshoe (2008) pp. 1055–1057 (`[3, Lemmas 3.1 & 3.3]`).
- **Disposition recommendation:** Do **not** claim Conjecture 6.5 (Theorem 1) as a novel result; credit Matsushita & Takahashi (*Nonlinear Anal.* 68(2):412–419, 2008; online Dec. 2006, `doi:10.1016/j.na.2006.11.007`, Lemmas 3.1 & 3.3) as prior art, and report **Conjecture 6.1 (Theorem 2)** (which remains completely novel and unaffected) — plus sharpness Propositions 1–2 if desired.
