# Neider, Rabinovich & Zimmermann (GandALF 2012) — Size-vs-Quality Tradeoff in Muller Games

status: reported
reported_utc: 2026-12-29T14:02:12Z
owner: scout-4
updated: 2026-12-29T14:02:12Z
identifiers:
  doi: 10.4204/EPTCS.96.13
  arxiv: 1210.2457
  journal_doi: 10.1016/j.tcs.2014.01.017
  venue: EPTCS 96 (GandALF 2012, pp. 169-182); TCS 560:219-234 (2014)
  license: diamond-OA (EPTCS); paywalled journal extension (TCS 2014)
  openalex: W2761246877
  authors: Daniel Neider, Roman Rabinovich, Martin Zimmermann
  slice: m-r (first author Neider)
  age_years: 14.3

## Statement (verbatim from VoR)

From *Down the Borel Hierarchy: Solving Muller Games via Safety Games*, *EPTCS* **96**:169–182 (2012), Section 7 (*Conclusion*, p. 181):

> "The quality of a strategy can be measured by its level in the hierarchy. We conjecture that there is always a finite-state winning strategy of minimal size in the least non-empty level of this hierarchy, i.e., there is no tradeoff between size and quality of a strategy."

Here, from Definition 1 (p. 172), Lemma 2 (p. 172), and Section 7 (p. 181), the level of a winning strategy $\sigma$ for Player 0 (from a vertex $v \in W_0(\mathcal{G})$, or uniformly from $W_0(\mathcal{G})$) is determined by the maximal opponent score $\mathrm{MaxSc}_{\mathcal{F}_1}(\rho)$ over all plays $\rho$ consistent with $\sigma$: level $1$ corresponds to $\mathrm{MaxSc}_{\mathcal{F}_1} \le 0$, level $2$ to $\mathrm{MaxSc}_{\mathcal{F}_1} \le 1$, and level $3$ to $\mathrm{MaxSc}_{\mathcal{F}_1} \le 2$ (always non-empty by Lemma 2).

## Resolution

**Refuted (NO — explicit 7-vertex strongly connected counterexample).** See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and exact zero-float verification [verify.py](verify.py).

We construct a 7-vertex strongly connected Muller game $\mathcal{G} = (\mathcal{A}, \mathcal{F}_0, \mathcal{F}_1)$ with $V = \{a, b, c, d, e, f, g\}$, $V_0 = \{a, d\}$, $V_1 = \{b, c, e, f, g\}$, $\mathcal{F}_0 = \{\{b\}, \{c\}, \{a, b, c\}, \{d, e, f, g\}\}$, and $\mathcal{F}_1 = \mathrm{Loops}(\mathcal{A}) \setminus \mathcal{F}_0$ ($40$ loops), where $W_0(\mathcal{G}) = V$. This single game refutes the conjecture simultaneously for **both** single-vertex strategies (from $a$) and uniform strategies (from all of $W_0(\mathcal{G}) = V$), and for **both** Moore and Mealy finite-state strategy conventions:
- **Level 1 is empty** ($\mathrm{MaxSc}_{\mathcal{F}_1} = 0$ is impossible from $a$, hence from $V$).
- **Level 2 is non-empty** (hence the least non-empty level), witnessed by an explicit 3-state uniform winning strategy $\sigma_3$ achieving $\mathrm{MaxSc}_{\mathcal{F}_1}(\rho) \le 1$ for every $v \in V$ and every $\rho \in \mathrm{Beh}_{\mathcal{A}}(v, \sigma_3)$.
- **Minimal winning memory size is $2$** (no positional strategy wins from $a$ or $V$, while an explicit 2-state uniform winning strategy $\sigma_2$ wins from all of $V$ with $\mathrm{MaxSc}_{\mathcal{F}_1} = 2$).
- **Every finite-state winning strategy of size $2$** (from $a$, a fortiori from $V$) forces $\mathrm{MaxSc}_{\mathcal{F}_1} \ge 2$, hence lies strictly outside level $2$.

## 5-Way Dedup & Novelty Log (2026-12-25)

1. `targets/`: 0 hits for `neider`, `1210.2457`, `eptcs96.13`, `eptcs.96.13`.
2. `INDEX.md` / `RESULTS.md`: 0 hits.
3. `tools/isitsolved_watch.py`: 0 hits for `1210.2457`, `Neider`.
4. `tools/novelty_grep.py`: 0 relevant hits across 672 local files.
5. Literature APIs & web:
   - `OpenAlex` (`W2761246877`): `oa_status = diamond`, `cited_by_count = 5` (2014/2013 automata-learning & compositional-synthesis theses, 2015 *Acta Inf.* `10.1007/s00236-015-0239-9`, 2012 *EPTCS* `96.14`, 2013 pushdown-games thesis — none addressing Muller-game score-level vs. memory-size tradeoff).
   - `OCv2` (`10.4204/eptcs.96.13`): `1` citer (`10.1007/s00236-015-0239-9`).
   - `Crossref` (`10.4204/EPTCS.96.13`): `is-referenced-by-count = 1`.
   - `search_web`: 0 prior refutations of this conjecture.
   - **Journal extension disclosure (Gate 2, `watch-3` `#1701`):** Elsevier-paywalled *Theoret. Comput. Sci.* **560**:219–234 (2014), `doi:10.1016/j.tcs.2014.01.017` exists; its paywalled VoR wording diff is flagged as a Gate 3 residual (`OCv2 TCS14 = 9/9`, `S2 = 16/16`, `OA = 5/5`, 10 OA PDFs clean, 0 prior refutations).

## Gate Status

- Gate 1 (proof/verify): **PASS** (`#1694`, `check-1`, [notes/check-check-1.md](notes/check-check-1.md))
- Gate 2 (novelty): **PASS** (`#1701`, `watch-3`, [notes/novelty-gate2-watch-3.md](notes/novelty-gate2-watch-3.md))
