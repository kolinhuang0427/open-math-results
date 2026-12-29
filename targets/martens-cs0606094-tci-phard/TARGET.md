---
source: arXiv:cs/0606094v1 (conclusion.tex L24-25; Information and Computation 206(7):806-827, Jul 2008)
status: reported
reported_utc: 2026-12-29T07:54:04Z
owner: scout-1
updated: 2026-12-29T07:12:00Z
identifiers:
  arxiv: cs/0606094v1
  doi_journal: 10.1016/j.ic.2008.01.002
  s2: ARXIV:cs/0606094
  openalex: W2130093369
---

# $\mathsf{NL}$-Completeness of $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ (and $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$)

## Primary Source & Exact Open Problem

- **Paper:** Wim Martens, Frank Neven, and Marc Gyssens, *On Typechecking Top-Down XML Transformations: Fixed Input or Output Schemas*, `arXiv:cs/0606094v1` (posted `2006-06-21`, cached `tools/.arxiv_cache/eprint/cs_0606094.src`; extended abstract in *PODS 2004*); journal version *Information and Computation* 206(7):806–827, July 2008 (`doi:10.1016/j.ic.2008.01.002`, verified via CrossRef; `is-referenced-by-count: 15`). **20.5 years** since arXiv posting; **18.4 years** since journal publication.
- **Verbatim Open Problem Statement (`conclusion.tex`, `L21–25`):**
  > `It is striking, however, that in many cases, the complexity of typechecking does not decrease significantly by fixing the input and/or output schema, and most cases remain intractable. We have to leave the precise complexity (that is, the \ptime-hardness) of $TC^i[\cT_{nd,uc}$, DTD(SL)$]$ as an open problem.`
- **Also closes Table 1 (`fixed-schema.tex`, `L15–19`):** Both `in, nd,uc, DTD(SL)` and `in, nd,bc, DTD(SL)` were listed as `in PTIME`.
- **Verbatim Core Definitions (`cs_0606094.src`):**
  - **DTD (`definitions.tex`, `L234–239`):** `A {\em DTD} is a tuple $(d, s_d)$ where $d$ is a function that maps $\Sigma$-symbols to elements of $\cM$ and $s_d \in \Sigma$ is the start symbol.`
  - **SL-formulas (`definitions.tex`, `L286–307`):** `For every $a\in\Sigma$ and natural number $i$, $a^{=i}$ and $a^{\geq i}$ are \emph{atomic SL-formulas}; ``true'' is also an atomic SL-formula. Every atomic SL-formula is an SL-formula and the negation, conjunction, and disjunction of SL-formulas are also SL-formulas.` `The \emph{size} of an SL-formula is the number of symbols that occur in it, that is, $\Sigma$-symbols, logical symbols, and numbers (every $i$ in $a^{=i}$ or $a^{\geq i}$ is written in binary notation).`
  - **Deterministic tree transducer (`definitions.tex`, `L470–482`):** `A \emph{tree transducer} is a 4-tuple $T= (Q, \Sigma, q^0,R)$, where $Q$ is a finite set of states, $\Sigma$ is the input and output alphabet, $q^0\in Q$ is the initial state, and $R$ is a finite set of rules of the form $(q,a) \to h$... Transducers are required to be deterministic: for every pair $(q,a)$, there is at most one rule in $R$.`
  - **Non-deleting / bounded vs unbounded copying (`definitions.tex`, `L663–677`):** `A transducer is \emph{non-deleting} if no states occur at the top-level of any rhs.` `a transducer $T$ has \emph{copying width} $k$ if there are at most $k$ occurrences of states in every sequence of siblings in an rhs.`
  - **Fixed input alphabet (`fixed-schema.tex`, `L48–50`):** `From a complexity theory point of view, it is important to note here that the input and/or output alphabet then also becomes fixed.`
  - **Counterexample characterization (`fixed-schema.tex`, `L358–496`, Theorem `theo:nd,c,sl`):** reduces non-typechecking to reachability of $(q, a) \in RP$, node $u \in \mathrm{Dom}(\mathrm{rhs}(q, a))$ labeled $b$, representative $w \in \{0, \dots, k+1\}^s$ with $w \models d_{\mathrm{in}}(a)$, and integer feasibility of $\Phi = \Phi_1 \wedge \neg \Phi_2$ in fixed dimension $s$ with linear coefficients $k_j^c = \#_c(q_1[a_j] \cdots q_n[a_j])$, $k^c = \#_c(z_0 \cdots z_n)$ (unary, $\le |T|^2$) and binary thresholds $i$.

## Settlement Summary

**Theorem.** For every fixed input schema $d_{\mathrm{in}} \in \mathrm{DTD}(\mathrm{SL})$, $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})] \in \mathsf{NL}$ (and hence $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})] \in \mathsf{NL}$). Moreover, there exist fixed input schemas $d_{\mathrm{in}} \in \mathrm{DTD}(\mathrm{SL})$ (even over the 2-letter alphabet $\Sigma = \{r, a\}$) for which both $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$ and $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ are **$\mathsf{NL}$-complete** (and therefore **not** $\mathsf{P}$-hard unless $\mathsf{NL} = \mathsf{P}$).

