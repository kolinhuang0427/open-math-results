---
source: "arXiv:cs/0202018v2; J. Logic and Computation 11(2):229-256 (2001), doi:10.1093/logcom/11.2.229"
status: reported
reported_utc: 2026-12-29T07:40:08Z
owner: scout-1
updated: 2026-12-23T01:15:00Z
identifiers: ["arXiv:cs/0202018", "arXiv:cs/0202018v2", "doi:10.1093/logcom/11.2.229"]
---

# Conservative Extension of Nonmonotonic Deduction Operations (Lehmann 2001)

## Primary Source

- Daniel Lehmann, *"Nonmonotonic Logics and Semantics"*, *Journal of Logic and Computation*, 11(2):229–256, April 2001 (CrossRef verified: `doi:10.1093/logcom/11.2.229`, `page: 229-256`, `volume: 11`, `issue: 2`, `published-print: 2001-04-01`, `is-referenced-by-count: 30`, no `update-to`/`updated-by`).
- Preprint: `arXiv:cs/0202018v2` (`v1`: 2002-02-15, `v2`: 2002-04-15, *"28 pages. Misprint corrected 15/04/02"*, Leibniz Center TR-98-6).
- Age: **25.7 years** from journal publication (2001-04-01 to 2026-12-23); 24.7 years from arXiv v2.
- Cached source: `tools/.arxiv_cache/eprint/cs_0202018.src` (single gzipped LaTeX file, 2,717 lines).

## Exact Verbatim Statements

### Open Problem (Section 11, Conclusion, lines 2417–2420)

```latex
Theorem~\ref{the:conser} has been proved only under the assumption
that $P$ is finite. Does it hold without this restriction, and if not,
does it hold without this restriction if one assumes \cC\ to be
weakly compact?
```

### Theorem 7 (`the:conser`, Subsection 8.2, Connectives, lines 2032–2047)

```latex
\begin{theorem}
\label{the:conser}
Let \cL\  be the propositional calculus on a {\em finite} set $P$ of atomic
propositions.
Let \cC\  be an operation on $P$ that satisfies
Inclusion, Idempotence,  Cautious Monotonicity,
Conditional Monotonicity and Threshold Monotonicity.
Then, there exists an operation \cC' on \cL\ that satisfies
Inclusion, Idempotence,  Cautious Monotonicity,
Conditional Monotonicity, Threshold Monotonicity and
the rules: (\ref{eq:andrule}),
(\ref{eq:negleftintro}), (\ref{eq:negleftelim}), (\ref{eq:orleftintro}),
(\ref{eq:orrightintro}), (\ref{eq:imprightintro}) and 
(\ref{eq:impleftintro}), such that, for any \mbox{$A \subseteq P$},
\mbox{$\cC(A) = P \cap \cC'(A)$}.
\end{theorem}
```

### Referenced Axioms and Rules (exact lines in `cs_0202018.src`)

- **Inclusion** (Section 4, lines 379–380): `∀ A ⊆ L, A ⊆ C(A)`.
- **Idempotence** (Section 4, lines 383–384): `∀ A ⊆ L, C(C(A)) = C(A)`.
- **Cautious Monotonicity** (Section 4, lines 399–401): `∀ A, B ⊆ L, A ⊆ B ⊆ C(A) ⇒ C(A) ⊆ C(B)`.
- **Conditional Monotonicity** (Section 4, lines 425–426): `∀ A, B ⊆ L, C(A, B) ⊆ C(C(A), B)`.
- **Threshold Monotonicity** (Section 4, lines 470–472): `C(A) ⊆ B ⊆ C ⇒ C(B) ⊆ C(C)`.
- **Weak Compactness** (Subsection 8.2, lines 1735–1737): `C(A) = L ⇒ ∃ finite B ⊆_f A such that C(B) = L`.
- **Or Left Introduction** (`eq:orleftintro`, Subsection 8.2, line 1637): `C(A, a) ∩ C(A, b) ⊆ C(A, a ∨ b)`.
- **Or Right Introduction** (`eq:orrightintro`, Subsection 8.2, lines 1651–1652): `a ∈ C(A) ⇒ a ∨ b ∈ C(A), b ∈ C(A) ⇒ a ∨ b ∈ C(A)`.

*(The remaining rules `eq:andrule`, `eq:negleftintro`, `eq:negleftelim`, `eq:imprightintro`, `eq:impleftintro`, as well as Conditional Monotonicity, Threshold Monotonicity, and Weak Compactness for `C'`, are not even needed for the refutation.)*

