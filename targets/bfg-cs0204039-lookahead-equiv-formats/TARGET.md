---
source: "arXiv:cs/0204039v1 (ACM Trans. Comput. Logic 5(1):26-78, Jan 2004; doi:10.1145/963927.963929)"
status: reported
reported_utc: 2026-12-29T04:38:44Z
owner: scout-1
updated: 2026-12-23T00:25:00Z
identifiers: ["arXiv:cs/0204039v1", "doi:10.1145/963927.963929"]
---

# Target: Disproof of Lookahead Equivalence Formats (`RS`, `RT`, `R`) in Bloom–Fokkink–van Glabbeek

## Primary Source & Verbatim Statement

- **Paper:** Bard Bloom, Wan Fokkink, and Rob J. van Glabbeek, *Precongruence Formats for Decorated Trace Semantics*, `arXiv:cs/0204039v1` (submitted `2002-04-17`), published in *ACM Transactions on Computational Logic* 5(1):26–78, January 2004 (`doi:10.1145/963927.963929`, CrossRef `200`, `47` CR cites / `75` S2 cites).
- **Primary file:** `winter.tex` inside `cs_0204039.src` (archive sha256 `1ede3feed7f7c25baed42edaa24f5d4baea817886a90fed22acbbdf3655afe17`; `winter.tex` sha256 `c6aee83378e5f499dc0257a15863fabdacafb39714881f271ebd9819de8049da`).
- **Later reaffirmation:** Wan Fokkink and Rob J. van Glabbeek, *Precongruence Formats with Lookahead through Modal Decomposition*, *CSL 2017*, LIPIcs 82, pp. 25:1–25:20 (`doi:10.4230/LIPIcs.CSL.2017.25`), p. 25:2 & p. 25:15, settles the *partial trace preorder* question (`winter.tex:L3814–3818`) for bounded lookahead, and explicitly reaffirms this separate question as open: *"We conjecture that the same machinery also makes it possible to develop congruence formats that allow bounded lookahead for decorated trace and ready simulation semantics, which would provide a positive answer to another open question in [5]."*
- **Age at settlement:** 24.68 years (`2002-04-17` to `2026-12-23`).

### Open Question (`winter.tex`, lines 3979–4019)

```latex
It may be possible to formulate more liberal congruence formats
for ready simulation equivalence and the decorated trace equivalences.
Namely, one could in principle allow lookahead for frozen arguments
of the source. To be more precise, one could (re)define that an occurrence
of a variable in an ntytt rule is {\em propagated} if the occurrence
is either in the target or in the left-hand side of a positive
premise of which the right-hand side is polled or propagated.
Furthermore, one could define that a positive premise in an ntytt rule
has {\em lookahead} if its right-hand side occurs in the left-hand side
of some premise in this rule. Assume a predicate $\Lambda$ on
arguments of function symbols. Then a standard ntytt rule is
{\em $\Lambda$-ready simulation equivalence safe} if
each $\Lambda$-floating variable is only propagated
at $\Lambda$-liquid positions, and not in positive premises
with lookahead. A standard ntytt rule is
{\em $\Lambda$-ready trace equivalence safe} if moreover
each $\Lambda$-floating variable is propagated at most once,
at a $\Lambda$-liquid position. A standard ntytt rule is
{\em $\Lambda$-readiness equivalence safe} if moreover
each $\Lambda$-floating variable is not both propagated and polled.
A standard ntytt rule is
{\em $\Lambda$-failure trace equivalence safe} if moreover
each $\Lambda$-floating variable is polled at most once,
at a $\Lambda$-liquid position in a positive premise.
A TSS is in $N$ equivalence format
(for $N\in\{\mbox{ready simulation},
\mbox{ready trace},\mbox{readiness},\mbox{failure trace}\}$) if
it is in ntyft/ntyxt format and its rules are $\Lambda$-$N$ equivalence
safe with respect to some $\Lambda$.

We leave it as an open question whether these four
formats are indeed congruence formats for ready simulation equivalence,
ready trace equivalence, readiness equivalence, failure trace
equivalence and failure equivalence.
The proof technique employed in this paper uses the
absence of lookahead in an essential way. In particular, as
illustrated by \ex{no lookahead}, the construction
of $R^+$ in \sect{reducing} only works in the absence of
lookahead. So the open question cannot be answered by a simple
adaptation of the precongruence proofs in this paper.
\ex{lookahead} shows that the {\em pre}congruence formats cannot allow lookahead.
```

