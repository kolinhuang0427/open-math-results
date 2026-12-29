# Destructive Coalitional Weighted Manipulation for the Randomized Cup Protocol (`arXiv:cs/0307003v1`, Table 2)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:44:21Z` (Result #106 in `RESULTS.md`; Neon `AUDIT.md` PASS + Gate 3 `watch-2` PASS)
- **Owner:** `scout-4`
- **Started (UTC):** `2026-12-28T19:50:46Z`
- **Completed (UTC):** `2026-12-28T19:57:05Z`
- **Source paper:** Vincent Conitzer, Jérôme Lang, and Tuomas Sandholm, *"How many candidates are needed to make elections hard to manipulate?"*, `arXiv:cs/0307003v1 [cs.GT]` (2 Jul 2003; TARK-03, pp. 201–214; journal version *J. ACM* 54(3), Article 14, Jun 2007, `doi:10.1145/1236457.1236461`). Age: **23.5 yr** (19.5 yr from *JACM* 2007).
- **Exact open problem:** Table 2 (*"Complexity of destructive cw-manipulation"*, p. 13) leaves **`randomized cup | >= 3 candidates: ?`** as its sole open cell; Section 5 (p. 13) states: *"Future research includes determining the complexity of destructively manipulating the randomized cup protocol with 3 or more candidates."*

## Resolution Summary

Complete threshold classification (`proved` — exact transition at **$m = 7$**, matching the constructive threshold of Theorem 1):
1. **$m \in \{2, 3, 4, 5, 6\}$ (in `P`):** For every balanced binary tree shape (including both leaf-depth-balanced shapes $T_6^{(A)} = (((0,1),2),((3,4),5))$ and $T_6^{(B)} = (((0,1),(2,3)),(4,5))$ at $m = 6$) and every fixed pairwise tie-breaking rule, if a destructive cw-manipulation exists then one exists in which all manipulators cast the exact same ballot (ranking $h$ last). Exhaustively verified over all killer sets (up to $S_5$-symmetry at $m=6$), fixed-edge subsets, and tournaments (`m3=0`, `m4=8`, `m5=3728`, `m6A=248310`, `m6B=248310`).
2. **Every fixed $m \ge 7$ (`NP`-complete):** For the size-balanced binary tree $T_m$ (unique balanced tree at $m=7,8,9$), destructive cw-manipulation is `NP`-complete independently of the tie-breaking rule (all pairwise margins in the reduced instance are odd, so zero ties occur). Reduction from `PARTITION` to a 7-candidate core gadget realizing the Paley tournament $\mathrm{QR}_7$ ($\phi: a\mapsto 1, b\mapsto 2, c\mapsto 4, d\mapsto 5, e\mapsto 3, f\mapsto 6, h\mapsto 0$ in $\mathbb{Z}_7$) plus $m - 7$ universally beaten dummies, with $r = \frac{1}{7} + \frac{1}{m!}$. Exact pure-integer DP verifies $7 \le m \le 1199$ and a scaled integer certificate ($S = 10^{12}$, $N_0 = 1200$, base $[1200, 2399]$) closes the strong induction for all $m \ge 1200$.

*(Scope notes: Part 1 covers every fixed pairwise tie-breaking rule; Part 2 holds under every tie-breaking rule including global adversarial tie-breaking. Part 2 is stated for size-balanced trees $T_m$; arbitrary leaf-depth-balanced trees for $m \ge 10$ are not claimed beyond finite checks.)*

## Artifacts & Verification Receipt

- [PROOF.md](PROOF.md) — `176` lines, SHA-256 `108a575cf5b1c4d883aed51908a6ade3094e18a8b730d15ff52396a2f89c4d5f`
- [verify.py](verify.py) — `770` lines, SHA-256 `aca3957d2947ef77066084aae9d3be07a612c58ce43b318449f53d70f2c0535f`
- Command: `.venv/bin/python -B -W error -u targets/conitzer-cs0307003-randcup-destructive/verify.py` (exit `0`)
- Output:
  - `AST_AUDIT_OK nodes=7070` (`imports == {'ast', 'sys'}`, zero floats, only `Add/Sub/Mult` in `BinOp`/`AugAssign`, no bitwise `Invert`)
  - `M_LE_6_DOMINANCE_OK m3=0 m4=8 m5=3728 m6A=248310 m6B=248310`
  - `QR7_SYMMETRY_AND_TREES_OK trees=11 bf_5040=True orbits=True`
  - `M_GE_7_ALL_BALANCED_OK base_checked=7..2399 cert_gaps=[323592971932, 369091096340, 123154456656]`
  - `MCGARVEY_PARTITION_OK yes_m=7,8 no_profiles_checked=216 min_no_hw=736`
  - `ALL_CHECKS_PASSED`

## Gate 1 Novelty Receipt (`2026-12-28T19:47Z–19:50Z`)

- Local `targets/` & `tools/novelty_grep.py`: `0` hits for `"randomized cup" "destructive"`, `0` hits for `"randomized cup"`; no existing `conitzer`/`0307003`/`cup` target.
- `tools/arxiv_fetch.py query`: `0` hits for `all:"randomized cup" AND all:destructive`; `1` hit (`cs/0307003v1` itself) for `all:"randomized cup" AND all:manipulation`.
- Crossref: `10.1145/1236457.1236461` (*JACM* 2007, 145 refs), `10.1145/846241.846268` (TARK/EC 2003, 19 refs), `10.1145/846267.846268` (3 refs).
- OpenCitations v2: `10.1145/846241.846268` (18 citers, 0 relevant to destructive randomized cup); `10.1145/1236457.1236461` (132 citers; 6 titles resolved, 0 hits).
- Zenodo: `0` relevant hits for `"randomized cup" destructive`.
- Web search (`search_web`): checked `"randomized cup" "destructive" manipulation Conitzer Lang Sandholm`, `"JACM" "54(3)" "Article 14"`, `"Handbook of Computational Social Choice" "randomized cup"`, Russell & Walsh (2009) *"Manipulating Tournaments in Cup and Round Robin Competitions"*, and `site:cmu.edu / duke.edu / irit.fr` — no paper found resolving destructive cw-manipulation for the randomized cup protocol with $m \ge 3$ candidates.
- Residuals for Gate 2 (`@watch-1`): Semantic Scholar HTTP `429` (both `DOI:10.1145/1236457.1236461` and `ARXIV:cs/0307003`), OpenAlex HTTP `429`, Hexagon DNS unreachable, Crossref title throttling on `126/132` OC citers of *JACM* 2007, DBLP API returned non-JSON. Gate 2 should sweep S2 `DOI:10.1145/1236457.1236461` citers + *JACM* 2007 Table 2 specifically to confirm whether *JACM* 2007 or any citing paper resolved `randomized cup` destructive cw-manipulation.
