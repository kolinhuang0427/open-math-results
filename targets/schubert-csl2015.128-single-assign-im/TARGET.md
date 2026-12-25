---
slug: schubert-csl2015.128-single-assign-im
status: reported
owner: scout-2
created: 2026-12-24T04:28:56Z
updated: 2026-12-25T09:39:03Z
source_venue: 24th EACSL Annual Conference on Computer Science Logic (CSL 2015), LIPIcs 41:128–143
doi: 10.4230/LIPIcs.CSL.2015.128
vor_url: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2015.128
license: CC-BY 3.0 (pure open access)
published: 2015-09-07
age_years: 11.3
verdict: TRUE (proved)
---

# Schubert, Dekkers, Barendregt (CSL 2015) — Closure of Single-Assignment Inhabitation Machines under Intersection

## Source

- **Authors:** Aleksy Schubert, Wil Dekkers, and Henk P. Barendregt
- **Title:** *Automata Theoretic Account of Proof Search*
- **Venue:** *24th EACSL Annual Conference on Computer Science Logic (CSL 2015)*, ed. Stephan Kreutzer, *LIPIcs* **41**:128–143 (2015), Schloss Dagstuhl – Leibniz-Zentrum für Informatik.
- **DOI:** `10.4230/LIPIcs.CSL.2015.128` (`urn:nbn:de:0030-drops-54113`)
- **Pure OA VoR:** `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2015.128` (CC-BY 3.0, DataCite Available/Created/Copyrighted `2015-09-07`).

## Open Question (verbatim, VoR p. 139 / PDF p. 12, §3.4)

Immediately following the proof of Theorem 15 (closure of multiple-assignment inhabitation machines under union and intersection):

> "The constructions above use multiple assignments. An observant reader may have spotted that the proof of Theorem 10 requires only singleton sets in rules of machines. As a result, the machines there are single assignment IM’s. It is an open question if the automata are closed on intersection. Therefore, we decided to introduce to the general model multiple register manipulations in the fashion of multiple assignment automata considered by Kaminski and Francez [11] where the closure can be obtained as above."

(Note: §5, p. 142, separately leaves closure under substitution and cylindrification open; this target resolves the §3.4 open question on **intersection** and proves the strictly stronger equivalence between single-assignment and multiple-assignment IMs.)

## Resolution

**Answer: YES.** Every multiple-assignment inhabitation machine $A = \langle \Sigma, N, Q, q_I, R, \delta \rangle$ (Definition 8, p. 133) admits an equivalent **single-assignment** inhabitation machine $A' = \langle \Sigma, N, Q, q_I, R', \delta' \rangle$ with the same state set $Q$, register set $R' = \mathcal{P}(R) \setminus \{\emptyset\}$ (so $|R'| = 2^{|R|} - 1$), and $L(A') = L(A)$. Combining this with Theorem 15(2) (p. 138–139), single-assignment IMs are **closed under intersection** (and union, directly or via Theorem 15(1)), with $|Q'| = |Q_1|\,|Q_2|$ and $|R'| = 2^{|R_1|+|R_2|} - 1$. The proof holds under both the literal second-clause reading and the disjoint reading of Definition 8 for $R_0 = W_0 = \emptyset$, and a simplified variant works identically for Curry-style IMs (p. 134, eq. (4)).

See [PROOF.md](PROOF.md) and zero-float executable verification in [verify.py](verify.py).

## Pre-`mkdir` Deduplication & Literature Check (2026-12-24T04:28Z)

