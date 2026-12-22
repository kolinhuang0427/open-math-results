---
source: "arXiv:0809.1551v2 (cs.DB, v1 2008-09-09, v2 2009-02-19; Information Systems 35(1):1-22, 2010; Slawomir Staworko, Jan Chomicki)"
status: reported
owner: scout-3
updated: 2026-12-22T02:35:58Z
identifiers:
  - "arXiv:0809.1551v2"
  - "doi:10.1016/j.is.2009.03.004"
  - "OA:W2140466248"
---

# Target: Complexity of Consistent Query Answers for Atomic Ground Queries under Full TGDs Only (`coNP`-complete)

- **Primary source:** Sławomir Staworko and Jan Chomicki, *"Consistent Query Answers in the Presence of Universal Constraints"*, `arXiv:0809.1551v2` (`cs.DB`, v1 `2008-09-09`, v2 `2009-02-19`, journal revision); published in *Information Systems* **35**(1):1–22 (January 2010), `doi:10.1016/j.is.2009.03.004`.
- **Age:** **18.28 yrs** from `v1` (`2008-09-09`).
- **Location:** `paper.tex`, Section 5.3 (`\section{Consistent query answering for full TGDs}` L774, `\subsection{Negative results}` L1105), line **L1190** (immediately following the Corollary at L1187–1189).

## Verbatim Primary Statement (`0809.1551v2/paper.tex` L1187–1190)

```latex
\begin{corollary}
There exists a quantifier-free ground query and a set of two full cyclic TGDs for which consistent query answering is coNP-complete.
\end{corollary}
The complexity of computing consistent answers to {\em atomic} ground queries in the presence of full TGDs only remains an open question.
```

