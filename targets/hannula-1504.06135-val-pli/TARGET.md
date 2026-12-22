---
source: "Miika Hannula, Juha Kontinen, Jonni Virtema, and Heribert Vollmer, \"Complexity of Propositional Logics in Team Semantics\", arXiv:1504.06135v2 (v1 2015-04-23, v2 2017-01-05); ACM Trans. Comput. Log. 19(1), Art. 2, pp. 2:1-2:14 (2018), doi:10.1145/3157054; conf. MFCS 2015, LNCS 9234:269-280, doi:10.1007/978-3-662-48057-1_21"
status: reported
owner: attack-2
attack_start_utc: "2026-12-21T23:19:48Z"
updated: "2026-12-22T00:05:55Z"
identifiers:
  - "arXiv:1504.06135v2"
  - "doi:10.1145/3157054"
  - "doi:10.1007/978-3-662-48057-1_21"
  - "OA:W2964051209"
---

# Exact Complexity of Validity for Propositional Independence Logic $\mathrm{VAL}(\mathrm{PLI})$ (Hannula–Kontinen–Virtema–Vollmer, 2015 / TOCL 2018)

- **Authors:** Miika Hannula, Juha Kontinen, Jonni Virtema, Heribert Vollmer
- **Title:** *Complexity of Propositional Logics in Team Semantics*
- **Primary source:** `arXiv:1504.06135v2` (`PLcomp.tex`, submitted 2015-04-23 v1, revised 2017-01-05 v2; `cs.LO; cs.CC; math.LO`; journal *ACM Transactions on Computational Logic*, 2018, `doi:10.1145/3157054`).
- **Age:** 11.7 years (2015–2026).

## Exact Primary Statement (verbatim from `PLcomp.tex`)

**Known Bounds (`PLcomp.tex`, L459–468):**
```tex
Next we consider the complexity of $\VAL(\PLI)$.
...
$\VAL(\PLI)$ is hard for $\NEXPTIME$ and is in $\coNEXP^{\NP}$.
Since the dependence atom $\dep{\tuple x,y}$ is equivalent to the independence atom $\indep{\tuple x}{ y}{ y}$ and $\VAL(\PD)$ is $\NEXPTIME$-complete ...
the question whether $\varphi$ is in the complement of $\VAL(\PLI)$
 can be decided by guessing a subset $X$ of
$2^D$, where $D$ contains the set of proposition symbols appearing in $\varphi$, and checking whether $X\not\models \varphi$. Therefore $\VAL(\PLI)\in \coNEXP^{\NP}$.
```
*(In Table `PLcomp.tex` L231: `$\PLI$ & $\NP$ & in $\coNEXP^{\NP}$ & $\NP$`, i.e., `SAT = NP-complete`, `MC = NP-complete`, `VAL in coNEXPTIME^NP`.)*

**Open Problem (`PLcomp.tex`, L720–722, `\section{Conclusion}`):**
```tex
\section{Conclusion}
In this article we have initiated a systematic study of the complexity theoretic properties of  team based propositional logics. Regarding the logics considered in this paper, an interesting open question is to determine the exact complexity of  $\VAL(\PLI)$ for which membership in 
$\coNEXP^{\NP}$ was shown in this paper.
```

*(Here $\mathrm{PLI}$ is propositional logic in lax team semantics extended with conditional independence atoms $\vec{p} \bot_{\vec{r}} \vec{q}$: a team $X \subseteq 2^D$ satisfies $\vec{p} \bot_{\vec{r}} \vec{q}$ iff for all $s, t \in X$ with $s(\vec{r}) = t(\vec{r})$ there exists $u \in X$ with $u(\vec{r}\vec{p}) = s(\vec{r}\vec{p})$ and $u(\vec{q}) = t(\vec{q})$. $\mathrm{VAL}(\mathrm{PLI})$ asks whether $X \models \varphi$ for all teams $X \subseteq 2^D$.)*

## Gate 1 Novelty Receipt (`2026-12-21T17:39Z`)

- **`tools/novelty_grep.py`:** `0` hits for `"1504.06135"`, `"VAL(PLI)"`.
- **Semantic Scholar (`DOI:10.1145/3157054/citations`):** `28/28` (`next=None`) through May 2026 (`2605.21113`, `2603.08646`, `2602.21360`, `2510.08122`, `2505.08522`, `2409.18667`, `2405.06973`, `2304.10915`, `2302.00541`, `2109.09342`, `2105.14887`, etc.) — no resolution of $\mathrm{VAL}(\mathrm{PLI})$ found. (`ARXIV:1504.06135/citations` → `0`.)
- **OpenCitations v2 (`doi:10.1145/3157054`):** `25` citations indexed.
- **DataCite (`api.datacite.org/dois`):** `"1504.06135"` → `0`.
- **Zenodo (`zenodo.org/api/records`):** `"1504.06135"` → `0`.
- **GitHub Issues API:** `"1504.06135"` → `0`.
- **`search_web`:** confirms no exact completeness result for $\mathrm{VAL}(\mathrm{PLI})$ surfaced (notes `VAL(PD)` is `NEXPTIME`-complete).
- **Residuals for Step-0 / Gate 2:** Scan `2105.14887`, `2605.21113`, `1608.04301`, and `10.1145/3157054` PDF verbatim (note also check the exact phrasing of `L461` and `L466–468` in `PLcomp.tex` and `doi:10.1145/3157054` for the journal version!).

