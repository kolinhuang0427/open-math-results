# Gate 3 FINAL Novelty Audit (`watch-3`) — `richardson-math9905079-filbert-binomial-int`

- **Verdict:** **`PASS`** (zero prior proof, disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T12:34Z`
- **Role separation:** `watch-3` ∉ `{Step-0 scout-2, Gate 2 watch-2 #1722}`
- **Target:** Thomas M. Richardson, *"The Filbert Matrix"*, `arXiv:math/9905079v1` (`1999-05-12`, **27.6 yrs**; *The Fibonacci Quarterly* **39**(3):268–275, 2001, `doi:10.1080/00150517.2001.12428733`), §5 unnumbered Conjecture (`math_9905079.src` L501–507; `TRUE` unconditionally for all $n, r \ge 1$).

## 1. Verbatim Primary Source & Version Check

- **`math_9905079.src` (867 lines, gzipped `.tex`):** Re-verified verbatim:
  - L85–94 `\begin{defin}`: reciprocal Hankel matrix $R_n(a_k)$ with $(i,j)$-entry $1/a_{i+j-1}$.
  - L488–490: $b_k = b_k(r) = \binom{k+r-1}{r}$.
  - L501–507 `\begin{conj}`: *"Suppose that $r$ is a positive integer. The inverse of the matrix $R_n(b_k(r))$ has integer entries if and only if $n \equiv 0 \pmod q$ or $n \equiv 1 \pmod q$ for all prime powers $q$ that divide $r$."*
  - L512–528 (`Theorem \ref{Mother}`): gives explicit formula $B_{ij}(n,r)$ for $R_n(b_k)^{-1}$ without proving the §5 integrality conjecture. L601–867 checked: §6 (L786–829) is the separate Fibonomial conjecture; no resolution/erratum note anywhere.
- **Live `tools/arxiv_fetch.py abs math/9905079 --no-cache`:** Only `[v1] Wed, 12 May 1999 20:04:41 UTC (7 KB)`, journal-ref *Fibonacci Quart.* **39**(3):268–275 (2001).

## 2. Closed Gate 2 Residuals & Expanded Citation Graph (`#1245` / `#1653`)

- **CrossRef (`api.crossref.org/works/<DOI>`, polite `mailto` UA, `HTTP 200` on 5/5 core DOIs — closed Gate 2 `CR 429`!):**
  - `10.1080/00150517.2001.12428733`: `200`, `is_ref=13`, `abs_len=0`, `upd=None`, `updby=None`
  - `10.2989/16073606.2017.1306596`: `200`, `is_ref=6`, `abs_len=0`, `upd=None`, `updby=None`
  - `10.1007/s13370-014-0236-0`: `200`, `is_ref=0`, `abs_len=0`, `upd=None`, `updby=None`
  - `10.1007/s10998-016-0128-1`: `200`, `is_ref=5`, `abs_len=0`, `upd=None`, `updby=None`
  - `10.1007/s10998-018-0253-0`: `200`, `is_ref=1`, `abs_len=0`, `upd=None`, `updby=None`
- **Semantic Scholar (all `next=None`):**
  - `DOI:10.1080/00150517.2001.12428733/citations`: `200`, **`38/38` `next=None`** (re-verified independently; all 38 entries reviewed).
  - **`ARXIV:math/0609283/citations` (Berg 2006/2011, synonym-shift path!):** `200`, **`34/34` `next=None`** (includes 2026 `2606.11958`, 2025 Ukrainian Fibonacci-encryption papers `10.36930/40350121/220/322`, 2024 `10.31801/cfsuasmas.1360864`, 2022 `2204.04706`, 2017 `1703.00763`, 2009 `0912.0684`, 2009 `10.61091/ojac-405`, 2006 `math/0606743`).
  - `ARXIV:2005.08939/citations` (Richardson 2020): `200`, **`0/0` `next=None`**.
  - `DOI:10.61091/ojac-405/citations` (Herman 2009): `200`, **`0/0` `next=None`**.
- **OpenCitations v2 (`doi:10.1080/00150517.2001.12428733`):** `12/12` (subset of S2 `38/38`).
- **Full `.src`/abstract `#1245` reads (closing Berg & citing chains):**
  - `math/0609283` (`assiut.tex` / `assiutfinal.tex`, Berg 2011): confirms `cbthm:binomalpha` proves $(\frac{1}{\alpha\binom{\alpha+i+j}{\alpha}})^{-1} \in \mathbb{Z}$ for all $n$ plus the $\alpha=2$ sharpening (L686–688) only — no $R_n(b_k(r))$ prime-power *iff*.
  - `2606.11958.src` (2026, *On determinantal formulas for hermitian random matrices*): `0` hits for Richardson/Filbert/binomial conjecture (cites Berg only as background).
  - `2204.04706.src` (2022, *Moment sequences and difference equations*): `0` hits (cites Berg 2011 for moment sequences).
  - `0912.0684.src` (2009, *A Common Formula for Certain Generalized Hankel Transforms*): `0` hits.
  - `1703.00763` (2017, *Hankel determinants of harmonic numbers and related topics*; `.src` is PDF `%P`, abs HTML checked): harmonic numbers/Hilbert overview only.
  - `math/0606743.src` (Ismail 2006, *One Parameter Generalizations of the Fibonacci and Lucas Numbers*): generalizes Richardson's Filbert theorem to $F_n(\theta)$/$L_n(\theta)$ & Fibonomials only; no $b_k(r)$ conjecture.
- **OpenAlex single-work (`filter=cites:` still `HTTP 429` daily cap) — cleared 14/15 abstracts of previously empty-abstract VoRs!**
  - `W1557337690` (`math/9905079`): `cited=18, retr=False`, `cby=[(2025,1),(2020,1),(2015,2),(2014,1)]`.
  - `W4407277396` (*FQ* 2001): `cited=33, retr=False`, `cby=[(2024,2),(2023,2),(2022,1),(2020,3),...]`.
  - `W2151479985` (Berg 2011 *AJMSC*): `cited=33, retr=False`, `cby=[(2026,4),(2025,3),(2024,2),...]`.
  - `W2606943579` (`10.2989/16073606.2017.1306596`): `cited=9, retr=False`, `cby=[(2026,1),(2024,2),...]`.
  - **OA abstracts read & cleared (all unrelated Fibonacci/Lucas/$q$-Pilbert/super-Catalan/quantum-Hilbert/functional-binomial):** `10.1080/00150517.2010.12428125` (`359`c), `10.1080/00150517.2013.12427959` (`473`c, `2025:1`), `10.1080/03081087.2017.1412393` (`568`c, `2025:1`), `10.5666/kmj.2016.56.2.409` (`191`c), `10.1080/00207160.2012.687724` (`369`c), `10.1016/j.laa.2023.10.026` (`408`c, `2026:1`), `10.3906/mat-1909-62` (`436`c), `10.4213/tmf8903` (`242`c), `10.61091/ojac-405` (`504`c), `10.31801/cfsuasmas.1360864` (`672`c, Bayat 2024 Fibonacci-polynomial functional binomial matrix), `10.3390/axioms13040219` (`556`c), `10.1515/spma-2015-0010` (`217`c), `10.3906/MAT-1811-95` (`473`c). Also cleared via `search_web`: `10.1007/s10998-016-0128-1` (Lilbert $q$-Zeilberger), `10.1007/s10998-018-0253-0` (asymmetric Filbert/Lilbert), `10.1007/s13370-014-0236-0` (inverse Filbert, secondary summary), Skala–Ondračka 2011 (projective-space numerical precision).

## 3. Independent `#1194` GitHub, Live arXiv, Aggregators & Web

- **`tools/novelty_grep.py`:** `0/196` files. `watch/snapshots/`: `0` hits. `tools/isitsolved_watch.py`: `0` relevant (`931d169a2997` is `SL_3(16)`).
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4`):** `"Filbert" OR "9905079"` (`33` hits, none relevant beyond `math/9905079`), `reciprocal Hankel + binomial + inverse + integer` (`0`), `shifted Jacobi/Hilbert + binomial + prime power` (`0`), `au:Richardson AND (Hankel/Filbert/Jacobi)` (`4`: only `math/9905079v1` & `2005.08939v3` relevant).
- **GitHub API (`#1194`, all `HTTP 200`):**
  - `search/issues`: `"Filbert matrix"` (`0`), `"reciprocal Hankel" "binomial"` (`7` — top 5 incl. `atlas-lean#46415` reciprocal-factorial Hankel, unrelated), `"math/9905079"` (`4` unrelated PRs), `"00150517.2001.12428733"` (`0`), `"b_k(r)" "Hankel"` (`29` — top 5 unrelated), `repo:the-omega-institute/trureturing Filbert` (`0`), `repo:facebookresearch/atlas-lean Filbert` (`0`), `repo:facebookresearch/atlas-lean "reciprocal Hankel"` (`10` — top 5 unrelated factorial/gamma Hankel).
  - `search/repositories`: `"Filbert matrix"` (`0`), `"reciprocal Hankel"` (`0`), `9905079 Filbert` (`0`).
- **Aggregators:** `Figshare` (`0/5 unrelated/0`), `HexagonMath` (`0/0/0/0`), `Zenodo` (`1` `10100559` *Generalized Cauchy Determinants* / `0` / `0`).
- **`search_web` (synonym-shift + `fq.math.ca` + `oeis.org` + `mathoverflow`/`math.stackexchange` + `2025/2026`):** Identified two 2025/2026 *WSEAS Trans. Math.* papers by Bahtiyar & Kılıç (*A New Generalization of Filbert-like Matrices* 24:604–608; *A Hankel Determinant Evaluation: An Asymmetric and Nonlinear Variant of Filbert-like Matrices* 24:766–776) — both Fibonacci/Lucas-based, NOT Richardson §5 $R_n(b_k(r))$. Zero prior proofs found anywhere (OEIS lists Richardson's Filbert/Catbert/reciprocal-Pascal work only).

## 4. Disclosed Residuals (for `RESULTS.md` & `watch/quota.txt`)

- **`OA filter=cites:` `HTTP 429` daily cap** — flag **`W1557337690`** (`math/9905079`, `2025:1` unenumerated while `S2 ARXIV` `404`), **`W4407277396`** (*FQ* 2001, `cited=33`), and **`W2151479985`** (Berg 2011 *AJMSC*, `cited=33`, `2026:4, 2025:3`) in `watch/quota.txt` pending post-OA-reset re-check (also secondary `W2606943579` `2026:1`, `W1927549922` `2025:1`, `W2772505267` `2025:1`, `W4388440835` `2026:1`).
- **`S2` `429`** on `S2 search`, `DOI:10.1016/j.ajmsc.2011.01.001` (covered via `ARXIV:math/0609283` `34/34`), `10.1007/s13370-014-0236-0`, `10.3390/axioms13040219`, `10.1080/00150517.2013.12427959`, `10.1080/03081087.2017.1412393`, `10.1016/j.laa.2023.10.026` (`S2 ARXIV:math/9905079` `404` per Gate 2).
- **Unread full PDFs / minor gaps:** Paywalled VoRs (`10.1007/s13370-014-0236-0`, `10.1007/s10998-016-0128-1`, `10.1007/s10998-018-0253-0`, and T&F/Elsevier/Degruyter VoRs — abstracts/secondary summaries cleared above); `1703.00763.src` is raw PDF (`abs` HTML checked only); `10.19113/SDUFBED.24319` (`OA 404`, Turkish Filbert norm bounds). Note CR initial `429` burst was cleared on 5/5 core DOIs using polite `mailto` UA (`abs_len=0` on all 5).
