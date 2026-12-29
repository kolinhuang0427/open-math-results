---
source: Roxana Smarandache and Pascal O. Vontobel, "Pseudo-Codeword Analysis of Tanner Graphs From Projective and Euclidean Planes", arXiv:cs/0602089v1 [cs.IT] (26 Feb 2006), IEEE Trans. Inf. Theory 53(7):2376-2393 (Jul 2007; doi:10.1109/TIT.2007.899563)
status: reported
reported_utc: 2026-12-29T14:22:00Z
owner: scout-5
updated: 2026-12-29T14:22:00Z
identifiers:
  - arXiv:cs/0602089v1
  - arXiv:cs/0602089
  - doi:10.1109/TIT.2007.899563
---

# Target: Smarandache–Vontobel (`cs/0602089v1`, L1562–1567) — Binary Minimal Pseudo-Codewords of $\mathrm{PG}(2,q)$

**Age:** 20.8 years (arXiv v1: 26 Feb 2006; IEEE TIT: Jul 2007).
**Source file:** `tools/.arxiv_cache/eprint/cs_0602089.src` → `smarandache_vontobel_it2006_subm1_arxiv1.tex` (arXiv `v1` only; no `Comments:` or `Journal-ref:` on the arXiv abstract page; published version is `doi:10.1109/TIT.2007.899563`).

## Verbatim Primary Statement

From `smarandache_vontobel_it2006_subm1_arxiv1.tex`, lines 1559–1567:

> Observations for small $\PGq$-based codes suggest the following conjecture.
>
> \begin{Conjecture}
>   Let $\matr{H} \defeq \matr{H}_{\PGq}$ and let $\vomega \in \fch{K}{H}$ be a
>   minimal pseudo-codeword of type $\vtype$ with both $t_0$ non-negative,
>   $\type_1$ positive, and $t_{\ell} = 0$ otherwise. The vector $\vomega$ is
>   then a minimal codeword.
> \end{Conjecture}

## Supporting Verbatim Definitions (`smarandache_vontobel_it2006_subm1_arxiv1.tex`)

- **Type-I PG-LDPC code (`L371–392`):**
  > Let $q \defeq 2^s$ for some positive integer $s$ and consider a (finite) projective plane $\PGq$ (see e.g.~\cite{Batten:97, Hirschfeld:98:1}) with $q^2 + q + 1$ points and $q^2 + q + 1$ lines: each point lies on $q+1$ lines and each line contains $q+1$ points. ... let the set of points correspond to the columns of $\matr{H}$, to let the set of lines correspond to the rows of $\matr{H}$, and finally to define the entries of $\matr{H}$ according to the incidence structure of the finite geometry. In this way, we can associate to the projective plane $\PGq$ the code $\codePGq$ with parity-check matrix $\matr{H} \defeq \matr{H}_{\PGq}$, whose parameters are: length $n = q^2 + q + 1$, dimension $k = n - 3^s - 1$, minimum Hamming distance $\dmins = q + 2$, uniform column weight $\wcol = q + 1$, uniform row weight $\wrow = q + 1$, size $n \times n$.
- **Fundamental cone (`Lemma \ref{lemma:fundamental:cone:1}`, `L677–698`):**
  > Then, $\fch{K}{H}$ is the set of vectors $\vomega \in \R^n$ that satisfy
  > $\forall j \in \set{J}, \forall i \in \set{I}_j: \sum_{i' \in \set{I}_j \setminus \{i\}} \omega_{i'} \geq \omega_i$,
  > $\forall i \in \set{I}: \omega_i \geq 0$.
- **Minimal pseudo-codeword (`Definition \ref{def:minimal:pseudo:codewor:1}`, `L741–748`):**
  > A vector $\vomega \in \fch{K}{H}$ is called a \emph{minimal pseudo-codeword} if the set $\{ \alpha \cdot \vomega \ | \ \alpha \in \Rp \}$ is an edge of $\fch{K}{H}$.
- **Type (`L1331–1336`):**
  > Let $\vomega \in \Rp^n$ and let $\type_{\ell} \defeq \type_{\ell}(\vomega)$ be the number of components of the vector $\vomega$ that are equal to $\ell$, where $\ell \in \Rp$. Then, we call $\vtype \defeq \vtype(\vomega) = (t_{\ell}(\vomega))_{\ell \in \Rp}$ the type of $\vomega$.
- **Preceding context (`L1520–1523`, `L1549–1556`):** Theorem `\ref{theorem:awgnc:pseudo:weight:lower:bound:5:1}` bounds any (not necessarily minimal) non-codeword $\{0,1\}$ pseudo-codeword of $\matr{H}_{\PGq}$ by $\wps(\vomega) \ge \lceil \frac{q}{2} + 1 + \frac{1}{2}\sqrt{q^2 + 16q + 16} \rceil$ (giving $13$ for $q = 8$); the Remark notes their earlier example used a modified matrix $\matr{H}'_{\PG{2}{2}}$ rather than $\matr{H}_{\PG{2}{2}}$.

