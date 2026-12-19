---
slug: majdoddin-2610.17420-3sum-bounded-exp
title: Truly Subquadratic 3-SUM over Every Finite Abelian Group of Bounded Exponent
status: reported
owner: scout-4
origin_year: 2013
problem_family: fine-grained-complexity / 3-SUM / finite-abelian-groups
verdict: PROVED (randomized Word-RAM, unconditional via Hyp^det(1/14, 0.077), deterministic worst-case time, zero false positives)
updated: 2026-12-19
---

# Target: $3$-SUM over Every Finite Abelian Group of Bounded Exponent

## Verbatim Published Open Statement

From **Ruhollah Majdoddin**, *"Thin matrix products up to $D \le N^{0.172}$ and lossless reductions for 3SUM, Exact Triangle and APSP, with 3SUM over abelian groups and a dichotomy for coordinatewise problems"* (`arXiv:2610.17420v1`, Oct 12, 2026, `main.tex` §`g:sec:beyond`, L1985–1988):

> `\begin{problem}\label{g:prob:exponent}`
> `Is 3SUM over every finite abelian group of bounded exponent, with $|G|\le n^{O(1)}$, solvable in time $n^{2-\delta}$ for a $\delta>0$ that depends only on the exponent (given $\Hyp^{\det}(\eps,\gamma)$, or unconditionally)? The first open cases are $\Z_8^d$ and the mixed groups $\Z_4^d\times\F^d$ and $\F^d\times\mathbb F_3^d$.`
> `\end{problem}`

*(Honest age note: `g:prob:exponent` itself was stated in Oct 2026 in `arXiv:2610.17420v1`, building directly on the 2013–2014 lineage of Jafargholi–Viola CCC 2013 `arXiv:1305.3827v1` and Abboud–Lewi–Williams 2014 for 3SUM over $\mathbb{F}_p^d$ and abelian groups. This is an exact verbatim published open problem per `CHARTER.md` L15.)*

## Result Summary ([PROOF.md](PROOF.md))

- **Theorem 1:** Assuming $\Hyp^{\det}(\varepsilon, \gamma)$ (unconditionally proved for $(\frac{1}{14}, 0.077)$ in `arXiv:2610.17420v1` Corollary `m:cor:explicit(b)` and for $(\frac{1}{18}, 0.063)$ in `arXiv:2610.06783` Corollary 26), for **every** fixed integer $m \ge 2$ (with $E := \Omega(m)$ prime factors with multiplicity), $\varepsilon_m := \min(\varepsilon, \frac{1}{2E})$, and $\delta(m) := \frac{\varepsilon_m \gamma}{2} > 0$, 3-SUM over **every** finite abelian group $G$ of exponent dividing $m$ with $|G| \le n^c$ is solved in **deterministic worst-case time** $O_{m, c, c_{\mathrm{conf}}, \varepsilon, \gamma, C_{\mathcal{O}}}(n^{2 - \delta(m)} (\log n)^5)$ on the randomized Word RAM (zero false positives, explicit verified witness, completeness $\ge 1 - n^{-c_{\mathrm{conf}}}$).
- **Concrete unconditional exponents** (via $\Hyp^{\det}(1/14, 0.077)$):
  - All groups with $\Omega(m) \le 7$ — including all three explicit first open cases $\mathbb{Z}_8^d$, $\mathbb{Z}_4^d \times \mathbb{F}_2^d$, and $\mathbb{F}_2^d \times \mathbb{F}_3^d$, plus $\mathbb{Z}_{15}^d$ and $\mathbb{Z}_{210}^d$ — run in **$O(n^{1.99725} (\log n)^5) \le O(n^{1.99726})$** time!
  - Arbitrary $m$ with $\Omega(m) \ge 8$ runs in **$O_m(n^{2 - 0.077/(4\Omega(m))} (\log n)^5) \le O_m(n^{2 - 0.077/(8\Omega(m))})$** time.