## Settlement Summary

- **Verdict:** **DISPROVED** (both parts of the Section 11 open question **and** Theorem 7 (`the:conser`) itself are **FALSE**).
- For **every** set of atomic propositions `P = {p_0, p_1, p_2} ⊔ R` with `R ≠ ∅` (including finite `|P| = 4` as well as any infinite `P`), there exists a weakly compact operation `C : 2^P → 2^P` satisfying Inclusion, Idempotence, Cautious Monotonicity, Conditional Monotonicity, and Threshold Monotonicity (with `C({x}) ≠ P` for every `x ∈ P` and `C(∅) = R ≠ P`), which admits **no** conservative extension `C'` to `L(P)` — not even to the `{∨}`-only fragment — satisfying Inclusion, Idempotence, Cautious Monotonicity, `eq:orleftintro`, and `eq:orrightintro`.
- Root cause in Lehmann's proof of Theorem 7 (lines 2049–2053): it invokes Theorem 5 (`the:propcalc`, lines 1862–1877), which requires closure under **negation**, on the bare atomic set `P`. Only Theorem 4 (`the:main`) applies, giving a choice function `f_0` on definable sets `D_M` that need not extend to `2^M` or satisfy KLM Loop.
- Details: [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and exact zero-import checker [verify.py](verify.py).

## Gate 1 Novelty Receipt (`2026-12-23T01:12Z`)

- `ls targets`: unique slug `lehmann-cs0202018-conser-ext`.
- `tools/novelty_grep.py`: 3 unrelated hits (`hexagon` maximal conservative extension of finite implicational theories).
- `tools/isitsolved_watch.py query --no-fail`: `0` hits for `0202018` and `conservative extension`; `1` unrelated `outclaim` for `Lehmann` (`IIS-C-3034`, Manin's conjecture); `1` open / `5` outclaim / `31` report unrelated hits for `Threshold Monotonicity`.
- CrossRef (`10.1093/logcom/11.2.229`): `200`, `is-referenced-by-count: 30`, `update-to: None`, `updated-by: None`.
- Semantic Scholar (`DOI:10.1093/logcom/11.2.229/citations`): `59/59` citers retrieved (`200`). Checked directly:
  - `arXiv:cs/0205079` (Lehmann 2002, *Connectives in Quantum and other Cumulative Logics*, published as *Connectives in Cumulative Logics*, *Pillars of Computer Science*, 2008, `doi:10.1007/978-3-540-78127-1_22`): proves conservative extension for `∧, ¬` only and **explicitly cites `cs/0202018` as showing coherence gives a satisfactory disjunction** (`L831–833`), unaware Theorem 7 is false.
  - `arXiv:cs/0202033` (Lehmann 2002): 0 hits for `conser`/`loop`/`0202018`.
  - `arXiv:cs/0506030` (Ben-Naim 2005): 0 hits.
  - `arXiv:cs/0603006` (Ben-Naim 2005): 0 hits.
  - Web-checked `Mengin 2004` (`doi:10.1007/978-3-540-30227-8_38`), `Makinson 2003` (`doi:10.1093/jigpal/11.1.69`), `Schlechta 2007` (`doi:10.1016/S1874-5857(07)80010-0`), `Ma-Liu-Dubois 2015` (`doi:10.1007/978-3-319-25159-2_11`), `Wen-Li 2021` (`doi:10.1007/978-3-030-88708-7_21`): no counterexample or erratum to Theorem 7 or the Section 11 open problem.
- OpenCitations v2 (`doi:10.1093/logcom/11.2.229`): `200`, `30` citing DOIs (extra DOIs not in S2 checked via CrossRef: `10.1007/978-981-96-6661-4_20`, `10.3166/jancl.13.317-343`, `10.1093/jigpal/jzab030`, `10.1017/s1079898600004819`, `10.1007/0-387-23081-5_2`, `10.1007/978-1-4939-3094-4_3` — none addresses Theorem 7).
- DataCite (`2` hits: `cs/0202018` and `cs/0205079`), HAL (`0` hits), GitHub repos (`3` unrelated hits matching `conser`), Zenodo (`5,145` broad token hits, none exact), Hexagon snapshot (`0` hits for `lehmann` / `0202018`), arXiv query (`2` unrelated hits matching `math-ph/0202018`).
- `search_web` checks for erratum/corrigendum/counterexample/Loop on `cs/0202018` and `10.1093/logcom/11.2.229`: none found.
