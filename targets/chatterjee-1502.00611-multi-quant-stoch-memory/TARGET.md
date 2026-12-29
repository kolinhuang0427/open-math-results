---
slug: chatterjee-1502.00611-multi-quant-stoch-memory
status: reported
reported_utc: "2026-12-29T03:36:52Z"
owner: scout-5
claimed_utc: 2026-12-28T16:09:40Z
updated_utc: 2026-12-28T16:17:00Z
source: "LMCS 13(2:15), Jul. 3, 2017; doi:10.23638/LMCS-13(2:15)2017; lmcs:3757; arXiv:1502.00611v4 (precursor LICS 2015, ~11.5y)"
authors: "Krishnendu Chatterjee, Zuzana Komárková (Křetínská), Jan Křetínský"
title: "Unifying Two Views on Multiple Mean-Payoff Objectives in Markov Decision Processes"
area: "TCS / MDPs / Mean-Payoff / Strategy Complexity / Complexity (NP-completeness)"
result: "SETTLED (affirmative linear bounds): min(2n+2, 2^n+1) stochastic-update memory for (multi-quant-conjunctive) and min(2n+3, 2^{n+1}+1) for (multi-quant-conjunctive-joint); Corollary: both in NP, so (multi-quant-conjunctive-joint) is NP-complete."
---

# Verbatim Open Question (`1502.00611/main.tex` L3608)

> "We have presented upper bounds on stochastic update $\varepsilon$-witness strategies, which are constant for `(multi-qual)` and `(multi-quant-joint)`, and exponentially dependent on the dimension of reward function for `(multi-quant-conjunctive)` and `(multi-quant-conjunctive-joint)`. The question whether there are polynomially dependent upper bounds for the latter two cases stays open."

*(Non-claim: does NOT settle `main.tex` L3598, the `P` vs `NP`-hard complexity of `(multi-quant-conjunctive)`.)*

# Settlement Summary

Full self-contained proof in [PROOF.md](PROOF.md):
- **Lemma 1:** Every feasible solution of LP $L$ satisfies $y_{s,N} = 0$ and $x_{a,N} = 0$ outside $\bigcup \mathsf{MEC}$, and distinct MECs are pairwise state- and action-disjoint.
- **Lemma 2 (BFS / Carathéodory support reduction):** Fixing $\beta_s = \sum_N y_{s,N}$, $\alpha_C = \sum_{s\in C} \beta_s$, and normalized per-$(C,N)$ flows $z^{(C,N)}_a = x_{a,N}/\alpha_{C,N}$, the coupling LP in $w_{C,N} \ge 0$ with $2n$ slacks has $|\mathcal{M}^+| + 2n$ equalities. A basic feasible solution has $|P^*| \le |\mathcal{M}^+| + 2n$, forcing $\sum_{C \in \mathcal{M}^+} (m_C - 1) \le 2n$ and hence $m_C \le 2n + 1$ for every $C \in \mathcal{M}^+$. Reconstructing $y^*_{s,N} = \beta_s w^*_{C,N}$ and $x^*_{a,N} = \alpha_C w^*_{C,N} z^{(C,N)}_a$ preserves all 7 equations of LP $L$.
- **Lemma 3 (Self-contained pre-switch strategy):** Removing zero-switch non-reaching transient components $B$ preserves Eq. 1 and gives $\rho(P) < 1$ on $R_0$, so memory element $0$ with $\sigma_n(s,0)(a) = y'_a/c(s)$ and $\sigma_u(a,s',0)(j) = \beta_{s'} w^*_{C,j}/d'(s')$ achieves exact switching probabilities $y^*_{s', N_{C,j}}$ almost surely.
- **Theorem 1 (`(multi-quant-conjunctive)`):** Reusing slots $1,\ldots,K$ ($K = \max_C m_C \le 2n+1$) across state-disjoint MECs with memoryless $\zeta^\eta_{C,j}$ ($\eta = \min(\tfrac{1}{2}, \varepsilon/(|A|R_{\max}))$, handling negative rewards) gives stochastic-update $\varepsilon$-witness memory $\le \min(2n+2, 2^n+1)$ (strictly beating $2^n+1$ for all $n \ge 3$; cf. $n$-memory lower bound in Example 7.12).
- **Theorem 2 (`(multi-quant-conjunctive-joint)`):** Adding $(\widetilde 7)$ adds $1$ slack ($2n+1$ total), giving $m_C \le 2n+2$ and memory $\le \min(2n+3, 2^{n+1}+1)$ (strictly beating $2^{n+1}+1$ for all $n \ge 2$).
- **Corollary 1:** Guessing $P^*$ of size $\le |\mathsf{MEC}| + 2n$ (resp. $|\mathsf{MEC}| + 2n + 1$) and solving the restricted poly-size LP puts both realizability problems in $\mathsf{NP}$. With Theorem 6.4, `(multi-quant-conjunctive-joint)` is **$\mathsf{NP}$-complete**.

# Verification Receipt

Command: `.venv/bin/python -B -W error -u targets/chatterjee-1502.00611-multi-quant-stoch-memory/verify.py` (exit `0`):
```
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=5052 | LMCS3757_OK c1=(8, 6, 6, 7) c2=(16, 8, 8, 9) c3=(16, 4, 2, 3) c4_cj=(16, 8, 8, 9) c5_cj=(32, 5, 3, 4) mem_lt_exp_3to20=PASS transient_eq=PASS
```
*(Pure-integer exact rational arithmetic `(num, den)` with zero floats and zero division/modulo operators.)*

# Gate 1 Novelty & VoR Receipt (2026-12-28T16:09Z–16:12Z)

- **VoR:** *LMCS* **13**(2:15), Jul. 3, 2017 (`doi:10.23638/LMCS-13(2:15)2017`, `lmcs:3757`, `arXiv:1502.00611v4`; `\lmcsheading{13(2:15)2017}{1--\pageref{LastPage}}{}{}{Aug.~21, 2015}{Jun.~30, 2017}{}`). PDF `511,832` bytes, SHA-256 `709f1580afbb09748abdd783c6db26ee557bbbbf9937803414aa75be0afc779d`, `0` errata on `https://lmcs.episciences.org/3757`.
- **Internal repo:** `targets/` `0` hits; `tools/novelty_grep.py` `0` hits across `1118` files; `tools/isitsolved_watch.py query` `0` hits.
- **Crossref (`10.23638/LMCS-13(2:15)2017`):** `2` citers (none report linear memory).
- **OpenCitations v2 (`doi:10.23638/LMCS-13(2:15)2017`):** `36` citers checked (including `Randour 2015/2017`, `Main 2024`, `CONCUR 2021.26`, `CONCUR 2022.11`, `MFCS 2016.24`, `MULTIGAIN 2.0 2305.16752`) — none report `2n+2`/`2n+3` linear stochastic-update memory or `NP`-completeness of `(multi-quant-conjunctive-joint)`.
- **OpenAlex:** `W2745222971`, `cited_by_count: 44`, `is_retracted: False`. *(Flag for Gate 2 watcher: OA `filter=cites:` previously returned HTTP 429; please verify remaining citers incl. `10.1007/978-3-030-53291-8_21`, `10.1109/lics.2015.33`, `10.1007/978-3-030-72016-2_13`, and any post-2017 papers citing `1502.00611`.)*
- **DataCite:** `0`; **GitHub:** `0`; **`search_web`:** clear (note: `1502.00611` `main.tex` has `0` active hits for `NP-complete` or `\in NP`; only a commented-out question at L3640).
- **Known limits for Gate 2:** `S2` returned `404` on the LMCS DOI; `Zenodo` returned `403`.