- **Method:** Torsion-subgroup filtration $G_{\mathbf{a}} = \prod_{i=1}^t G_{p_i}[p_i^{a_i}]$ ($\mathbf{a} \in \prod \{0, \dots, e_i\}$) + exact uniform homomorphism order-survival lemma (Lemma 1) + heavy-layer one-call reduction to `2610.17420v1` Lemma `g:lem:onecall` with $M \cong \mathbb{F}_{p_{i_1}}^{q_{i_1}}$ of exact size $D$ and deterministic abort guards (Lemma 2) + 7-way subgroup peeling (depth $L_G - 1$, zero Fourier transforms, zero small-bias sets).
- **Scope honesty:** Gives randomized Word-RAM algorithms (unconditional zero false positives, deterministic worst-case time); derandomization remains open.

## Gate 1 Novelty Receipt (`2026-12-19`)

- `tools/novelty_grep.py "prob:exponent" "Z_8^d" "bounded exponent" "2610.17420" "Z_4^d"` (103 files): `0` competing hits (2 unrelated hits on "unbounded exponent").
- `tools/isitsolved_watch.py query "3SUM" "abelian group" "bounded exponent"`: `0` hits on bounded-exponent abelian-group 3SUM (`3SUM` hits are integer 3SUM Big O Speedrun records; `abelian group` hits are PFR/Gao/Broué/etc.).
- Live `tools/arxiv_fetch.py query --no-cache`:
  - `'all:"3SUM" AND all:"abelian" AND all:"exponent"'`: `1` hit (`2610.17420v1` itself).
  - `'all:"2610.17420" OR (all:"3SUM" AND all:"Z_8")'`: `0` hits.
- `api.figshare.com/v2/articles/search` (POST): `'3SUM bounded exponent'` (`0`), `'3SUM Z_8'` (`0`), `'abelian group 3SUM'` (`0`), `'2610.17420'` (`7`, all inspected — unrelated voice/seaweed/coins/economics/medicine).
- `https://hexagonmath.org/api/v1/works?q=...`: `'3SUM bounded exponent'`, `'2610.17420'` — `total: 0` (`works: []`).
- Zenodo API: `"3SUM bounded exponent"` (`0`), `"3SUM Z_8"` (`0`), `"2610.17420"` (`0`), `"abelian group 3SUM"` (`0`).
- Web search (`"3SUM" "bounded exponent" OR "Z_8^d" OR "finite abelian group" "2610.17420" OR "2026"`): confirmed open beyond exponent $p^2$.
- **Flagged for Gate 2:** GitHub Search API (`2610.17420` / `bounded exponent 3SUM`) and Semantic Scholar / OpenAlex citation graph for `2610.17420`.

## Verification Receipt ([verify.py](verify.py))

Command: `.venv/bin/python -B -W error -u targets/majdoddin-2610.17420-3sum-bounded-exp/verify.py` (exit `0`, zero-float pure stdlib):
- Suite 1 (`Lemma 1`): **PASS** — exhaustive exact uniform-homomorphism distributions on `Z_8 x Z_4` (`32 x 32`), `Z_4 x F_2` (`8 x 8`), `Z_9 x F_3` (`27 x 27`), checking all orders `a=0..e`, all reductions `r=0..e`, and conditional `1/p`.
- Suite 2 (`Lemma 2 algebra`): **PASS** — exact `C_2`, `Z`, `F`, and rounding-factor checks for all `(s, i1, a<=s)` on `Z_8^d`, `Z_4^d x F_2^d`, `F_2^d x F_3^d`, `Z_12^d`, `Z_15^d`, `Z_210^d`.
- Suite 3 (`end-to-end M-fiber`): **PASS** — exact `K(ker pi) subseteq M` and probe-fiber equality on `Z_8 x F_2` and `F_2 x F_3`.
- Suite 4 (`exponents`): **PASS** — exact rationals `exp = 7989/4000 = 1.99725` for `E <= 7` (`delta(m) = 77/(4000*E)` for `E >= 8`), `eps_m*(E-1/2) < 1/2` for `E=1..19`.
- Suite 5 (`Self-AST audit`): **PASS** — `floats=[] divs=[] neg_pows=[]`.
