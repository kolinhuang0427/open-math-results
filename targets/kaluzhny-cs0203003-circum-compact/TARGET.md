---
source: "arXiv:cs/0203003v1; J. Logic and Computation 5(1):111-122 (Jan 1995)"
status: reported
reported_utc: 2026-12-29T07:40:08Z
owner: scout-1
updated: 2026-12-23T01:46:00Z
identifiers: ["arXiv:cs/0203003", "arXiv:cs/0203003v1", "doi:10.1093/logcom/5.1.111"]
---

# Compactness of Circumscription on Infinite Languages (Kaluzhny–Lehmann, JLC 1995)

## Primary Source

- Yuri Kaluzhny and Daniel Lehmann, *"Deductive Nonmonotonic Inference Operations: Antitonic Representations"*, *Journal of Logic and Computation* 5(1):111–122, January 1995 (`doi:10.1093/logcom/5.1.111`).
- Preprint: `arXiv:cs/0203003v1` (2002-03-01, plain gzipped LaTeX, `1,058` lines).
- Age: **31.9 years** from journal publication (Jan 1995 to Dec 2026); 24.8 years from `arXiv:cs/0203003v1`.
- Cached source: `tools/.arxiv_cache/eprint/cs_0203003.src`.

## Exact Verbatim Statements (`main.tex`)

### Open Question (Section 4, lines 975–982)

```latex
For Circumscription, since the inference operation defined by 
Circumscription may be defined by some preferential model, 
it is clearly supraclassical, right-absorbing, left-absorbing and deductive. 
When the so-called
{\em well-foundedness} assumption is satisfied, it is also cumulative.
If the language is logically finite, it is also, obviously, compact and 
therefore has an antitonic representation by Theorem~\ref{the:newrep}.
We do not know yet whether it is compact even when the language is infinite.
```

### Definition of Compactness (`eq:comp`, lines 265–269)

```latex
{\rm (compactness)} & x \in \cC(X) \ \Ra \ \exists A_{x} \subseteqf X 
\nonumber \\
& {\rm \ such \ that \ } \forall Y , {\rm \ if \ }
A_{x} \subseteqf Y \subseteq X , {\rm \ then \ } x \in \cC(Y)
\label{eq:comp} \\
```

(As lines `372–376` show, the intended condition is `A_x \subseteq Y \subseteq X` for arbitrary $Y$; our counterexample produces finite $Y_N$, refuting both readings.)

### Background on Circumscription (`main.tex:L166–167`)

```latex
and Circumscription adds to the facts what can be deduced from the defaults
when abnormalities are minimized.
```

## Settlement Summary

- **Verdict:** **NO — Circumscription is NOT compact on a countably infinite propositional language** (even though it is unconditionally well-founded on every theory, and hence supraclassical, left-absorbing, right-absorbing, deductive, and cumulative).
- Let $\mathcal{P} = \{q\} \cup \{p_n : n \in \mathbb{N}\}$ with parallel circumscription minimizing all variables in $\mathcal{P}$ ($M \prec M' \iff M \subsetneq M'$), and set
  $$X = \{q \vee p_0\} \cup \{q \to p_n : n \in \mathbb{N}\} \cup \{\neg q \to (p_n \to p_{n+1}) : n \in \mathbb{N}\}.$$
  Then $\mathrm{Mod}(X) = \{M_0, M_1\}$ with $M_0 = \{p_n : n \in \mathbb{N}\} \subsetneq \{q\} \cup M_0 = M_1$, so $\neg q \in \mathcal{C}(X)$. Yet for every finite $A \subseteq_f X$, picking $N \ge$ all indices in $A$, the finite set $Y_N = \{q \vee p_0\} \cup \{q \to p_n : n \le N\} \cup \{\neg q \to (p_n \to p_{n+1}) : n \le N\}$ satisfies $A \subseteq_f Y_N \subseteq X$ and admits $M_N = \{q, p_0, \ldots, p_N\}$ as a $\subseteq$-minimal model, so $\neg q \notin \mathcal{C}(Y_N)$.
- Consequently, $\mathcal{C}$ also fails supracompactness (`eq:supracomp`) and admits no antitonic representation (`eq:interscumul`, by Theorem `the:newrep` and directly via $M_1$).
- Details: [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and zero-import, zero-float verifier [verify.py](verify.py) (`PASS`, `IMPORTS: [] FLOATS: [] BAD_OPS: []`).

## Gate 1 Novelty Receipt (`2026-12-23T01:46Z`)

- `ls targets`: unique slug `kaluzhny-cs0203003-circum-compact`.
- `tools/novelty_grep.py`: `0` relevant hits (`1` unrelated `NTAB` line).
- `tools/isitsolved_watch.py query --no-fail`: `0` hits for `Kaluzhny Lehmann circumscription compact`.
- CrossRef: `10.1093/logcom/5.1.111`, *Journal of Logic and Computation* 5(1):111–122, Jan 1995 (`200`).
- Semantic Scholar (`ARXIV:cs/0203003` and `DOI:10.1093/logcom/5.1.111`): `7/7` citers returned:
  - `Lehmann 2001` (*JLC*, `arXiv:cs/0202018`, cached): `.tex` grepped — references Kaluzhny–Lehmann in bibliography and discusses Weak Compactness only, does not mention Circumscription compactness.
  - `Golan 2026` (*Topoi*, `doi:10.1007/s11245-026-10375-9`): web-checked — philosophy of radically open reason relations (rejecting CM/CT).
  - `Schlechta 1996` (*JLC*, `doi:10.1093/logcom/6.4.599`): web-checked — completeness for stoppered/ranked preferential models.
  - `Rott–Pagnucco 1999` (*JPL*, `doi:10.1023/A:1004344003217`): web-checked — severe withdrawal and recovery.
  - `2006` modal defeasible reasoning, `2002` natural deduction, undated faceted taxonomies (not linked to Circumscription compactness).
- OpenCitations v2 (`doi:10.1093/logcom/5.1.111`): `2/2` (`10.1007/s10115-006-0048-0` and `10.1023/a:1004344003217`).
- OpenAlex (`doi:10.1093/logcom/5.1.111`): `6` cites (`2026: 1`).
- DataCite (`0`), Zenodo (`0`), HAL (`0`), `search_web` (`0` prior counterexamples or settlements found).