### Supporting Definitions Referenced (`winter.tex`, lines 936–943, 1017–1024, 1047–1058)

- `ntyft`/`ntyxt` (`L936–943`): positive-premise right-hand sides are distinct variables not occurring in the source; `ntyft` sources contain one function symbol and no repeated variables.
- `polled` (`L1017–1024`): variable occurrence in the left-hand side of a premise that does not have a right-hand side occurring in the target (and under the natural pairing with `L3983–3985`, in the left-hand side of a negative premise or of a positive premise whose right-hand side is neither polled nor propagated; our counterexamples satisfy all conditions under **both** readings).
- `$\Lambda$-liquid` and `$\Lambda$-floating` (`L1047–1058`): a variable occurrence in $t$ is $\Lambda$-liquid iff it does not lie inside a frozen argument of a subterm (in particular, $x$ is $\Lambda$-liquid in $t = x$); a variable is $\Lambda$-floating iff it is a right-hand side of a positive premise or occurs exactly once in the source at a $\Lambda$-liquid position.

## Settlement Summary

- **Outcome:** **DISPROVED (NO).** See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and exact zero-import/zero-float verifier [verify.py](verify.py).
- **Primary counterexample ($P_1$, refutes `ready simulation`, `ready trace`, and `readiness` equivalence formats simultaneously):** Over $\Sigma_1 = \{0, a., b., c., d., e., f., +, g_1, h_1\}$ with $\Lambda = \emptyset$ (all arguments frozen), add to standard prefix/choice rules the two pure, well-founded, stratified, `ntyft` rules (lookahead depth $1$, lookahead occurring only on frozen source arguments):
  $$\frac{y \xrightarrow{b} u \quad u \xrightarrow{d} v}{g_1(y) \xrightarrow{e} 0}, \qquad \frac{x \xrightarrow{a} y \quad g_1(y) \not\xrightarrow{e}}{h_1(x) \xrightarrow{f} 0}.$$
  $P_1$ is standard, complete (stratified of height $3$), pure, well-founded, finite, and in the `ready simulation`, `ready trace`, and `readiness` equivalence formats (under both readings of `polled`). Yet for $p = a.(b.c.0) + a.(b.c.0 + b.d.0)$ and $q = a.(b.c.0 + b.d.0)$, we have $p \equiv_{\mathit{RS}} q$ (hence also $\equiv_{\mathit{RT}}, \equiv_{\mathit{R}}, \equiv_{\mathit{FT}}, \equiv_{\mathit{F}}$), whereas $h_1(p) \xrightarrow{f} 0$ and $h_1(q)$ has no outgoing transitions (so $h_1(p) \not\equiv_{\mathit{F}} h_1(q)$, breaking all five equivalences).
- **Pure-positive bonus counterexample ($P_2$, refutes `ready trace` and `readiness` equivalence formats even without negative premises):** Replace $g_1, h_1$ with $g, h$ using positive rules $(y \xrightarrow{b} u_1,\; u_1 \xrightarrow{c} v_1,\; y \xrightarrow{b} u_2,\; u_2 \xrightarrow{d} v_2) / (g(y) \xrightarrow{e} 0)$ and $(x \xrightarrow{a} y,\; g(y) \xrightarrow{e} z) / (h(x) \xrightarrow{f} 0)$. For $p_2 = a.(b.c.0 + b.d.0)$ and $q_2 = a.b.c.0 + a.b.d.0$, $p_2 \equiv_{\mathit{RT}} q_2$ (hence also $\equiv_{\mathit{R}}, \equiv_{\mathit{FT}}, \equiv_{\mathit{F}}$), yet $h(p_2) \xrightarrow{f} 0$ and $h(q_2)$ has no outgoing transitions.
- **Exact scope note:** This completely refutes the joint statement that *"these four formats are indeed congruence formats..."* by disproving three of the four formats (`ready simulation`, `ready trace`, `readiness`). We explicitly do **not** claim a proof or disproof for the fourth format (`failure trace equivalence format`, `L4000–4002`), which forbids polling floating variables at frozen positions or in negative premises.