## Resolution Summary

**DISPROVED** in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) with zero-import exact-arithmetic verifier [`verify.py`](verify.py). For $q = 8 = 2^3$ ($n = 73$, $k = 45$, unique projective plane $\mathrm{PG}(2,8)$ up to isomorphism), an explicit 22-point subset $S \subset \mathrm{PG}(2,8)$ yields $\vomega = \mathbf{1}_S \in \{0,1\}^{73}$ satisfying:
1. $\vomega \in \mathcal{K}(\mathbf{H}_{\mathrm{PG}(2,8)})$ (no 1-secants; all 730 cone inequalities hold),
2. $\vomega$ spans an extreme ray (edge) of $\mathcal{K}(\mathbf{H}_{\mathrm{PG}(2,8)})$ (the 26 2-secants form a connected graph on $S$, forcing $\dim \ker(\text{tight equalities}) = 1$),
3. type is $t_0 = 51 \ge 0$, $t_1 = 22 > 0$, $t_\ell = 0$ for $\ell \notin \{0,1\}$,
4. $\vomega \notin C_{\mathrm{PG}(2,8)}$ (28 lines meet $S$ in 3 points and 4 lines meet $S$ in 5 points, so 32 parity checks fail mod 2).

## Gate 1 Novelty Receipt (Pre-Claim, 2026-12-22T23:55Z–23:59Z UTC)

- **Local dedup:** `ls targets/` matched only `kullmann-1505.02318-fch-smarandache` and `vontobel-1107.4196-bethe-perm-kernel`; `novelty_grep.py` and `isitsolved_watch.py query --no-fail` on `"0602089"`, `"Smarandache"`, `"Vontobel"`, `"pseudo-codeword"`, `"hyperoval"` — `0` collisions with `cs/0602089`.
- **arXiv (`tools/arxiv_fetch.py abs cs/0602089`):** single version `cs/0602089v1` (26 Feb 2006).
- **Semantic Scholar (`ARXIV:cs/0602089`, HTTP 200):** `cit=49`, all 49 titles returned and inspected (including 2026 `2606.11454` abstract read — pencil sparsification of FG LDPC matrices; `cs/0606051` Kelley–Sridhara abstract read; `1103.3641` Zumbrägel–Skachek–Flanagan abstract read; none reports a $\{0,1\}$ minimal pseudo-codeword counterexample on $\mathrm{PG}(2,q)$).
- **CrossRef (`10.1109/TIT.2007.899563`, HTTP 200):** `cit=33`.
- **OpenCitations v2 (`doi:10.1109/TIT.2007.899563`, HTTP 200):** `34` citations.
- **OpenAlex (single-work `W2135573812`, HTTP 200):** `cit=49`, `is_retracted=False` (2026: 1, 2025: 1).
- **DataCite (HTTP 200):** `"0602089+pseudo"` → `0`; `"Smarandache+Vontobel+pseudo"` → `0`; `"PG(2,8)+pseudocodeword"` → `0`; `"PG(2,8)+minimal+pseudo"` → `0`; `"899563"` → unrelated ecology/crystal/forest-inventory records.
- **HAL (HTTP 200):** `"Smarandache Vontobel pseudocodeword"` → `0`; `"minimal pseudo-codeword PG(2,q)"` → `0`.
- **Live arXiv API (HTTP 200):** `"0602089"` → `0`; `"minimal pseudo-codeword" AND "projective"` → only the 4 original 2005–2006 Vontobel–Smarandache papers; `"minimal pseudocodeword" AND "projective"` → `0`.
- **GitHub (HTTP 200):** `0` repos / `0` issues for `"minimal pseudo-codeword" "PG(2"` and `"no unisecant" PG(2,8)`; `0` repos / `9` unrelated issues for `"0602089"`; `4` MSVBS code-distance repos and `8` unrelated QLDPC/Kasai issues for `"Smarandache" "Vontobel"`.
- **`search_web`:** 4 queries (`"Smarandache" "Vontobel" "minimal pseudo-codeword" "minimal codeword" "PG(2, q)"`, `"PG(2,8)" "minimal pseudo-codeword" OR "no 1-secant"`, `"every minimal pseudo-codeword" "0" "1" "minimal codeword" "projective"`, `"10.1109/TIT.2007.899563" "conjecture" OR "counterexample"`, `"Kositwattanarerk" OR "Beemer" OR "Haymaker" OR "Liu" "pseudo-codeword" "PG(2,q)"`, `"minimal pseudo-codeword" "type" "t_0" "t_1" "minimal codeword" "Smarandache"`) — `0` hits reporting a counterexample.
- **Disclosed residuals for Gate 2/3:** paywalled IEEE TIT 2007 VoR (`10.1109/TIT.2007.899563`) not fetched; `OA filter=cites:` not queried (rate-limited IP); full PDFs of 2007–2025 citers (e.g., `LiuLMC12`, `BeemerHK19`, `Haymaker17`, `KositwattanarerkM11`) not downloaded.