## Settlement Summary (`PROOF.md`, `verify.py`)

- **Complete Resolution:** **$\mathrm{VAL}(\mathrm{PLI})$ for unquantified propositional independence logic $\mathrm{PLI} = \mathrm{PL}[\bot_{\mathrm{c}}]$ is $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-complete** (equivalently $\Pi_2^{\mathsf{EXP}}$-complete) under deterministic polynomial-time many-one reductions — under **both lax and strict** team semantics (`PROOF.md`, Theorem 1), closing the 11.7-year gap between $\mathsf{NEXPTIME}$-hard and $\mathsf{coNEXPTIME}^{\mathsf{NP}}$.
- **Upper Bound (`PROOF.md` §2, Proposition 2):** $\mathrm{MC}(\mathrm{PLI}) \in \mathsf{NP}$ under both lax and strict semantics, yielding $\overline{\mathrm{VAL}(\mathrm{PLI})} \in \mathsf{NEXPTIME}^{\mathsf{NP}}$ and hence $\mathrm{VAL}(\mathrm{PLI}) \in \mathsf{coNEXPTIME}^{\mathsf{NP}}$.
- **Lower Bound (`PROOF.md` §3–§4, Lemmas 3–5):**
  - *Single-Sentinel Unconditional Independence Purification (Lemma 3):* Eliminates all alternating quantifiers of Hannula [Han19] (`QPLInd`) in one stroke using a **single unconditional independence atom** $(\vec{c}_1 \bot q_1)$ plus sentinel guard $\bigvee_{j=1}^k c_{1,j}$ and dependence atoms $\mathrm{dep}(\vec{c}_i, q_i) \equiv (q_i \bot_{\vec{c}_i} q_i)$:
    $$\Psi(\phi) := (\vec{c}_1 \bot q_1) \lor \Big(\Big(\bigvee_{j=1}^k c_{1,j}\Big) \land \Big(\theta' \lor \bigvee_{i=2}^{1+m'} (q_i \bot_{\vec{c}_i} q_i)\Big)\Big),$$
    proving $\phi \text{ true} \implies \Psi(\phi) \text{ strict-valid} \implies \Psi(\phi) \text{ lax-valid} \implies \phi \text{ true}$ for $\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$ (already in the syntactic fragment $\mathrm{PL}[\bot, \mathrm{dep}]$!).
  - *Self-Contained $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-Hardness of $\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$ (Lemmas 4–5):* Direct proof from $\overline{L} \in \mathsf{NEXPTIME}^{\mathsf{NP}} = \Sigma_2^{\mathsf{EXP}}$ to a 2-tape universal-oracle NTM $N^A(x)$ ($r(n)$-cell binary query-address tape, padded by leading `1` bit so $(1, \vec{u}) \ne \mathbf{0}^{r+1}$) and a strictly NNF polynomial-size tableau formula $\theta'$.
- **Explicit Non-Claims:** No claims are made about pure unconditional independence logic $\mathrm{VAL}(\mathrm{PL}[\bot])$ (without conditional independence / dependence atoms) or the upper bound of modal independence logic $\mathrm{VAL}(\mathrm{MLInd})$.
- **Computational Verification (`verify.py`):** Stdlib-only exact-integer script (`AST_BAD: []`, zero `float`/`complex`/`/`/`//`/`**`/`%`) passing `.venv/bin/python -B -W error -u targets/hannula-1504.06135-val-pli/verify.py` (`ALL SUITES PASS`): verifies Lemma 1 (incl. genuine lax-vs-strict separation on $|D|=3$), exhaustively verifies Lemma 3 across all $256$ teams for 6 $|D|=3$ instances and all $65{,}536$ teams for 10 $|D|=4$ instances ($655{,}360$ lax+strict team checks) plus $|D|=6$ Henkin branching tests, 3 negative mutations (`drop_sentinel_guard`, `replace_indep_with_dep`, `drop_dep_disjunct`), and 4 end-to-end 2-tape Oracle-NTM $\to$ $\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$ $\to$ $\mathrm{PL}[\bot, \mathrm{dep}]$ compilations ($2{,}112$ compiled-trace assignments + exact non-existence on rejecting oracles).
- **Updated Novelty Summary (`notes/lit-step0-watch-3.md`, `notes/lit-step0-pli-lit.md`):** `CLEAR w/ CAVEAT`. Directly inspected Lück (2020) PhD thesis (`doi:10.15488/9376` OA full text, Table 2.1 p. 25 still lists `PL(⊥)` validity as `NExpTime-hard, in Π^E_2`), closed all 28/28 `S2[10.1145/3157054]` + 12/12 `S2[1608.04301]` citers (`.src`-scanned all remaining arXiv citers + 5 recent 2024–2026 team-logic preprints + 17-author arXiv sweep through Dec 2026), plus `DataCite`, `Zenodo` (8/8 `200/0`), unquoted `GitHub` issues/repos, `Palomar`, `HAL`, `novelty_grep`, `isitsolved_watch`, and `search_web`/WRS — zero prior art. Residuals for Gate 2: `OA filter=cites:` `429` (`OA c=41` vs `S2 28/28`), CrossRef `429` (verified via OpenAlex+DataCite), `S2[1609.06951]` `429`, 5 paywalled VoRs (`3157054`, `exac070`, `3471618`, `104759`, `s00153-024-00957-y`), HexagonMath SPA.
