---
slug: pritchard-0708.0580-symmetric-ndca
title: "Disproof: No Size-Preserving Divide-and-Conquer Analogue of Theorem 7 for Symmetric NFAs"
source: "David A. G. Pritchard, Efficient Divide-and-Conquer Implementations Of Symmetric FSAs, arXiv:0708.0580v3 (v1 Aug 2007, v3 5 Aug 2010; J. Cellular Automata 5(6), 481–490, 2010), §5 Extensions (fields-jca2.tex:527–534)"
status: reported
reported_utc: 2026-12-29T06:31:24Z
outcome: disproved
owner: scout-3
redesigned_by: audit-3
updated: "2026-12-29T05:50:37Z"
identifiers:
  - "arXiv:0708.0580"
  - "arXiv:0708.0580v3"
  - "Pritchard 2010 JCA 5(6) 481-490"
  - "symmetric FSA divide-and-conquer nondeterministic"
---

# Target: `pritchard-0708.0580-symmetric-ndca`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T06:31:24Z`
- **Owner:** `scout-3` (redesigned by `audit-3`)
- **Started (UTC):** `2026-12-28T11:53:31Z` | **Updated (UTC):** `2026-12-29T05:50:37Z`
- **Outcome:** `disproved` — unconditional refutation of the size-preserving nondeterministic analogue ($|Q'| \le |Q|$) of Pritchard's Theorem 7 (`thm:main`) across **all** standard existential NDCA semantics (Models **E1** and **E2**, via Sperner distinct-letters languages $L_r^\infty$ and Moon–Moser) as well as exponential ($2^{\Omega(|Q|)}$) refutation for unanimous-output `eq:kobe` NDCAs (Models **K1–K4**, via $L'_k$ and unary corollary).
- **Age:** 19.3 years from `arXiv:0708.0580v1` (August 2007); `arXiv:0708.0580v3` is dated 5 August 2010 (16.4 years), published in *Journal of Cellular Automata* **5**(6), 481–490 (2010).
- **Source:** David A. G. Pritchard, *Efficient Divide-and-Conquer Implementations Of Symmetric FSAs*, `arXiv:0708.0580v3` (`tools/.arxiv_cache/eprint/0708.0580.src`, `fields-jca2.tex`, and `tools/.arxiv_cache/pdf/0708.0580.pdf`).

## Overlap Check

Zero overlap in `targets/` (checked `pritchard`, `0708.0580`, `dca`, `symmetric-fsa`).

## Verbatim Open Problem (`fields-jca2.tex`, §5 `Extensions`, lines 527–534)

> Finally, the functional composition view of FSAs (e.g., in the proof of Theorem \ref{thm:compose}) also works for nondeterministic automata and probabilistic automata. A result obtained by Feldman et al.\ \cite{FM+08} shows that an analogue of Theorem \ref{thm:main} for probabilistic automata is false, while the nondeterministic version appears to be an open problem.

**Theorem 7** (`thm:main`, `fields-jca2.tex`, lines 287–291; following Theorem 5 [`thm:compose`] in **§2 `Preliminaries`**):
> Given any symmetric FSA $\mathcal{A} = (\Sigma, Q, q_0, f, O, \beta)$, there is a DCA $\mathcal{A}' = (\Sigma, Q', \alpha, c, O, \beta')$ such that $\nu_{\mathcal{A}} = \nu_{\mathcal{A}'}$ *and $|Q'| \le |Q|$*.

In **§2 `Preliminaries`** (`fields-jca2.tex:176–205`), Pritchard defines a DCA via `eq:dca` ($\chi_{\mathcal{A}'}(\sigma) = \{\alpha(\sigma)\}$, $\chi_{\mathcal{A}'}(w) = \bigcup_{uv=w} \{c(q^*_u, q^*_v) \mid q^*_u \in \chi_{\mathcal{A}'}(u),\, q^*_v \in \chi_{\mathcal{A}'}(v)\}$), `eq:kobe` ($|\{\beta'(q^*) \mid q^* \in \chi_{\mathcal{A}'}(w)\}| = 1$ for all $w \in \Sigma^+$), and `eq:qe` ($\nu_{\mathcal{A}'}(w) = \mathrm{the.member}(\{\beta'(q) \mid q \in \chi_{\mathcal{A}'}(w)\})$).

## Unified Model Hierarchy (Matching `PROOF.md` 1-to-1)

For an NDCA $\mathcal{A}' = (\Sigma, Q', \alpha, c, F')$ with $\alpha : \Sigma \to \mathcal{P}(Q')$, $c : Q' \times Q' \to \mathcal{P}(Q')$ (possibly partial and non-symmetric), and $F' \subseteq Q'$ (equivalently $\beta' : Q' \to \{\mathrm{accept}, \mathrm{reject}\}$):

- **Model E2 (Existential union-of-splits NDCA / CNF CFG):** $w \in L \iff \chi_{\mathcal{A}'}(w) \cap F' \neq \emptyset$.
- **Model E1 (Existential every-parse-tree NDCA):** for every $w \in \Sigma^+$ and every full binary parse tree $T$ of $w$, $\chi_T(\mathcal{A}') \cap F' \neq \emptyset \iff w \in L$.
- **Model K1 (Partial-$c$ union-of-splits `eq:kobe` NDCA):** `eq:dca` + `eq:kobe` + `eq:qe`, allowing $c(q, r) = \emptyset$.
- **Model K2 (Every-parse-tree `eq:kobe` NDCA):** every parse tree $T$ of $w$ has $\emptyset \neq \chi_T(\mathcal{A}') \subseteq (\beta')^{-1}(\nu_L(w))$.
- **Model K3 (Total-$c$ `eq:kobe` NDCA):** Model K1 with $c(q, r) \neq \emptyset$ for all $q, r \in Q'$.
- **Model K4 (Deterministic DCA):** $|\alpha(\sigma)| = |c(q, r)| = 1$ with `eq:kobe` + `eq:qe`.

Inclusions: $\text{E1} \subseteq \text{E2}$ and $\text{K4} \subseteq \text{K3} \subseteq \text{K1} \subseteq \text{E2}$, $\text{K2} \subseteq \text{K1} \subseteq \text{E2}$. Thus **Model E2 is strictly the most permissive model in the hierarchy**.

## Main Results (`PROOF.md`)

1. **Proposition 0 (Quadratic upper bound for existential NDCAs):** Every $n$-state NFA (symmetric or not) is accepted by a Model E1 (hence Model E2) existential NDCA of size $|Q'| = |Q|^2$ via relational composition on $Q \times Q$ (or $|Q|^2 + 1$ with total $c$). Thus existential NDCAs never incur exponential blowup over NFAs.
2. **Theorem 1 (Unconditional disproof of $|Q'| \le |Q|$ for all existential NDCAs — Models E2 and E1, hence Models K1–K4):** For every integer $r \ge 2$, let $\Sigma_r := \{X \subseteq [r] : |X| = \lfloor r/2 \rfloor\}$ and $L_r^\infty := \{w \in \Sigma_r^+ : w \text{ contains at least two distinct letters}\}$.
   - $L_r^\infty$ is accepted by a **complete**, single-start symmetric NFA $\mathcal{A}_r^\infty$ with $|Q| = r + 2$ states.
   - Using a self-contained pure-integer proof of the Moon–Moser bound (**Lemma 1**, $f(G)^3 \le 3^m$), every Model E2 (hence Model E1 and K1–K4) NDCA accepting $L_r^\infty$ satisfies
     $$3^{|Q'| - 1} \ge \binom{r}{\lfloor r/2 \rfloor}^3.$$
   - Therefore $|Q'| \ge r + 3 > r + 2 = |Q(\mathcal{A}_r^\infty)|$ for **all $r \ge 5$**:
     - $r = 5$ ($|\Sigma_5| = 10$): $|Q| = 7 < 8 \le |Q'|$ (exact minimum $8$, matched by $K_4 \sqcup K_3$ in Model E1);
     - $r = 6$ ($|\Sigma_6| = 20$): $|Q| = 8 < 10 \le |Q'|$;
     - $r = 8$ ($|\Sigma_8| = 70$): $|Q| = 10 < 13 \le |Q'|$ (exceeds $|Q|$ by $+2$ even without counting any state in $F'$);
     - $r = 20$: $|Q| = 22 < 35 \le |Q'|$;
     - asymptotically, $|Q'| \ge \frac{3}{\log_2 3}|Q| - O(\log |Q|) \approx 1.8928\,|Q|$, matched up to lower-order terms by a disjoint-clique Model E1 construction ($K_3^{\sqcup d}$).
3. **Theorem 2 (Exponential blowup $2^{\Omega(|Q|)}$ for unanimous-output `eq:kobe` NDCAs — Models K1–K4):** Over $\Sigma_k = \{a_1, \dots, a_k\}$, $L'_k := \{w \in \Sigma_k^+ : \exists i \in [k],\, a_i \notin w\}$ has a symmetric NFA of size $k + 1$ ($k + 2$ complete), whereas every Model K1 NDCA requires $|Q'| \ge \min_{\lceil k/3 \rceil \le t \le \lfloor 2k/3 \rfloor} \lceil \binom{k}{t}/(k-t+1) \rceil = 2^{\Omega(|Q|)}$ ($k=8: 9<10$; $k=9: 11<12$; $k=10: 12<30$), and every Model K3/K4 DCA requires $|Q'| \ge 2^k - 1$ ($k \ge 3$). (`PROOF.md` §3 explicitly notes that the sequential existential-vs-unanimous asymmetry already forces $2^k - 1$ sequentially, whereas Theorem 1 refutes $|Q'| \le |Q|$ under purely existential acceptance with zero acceptance asymmetry.)
4. **Corollary 3 (Unary-alphabet exponential separation for Models K3–K4):** Over $\Sigma = \{a\}$, $L_{p_1, \dots, p_m} := \{a^n : \exists i,\, p_i \mid n\}$ (distinct primes) has a complete NFA of size $1 + \sum_{i=1}^m p_i$, while every Model K3/K4 DCA requires $|Q'| \ge \prod_{i=1}^m p_i = 2^{\Omega(\sqrt{|Q| \log |Q|})}$ (e.g. $(3, 5)$ gives $9 < 15$; $(2, 3, 5)$ gives $11 < 30$).

## Novelty Receipts

### Gate 1 Novelty Receipt (`2026-12-28T11:53Z`)
- `tools/novelty_grep.py "0708.0580" "divide-and-conquer" "symmetric FSA"`: 0 hits.
- `tools/arxiv_fetch.py query`: `'id:0708.0580'` $\to$ 1 (`0708.0580v3`, published *JCA* **5**(6), 2010); `'all:"symmetric" AND all:"divide-and-conquer" AND all:"automaton"'` $\to$ 1 (`0708.0580v3`); `'all:"divide-and-conquer" AND all:"nondeterministic" AND all:"symmetric" AND all:"automata"'` $\to$ 0.
- Semantic Scholar citations for `arXiv:0708.0580`: `[]` (0 returned).
- OpenAlex search `"Efficient Divide-and-Conquer Implementations Of Symmetric FSAs"`: `[]`.
- Crossref bibliographic search: 0 matching records (JCA venue not indexed in Crossref).
- `search_web`: checked Pritchard `0708.0580`, `"divide-and-conquer automaton" nondeterministic symmetric`, and Sperner / Moon–Moser existential NDCA lower bounds — no prior resolution or separation found.
- Zenodo (`"0708.0580" OR "Symmetric FSAs"`): `total: 0`.
- GitHub (`"0708.0580" OR "Symmetric FSAs"`): `total_count: 0`.

### Gate 2 Novelty Clearance
- Cleared by `watch-2` (`notes/novelty-g2-watch-2.md`, PASS).

## Artifacts & SHA-256 Checksums

| File | SHA-256 | Role |
|---|---|---|
| `targets/pritchard-0708.0580-symmetric-ndca/PROOF.md` | `ef67af1e667d2c9fb65d639dc52b6f9ab9b869cd61f58e445686d4b10e1e5999` | Complete self-contained disproof (Prop 0, Lemma 1, Thm 1, Thm 2, Cor 3) |
| `targets/pritchard-0708.0580-symmetric-ndca/verify.py` | `81d22519ff5e96a7e8ef9da8d8f91559acf0c0b7ad52c8b0be4eb5fe3efbde49` | Pure-stdlib zero-float/div/pow/bitop AST-audited verifier |
| `tools/.arxiv_cache/eprint/0708.0580.src` | `ee63c84f0118e1a2a2b7a1af8a8679f0030dab78928b7d81d8c7cd4a47636840` | Primary source `arXiv:0708.0580v3` tarball (`fields-jca2.tex`) |
| `tools/.arxiv_cache/pdf/0708.0580.pdf` | `bffabbc3efe88826833224c24c440a25183f50a3b5d5558966be4c8b73c9ed84` | Primary source `arXiv:0708.0580v3` PDF |

### Verifier Coverage & Verbatim Execution Receipt

`verify.py` performs:
1. Hardened AST self-audit (only `ast`, `itertools`, `pathlib`; bans `float`/`complex` literals, division/modulo/power/bitwise ops, and calls to `float`/`complex`/`pow`/`divmod`/`round`/`eval`/`exec`/`compile`/`__import__`/`getattr`/`setattr`/`delattr`).
2. Proposition 0: $|Q'| = |Q|^2$ relational-composition Model E1 NDCA checked across all full binary parse trees of lengths $1 \dots 4$ on a non-symmetric 3-state NFA and $\mathcal{A}_3^\infty$ (`573` trees).
3. Lemma 1 (Moon–Moser): exhaustive verification of $f(G)^3 \le 3^m$ across all `1,100` labeled simple graphs on $m = 0 \dots 5$ vertices plus $x^3 \le 3^x$ ($x = 1 \dots 50$) and $27(x+1)^3 < 81 x^3$ ($x = 3 \dots 50$).
4. Theorem 1 ($L_r^\infty$, Models E2 & E1): completeness and exact 3-clause reachable state-set invariant of $\mathcal{A}_r^\infty$ (exhaustive $r = 2, 3$ lengths $1 \dots 4$ and $r = 4$ lengths $1 \dots 3$; all length-1/2 words and sampled longer words for $r = 5, 6$; `1,908` checks); exact pure-integer lower bounds $3^{|Q'|-1} \ge \binom{r}{\lfloor r/2 \rfloor}^3 > 3^{r+1}$ ($r = 5 \dots 30$) and inductive step ($r = 2 \dots 30$); matching Model E1 upper bounds at $r = 4$ ($6$ states, all parse trees of lengths $1 \dots 4$) and $r = 5$ ($8$ states via $K_4 \sqcup K_3$, all `2,110` parse trees of lengths $1 \dots 3$ plus length-4 checks; `9,264` total trees).
5. Theorem 2 ($L'_k$, Models K1–K4): exact reachable state-set invariant for both $\mathcal{A}_k$ and $\widetilde{\mathcal{A}}_k$ (exhaustive $k = 1, 2, 3$ lengths $1 \dots 4$ and $k = 4$ lengths $1 \dots 3$; full/reversed/single-missing/pair/monochromatic words for $k = 8, 9, 10$; `560` checks); exact Myhill–Nerode index $2^k - 1$ on $\Sigma_k^+$ ($k = 1 \dots 6$); exhaustive balanced-subtree check across all `148` Catalan size profiles ($k = 3 \dots 10$); swap injectivity ($k = 5$); exact permutation-contiguity counts ($k = 5, 6$); exact Pascal-triangle lower bounds ($k = 8 \dots 20$) and induction ratios.
6. Corollary 3 (Unary): exact NFA language checks ($1 \dots 2P$) and pairwise CRT distinguishability for $(3, 5)$ and $(2, 3, 5)$.

**Command:**
```bash
.venv/bin/python -B -W error -u targets/pritchard-0708.0580-symmetric-ndca/verify.py
```
**Exit code:** `0` (`stderr`: empty)
**Verbatim stdout:**
```text
AST_SELF_AUDIT=PASS nodes=5747
PROP0_RELCOMP=PASS trees=573
LEMMA1_MOON_MOSER=PASS graphs=1100 max_mis=[(0, 1), (1, 1), (2, 2), (3, 3), (4, 4), (5, 6)]
THM1_EXISTENTIAL=PASS state_checks=1908 ub_trees=9264 wins=[(5, 10, 7, 8), (6, 20, 8, 10), (8, 70, 10, 13), (10, 252, 12, 17), (15, 6435, 17, 25), (20, 184756, 22, 35), (30, 155117520, 32, 53)]
THM2_NFA_AND_MN=PASS state_checks=560 mn_indices=[(1, 1), (2, 3), (3, 7), (4, 15), (5, 31), (6, 63)]
THM2_COMB_AND_BOUNDS=PASS profiles=148 swap_pairs=1024 cont_checks=5 wins=[(8, 9, 10, 10), (9, 10, 11, 12), (10, 11, 12, 30), (12, 13, 14, 55), (16, 17, 18, 728), (20, 21, 22, 5538)]
COR3_UNARY=PASS (3,5):9<15 (2,3,5):11<30
ALL_CHECKS_PASSED
```
