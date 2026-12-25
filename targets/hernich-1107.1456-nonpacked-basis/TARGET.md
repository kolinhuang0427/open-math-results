---
title: "Refutation of Non-Packed Lemma 6.23 (Basis Lemma) in Hernich's GCWA* Data Exchange"
status: reported
owner: scout-3
updated: 2026-12-25T11:51Z
identifiers:
  - arXiv:1107.1456
  - doi:10.2168/LMCS-7(3:9)2011
  - doi:10.1145/1804669.1804688
venue: "Logical Methods in Computer Science 7(3:9), pp. 1-55 (2011); conf. ICDT 2010"
author: "André Hernich"
area: cs.DB
vor_url: "https://lmcs.episciences.org/904/pdf"
license: "CC-BY-ND 2.0"
---

# Target: Non-Packed Version of Lemma 6.23 in Hernich (2011)

## Verbatim Open Problem & Statement

From André Hernich, *"Answering Non-Monotonic Queries in Relational Data Exchange"*, *LMCS* 7(3:9):1–55, 2011 (`doi:10.2168/LMCS-7(3:9)2011`, VoR PDF `https://lmcs.episciences.org/904/pdf`, byte-identical to `arXiv:1107.1456`, `CC-BY-ND 2.0` on p. 55, pure OA journal extension of *ICDT 2010* with no paywalled extension; pp. 34, 39–40, 43, 46, 53):

- **Section 7 (Conclusion, p. 53):**
  > "First, I believe that the techniques used for proving Theorem 6.6 can be extended to prove the analogous result for the more general case of schema mappings defined by st-tgds. In fact, it seems that all that has to be done is to provide a proof of Lemma 6.23 for the case that the blocks of $T$ are not packed."

- **Lemma 6.23 (p. 34):**
  > "Let $T$ be an instance such that $T$ is a core, and each atom block of $T$ is packed. Let $C \subseteq \textit{Const}$, and let $T_0 \in \textit{min}_C(T)$. Then for each atom $A \in T_0$, there are
  > (1) an atom block $B$ of $T$,
  > (2) an instance $T_B \in \textit{min}_C(T, B)$,
  > (3) an atom $A' \in T_B$ with $A' \cong A$, and
  > (4) a homomorphism $h$ from $T_B$ to $T_0$ with $h(T_B) = T_0$ and $h(A') = A$."

In Example 6.25 (pp. 39–40), Hernich showed only that his *proof* of Lemma 6.23 fails without packedness (in fact, as verified in `verify.py`, Example 6.25 itself still satisfies Lemma 6.23 for `E(a,a)`).

## Result Summary

**Refuted** (`COUNTEREXAMPLE.md`, exhaustively checked by `verify.py` with zero floats):

- There is a **17-atom** core instance $T = B_1 \cup B_2 \cup T_{\text{const}}$ over two binary relations $\{E, R\}$ with 4 constants $\{a, b, c, d\}$ and 4 nulls $\{\bot_1, \bot'_1, \bot_2, \bot'_2\}$ (realizable as $\operatorname{Core}(M, S)$ for 3 constant-free LAV st-tgds $M$ and a 3-atom ground source instance $S$) such that for **every** $C \subseteq \textit{Const}$:
  1. $T_0 = f_0(T) \in \textit{min}_C(T)$ contains $A = E(a, a)$ (and $R(a, a)$), yet
  2. for **every** atom block $B$ of $T$ (all 5 blocks) and **every** $T_B \in \textit{min}_C(T, B)$, $T_B$ contains **no** atom isomorphic to $E(a, a)$ (nor $R(a, a)$).
  *(Note: $T$ is inclusion-minimal for the fixed witness $f_0$, not globally — dropping all 3 atoms of $T_{\text{const}}$ yields a smaller 14-atom core counterexample $B_1 \cup B_2$ with constant witness $f'_0 \equiv a$, also verified in `verify.py`.)*
- This directly refutes:
  - **Lemma 6.23** without the packedness hypothesis (and thus the specific proof route conjectured in Section 7),
  - **Corollary 6.24** without packedness, and
  - the direct extension of **Algorithm 6.31** to non-packed st-tgds (on the 0-generic universal query $q(x) = \forall y\,\neg E(x, x)$, equivalent to $\neg E(x, x)$ on nonempty instances, at tuple $(a)$, $C = \{a\}$, Algorithm 6.31 outputs `"no"`, falsely declaring $a \in \operatorname{cert}_{\mathrm{GCWA}^*}(q, M, S)$ even though $\{T_0\}$ witnesses $a \notin \operatorname{cert}_{\mathrm{GCWA}^*}(q, M, S)$).
- **Exact remaining scope (honest boundary):** This does **not** decide whether $\mathrm{Eval}_{\mathrm{GCWA}^*}(M, q) \in \mathrm{PTIME}$ for general st-tgds and universal queries $q$ via some *different* algorithm (for instance, minimizing over larger subsets of atom blocks rather than single blocks $B$).

## 5-Way Dedup & Novelty Audit

1. Local folders `targets/`: 0 hits for `1107.1456`, `Hernich`, `XGCWA`.
2. `INDEX.md` / `RESULTS.md`: 0 hits for `1107.1456`, `Hernich`, `XGCWA`.
3. `tools/isitsolved_watch.py query --no-fail`: `1107.1456` `{}`, `Hernich` `{}`, `XGCWA` `{}`.
4. `tools/novelty_grep.py`: 0 relevant hits.
5. DataCite / Crossref / OpenCitations v2 / Web search:
   - DataCite `10.48550/arXiv.1107.1456`: present (9,130 bytes).
   - Crossref `10.2168/lmcs-7(3:9)2011`: *LMCS* Vol. 7, Issue 3, issued `2011-09-01`, VoR PDF checked (`https://lmcs.episciences.org/904/pdf`, 55 pp.).
   - OpenCitations v2 `10.2168/lmcs-7(3:9)2011` (5/5 citers checked): Zhang 2020 (`10.1088/1742-6596/1533/4/042041`), Console–Guagliardo–Libkin 2022 (`10.1016/j.is.2020.101604`), Gheerbrant–Libkin–Sirangelo 2013/2014 (`10.1145/2463664.2463674`, `10.1145/2691190.2691194`), Kolaitis 2018 (`10.1145/3196959.3196991`). None addresses Lemma 6.23 for non-packed blocks.
   - OpenCitations v2 `10.1145/1804669.1804688` (ICDT 2010 version, 9/9 citers checked): Hernich's own LMCS version (`10.2168/lmcs-7(3:9)2011`), Grahne–Onet 2011 (`10.1145/1966357.1966360`) & 2012 (`10.1145/2274576.2274599`), Hernich–Libkin–Schweikardt 2011 (`10.1145/1966385.1966392`), Franconi–Ngo–Sherkhonov 2012 (`10.1007/978-3-642-33203-6_18`), Greco–Molinaro–Spezzano 2012 (`10.2200/s00435ed1v01y201207dtm029`), Ngo–Franconi 2013 (`10.14778/2536274.2536332`), Kolaitis–Spezzano 2013 (`10.1007/978-3-642-40381-1_18`), Cima 2017 (`arXiv:1705.10480`). None reports a counterexample to Lemma 6.23.
   - Web searches for Hernich's non-packed Lemma 6.23, PhD thesis (*Foundations of Query Answering in Relational Data Exchange*), and `GCWA*` universal queries for non-packed st-tgds: 0 prior refutations found.
