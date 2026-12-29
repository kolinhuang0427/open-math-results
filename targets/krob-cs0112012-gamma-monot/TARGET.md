---
title: "Disproof of gamma_M Monotonicity in Trace Monoid Dependence Graphs"
source: "arXiv:cs/0112012v2 (STACS 2002; Discrete Math. 273(1-3):131-162, 2003), average.tex:1121-1131"
status: reported
reported_utc: 2026-12-29T07:48:28Z
owner: scout-3
updated: 2026-12-23T00:31:00Z
identifiers: ["arXiv:cs/0112012v2", "doi:10.1016/S0012-365X(03)00233-4", "doi:10.1007/3-540-45841-7_39", "hal:hal-00018551v1", "openalex:W2041479579", "sha256:388d04bc9f30dbf467728ea027b00977a0e64f71e2f1afbd16f539dd9594916e"]
---

# Monotonicity of $\gamma_{\mathbb{M}}$ in Dependence Graphs (Krob–Mairesse–Michos, 2001/2003)

## Verbatim Primary Statement

Source: Daniel Krob, Jean Mairesse, and Ioannis Michos, *Computing the average parallelism in trace monoids*, `arXiv:cs/0112012v2` (`2001-12-12`, extended version of *STACS 2002*; journal version *Discrete Math.* 273(1–3):131–162, 2003), cached eprint `tools/.arxiv_cache/eprint/cs_0112012.src` (`SHA-256: 388d04bc9f30dbf467728ea027b00977a0e64f71e2f1afbd16f539dd9594916e`), `average.tex:1121–1131`:

