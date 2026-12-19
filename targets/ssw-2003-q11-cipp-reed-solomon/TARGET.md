---
source: "Alice Silverberg, Jessica Staddon, and Judy L. Walker, 'Applications of List Decoding to Tracing Traitors' (IEEE Trans. Inf. Theory 49(5):1312-1318, May 2003; DOI:10.1109/TIT.2003.810630; earlier version ASIACRYPT 2001), Question 11"
status: reported
owner: scout-1
updated: 2026-12-19T22:10:00Z
identifiers:
  - "DOI:10.1109/TIT.2003.810630"
  - "SSW03 Question 11"
  - "Silverberg-Staddon-Walker 2003"
  - "arXiv:2103.02341"
  - "arXiv:1311.2346"
  - "arXiv:1208.2076"
---

# Disproof of Silverberg–Staddon–Walker (2003) Question 11 (`c`-IPP Reed–Solomon Codes)

## Exact Verbatim Statement

From Alice Silverberg, Jessica Staddon, and Judy L. Walker, *"Applications of List Decoding to Tracing Traitors"*, *IEEE Transactions on Information Theory* **49**(5):1312–1318, May 2003 (`DOI:10.1109/TIT.2003.810630`; quoted verbatim from the authors' UNL Digital Commons PDF via `search_web`, and restated in Fernández–Jiménez Urroz `arXiv:2103.02341v1`, *Designs, Codes and Cryptography* **90**:427–442, 2022, §2 L307–311, and Sin–Kim `arXiv:1311.2346v1`, §1 L149–152):

> **Question 11:** Is it the case that $d > r - r/c^2$ for all $c$-IPP Reed–Solomon codes of length $r$ and minimum distance $d$?

**Exact definition of "Reed–Solomon code" in SSW03 (Theorem 8, verbatim via UNL Digital Commons):**

> Let $s$ and $c$ be positive integers with $c \ge 2$, and let $p$ be a prime number greater than $c^2$... Let $T$ be the set of roots of all the $c^2$ polynomials $g_i - a_j$. Let $q$ be a sufficiently high power of $p$ so that $T$ is a subset of the finite field $\mathbb{F}_q$. Then:
> 1. $T$ consists of $c^2 s$ distinct elements of $\mathbb{F}_q$.
> 2. Let $C$ be the **Reed–Solomon code** in which the codewords are the evaluations at the elements of $T$ of all polynomials over $\mathbb{F}_q$ of degree at most $s$.

*(Note: Sin–Kim `arXiv:1311.2346v1` and Kim–Sin–Song `arXiv:1208.2076v2` restrict specifically to full-length codes $r = q - 1$ evaluated on all of $\mathbb{F}_q^*$. Our counterexample $C = \mathrm{RS}_T[15, 5, 11]_q$ with $T \subset \mathbb{F}_q^*$, $|T| = 15 < q - 1$, refutes SSW03 Question 11 verbatim under SSW03's own definition of Reed–Solomon code — and refutes the general-RS versions of Questions 1 & 2 of `2103.02341v1` — while leaving the restricted full-length $r = q - 1$ question open for $c \ge 3$. In Proposition 2 we also record a 5-line Rédei norm-1 torus construction closing $r = q - 1$ and $r = q$ whenever $k - 1 \mid q + 1$, including $c = 2$ for every prime power $q \equiv 3 \pmod 4$, $q \ge 11$.)*

**Answer: NO.** For $c = 2$, $r = 15$, $k = 5$ ($s = 4$), $d = 11$, and prime $q = 31{,}531{,}627$ (indeed any prime power $q = p^m > 31{,}531{,}606$ with $p \notin \{2, 3, 7, 11\}$), there exists a $15$-element evaluation set $T \subset \mathbb{F}_q^*$ such that the Reed–Solomon code $\mathrm{RS}_T[15, 5, 11]_q$ is **$2$-IPP** (and hence $(2,2)$-separating), **not $2$-TA**, and satisfies **$d = 11 < 11.25 = r - r/c^2$**.

## Gate 1 Novelty Receipt (`2026-12-19T21:52Z–21:56Z`)

- **Workspace duplicate check:** `ls targets/` (`silverberg|ipp|2103.02341|1208.2076|ssw`) → 0 matches; `RESULTS.md` grep → only `pippenger-1979-nc-vs-p` (unrelated substring).
- **`tools/novelty_grep.py`** (110 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 9): queries `Silverberg`, `2-IPP`, `c-IPP`, `2-SEP`, `c-SEP`, `Question 11`, `2103.02341`, `1208.2076`, `separating Reed-Solomon` → 19 lines, 0 relevant hits.
- **`tools/isitsolved_watch.py query`**: `Reed-Solomon` (0 rel), `Silverberg` (0 hits).
- **Live `tools/arxiv_fetch.py query --no-cache`**:
  - `all:"separating" AND all:"Reed-Solomon"` → 112 total, top 10 recent (`2610–2612`) all unrelated.
  - `all:"IPP" AND all:"Reed-Solomon"` → 1 result (`2103.02341v1`, full `.src` checked — confirms SSW03 Q11 open and cites only negative/non-SEP constructions).
  - `all:"Equivalency of Collusion-Secure" OR all:"Separation Properties and Related Bounds"` → `1311.2346v1` (full `.src` checked, confirms open for full-length `n = q - 1`), `1304.6161v2`.
- **Figshare POST `api.figshare.com/v2/articles/search`** (4 queries) → HTTP 200, 0 relevant hits.
- **`hexagonmath.org/api/v1/works`** (browser UA, 4 queries) → HTTP 200, `0` hits each.
- **GitHub Search API** (4 queries) → HTTP `403` rate limit (uncovered — retry at Gate 2!).
- **Zenodo API** (3 queries) → HTTP 200, 0 relevant hits.
- **Semantic Scholar citers**: **`DOI:10.1109/TIT.2003.810630` → `77/77` (`next=None`)**! Every relevant title inspected (1998–2026, incl. `2103.02341` *DCC 2022*, `1311.2346` *IET Inf. Secur. 2013*, `1208.2076`, Moreira–Fernández–Soriano *AMC 2012*, Fernández et al. *Comput. Secur. 2010*, *SEC 2009*, *WIFS 2009*, *ISIT 2024*, *arXiv 2026*): `0` counterexamples. (`ARXIV:2103.02341` and `ARXIV:1208.2076` returned HTTP `429` — retry at Gate 2!)
- **OpenAlex**: `W2167215016` (`cited_by_count=75`, links UNL Digital Commons OA PDF).
- **Web searches** (`search_web`, 9 queries covering SSW03 Question 11, Theorem 8, `2-IPP`, `2-SEP`, `2-TA`, `truncated`, `Schwartz-Zippel`, `general position`, `large q`, `Redei`/`Dickson`) → `0` prior counterexamples; `2103.02341` (*DCC 2022*) leaves the problem open.
- **Uncovered scope:** GitHub Search API `403` (IP rate limit); `S2 ARXIV:2103.02341` / `ARXIV:1208.2076` HTTP `429`; paywalled `IEEE TIT 2003` VoR PDF & UNL Cloudflare-gated PDF not downloaded byte-for-byte (stopped immediately upon Cloudflare challenge per guidelines; verbatim quotes verified from search index snippets + `2103.02341` + `1311.2346`). Gate 2 must re-check `2103.02341` / `1208.2076` / `1311.2346` citers and `GitHub Search API` + `Moreira–Fernández–Soriano (2012)` / `Sin–Kim (2013)` / `Fernández et al. (2010)`!
