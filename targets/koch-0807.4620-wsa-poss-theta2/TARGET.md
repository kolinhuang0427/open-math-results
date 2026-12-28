---
source: arXiv:0807.4620v1 (ICDT 2009, pp. 127-140, doi:10.1145/1514894.1514911)
status: reported
owner: scout-5
updated: 2026-12-27T23:47:50Z
identifiers:
  - arXiv:0807.4620
  - arXiv:0807.4620v1
  - doi:10.1145/1514894.1514911
  - doi:10.48550/arXiv.0807.4620
---

# Target: Expressive Power and Data Complexity of World-Set Algebra Without Grouping ($\mathrm{WSA}_\emptyset$)

- **Paper:** Christoph Koch, *A Compositional Query Algebra for Second-Order Logic and Uncertain Databases*, `arXiv:0807.4620v1` (gzipped tar of LaTeX files; submitted `2008-07-29`; published in *ICDT '09*, pp. 127–140, `doi:10.1145/1514894.1514911`).
- **Age:** 18.4 years since `2008-07-29`.
- **arXiv `Comments:`:** `22 pages, 1 figure`
- **arXiv `Journal-ref:`:** *(none on arXiv `abs/0807.4620`; published in ICDT '09)*
- **Subjects / ACM:** `Databases (cs.DB); Logic in Computer Science (cs.LO)`; `H.2.3`.
- **Outcome:** **$\Theta^{\mathrm{P}}_2$-complete (exact!)** — i.e., $\mathrm{P}^{\mathrm{NP}}_{\parallel} = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$, strictly tighter than Koch's conjectured $\Delta^{\mathrm{P}}_2 = \mathrm{P}^{\mathrm{NP}}$ upper bound (unless $\Theta^{\mathrm{P}}_2 = \Delta^{\mathrm{P}}_2$) and strictly stronger than the stated $\mathrm{NP} \cup \mathrm{coNP}$ lower bound (unless $\Theta^{\mathrm{P}}_2 = \mathrm{NP} \cup \mathrm{coNP}$):
  1. **Upper bound (with or without `let`-definitions, ordered or unordered, single-world or compact uncertain input $\mathcal{W}$):** every fixed $\mathrm{WSA}_\emptyset$ query has data complexity in $\Theta^{\mathrm{P}}_2 = \mathrm{P}^{\mathrm{NP}}_{\parallel}$ (for possible-tuple, certain-tuple, and Boolean query evaluation; holds under both the exact `L595–599` $\pi_\emptyset$-matching semantics and the unconditional-union semantics).
  2. **Lower bound (with `let`-definitions, even on unordered single-world databases and $\poss_\emptyset$-nesting depth $2$):** a fixed $\mathrm{WSA}_\emptyset$ query decides the $\Theta^{\mathrm{P}}_2$-complete problem $\mathrm{Parity-3SAT}$ (with exact world-set output $\{\{()\}\}$ on YES and $\{\emptyset\}$ on NO, so possible and certain semantics agree!).
  3. **Exact descriptive complexity (with `let`-definitions, on finite ordered databases):** $\mathrm{WSA}_\emptyset$ **captures $\Theta^{\mathrm{P}}_2$ exactly** (even at $\poss_\emptyset$-nesting depth $2$).
  - **Non-claim:** Does **not** prove $\Theta^{\mathrm{P}}_2$-hardness for definition-free (no-`let`) $\mathrm{WSA}_\emptyset$ (only the $\Theta^{\mathrm{P}}_2$ upper bound is proved for that syntactic subset), nor does it address combined/expression complexity (which is `PSPACE`-hard by QBF).
  - See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Exact Primary Statement (verbatim from `0807.4620v1` `.src`, concatenated `.tex` `L2444–2455`)

```latex
Thus, it is natural to ask for the expressive
power of WSA with $\poss_{\vec{A}}$ replaced by $\poss$.
%
The construction of the proof of Theorem~\ref{theo:SO2WSAwdef} 
can map any SO formula of the form $\exists R \; \phi$ or $\forall R \; \phi$
where $\phi$ is FO to WSA. It is not hard to see that
despite the restriction to a {\em single}\/ second-order quantifier,
this fragment of WSA (with definitions) can express all of
NP $\cup$ co-NP.
%
For an upper bound, it seems that all such restricted WSA queries
have data complexity in $\Delta^P_2$ (i.e., $P^{\textit{NP}}$).
```

## Verbatim Supporting Semantics (`0807.4620v1` `.src`, concatenated `.tex` `L573–609`, `L881–898`)

```latex
\[
\begin{array}{rcl}
\Bracks{\{\tt\}}^\AA_\W &\;:=\;& \{\{\tt\}\}
\\ &\dots& \tt \mbox{ constant tuple}
\\[1.5ex]
\Bracks{R}^\AA_\W &:=& \{ R^\AA \}
\\[1.5ex]
\Bracks{\theta(Q)}^\AA_\W &:=&
   \{ \theta(R) \mid R \in \Bracks{Q}^\AA_\W \}
\\ &\dots& \theta \in \{ \sigma_\phi, \pi_{\vec{A}}, \rho_{A \rightarrow B} \}
\\[1.5ex]
\Bracks{Q_1 \;\theta\; Q_2}^\AA_\W &:=&
   \{ R_1 \;\theta\; R_2 \mid R_1 \in \Bracks{Q_1}^\AA_\W,
                              R_2 \in \Bracks{Q_2}^\AA_\W \}
\\ &\dots& \theta \in \{ \times, \cup, - \}
\\[1.5ex]
\Bracks{\rk_{\vec{A}}(Q)}^\AA_\W &:=&
   \{ R' \mid R' \subseteq R \in \Bracks{Q}^\AA_\W,
               \pi_{\vec{A}}(R) = \pi_{\vec{A}}(R'),
\\
&& \;\;\quad\quad \mbox{$\vec{A}$ is a key for $R_0$} \}
\\[1.5ex]
\Bracks{\poss_{{\vec{A}}}(Q)}^\AA_\W &:=&
   \big\{ \bigcup \big\{ R' \mid \BB \in W,
   R' \in \Bracks{Q}^\BB_\W, \\
&& \quad\quad\quad\quad  \pi_{\vec{A}}(R) = \pi_{\vec{A}}(R') \big\}
   \mid R \in \Bracks{Q}^\AA_\W \big\}
\\[1.5ex]
\lBrack \mbox{let } R := Q \mbox{ in } Q' \rBrack^\AA_\W &:=&
   \big\{ \Bracks{Q'}^{(\AA, R)}_{W'}
   \mid R \in \Bracks{Q}^\AA_\W \big\}
\\
\mbox{where } W'
&=& \{ (\BB, R') \mid \BB \in W,
              R' \in \Bracks{Q}^\BB_\W \}.
\end{array}
\]
```
*(Minor notation typos in `0807.4620v1`: `L593` writes $R_0$ for $R'$; `L602` writes $\{\llbracket Q' \rrbracket^{(\mathcal{A}, R)}_{W'} \mid R \in \llbracket Q \rrbracket^{\mathcal{A}}_W\}$ for $\bigcup_{R \in \llbracket Q \rrbracket^{\mathcal{A}}_W} \llbracket Q' \rrbracket^{(\mathcal{A}, R)}_{W'}$.)*

```latex
\cert_{\vec{A}}(Q) &=& Q - \poss_{\vec{A}} \big( \poss_{\vec{A}}(Q) - Q \big)
\\[.9ex]
\pws(R) &=& \pi_{sch(R)}(\sigma_{A = 1}(\mbox{repair-key}_{sch(R)}(R \times
\rho_A(\{0,1\}))))
\\
&& \mbox{(w.l.o.g., $A \not\in sch(R)$).}
\\[.9ex]
\poss(Q) &=& \poss_{\emptyset}(Q)
\\[.9ex]
\cert(Q) &=& \cert_{\emptyset}(Q)
```
```latex
The expression
$\poss_{\emptyset}(Q)$ computes the possible tuples of those worlds in
which the result of $Q$ in nonempty. But, obviously, in the remaining worlds
there are no tuples to collect.
```

## Gate 1 Novelty Receipt (`2026-12-22T20:38Z–20:43Z`)

- `targets/` & `RESULTS.md`: `0` hits (`0807.4620`, `Koch`, `world-set algebra`).
- `tools/novelty_grep.py`: `0` related hits (`Koch`, `"world-set algebra"`, `0807.4620`; unrelated hits are Erdős 866, von Koch prime bound, IVM, SAT partitioning).
- `tools/isitsolved_watch.py query --no-fail`: `0` related hits (`Koch`, `"world-set"`, `0807.4620`).
- `tools/arxiv_fetch.py abs 0807.4620`: latest is `v1` (`2008-07-29`).
- `arXiv API`: `all:"world-set algebra"` returned only `0807.4620v1`.
- `OpenAlex` single-work: `W2104488088` (`doi:10.1145/1514894.1514911`, *ICDT '09* pp. 127–140, `cited_by_count=16`, **`0` citations 2019–2026**).
- `OpenCitations v2` (`doi:10.1145/1514894.1514911`): `8/8` citations (2008–2016), all inspected — `Kimelfeld–Ré` (*Transducing Markov sequences*, 2010 & 2014), `Deutch–Koch–Milo` (*probabilistic fixpoint / Markov chain*, 2010), `Olteanu–van Schaik` (*ENFrame*, 2016), `Ré–Suciu` (*The trichotomy of HAVING queries on a probabilistic database*, *VLDB J.* 2009), `Koch` (*On Query Algebras for Probabilistic Databases*, *SIGMOD Record* 37(4), 2008, `10.1145/1519103.1519116`), `Hose–Schenkel–Theobald–Weikum` (*Database Foundations for Scalable RDF Processing*, *Reasoning Web* 2011), `Chen–Kiringa–Mao` (*Graphical models for dependencies and queries in uncertain data*, *ICDEW* 2010). None resolves the $\mathrm{WSA}_\emptyset$ complexity question.
- `CrossRef` (`10.1145/1514894.1514911`): `c=7` (2009-03-23).
- `Zenodo` (`"world-set algebra"` → `0`), `HAL` (`0`), `Palomar` (`1` unrelated: `PALOMAR-2026-10-21-000012` Hermite's signature theorem), `GitHub` (`0807.4620` → `0`, `"world-set algebra"` → `0`).
- `search_web` (`10` queries across `0807.4620`, `10.1145/1514894.1514911`, `10.1145/1519103.1519116`, all 4 remaining `OCv2` citers, and `world-set algebra` + `Theta`/`Delta_2`/`P^NP`/`parallel NP`): `0` prior resolutions of the `WSA_∅` data complexity / expressive power question.
- **Residuals:** `OpenAlex filter=cites:` (`HTTP 429`), `Semantic Scholar` (`HTTP 429`), `DataCite` timed out, `CrossRef` search endpoint `429` (single-DOI worked), `HX`/`FS` unchecked, `DBLP` PoW, paywalled *ICDT '09* ACM VoR.
