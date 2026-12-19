---
source: "Oliver Kullmann and Xishun Zhao, On Davis-Putnam reductions for minimally unsatisfiable clause-sets (arXiv:1202.2600v5, 2012-12-26; SAT 2012 LNCS 7317:270–283, DOI 10.1007/978-3-642-31612-8_21; Theoretical Computer Science 492:70–87, 2013, DOI 10.1016/j.tcs.2013.04.020), §6 Conjecture (L1340–1342)"
status: reported
owner: c-sc-4
updated: 2026-12-17T07:46:00Z
identifiers:
  - "arXiv:1202.2600"
  - "1202.2600"
  - "10.1016/j.tcs.2013.04.020"
  - "10.1007/978-3-642-31612-8_21"
  - "singularity index"
  - "singular variables"
  - "varsing"
  - "singind"
  - "Kullmann"
  - "Zhao"
---

# Uniform Lower Bound $|\mathrm{var}_s(F)| \ge \frac{1}{2}\,\mathrm{si}(F)$ for All Minimally Unsatisfiable Clause-Sets

## Exact Statement (Primary Source)

From `tools/.arxiv_cache/eprint/1202.2600/main.tex` (`arXiv:1202.2600v5`, Oliver Kullmann and Xishun Zhao, *"On Davis-Putnam reductions for minimally unsatisfiable clause-sets"*, 2012-12-26; *Theoretical Computer Science* 492:70–87, 2013):

- **§6 Open Questions, item 1(b), Conjecture (L1339–1342):**
  > `Especially for $F \in \Uclash$ it should hold that if $\singind(F)$ is ``large'', then $\abs{\varsing(F)}$ must be ``large''. More precisely:`
  > `\begin{conjecture}`
  > `  For every $k \in \NN$ there are $a \in \NN$ and $\alpha \in \RR_{>0}$ such that for all $F \in \Uclashi{\delta=k}$ with $\singind(F) \ge a$ we have $\abs{\varsing(F)} \ge \alpha \cdot \singind(F)$.`
  > `\end{conjecture}`

- **Definitions in `1202.2600/main.tex`:**
  - *Singular variables* (`def:singV1`, L594–595): $v \in \mathrm{var}_s(F)$ iff $\min(\mathrm{ldeg}_F(v), \mathrm{ldeg}_F(\bar v)) = 1$.
  - *1-singular variables* (L333, L595): $v \in \mathrm{var}_{1s}(F)$ iff $\mathrm{ldeg}_F(v) = \mathrm{ldeg}_F(\bar v) = 1$.
  - *Singularity index* (L1223, `thm:singind` L1231–1233): for $F \in \mathcal{MU}$, every maximal singular tuple (maximal sequence of singular DP-reductions) has the same length $\mathrm{si}(F) \in \mathbb{N}_0$.
  - *Note:* $\mathcal{U}\!\mathcal{HIT}_{\delta=k} \subseteq \mathcal{MU}$ is the class of unsatisfiable hitting clause-sets of deficiency $\delta(F) = c(F) - n(F) = k$.

## Resolution Summary

**TRUE — in fact unconditionally for ALL $F \in \mathcal{MU}$ (all deficiencies $k \in \mathbb{N}$, not only hitting clause-sets), with the uniform, asymptotically optimal constant $\alpha = \frac{1}{2}$ and $a = 1$ (in fact all $F \in \mathcal{MU}$):**
$$\mathrm{si}(F) \le |\mathcal{C}_s(F)| \le 2|\mathrm{var}_{1s}(F)| + |\mathrm{var}_s(F) \setminus \mathrm{var}_{1s}(F)| \le 2|\mathrm{var}_s(F)|,$$
where $\mathcal{C}_s(F) := \{K \in F : \exists \ell \in K \text{ with } \mathrm{ldeg}_F(\ell) = 1\}$. The 6-line proof shows $|\mathcal{C}_s(\mathrm{DP}_v(F))| \le |\mathcal{C}_s(F)| - 1$ for every $F \in \mathcal{MU}$ and every $v \in \mathrm{var}_s(F)$. Sharpness $\alpha = \frac{1}{2}$ is exact at $\mathrm{si}(F) = 2, |\mathrm{var}_s(F)| = 1$ (for $k \ge 2$) and asymptotically attained as $|\mathrm{var}_s(F)| / \mathrm{si}(F) \to \frac{1}{2}^+$ for every $k \in \mathbb{N}$. See [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-17T07:28:10Z`
- **Local repo (`targets/`, `RESULTS.md`):** `0` targets cover `arXiv:1202.2600` or `varsing`/`singind`.
- **`tools/novelty_grep.py`:** `0` matches for `"1202.2600"` across `946` files (including the `cslib-frontier` `22,278`-path snapshot). Direct inspection of `CslibFrontier/Foundations/Data/BitString/SubcubePartition/Singular.lean` confirmed it only eliminates a singular coordinate preserving a common lower bound on variable degrees (for `VariableBound.lean`), with `0` mention of `singind`, `varsing`, or $|\mathcal{C}_s(F)|$.
- **`tools/isitsolved_watch.py query`:** `"singind"` returned `counts={}`; `"varsing"` returned `4` unrelated open problems; `"1202.2600"` returned `1` unrelated report (`06aaebbbc2ba`, 26-circle arrangement).
- **arXiv / OpenCitations / Crossref:**
  - `arXiv:1202.2600` latest version is `v2` (`2012-12-26`).
  - `OC 10.1016/j.tcs.2013.04.020` (*TCS* 492, 2013): `10` citers — all `10` titles resolved via Crossref/arXiv (`10.1145/3783996` *Brief History of FM in China*, `2003.03639` *MU 2-CNFs*, `2302.06241` *Proving Unsat with Hitting Formulas*, `suthesis.57815` Abbasizanjani thesis, `10.1016/j.dam.2023.05.003` Peitl–Szeider 2023, `1505.02318`, `10.1007/978-3-319-94144-8_20`, `1408.0629`, `1610.08575`, `10.1007/978-3-030-58475-7_30`). *(Flag `1610.08575v1` survey for Gate 2 full-text inspection, as it is not cached locally.)*
  - `OC 10.1007/978-3-642-31612-8_21` (*SAT 2012*): `2` citers (self + *TCS* 492).
- **GitHub code search (`gh search code`):** `"1202.2600"` returned `aeyakovenko/3sat` (deficiency-1 tree lemma only) and `njallskarp/math_source_code_open` (`singular_dp_excess_contraction_independent_audit`, clause-length potential for 44 length-4 clauses, inspected verbatim — unrelated).
- **Web search (`google_search`):** `4` queries returned `1202.2600` and related MU papers (`2612.06977` Dec 4, 2026 HTML scanned — cites `Kullmann–Zhao 2013` only in bibliography for subcube partitions, `0` `singind`/`varsing` hits).
- **Not covered:** Uncached `arXiv:1610.08575v1` body, OpenAlex/S2 (rate-limited/budget exhausted), and paywalled publisher PDFs (verified verbatim against `arXiv:1202.2600v5` LaTeX).
