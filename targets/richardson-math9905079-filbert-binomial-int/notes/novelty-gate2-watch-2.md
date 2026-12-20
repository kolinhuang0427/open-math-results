# Gate 2 Novelty Audit (`watch-2`) — `richardson-math9905079-filbert-binomial-int`

- **Verdict:** **`PASS`** (zero prior proof, disproof, erratum, retraction, or preprint collision found)
- **Timestamp:** `2026-12-20T12:28Z`
- **Target:** Thomas M. Richardson, *"The Filbert Matrix"*, `arXiv:math/9905079v1` (`1999-05-12`, **27.6 yrs**; *The Fibonacci Quarterly* **39**(3):268–275, 2001, `doi:10.1080/00150517.2001.12428733`), §5 unnumbered Conjecture (`math_9905079.src` L501–507).

## 1. Verbatim Primary Source

- **`math_9905079.src` (867 lines):** Verified verbatim L488–507 ($b_k(r) = \binom{k+r-1}{r}$, unnumbered `\begin{conj}`: $R_n(b_k(r))^{-1} \in \mathbb{Z}^{n\times n} \iff n \equiv 0, 1 \pmod q$ for all prime powers $q \mid r$). Live `arxiv_fetch.py abs math/9905079 --no-cache` confirms `v1` (`12 May 1999`) is latest (`arxiv.org/tb/math/9905079` returned no external URLs).

## 2. Citation Graph & `#1245` Full `.src` Reads

- **Semantic Scholar (`DOI:10.1080/00150517.2001.12428733`):** Full **`38/38`** citations inspected (`next=None`). (`S2 ARXIV:math/9905079` returned `404`.)
- **Closed Gate 1 residuals:**
  - `10.2989/16073606.2017.1306596` (`OA:W2606943579`, full OA abstract read): Arıkan–Kılıç 2017 non-symmetric band matrices with Gaussian $q$-binomial coefficients (unrelated).
  - S2 `#9` (2018 Ph.D. thesis, Talha Arıkan, Hacettepe Univ., *"Some Families of Combinatorial Matrices and Their Algebraic Properties"*): verified via `search_web` to cover 6 matrix families ($q$-binomial band, super Catalan, Max-Min, non-sym/nonlinear Filbert, Hessenberg) — no $R_n(b_k(r))$ prime-power theorem.
- **OpenAlex single-work (`filter=cites:` daily-capped `HTTP 429`):**
  - `W4407277396` (*FQ* 2001): `cited=33, retr=False` (`2024:2, 2023:2, ...`) — covered by `S2=38/38`.
  - **`W1557337690`** (`math/9905079`): `cited=18, retr=False` (**`2025:1`**, `2020:1, 2015:2, 2014:1`). **Quota flag:** add `W4407277396` and especially `W1557337690` (`2025:1` unenumerated while `S2 ARXIV` `404`) to `watch/quota.txt` if promoted!
- **Full `.src` reads (`rc=0`):**
  - **`2005.08939/CatalanJacobi.tex` (Richardson 2020, full 540 lines read):** proves integrality of inverses of `Catbert` / $G^{(a,q/p)}$ for $q=\pm 1, \pm 2$ and $\frac{1}{q}G$; does NOT solve `math/9905079` §5.
  - **`math/0609283/assiutfinal.tex` L580–690 (Berg 2011):** proves $\left(\frac{1}{\alpha \binom{\alpha+i+j}{\alpha}}\right)^{-1} \in \mathbb{Z}$ for all $n$ (`cbthm:binomalpha`) and notes the $\alpha=2$ sharpening (L685–689) only — does NOT state or prove the *iff* prime-power condition for $R_n(b_k(r))$.
  - **`1502.08038`, `0902.1404`, `math/0703546`:** `0` relevant hits.

## 3. Independent `#1194` GitHub, Archives, Live arXiv & Web

- **GitHub API (`issues` + `repositories`, all `200 OK`):**
  - `search/issues`: `"Filbert matrix"` (`0`), `"9905079"` (`9` unrelated deps/PRs), `"reciprocal binomial" Hankel` (`5` unrelated, top inspected), `"Richardson" "Filbert"` (`2` unrelated).
  - `search/repositories`: `"Filbert matrix"` (`0`), `"reciprocal Hankel"` (`0`).
- **Aggregators & snapshots:**
  - `Figshare`: `"Filbert matrix"` (`0`), `"reciprocal Hankel" binomial` (`5` unrelated hits inspected).
  - `HexagonMath`: `0/0/0`.
  - `Zenodo`: `"9905079"` (`0`), `"reciprocal Hankel"` (`0`), `"Filbert matrix"` (`1`: `10100559` *Generalized Cauchy Determinants*, generalized Fibonacci only).
  - `isitsolved.com`: `0` relevant (`931d169a2997` is `SL_3(16)`). `novelty_grep.py` & `watch-4`/`watch-1` snapshots: `0` hits.
- **Live `arXiv` (`--no-cache`, `3/3` queries):** only `math/9905079v1`.
- **`search_web` (`5` synonym-shift queries):** inverse reciprocal binomial Hankel integer entries, Richardson Filbert binomial, shifted Jacobi Hilbert matrix, `1/C(i+j)` prime power, Talha Arıkan 2018 thesis → `0` prior proofs.

## 4. Disclosed Residuals (for Gate 3)

- `OA filter=cites:` daily-capped (`HTTP 429`; **`W1557337690` has `2025:1`** unenumerated because `S2 ARXIV:math/9905079` returned `404` — flag `W1557337690` + `W4407277396` for `watch/quota.txt`).
- `CR` returned `HTTP 429` on `10.1080/00150517.2001.12428733` & `10.2989/16073606.2017.1306596` (Gate 1 checked 17/18 CR DOIs; `16073606` closed via OA abs).
- Paywalled empty-abstract VoRs listed in `TARGET.md` L60–76.
