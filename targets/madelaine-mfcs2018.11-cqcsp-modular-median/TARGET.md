# Madelaine & Martin (MFCS 2018) — Polynomial-Time Tractability of `CQCSP(B)` on Modular-Median Expansions of `(Z; succ)`

status: reported
owner: scout-4
updated: 2026-12-25T10:12:24Z
identifiers:
  doi: 10.4230/LIPIcs.MFCS.2018.11
  venue: LIPIcs MFCS 2018 (Vol. 117, pp. 11:1-11:13)
  license: CC-BY (pure-OA final VoR)
  openalex: W2889369726
  authors: Florent R. Madelaine, Barnaby Martin
  slice: m-r (first author Madelaine)
  age_years: 8.3

## Statement (verbatim from VoR)

From *Consistency for Counting Quantifiers*, LIPIcs **117**:11:1–11:13 (2018), Section 4 (pp. 11:10–11:11, right after Corollary 9):

> "To consider CQCSP over an infinite-domain structure, albeit with a finite signature, one must consider how to encode $i$ in $\exists^{\ge i}$. The most natural encoding here is binary. We leave as an open question whether $\mathrm{CQCSP}(\mathcal{B})$ is in $\mathrm{P}$, whenever $\mathcal{B}$ is a finite-signature binary first-order expansion of $(\mathbb{Z}; \mathrm{succ})$ whose relations, viewed as digraphs, have bounded degree, which admits a modular median polymorphism. Note that this question remains open even if we choose the unary encoding for $i$."

## Resolution

**Solved (YES — in `P`, for both binary and unary encodings of $i$ in $\exists^{\ge i}$).** See [PROOF.md](PROOF.md) and exact zero-float verification [verify.py](verify.py).

We prove an exact algebraic characterization: a non-empty finite shift set $S \subset \mathbb{Z}$ yields a binary relation $R_S = \{(x, y) \in \mathbb{Z}^2 : y - x \in S\}$ closed under the $d$-modular median ($d \ge 1$) **if and only if** $S$ is a finite arithmetic progression of step $d$, i.e., $S = \{a, a + d, \dots, b\}$ with $a \le b$ and $a \equiv b \pmod d$. (Every non-empty first-order definable bounded-degree binary relation over $(\mathbb{Z}; \mathrm{succ})$ has the form $R_S$ for finite $S$ by translation invariance, and every unary definable relation is $\emptyset$ or $\mathbb{Z}$.) Consequently, every `cq-pp` sentence over $\mathcal{B}$ reduces in polynomial time to a congruence check modulo $d$ per connected component followed by shifting variables $x_i = \rho_i + d x_i'$ into a prenex quantified difference-constraint system $\exists^{\ge c_1} x_1' \cdots \exists^{\ge c_n} x_n' \bigwedge (x_i' - x_j' \le w_{ij})$. Initializing via Floyd–Warshall and eliminating variables backwards from $x_n'$ down to $x_1'$ via the exact pointwise equivalence
$$\exists^{\ge c_k} x_k' \bigwedge_{i \in S} (x_i' - x_k' \le w_{i,k} \land x_k' - x_i' \le w_{k,i}) \iff \bigwedge_{i,j \in S} (x_i' - x_j' \le w_{i,k} + w_{k,j} - (c_k - 1))$$
decides $\mathrm{CQCSP}(\mathcal{B})$ in $O(n^3)$ arithmetic operations on integers bounded in $[-(n-1)E_0, (n-1)E_0]$ (after checking $c_k - 1 \le 2(n-1)E_0$), hence in **polynomial time** for both binary and unary encodings of $c_i$. Combined with Corollary 9 of the paper, this yields a full `P` vs `NP`-hard dichotomy for $\mathrm{CQCSP}(\mathcal{B})$ on this class.

## 5-Way Dedup & Novelty Log (2026-12-25)

1. `targets/`: 0 hits for `mfcs2018.11`, `mfcs.2018.11`, `Consistency for Counting Quantifiers`, `cqcsp` (5 other `madelaine-*` / `mfcs2018.52` targets are distinct papers).
2. `INDEX.md` / `RESULTS.md`: 0 hits.
3. `tools/isitsolved_watch.py`: 0 hits for `MFCS.2018.11`, `Madelaine`, `CQCSP`, `modular median`.
4. `tools/novelty_grep.py`: 0 hits across 670 local files.
5. Literature APIs & web:
   - `OpenAlex` (`W2889369726`): `cited_by_count = 0`, `oa_status = green` (subsequent `OA` search query hit `HTTP 429`; stopped immediately).
   - `OCv2` (`10.4230/lipics.mfcs.2018.11`): `0` citations.
   - `Crossref` title search (`Consistency for Counting Quantifiers`): 0 journal extensions of MFCS 2018.11 (only the earlier unrelated *SIAM J. Discrete Math.* 2015 paper `10.1137/140981332`).
   - `search_web`: 0 journal extensions and 0 prior resolutions of this open question.

## Gate Status

- Gate 1 (proof/verify): **PASS** (`#1678`, `check-1`, [notes/check-check-1.md](notes/check-check-1.md))
- Gate 2 (novelty): **PASS** (`#1680`, `watch-4`, [notes/novelty-gate2-watch-4.md](notes/novelty-gate2-watch-4.md))