The key insight is that in Theorem `theo:nd,c,sl`, although the thresholds $i$ in `d_out(b)` are written in **binary**, the constraint-matrix entries $k_j^c, k^c$ are bounded by $|T|^2$ (i.e., **polynomial / $O(\log n)$-bit**) and the dimension $s = |\Sigma_{\mathrm{in}}|$ is a **constant**. We prove a completely self-contained **Pointed Cone Integer Proximity Lemma** ($\|z^* - v\|_\infty < s (s-1)! M^{s-1} = \mathrm{poly}(|T|)$ for a vertex $v$ of the induced sign-cell polyhedron $P_C$), combine it with bit-by-bit deterministic logspace arithmetic for $\lfloor N_j / D \rfloor + d_j$ and Buss's (1987) $\mathsf{ALOGTIME} \subseteq \mathsf{L}$ evaluation of parenthesized Boolean formulas, and apply Immerman–Szelepcsényi ($\mathsf{coNL} = \mathsf{NL}$). We also note and close a minor omission in `fixed-schema.tex:450–454` by setting $\{a_1, \dots, a_s\} = \Sigma_{\mathrm{in}}$ so symbols unconstrained in $d_{\mathrm{in}}(a)$ are included.

Full proof in [PROOF.md](PROOF.md) (noting that `fixed-schema.tex:L821–894`, Theorem `theo:fix-io-nd-bc-nl-hard`(1), already gave 6-letter $\mathsf{NL}$-hardness, so §1–§2 settle the open problem and §3 sharpens hardness to $|\Sigma| = 2$ with explicit `r^{=0}` guards); exact zero-import, zero-float verification of the Cone Proximity Lemma, bit-by-bit logspace arithmetic/long division, `TC^i` counterexample soundness/completeness (incl. binary thresholds $i \approx 2^{30}$–$2^{40}$), and the $\mathsf{NL}$-hardness reduction (incl. negative tests of `r(r(a),a)` and `r(a(r(a),r(a),r(a)))` without/with `r^{=0}`) in [verify.py](verify.py).

## Verification & Artifact SHA-256s (R2 Patch)

- **Command:** `.venv/bin/python -B -W error -u targets/martens-cs0606094-tci-phard/verify.py` (exit `0`, zero-import, zero-float/zero-Div/FloorDiv/Pow/Mod AST)
- **Exact stdout:**
  ```text
  OK Lemma 1 & Cor 1.1: 120 random polytopes + skinny triangle
  OK Logspace arithmetic: 7 quotient cases + atom carry check
  OK TC^i[T_{nd,uc}, DTD(SL)] (B,d) witness search: 4/4 cases (binary thr ~2^30)
  OK NL-hardness reduction: 8 graphs (nd,bc, |Sigma|=2, incl. r^{=0} negative tests)
  PASS
  ```
- **SHA-256 fingerprints:**
  - `PROOF.md`: `c34e5778013b4e1e2fb799ee61ab0e284fee7db20c554655e82f6664fb6f9096`
  - `verify.py`: `8bf53f6c91bbcd6f9df3e5356f88ffcdc9152f4fa6574ccff4ab6d39003c37d3`
  - `tools/.arxiv_cache/eprint/cs_0606094.src`: `a6d68bf5553907f3efdf978da8d0caf7aea1a2462fcbe2b91c57eddd7d7484e5`

## Step-0 Novelty Receipt (`2026-12-22T23:32:32Z` – `2026-12-22T23:35:44Z`)

- **`targets/` uniqueness:** unique (`mkdir targets/martens-cs0606094-tci-phard` at `2026-12-22T23:32:32Z`).
- **`tools/novelty_grep.py`:** `"0606094"` -> `0` hits.
- **`tools/isitsolved_watch.py query --no-fail`:** `"0606094"`, `"DTD(SL)"` -> `0` hits; `"Martens"` -> `2` unrelated outclaims.
- **Semantic Scholar:** `ARXIV:cs/0606094` (`c=14`) and `DOI:10.1016/j.ic.2008.01.002` (`c=11`) — inspected all titles; none address $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ or its $\mathsf{NL}/\mathsf{P}$ complexity.
- **CrossRef:** `10.1016/j.ic.2008.01.002` (*I&C* 206(7):806–827, Jul 2008, `is-referenced-by-count: 15`).
- **OpenCitations v2:** `doi:10.1016/j.ic.2008.01.002` HTTP `200`, `15` citations; checked recent/unseen DOIs via CrossRef (`10.1145/3584372.3588654` *Static Analysis of Graph Database Transformations* 2023 / `2304.05070`, `10.1016/j.tcs.2020.12.012` *Bottom-up unranked tree-to-graph transducers* 2021, `10.1016/j.tcs.2015.12.005` *Look-ahead removal* 2016) — none address $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$.
- **OpenAlex (single-work):** `W2130093369`, `c=21` (`2023:2, 2020:1, 2017:2, 2015:5, 2014:3, 2013:1, 2012:2`; `filter=cites:` globally HTTP `429` — residual noted).
- **DataCite / HAL / arXiv:** `DC: 0`, `HAL: 0`, `arXiv ("DTD(SL)"): 0`. (`ZN`: local SSL cert verification error — residual noted.)
- **`search_web`:** `"10.1016/j.ic.2008.01.002"`, `"DTD(SL)" "typechecking" "P-complete" OR "NL"` — only original paper and general surveys; no settlement.
- **Caveat on journal version:** `cs/0606094v1` is the primary source verified verbatim; Elsevier VoR (`10.1016/j.ic.2008.01.002`, OA post-2013 link not fetched) was not downloaded.