> Consider two dependence graphs $(\Sigma,D_1)$ and $(\Sigma,D_2)$ with $D_1\subset D_2$. The intuition is that $\M(\Sigma,D_1)$ should be `more parallel' than $\M(\Sigma,D_2)$. In accordance with this intuition, it is elementary to prove that $\lambda_{*}(\Sigma,D_1)\leq \lambda_{*}(\Sigma,D_2)$. However, the corresponding inequalities do not hold for $\lambda_{\M}$ and $\lambda_{\mathrm{cf}}$. Consider for instance the trace monoids over three or four letters whose average heights are given in section \ref{se-234}. This raises some interesting issues on how to interpret these quantities. On the other hand, we conjecture that the inequality $\gamma_{\M}(\Sigma,D_1)^{-1}\leq \gamma_{\M}(\Sigma,D_2)^{-1}$ is satisfied.

Relevant definitions in `average.tex`:
- **Cartier–Foata decomposition & height (`average.tex:195–210`):** cliques $\mathfrak{C}$ are non-empty traces of mutually independent letters; $(u, v) \in \mathfrak{C} \times \mathfrak{C}$ is CF-admissible iff for every $b \in \operatorname{alph}(v)$ there exists $a \in \operatorname{alph}(u)$ with $(a, b) \in D$; $h(t)$ is the number of factors in the unique CF-decomposition.
- **Definition of $\gamma_{\mathbb{M}}$ (`average.tex:817–825`, `eq-gamma`):** $\gamma_{\mathbb{M}}(\Sigma, D) = \lim_{m \to \infty} \frac{E_m[l]}{m} = \lim_{m \to \infty} \frac{\sum_{t \in {}_m\mathbb{M}} |t|}{m |{}_m\mathbb{M}|}$, and its inverse $\gamma_{\mathbb{M}}(\Sigma, D)^{-1}$ is the analog of $\lambda_*$ and $\lambda_{\mathbb{M}}$.
- **Graph of cliques & strong connectivity (`average.tex:235–237`, `258–262` `le-stco`)** and **automorphism-orbit coloration matrices (`average.tex:381–394`)**.

*(Age: 25.0 yrs from `2001-12-11` first arXiv submission.)*

## Settlement

**DISPROVED.** See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and exact zero-float script [verify.py](verify.py).

On $\Sigma = \{x_0, \dots, x_{r-1}, u, a, b\}$ ($|\Sigma| = r + 3$), let $D_1$ be the reflexive dependence relation forming a clique $K_r$ on $\{x_0, \dots, x_{r-1}\}$ plus a universal vertex $u$ adjacent to all other vertices (so $a, b$ are independent), and let $D_2 = D_1 \cup \{(a,b),(b,a)\}$. Both $D_1$ and $D_2$ are connected with $D_1 \subsetneq D_2$. Certified to violate the conjecture for $r \in \{5, 6, 7, 8, 10, 20\}$ (whereas $r = 4$ satisfies $\gamma_1 > \gamma_2$):
- **Primary witness ($r = 6$, $|\Sigma| = 9$):** $\gamma_{\mathbb{M}}(\Sigma, D_1) < \frac{177}{100} < \gamma_{\mathbb{M}}(\Sigma, D_2)$, hence $\gamma_{\mathbb{M}}(\Sigma, D_1)^{-1} > \frac{100}{177} > \gamma_{\mathbb{M}}(\Sigma, D_2)^{-1}$ (gap $> 0.004265$; reversal already visible at finite height $h = 120$).
- **Minimal witness in the family ($r = 5$, $|\Sigma| = 8$):** $\gamma_{\mathbb{M}}(\Sigma, D_1) < \frac{1091}{625} < \gamma_{\mathbb{M}}(\Sigma, D_2)$, hence $\gamma_{\mathbb{M}}(\Sigma, D_1)^{-1} > \frac{625}{1091} > \gamma_{\mathbb{M}}(\Sigma, D_2)^{-1}$ (gap $> 0.000066$).

Verification: `.venv/bin/python -B -W error -u targets/krob-cs0112012-gamma-monot/verify.py` exits `0`, prints `ALL SUITES PASS`; AST audit: `IMPORTS: ['fractions', 'itertools'] FLOATS: [] BADS: []`.

## Gate 1 Novelty Check Receipt (`2026-12-23T00:27Z–00:30Z`)

- `tools/isitsolved_watch.py query --no-fail "Krob" "Mairesse" "Michos" "0112012" "trace monoid" "Cartier-Foata"`: `0` claims on `cs/0112012` or $\gamma_{\mathbb{M}}$ monotonicity (`Krob`: unrelated `IIS-C-2895`; `Mairesse`: unrelated `IIS-C-6250`; `trace monoid`: 4 unrelated reports; `Michos`/`0112012`/`Cartier-Foata`: `{}`).
- `tools/novelty_grep.py "0112012" "Krob" "Mairesse" "Michos" "average parallelism" "trace monoids"`: 5 unrelated hits (zero hits on this conjecture).
- `CrossRef` (`query.title="Computing the average parallelism in trace monoids"`): `10.1016/s0012-365x(03)00233-4` (`21` cites, *Discrete Math.* 273:131–162, 2003); `10.1007/3-540-45841-7_39` (`5` cites, *STACS 2002*).
- `OpenCitations v2` (`doi:10.1016/s0012-365x(03)00233-4`): `200`, **`21` citing works** — all 21 DOIs resolved via CrossRef (`2004–2025`, incl. `10.3390/proceedings2025123008` Michos–Kourouzides 2025, `10.1007/s10626-025-00415-8` Abbes–Jugé 2025, `10.1016/j.disc.2021.112455` Abbes–Mairesse–Chen 2021, `10.1142/s0129054108005796` Bertoni–Radicioni 2008, `10.1016/j.jcta.2015.05.003` Abbes–Mairesse 2015, etc.) — none address or refute $\gamma_{\mathbb{M}}$ monotonicity.
- `arXiv` (`tools/arxiv_fetch.py`): `all:"trace monoids" AND all:"average parallelism"` returned 1 result (`cs/0112012v2`); `all:"trace monoid" AND (all:"height" OR all:"parallelism" OR all:"speedup")` returned 5 results (`2612.29650v1`, `2605.24759v1`, `2505.12810v1`, `1505.00546v1`, `cs/0112012v2`). Inspected full eprint `2505.12810.src` (Abbes–Jugé 2025): zero hits on $\gamma_{\mathbb{M}}$ monotonicity.
- `DataCite`: `200`, `1` hit (`10.48550/arxiv.cs/0112012` itself).
- `Zenodo`: `200`, `6` unrelated hits.
- `HAL` (`fl=title_s,doiId_s,uri_s,producedDate_s`): `200`, `2` hits (`hal-00165935v1` 2002, `hal-00018551v1` 2003 — authors' own papers).
- `Figshare` (POST): `200`, `0` hits.
- `GitHub` (`repositories` / `issues`): `200`, `0` repos; `13` unrelated issues (substring/PR noise).
- `search_web`: 4 queries covering title + `"conjecture"/"counterexample"/"disproved"`, `"Krob" "Mairesse" "Michos" 2003 cited by`, `"gamma_M" monotonic`, and the 3 newest/closest citing papers (`proceedings2025123008`, `j.disc.2021.112455`, `s10626-025-00415-8`) — zero prior disproofs or resolutions found.
- **Residuals:** `S2` returned `429` (`cs/0112012` and `10.1016/S0012-365X(03)00233-4`); `OpenAlex` single work resolved (`W2041479579`, `cited_by_count=35`), while `OA filter=cites:` returned `429` (14 works above OCv2's 21 remain unenumerated); paywalled journal VoR `10.1016/S0012-365X(03)00233-4` (*Discrete Math.* 273:131–162, 2003) and paywalled citing papers (e.g. `10.1142/s0129054108005796`, `10.1016/j.jcta.2015.05.003`, `10.1016/j.disc.2021.112455`, `10.3390/proceedings2025123008` full PDF) not read directly.