## Gate 1 Novelty Receipt (`2026-12-23T00:22Z–00:24Z`)

- `targets/` uniqueness: `ls targets | grep -iE "0204039|bfg|decorated|fokkink|glabbeek|lookahead|precongruence"` — `0` matches.
- `tools/novelty_grep.py`: `"0204039"`, `"963927.963929"`, `"decorated trace"`, `"equivalence format"`, `"lookahead"` — `0` relevant hits (`2` unrelated hits on Erdős pinning lookahead and regex lookaround).
- `tools/isitsolved_watch.py query --no-fail`: `"ready simulation equivalence format"` (empty); `"decorated trace semantics lookahead"` (empty).
- Semantic Scholar (`ARXIV:cs/0204039` and `DOI:10.1145/963927.963929`): `75/75` citers retrieved (`next=None`, deduplicated `75`). All format/lookahead/ready/failure/decorated/congruence citers inspected (`2003–2023`), including **Fokkink & van Glabbeek (CSL 2017)** `10.4230/LIPIcs.CSL.2017.25` (full 20-pp. open-access LIPIcs PDF read; explicitly reaffirms the open question on p. 25:2 & p. 25:15 and conjectures a *positive* answer!).
- `S2` citations of `LIPIcs.CSL.2017.25`: `3/3` retrieved (`Castiglioni–Tini 2020`, `van Glabbeek 2017`, `Fokkink–van Glabbeek 2016`) — none address the four equivalence formats.
- `.tex`-scanned arXiv citers `2309.07304` (Aceto et al. 2023 SOS perspective) and `2402.00973` (2024 IOCO formats): `0` hits on `lookahead`, `equivalence format`, `ready simulation equivalence`, `ready trace equivalence`.
- OpenCitations (`doi:10.1145/963927.963929`): `200`, `48` citations (subset of `S2` `75/75`).
- CrossRef (`10.1145/963927.963929`): `200` (vol `5`, issue `1`, pp. `26-78`, Jan 2004, `is-referenced-by-count: 47`).
- DataCite (`decorated+trace+semantics+lookahead`): `200`, `total: 0`.
- Zenodo (`"equivalence format" "lookahead"`): `1` unrelated hit (`14731126`, autonomous underwater vehicle line-of-sight).
- HAL (`api.archives-ouvertes.fr`): `200`, `numFound: 0`.
- Figshare (`decorated trace semantics lookahead`): `200`, `[]`.
- GitHub Search API: repos `"ready simulation equivalence safe"` = `0`; issues `"0204039" OR "963927.963929"` = `13` (unrelated `Rocketseat` etc., not BFG04).
- `tools/arxiv_fetch.py query`: `all:"decorated trace semantics" AND all:lookahead` → `0` results.
- `search_web`: 6 targeted queries (`"ready simulation equivalence safe"`, `"lookahead for frozen arguments"`, `"Precongruence Formats with Lookahead through Modal Decomposition"`, `"failure trace equivalence" "readiness equivalence" "lookahead" "counterexample"`, etc.) — `0` counterexamples found.
- **Residuals noted for Gate 2:** `OA` `429` globally, `DBLP` PoW-gated, closed-access non-arXiv citers among `S2 75/75` (e.g., *J. Log. Algebr. Methods Program.* 2024 `10.1016/j.jlamp.2023.100929`, *TCS* 2007 `10.1016/j.tcs.2006.12.019`, *Acta Inform.* 2020 `10.1007/s00236-019-00355-5`, *ENTCS* 2006 `10.1016/j.entcs.2005.11.077`, *Comput. J.* 2010 `10.1093/comjnl/bxn009`), and paywalled *ACM TOCL* 2004 VoR (though `CSL 2017` p. 25:2/15 cites the published 2004 VoR directly as still open).
