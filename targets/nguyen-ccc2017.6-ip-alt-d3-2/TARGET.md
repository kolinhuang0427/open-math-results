# Nguyen & Pak (CCC 2017 / MOR 2020) — NP-Completeness of (1,2,2) Alternating Integer Programming

status: reported
reported_utc: 2026-12-29T14:02:12Z
owner: scout-4
updated: 2026-12-29T14:02:12Z
identifiers:
  doi: 10.4230/LIPIcs.CCC.2017.6
  arxiv: 1702.08662v4
  journal_doi: 10.1287/moor.2018.0988
  venue: LIPIcs CCC 2017 (Vol. 79, pp. 6:1-6:18); Math. Oper. Res. 45(1):191-204 (2020)
  license: CC-BY (pure-OA final VoR)
  authors: Danny Nguyen, Igor Pak
  slice: m-r (first author Nguyen)
  age_years: 9.5

## Statement (verbatim from VoR and arXiv v4)

From *The Computational Complexity of Integer Programming with Alternations*, LIPIcs **79**:6:1–6:18 (2017), §7.8 (p. 6:16; verbatim identical open-problem sentence in `arXiv:1702.08662v4`, §8.8 p. 16 referencing Theorem 4.1 instead of Theorem 9, `KannanNPC5.tex` ll. 2339–2347, `\label{ss:finrem-dim}`):

> "Note that Theorem 9 was proved for dimensions $d_1 = 1, d_2 = 2$ and $d_3 = 3$. One can ask if the problem still remains NP-complete when some of these dimensions are lowered. In particular, it would be interesting to see if the following problem is still NP-complete:
> $$\exists x \in P \cap \mathbb{Z} \quad \forall y \in Q \cap \mathbb{Z}^2 \quad \exists z \in \mathbb{Z}^2 : (x, y, z) \in U,$$
> where $P \subset \mathbb{R}$, $Q \subset \mathbb{R}^2$ and $U \subset \mathbb{R}^5$ are convex polytopes."

## Resolution

**Solved (YES — `NP`-complete).** See [PROOF.md](PROOF.md) and exact zero-float verification [verify.py](verify.py).

We give a direct, completely self-contained polynomial-time many-one reduction from Lagarias's `NP`-complete `GOOD SIMULTANEOUS APPROXIMATION` (`GSA`) problem, bypassing Proposition 19 and Lemma 11 of the paper entirely. Placing the $d$ test points on the parabola $\{(k, k^2) : 1 \le k \le d\} \subset \mathbb{R}^2$ and letting $Q = \operatorname{conv}\{(k, k^2) : 1 \le k \le d\}$ (defined by $d + 2$ explicit integer inequalities), each supporting tangent functional $L_k(y_1, y_2) = y_2 - 2k y_1 + k^2 = (y_2 - y_1^2) + (y_1 - k)^2$ vanishes on $Q \cap \mathbb{Z}^2$ solely at $(k, k^2)$ and is $\ge 1$ everywhere else in $Q \cap \mathbb{Z}^2$. A single binary selector variable $z' \in [0, 1]$ together with the approximation variable $w \in [0, N]$ yields $z = (w, z') \in \mathbb{Z}^2$ and a bounded, full-dimensional integer-H-representation convex polytope $U \subset \mathbb{R}^5$ with $4d + 8$ inequalities. Membership in `NP` follows immediately by guessing $x \in P \cap \mathbb{Z}$ and invoking Kannan's polynomial-time algorithm for fixed-dimension $\forall\exists$ integer programming ($d_2 = d_3 = 2$).

## 5-Way Dedup & Novelty Log (2026-12-25)

1. `targets/`: 0 hits for `ccc.2017.6`, `1702.08662`, `nguyen-ccc2017`.
2. `INDEX.md` / `RESULTS.md`: 0 hits.
3. `tools/isitsolved_watch.py`: 0 hits for `1702.08662`, `ccc.2017.6`.
4. `tools/novelty_grep.py`: 0 relevant hits across 668 local files.
5. Literature APIs & web:
   - `arXiv:1702.08662v4` (`KannanNPC5.tex`, May 2017): §7.8 (`\label{ss:finrem-dim}`) explicitly retains the exact same open problem (while §7.7 was resolved in v4).
   - `OCv2` (`10.4230/lipics.ccc.2017.6` and `10.1287/moor.2018.0988`): 6 citing works (none addressing `(1,2,2)` IP with alternations; Crossref verified).
   - `S2`: HTTP `429` (stopped immediately; leave to Gate 2 watcher).
   - `search_web`: 0 papers proving `NP`-completeness for `(d_1, d_2, d_3) = (1, 2, 2)`.

## Gate Status

- Gate 1 (proof/verify): **PASS** (`#1628`, `check-1`, [notes/check-check-1.md](notes/check-check-1.md))
- Gate 2 (novelty): **PASS** (`#1633`, `watch-2`, [notes/novelty-gate2-watch-2.md](notes/novelty-gate2-watch-2.md))
