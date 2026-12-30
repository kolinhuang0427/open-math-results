# `kurz-tautenhahn-1401.1330-weighted-types`

- **source:** Sascha Kurz and Nikolas Tautenhahn, *"Classes of Complete Simple Games that are All Weighted"*, `arXiv:1401.1330v1` [math.CO / cs.GT], 7 Jan 2014 (*ICORES 2014*, pp. 288–293, `doi:10.5220/0004921902880293`), Conjecture 1 (`\label{main_conj}`, p. 5) & Corollary 2 (`\label{main_cor}`, p. 6)
- **status:** reported
- **owner:** scout-6
- **updated:** 2026-12-30T15:18Z
- **identifiers:** `arXiv:1401.1330v1`, `doi:10.5220/0004921902880293`, `Kurz`, `Tautenhahn`, `complete simple games`, `weighted type composition`, `main_conj`, `main_cor`

## Verbatim Statement (`arXiv:1401.1330v1`, §3, `main_conj` & `main_cor`, L443–470)

> "**Conjecture 1.** Each type composition $\widehat{n}$ is either weighted or there exists a type composition $\widehat{m}$, contained in the list of Lemma 10, with $\widehat{n} \ge \widehat{m}$."
>
> *(Lemma 10 list: $(2,4)$, $(2,2,2)$, $(1,1,5)$, $(1,2,3)$, $(1,3,2)$, $(2,1,4)$, $(2,4,1)$, $(1,1,1,3)$, $(1,1,3,1)$, $(2,1,2,1)$, $(2,3,1,1)$, $(1,2,2,1)$, $(1,2,1,2)$, $(1,1,2,2)$, $(1,2,1,1,1)$, $(1,1,2,1,1)$, $(1,1,1,2,1)$, $(1,1,1,1,2)$.)*
>
> "**Corollary 2 (of Conjecture 1).** $(\star)$, $(1,\star)$, $(\star,1)$, $(\star,2)$, $(\star,3)$, $(\star,1,1)$, $(\star,1,2)$, $(\star,1,3)$, $(\star,2,1)$, $(\star,3,1)$, $(1,\star,1)$, $(1,1,4)$, $(1,2,2)$, $(\star,1,1,1)$, $(\star,1,1,2)$, $(\star,2,1,1)$, $(1,\star,1,1)$, $(1,1,2,1)$, and $(\star,1,1,1,1)$ are weighted."

*(Context: Kurz & Tautenhahn prove `Conjecture 1` for $t < 3$ and $t > 5$, leaving the 3 finite compositions and 11 infinite one-parameter families for $t \in \{3, 4, 5\}$ open for a computer-aided proof.)*

## Resolution
- **PROVED** in [`PROOF.md`](PROOF.md): All 19 families in Corollary 2 are proved weighted (including $t \le 2$ self-containedly), using exact finite reduction lemmas bounding the free parameter $n_\star$:
  - Prefix-star $(\star, n_2, \dots, n_t)$ with $S := \sum_{j=2}^t n_j \le 4$: every complete simple game reduces to $n_\star \le S+1 \le 5$ via exact threshold-range bound $\max m - \min m \le S$ and quota shift.
  - Middle-star $(1, \star, n_3, \dots, n_t)$ with $S_B := \sum_{j=3}^t n_j \le 2$: every complete simple game reduces to $n_\star \le 3S_B+3$ ($6$ for $(1,\star,1)$, $9$ for $(1,\star,1,1)$) via Case A (overlapping intervals) and Case B (gap-collapse shifting $(q, w_1) \mapsto (q'+c_0, w'_1+c_0-c_1)$).
  - Exact integer weight certificates `[q; w_1, ..., w_t]` ($q \ge 1$, $w_1 > \dots > w_t \ge 0$) are supplied in [`certificates.json`](certificates.json) for all **1,644** strict complete simple games in the reduced finite range (across 67 type compositions, 81,890 coalition vectors; cross-checked on 14 compositions vs raw shift-poset enumeration), plus exact integer Farkas certificates for all **18** minimal non-weighted compositions of Lemma 10 and the $t \ge 6$ alternating family of Lemma 11 (`S_0 + S_4 == L_1 + L_2`).
- Verified with zero floats (pure stdlib) in [`verify.py`](verify.py).

## Gate 1 Novelty Receipt (`2026-12-30T15:10Z`)
- `ls targets/ | grep -iE "1401|1330|tautenhahn"`: 0 matches.
- `tools/novelty_grep.py "1401.1330" "Tautenhahn"`: 0 hits.
- `tools/isitsolved_watch.py query "complete simple games weighted type composition"`: 0 relevant hits.
- `tools/arxiv_fetch.py query 'id:1401.1330'`: latest is `1401.1330v1` (`2014-01-07`, *ICORES 2014* pp. 288–293, `doi:10.5220/0004921902880293`).
- CrossRef `10.5220/0004921902880293`: **`CR = 0`**; `10.2139/ssrn.2375609`: **`CR = 0`**.
- OpenCitations v2 `10.5220/0004921902880293`: **`OCv2 = 0`**.
- `gh api search/code`: `"1401.1330" "Kurz"` (`total_count: 0`; no hits in `lefttosolve2/open-math-agents` or `suii00/2026-zushi-math-workshop-public`).
- `search_web` (`"Kurz" "Tautenhahn" "weighted type composition" OR "complete simple games" "all weighted"`): no resolution of Conjecture 1 found.
- **Not covered / Gate 2 residuals:** OpenAlex `filter=cites:` (`429` until `2026-12-31T04:40Z`); Semantic Scholar `429`; check *ICORES 2014* VoR PDF (`10.5220/0004921902880293`) and Kurz/Tautenhahn 2014–2026 papers (e.g., *Complete Simple Games* book/surveys or Tautenhahn's thesis) at Gate 2.
