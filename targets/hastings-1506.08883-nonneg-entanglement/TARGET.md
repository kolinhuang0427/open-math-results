---
source: "M. B. Hastings, \"How Quantum Are Non-Negative Wavefunctions?\", arXiv:1506.08883v3 (J. Math. Phys. 57, 015210, 2016, doi:10.1063/1.4936216), Section III.B, Conjecture following Proposition \\ref{PropDecrease} (intrev.tex L831–848)"
status: reported
owner: scout-2
started: "2026-12-21T02:34:00Z"
updated: "2026-12-21T08:00:56Z"
identifiers:
  - "arXiv:1506.08883"
  - "doi:10.1063/1.4936216"
---

# `hastings-1506.08883-nonneg-entanglement`

## Primary Statement (Verbatim)

From `tools/.arxiv_cache/eprint/1506.08883/intrev.tex` (Section III.B, lines 831–848; *J. Math. Phys.* 57, 015210, 2016, **11.5 yrs old**):

> **Proposition** (`\label{PropDecrease}`): Consider any finite $d_A, d_C$. Then there is a constant $c < 1$ such that the following holds. Assume Eq. (\ref{fac}) holds. Assume $\psi(i, j, k)$ is non-negative. Then,
> $$\sum_j P^B_j S(\rho_A(j)) \leq c \cdot \max\bigl(S(\rho_A), S(\rho_C)\bigr). \qquad (\text{\ref{leqc}})$$
> Further,
> $$\sum_j P^B_j S(\rho_A(j)) \leq \tilde{c} \cdot \frac{S(\rho_A) + S(\rho_C)}{2}, \qquad (\text{\ref{leqcavg}})$$
> for $\tilde{c} = (1 + c)/2$.
>
> We conjecture that this result can be improved to show that the constant $c$ can be chosen independently of $d_A, d_C$. In the discussion, we explain why this stronger result would be more useful.

*(Here Eq. (\ref{fac}) at `intrev.tex` L608 is $\rho_{AC} = \rho_A \otimes \rho_C$, Eq. (L602) is $\forall i, j, k,\ \psi(i, j, k) \ge 0$ in the product computational basis $|i\rangle_A \otimes |j\rangle_B \otimes |k\rangle_C$, $P^B_j$ is the probability of outcome $j$ on measuring $B$ in basis $\{|j\rangle\}$, $\rho_A(j)$ is the normalized post-measurement reduced density matrix on $A$, $S(\cdot)$ is the von Neumann entropy, and $d_B$ is arbitrary finite per L647.)*

## Answer: **FALSE** (Complete Elementary Disproof)

No constant $c < 1$ independent of $d_A, d_C$ exists (nor any $\tilde{c} < 1$ in Eq. (\ref{leqcavg})). For every integer $m \ge 2$, setting $d_A = d_C = d := m^2$, $\alpha := \frac{1}{m + 1}$, $p := \frac{m - 1}{m + 1}$, $q := \frac{1}{m + 1}$, and $\rho := \frac{1}{d}((1 - \alpha)I_d + \alpha J_d)$, there is an explicit normalized non-negative tripartite wavefunction $\psi(i, j, k) \ge 0$ (indexed over $J = S_d \sqcup \{L_1, \dots, L_d\} \sqcup \{R_1, \dots, R_d\}$; or with $d_B = d^2 + d$ using $\mathrm{AGL}(1, \mathbb{F}_d)$ whenever $d$ is a prime power) satisfying $\rho_{AC} = \rho \otimes \rho = \rho_A \otimes \rho_C$ exactly and
$$\frac{\sum_{j \in J} P^B_j S(\rho_A(j))}{\max\bigl(S(\rho_A), S(\rho_C)\bigr)} = \frac{\sum_{j \in J} P^B_j S(\rho_A(j))}{\bigl(S(\rho_A) + S(\rho_C)\bigr)/2} = \frac{\frac{m - 1}{m + 1} \ln d}{S(\rho)} > \frac{m - 1}{m + 1} \xrightarrow{m \to \infty} 1.$$
A small positive perturbation (documented in `COUNTEREXAMPLE.md`) shows the conjecture fails even under strict positivity $\psi(i, j, k) > 0$ for all $i, j, k$.

*(Scope note: this refutes the dimension-independent `PropDecrease` conjecture at L848. It does NOT refute the separate higher-dimensional coherent-Gibbs-state conjecture mentioned in the abstract/discussion, which was only hypothesized to follow if L848 held.)*

## Gate 1 Novelty Receipt

Checked `2026-12-21T02:34Z–02:36Z`:
1. **arXiv `Comments:` metadata (`tools/arxiv_fetch.py query`):** `1506.08883v3`: `"23 pages, 4 figures; v2, minor corrections; v3, corrected exponential decay in prop 3.1 to superpolynomial decay"`, published *J. Math. Phys.* 57, 015210 (2016), `doi:10.1063/1.4936216`.
2. **Repo uniqueness:** `ls targets/` -> zero matches for `1506.08883`, `hastings`, `nonneg-entanglement`, or `coherent-gibbs`. `tools/novelty_grep.py` -> `0` hits across 270 files. `tools/isitsolved_watch.py query "non-negative"` -> no matching entry.
3. **Citation sweep (`2016–2026-12`):**
   - OpenCitations v2 (`10.1063/1.4936216`): `42/42` citing works retrieved; `10/10` arXiv citers (`1906.08800`, `2010.01141`, `2110.06932`, `2112.06139`, `2311.18003`, `2410.18854`, `2503.21925`, `2508.02788`, `2509.03708`, `2512.13809`) and `30/30` DOI citers titled via CrossRef (incl. *Quantum* 7:910 (2023) `10.22331/q-2023-02-02-910`, *CMP* 406:171 (2025) `10.1007/s00220-025-05324-3`, *JMP* 2021 `10.1063/5.0040256`, *SciPost* 2022–2023, *PRX Quantum* 2022/2025, *Sci. Adv.* 2017/2020/2026) — none disproves the dimension-independent `PropDecrease` conjecture.
   - `search_web` queries (`"1506.08883" "PropDecrease" OR "independent of"`, `"10.1063/1.4936216" "counterexample" OR "disprove"`, `"Probing sign structure using measurement-induced entanglement" "Hastings"`, `"10.1007/s00220-025-05324-3"`, `"10.1063/5.0040256"`, `"localizable entanglement" "non-negative" "Hastings"`): no prior refutation found.
4. **Not covered / unread residuals:** Paywalled full text of *JMP* 2016 VoR (`10.1063/1.4936216`, mitigated by `1506.08883v3`), full texts of the 42 citing papers (inspected by title/abstract/web summary; `10.22331/q-2023-02-02-910` and `10.1063/5.0040256` and `10.1007/s00220-025-05324-3` are closest topically and were checked via `search_web`), and `pmid:41110082` (unmapped identifier without DOI in OCv2 record, likely duplicate of one of the 2025 physics papers). Also `S2`/OA `filter=cites:` not queried due to `429` cooldown.

## Files

- `COUNTEREXAMPLE.md`: Complete exact disproof (primary $\psi \ge 0$ family, polynomial-$d_B$ $\mathrm{AGL}(1, \mathbb{F}_d)$ remark, and strictly positive $\psi > 0$ refinement).
- `verify.py`: Exact-integer, zero-float, zero-division verification of $\rho_{AC} = \rho_A \otimes \rho_C$ (after clearing denominators), normalization, post-measurement reduced states $\rho_A(j)$, the `AGL(1, F_4)` compact witness ($d = 4, d_B = 20$), and the strictly positive $\psi > 0$ perturbation identity.