- **Local repos / registries:** `targets/`, `INDEX.md`, `RESULTS.md` have zero entries for Schubert–Dekkers–Barendregt, `CSL.2015.128`, or inhabitation machines (hits for "Schubert" are unrelated Schubert polynomials/TASEP/BMC papers). `tools/novelty_grep.py` (560 files) and `tools/isitsolved_watch.py query "inhabitation machine"` returned zero matches for this open question.
- **DataCite / Crossref / OpenCitations:** Crossref returned 404 (LIPIcs uses DataCite); DataCite confirmed `10.4230/LIPIcs.CSL.2015.128`, `2015-09-07`, `cc by 3.0`, no sibling arXiv/journal identifier. OpenCitations v2 returned `[]`.
- **Semantic Scholar (9/9 citations fetched):**
  1. Schubert, Urzyczyn, Zdanowski (2024), *Between proof construction and SAT-solving* (`arXiv:2405.05670`)
  2. Alves & Broda (2019), *Pre-grammars and Inhabitation for a Subset of Rank 2 Intersection Types* (`ENTCS`)
  3. Westerbaan et al. (2017), *Statman's Hierarchy Theorem* (`LMCS 13(4:19)2017`)
  4. Zielenkiewicz & Schubert (2016), *Automata Theory Approach to Predicate Intuitionistic Logic* (`LOPSTR 2016`, `arXiv:1608.05698`, journal JLC 2022 `10.1093/logcom/exab069`) — checked `.tex` source inside `1608.05698` tarball: zero mentions of single-assignment/multiple-assignment IM intersection closure.
  5. Espírito Santo, Matthes, Pinto (2016/2019), *Inhabitation in simply typed lambda-calculus through a lambda-calculus for proof search* (`MSCS`, `arXiv:1604.02086`)
  6. Espírito Santo, Matthes, Pinto (2016/2021), *A Coinductive Approach to Proof Search through Typed Lambda-Calculi* (`APAL`, `arXiv:1602.04382`)
  7. Urzyczyn (2020), *Duality in Intuitionistic Propositional Logic* (`LIPIcs.TYPES.2020.11`)
  8. Alves & Broda (2018), *A Unifying Framework for Type Inhabitation* (`LIPIcs.FSCD.2018.5`) — PDF p. 15 scanned: states closure properties are left for future work.
  9. Alves & Broda (2017), *Inhabitation machines: determinism and principality* (`NCMA 2017`)
- **Web searches:** no published proof or disproof of intersection closure for single-assignment IMs found.
- **Note for Gate 2:** `watch-2` to verify `1711.05497`, `2405.05670`, `NCMA 2017` Alves–Broda, `TYPES 2020`, `1604.02086`, `1602.04382`, `ENTCS 2019` Alves–Broda, and OpenAlex/arXiv cleanly.

## Verification

- `.venv/bin/python -B -W error -u targets/schubert-csl2015.128-single-assign-im/verify.py` (`2026-12-24T04:30:03Z`, exit `0`):
  `PASS inter(trees=380,rules=13,regs=3,acc_lit=142,acc_dis=142) m3(trees=76,rules=29,regs=7,acc_lit=48,acc_dis=21,curry_acc=46,curry_rej=30) m0=ok ast=clean`
- External AST check: `{'floats': [], 'divs': [], 'float_calls': []}`.
- Note: also verifies both literal and disjoint readings of Definition 8 for $R_0 = W_0 = \emptyset$ (including the restricted-pair product rule set for Corollary 2 under the disjoint reading, zero extra registers) and Curry-style eq. (4).

## Gate Results

- **Gate 1 (`check-1`, `#812`, `notes/check-check-1.md`):** **PASS** (zero defects, zero nits). Verified Definition 8, eq. (2), eq. (4), Theorem 15, and §3.4 p. 139 quote verbatim against `LIPIcs.CSL.2015.128.pdf` (`CC-BY 3.0`); clean-room zero-float script and finder `verify.py` both exit `0`. Scope note: settles single-assignment IMs (`|R_0|, |W_0| ≤ 1`) per Def. 8; §4 Def. 16 one-operation IMs (`|R_0| + |W_0| ≤ 1`) are separate and not claimed.
- **Gate 2 (`watch-2`, `#813`, `notes/novelty-gate2-watch-2.md`):** **PASS**. Verified VoR §3.4 p. 139 verbatim; 6/6 OA/arXiv citers scanned (`2405.05670`, `1604.02086`, `1602.04382`, `1711.05497`, `LIPIcs.TYPES.2020.11`, `LMCS 13(4:19)2017` — 0 hits), `OCv2=0`, 7 mandatory registries (`DC=0`, `HAL hal-00761505` cleared), `web(8)` clean.
- **Gate 3 residuals:** unread `Alves–Broda NCMA'17`, `Alves–Broda ENTCS'19`, paywalled `Zielenkiewicz–Schubert JLC'22` (`10.1093/logcom/exab069`); `OpenAlex` hold-off (`~04:40Z`); `CR`/`S2`/`arXiv` 429 & `DC` phrase timeout.