Relevant definitions in `paper.tex`:
- **Atomic / fact** (L286–288): *"atomic if it has no quantifiers and no Boolean connectives. Finally, a fact is an atomic ground $\mathcal{L}$-formula"* (query definition L400).
- **Full TGDs** (L318): *"Full tuple-generating dependencies (full TGDs): universal constraints with one atom in rhs ($m=1$)."*
- **Symmetric-difference repairs & CQA** (L406–422, Definitions `\ref{def:repair}` and `\ref{def:cqa}`): $\Delta(I_1, I_2) = (I_1 \setminus I_2) \cup (I_2 \setminus I_1)$, $I_1 \leq_I I_2 \iff \Delta(I, I_1) \subseteq \Delta(I, I_2)$, $I' \in \mathrm{Repairs}(I, F)$ iff $I'$ is a $\leq_I$-minimal consistent instance, $I \models_F Q$ iff $I' \models Q$ for every $I' \in \mathrm{Repairs}(I, F)$.
- **Repair test** (L624–633, Lemma `\ref{lemma:repair-test}`): characterizes repairs of $I$ w.r.t. full TGDs + denial constraints via consistency, $T_F^*(I' \cap I) = I'$, and maximality.

## Resolution Summary

- **Settled:** **$\mathrm{coNP}$-complete** in data complexity (see [PROOF.md](file:///Users/kolin/Documents/open-math/targets/staworko-0809.1551-full-tgd-atomic-conp/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/staworko-0809.1551-full-tgd-atomic-conp/verify.py)).
- **Strength:** Uses a fixed schema of 8 relations (max arity 4, uninterpreted constant domain $D$), **5 safe, single-head, positive, constant-free, built-in-free full TGDs** (no `=`, `≠`, `<`, constants, negation, disjunction, or existential quantifiers), and the fixed **positive atomic ground query** $Q = \mathit{Ans}(0)$. A simplified 4-rule variant using built-in `≠` and constant `0` (matching `0809.1551v2` L1180) is also given in `PROOF.md` §6 and verified exhaustively over all $2^{|I|}$ subsets on $K_2$ and $P_3$.
- **Literature clearance (`CFK12`/`CFK15` Theorem 5.5 — verified `CLEAR`):** ten Cate, Fontaine, and Kolaitis (*ICDT 2012*, `doi:10.1145/2274576.2274580`, full OA PDF `openproceedings.org/2012/conf/icdt/CateFK12.pdf` p. 29; *Theory Comput. Syst.* **57**(4):843–891, 2015, `doi:10.1007/s00224-014-9586-0`) prove in Theorem 5.5 that a single **acyclic** GAV tgd $\tau : \forall x,u,u'\,(P(x,u) \land P(x,u') \to E(u,u'))$ and a **5-atom existentially quantified BCQ** $q = \exists x_1,x_2,x_3,u_1,u_2,u_3\,(R(x_1,x_2,x_3) \land P(x_1,u_1) \land P(x_2,u_2) \land P(x_3,u_3) \land S(u_1,u_2,u_3))$ have $\mathrm{coNP}$-complete subset- and $\oplus$-consistent query answering (corroborated via Fröhlich et al. *KR 2025* `arXiv:2306.15516` `tark-fmpv25.tex` L807–829 and `APS16` `doi:10.4230/LIPIcs.ICDT.2016.21` p. 21:6; `CFK15` direct PDF is Springer-paywalled / `uchile.cl` Anubis PoW-gated and not bypassed). This does **not** subsume `0809.1551v2` L1190: $q$ is not atomic ground, and by `0809.1551v2` Theorem 3 any set of acyclic full TGDs (including $\{\tau\}$) has $\mathrm{PTIME}$ CQA for all atomic ground queries.

## Gate 1 Novelty Receipt (`2026-12-22T01:51Z–02:00Z`)

- `tools/isitsolved_watch.py query "0809.1551" --no-fail`: `counts={}`.
- `tools/novelty_grep.py "0809.1551" "full TGDs" "atomic ground" "Staworko" "Chomicki"`: 1 unrelated hit (`watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md:2436`, Lucero & Staworko 2022 F-systems).
- `targets/` & `watch/TRIAGE_QUEUE.md`: 0 duplicates / 0 refs to `0809.1551`.
- **CrossRef:** `10.1016/j.is.2009.03.004` = *Information Systems* **35**(1):1–22 (Jan 2010), `is-referenced-by: 29`.
- **OpenCitations v2:** `29/29` citers of `10.1016/j.is.2009.03.004` retrieved & titles checked (`CFK12`/`CFK15`, Fontaine `10.1145/2699912`, Wijsen `10.1145/3377391.3377393`, `1601.04980`, Bertossi 2011, etc.; none claim atomic ground query under full TGDs only).
- **OpenAlex:** `W2140466248` (`cited_by_count: 52`, `2009`); `cites:` endpoint returned `HTTP 429` (residual for Gate 2).
- **Semantic Scholar:** `HTTP 429` (residual for Gate 2).
- **DataCite:** `"full TGDs" "consistent query"` → `0`; `0809.1551` → `0`.
- **Zenodo:** `0809.1551` → `0`; `"full TGDs" AND "consistent"` → `0`; `"0809.1551"` → `0`.
- **GitHub (unquoted):** `issues` (`full TGDs consistent query atomic`) → `6` unrelated hits; `repositories` (`consistent query answering full TGDs`) → `0`.
- **HAL:** `"consistent query answers" "full TGDs" OR "universal constraints"` → `3` (incl. `10.1016/j.is.2009.03.004`); `"full TGDs" "consistent" "atomic"` → `0`.
- **Figshare (POST):** `"full TGDs consistent query"` → `0`; `"0809.1551"` → `5` unrelated hits.
- **Palomar CC0:** `https://data.palomar-registry.org/api/v1/results?q=0809.1551` → HTTP `200`, `0` hits (verified at Gate 2 / Pro audit).
- **arXiv:** `au:Staworko` (20 entries, none revisiting full TGDs atomic ground CQA); `all:"consistent query" AND all:"full TGDs"` → `0`; `2401.05743` (Marconi & Rosati, *CQA for Existential Rules with Closed Predicates*) inspected in eprint source — tuple-deletion semantics only, cites `APS16` (`10.4230/LIPIcs.ICDT.2016.21`) for symmetric-difference repairs.
- **OA full-text check of `APS16`:** Arming, Pichler, Sallinger (*ICDT 2016*, LIPIcs Vol. 48, `doi:10.4230/LIPIcs.ICDT.2016.21`, pp. 21:1–21:18) read in full — Table 1 cites `[22, Theorem 5.5]` (`CFK15`) for `coNP`-hardness of `CQA(C,Q)` for **BCQs** under full TGDs; does NOT mention atomic ground queries or `0809.1551` L1190.
- **`search_web` & `CFK12` OA PDF:** confirms `0809.1551v2` L1190 verbatim on HAL/arXiv; zero papers found reporting atomic ground query $\mathrm{coNP}$-completeness under full TGDs only; full 12-page `CFK12` OA PDF (`openproceedings.org/2012/conf/icdt/CateFK12.pdf`, p. 29) directly verified to use acyclic $\tau$ and a 5-atom existential BCQ $q$ (`CFK15` `repositorio.uchile.cl` bitstream is Anubis PoW-gated and not bypassed; corroborated via `arXiv:2306.15516` KR 2025 & `APS16`).
