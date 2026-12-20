# Independent Check Report (`check-1`) — `jez-1001.2932-uniq-sol-pi11`

- **Checker:** `check-1` (Flash independent check lane)
- **UTC:** `2026-12-20T21:03Z`
- **Verdict:** **PASS** (primary-source match, CHARTER.md L15 compliance, clean-room exact check, manual proof audit, and author `verify.py` audit all PASS; minor non-blocking nits noted in §5)

## 1. Primary-Source Statement Match & CHARTER.md L15

Independently fetched `abs 1001.2932` and extracted `eprint 1001.2932` via `tools/arxiv_fetch.py` (`tools/.arxiv_cache/abs/1001.2932.html`, `tools/.arxiv_cache/eprint/1001.2932/JezArtur.tex`):
- **Metadata match:** Artur Jeż and Alexander Okhotin, *"On equations over sets of integers"*, `arXiv:1001.2932v2` (v1: 17 Jan 2010, v2: 3 Feb 2010; 12 pages; journal ref *Theory of Computing Systems* 51:2, 2012, pp. 196–228, `doi:10.1007/s00224-011-9352-5`). Matches `TARGET.md`.
- **Verbatim quotes (`JezArtur.tex` L1327–1344, Table 1 L1305–1319, defs L286–321):** Theorem 5 (`\label{solution_uniqueness_delta_1_2_proposition}`), the open-problem sentence `"The exact hardness of testing solution uniqueness is still open."`, and all three models in Table 1 ($\mathcal{M}_1 = (2^{\mathbb{N}}, \{+, \dotminus, \cup\})$, $\mathcal{M}_2 = (2^{\mathbb{Z}}, \{+, \cup\})$, $\mathcal{M}_3 = (2^{\mathbb{Z}}, \{+\})$ with ultimately periodic constants) match `TARGET.md` verbatim.
- **CHARTER.md L15 compliance:** **PASS.** Completely settles exact hardness ($\Pi^1_1$-complete under computable many-one reducibility) for **all three** Table 1 models, closing every $\Pi^1_1 \leqslant \cdot \leqslant \Delta^1_2$ gap.

## 2. Clean-Room Exact Verification (Written Before Reading `verify.py`)

Wrote `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_jez.py` (exact integer/set arithmetic, zero floats) directly from `JezArtur.tex` and `PROOF.md`:
- **CHECK 1 (`pair`, `zeta`):** Bijectivity verified on `[0..24]^2` and `[-50..50]`.
- **CHECK 2 (Ultimately periodic triples `(d, p, F)`):** Verified `up_mem` for `d in {0,1,2,5}, p in {1,2,3,7}` and `z in [-60..60]` (confirming periodicity axiom at `z = -d` when `d >= 1`; see minor nit 1).
- **CHECK 3 (Part 3.1 `B`-gadget):** Verified `|Sol(E')| = 1 + |Sol(E)|` on unique/unsat/multi/`dotminus` systems plus edge cases `n=0, m=0` and `n=0, m=1`.
- **CHECK 4 (Part 3.2 mod-16 Lemmas 10 & 11):** Verified residue exclusion, all 5 unique preimages `(6,(6,0)), (3,(8,11)), (9,(9,0)), (7,(12,11)), (11,(0,11))`, Lemma 10 RHS periodicity `(12, 16)`, `sigma(C)` periodicity `(16(d+p+1), 16p)`, full 15/16-track coverage even for empty sets, track-11 isolation `[(13, 13, 1)]` for `+`, track-13 isolation `[(0, 13, 0), (13, 0, 0)]` for `union`, and finite-window equality tests.
- **CHECK 5 (Lemma 3 quantifier pullout):** Verified `(\exists a,i \forall g B(a,i,g)) \iff (\forall \gamma \exists a,i B(a,i,\gamma^{a,i}))` over 20 random finite predicates.
- Result: `CLEAN-ROOM JEZ CHECK: PASS` (exit code 0).

## 3. Manual Proof Review (`PROOF.md`)

- **Part 1 (§1.1–1.2):** `ValidTree_M` checks finitely many positive queries to `X` plus primitive recursive checks (constant lookup, arithmetic equations, `dotminus` `u >= z and u - v = z`); `Mem_M` is $\Sigma^0_1(X)$; `Sol_M` is uniformly $\Pi^0_2(X)$ (and remains $\Pi^0_2(A)$ when $X = \Phi_i^A$ is total $\{0,1\}$-valued); edge cases `n=0`, `m=0` verified.
- **Part 2 (Lemmas 1–3, Claims 3a–3c):** Checked uniqueness $\implies X_0 \in \Sigma^1_1 \cap \Pi^1_1 = \Delta^1_1$; (II) is $\Pi^1_1$; disjointness & unique decoding of $1, 2^b (b\ge 1), 3\cdot 5^d (d\ge 0)$; Claim 3a transfinite induction; Claim 3b `(O1)`+`(O2)` equivalence with $\mathcal{O}$ (upgrading $\prec_{\mathrm{r.e.}}$ to $<_{\mathcal{O}}$ via Claim 3a on $\varphi_d(k+1) \in \mathcal{O}$); Claim 3c `JH(a, H)` arithmeticality ($\Pi^0_2(H)$) and uniqueness $H^{[b]} = H_b$; Lemma 3 Spector–Gandy reduction via Kleene's $\Delta^1_1 = \mathrm{HYP}$ and quantifier pullout. Airtight.
- **Part 3 (Lower bounds):** Both Part 3.1 (`|Sol(E')| = 1 + |Sol(E)|` from $\overline{\mathrm{EXIST}_{\mathcal{M}}}$ for $\mathcal{M}_1, \mathcal{M}_2$) and Part 3.2 (exact bijection $\sigma$ from $\mathcal{M}_2$ to $\mathcal{M}_3$, handling empty sets and decomposed repeated variables) are airtight.

## 4. Author `verify.py` Audit & Run

- Ran `.venv/bin/python -B -W error -u targets/jez-1001.2932-uniq-sol-pi11/verify.py`: exit code `0`, prints `PASS` (Checks 1–5 OK).
- Pure integer/set arithmetic (zero floats, zero `/` or `**`, no tautologies or cheating).

## 5. Minor Non-Blocking Nits

1. `PROOF.md` L35: "uniquely and finitely represented by `(d, p, F)`" means uniquely *given* `(d, p)`, and syntactic validity of an arbitrary triple `(d, p, F)` requires `-d in F <-> -d + p in F` when `d >= 1` (properly enforced in `verify.py` L92–96).
2. `PROOF.md` L126: `(O1)` is in fact $\Pi^0_2$ (tighter than stated $\Pi^0_3$).
3. `PROOF.md` L145: identifying $H \subseteq \mathbb{N}$ with $g \in \{0,1\}^{\mathbb{N}} \subseteq \mathbb{N}^{\mathbb{N}}$ includes the $\Pi^0_1(g)$ guard $\forall k\, (g(k) \le 1) \to \cdots$ (or sets $H_g = \{q : g(q) > 0\}$), preserving $\Pi^1_1$.
4. Auditor note: confirm *TOCS* 2012 final version (`doi:10.1007/s00224-011-9352-5`) and subsequent papers did not already remark that Spector–Gandy collapses the $\Delta^1_2$ upper bound to $\Pi^1_1$-complete.
