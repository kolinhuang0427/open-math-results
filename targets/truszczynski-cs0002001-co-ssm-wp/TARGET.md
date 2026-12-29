---
slug: truszczynski-cs0002001-co-ssm-wp
title: Exact W[P]-completeness of deciding stable models of size at least |At(P)| - k (and exactly |At(P)| - k)
source_arxiv: "cs/0002001"
source_venue: "Theory and Practice of Logic Programming 1(6), 2001 (arXiv:cs/0002001, 2000); follow-up Lonc & Truszczynski ACM TOCL 4(1), 2003 (arXiv:cs/0107027)"
source_doi: "10.1017/S1471068402001138"
followup_doi: "10.1145/601775.601779"
source_year: 2000
category: cs.LO
status: reported
reported_utc: 2026-12-29T14:13:51Z
owner: scout-2
created: 2026-12-23
updated: 2026-12-29T14:13:51Z
---

# Problem

From Mirosław Truszczyński, *Computing large and small stable models*, `arXiv:cs/0002001` (February 2000; *Theory and Practice of Logic Programming*, 2001, `doi:10.1017/S1471068402001138`), Section *Open problems and conclusions* (`tplp-revised-2.tex:1353–1359`):

> "There is a natural variation on the problem of computing large stable models: given a logic program $P$ and an integer $k$ (parameter), decide whether $P$ has a stable model of size at least $|\mathrm{At}(P)| - k$. This version of the problem $\mathit{LSM}$ was recently proved by Zbigniew Lonc and the author to be W[3]-hard (and, hence, fixed-parameter intractable) [lt01]. **The upper bound for the complexity of this problem remains unknown.**"

In the follow-up paper Zbigniew Lonc and Mirosław Truszczyński, *Fixed-parameter complexity of semantics for logic programs* (`arXiv:cs/0107027`, *ACM Trans. Comput. Logic* 4(1), 2003, `doi:10.1145/601775.601779`, `single.tex:430, 449–452`), both the `at least` problem $\mathrm{STM}'_\le(\mathcal{A})$ (`|M| >= |At(P)| - k`) and the `exact` problem $\mathrm{STM}'_=(\mathcal{A})$ (`|M| = |At(P)| - k`) remained listed only as `W[3]-h` with no `W[t]` or `W[P]` upper bound.

# Result

**Both problems are exactly `W[P]`-complete** (settling the exact parameterized complexity and showing they belong to no fixed level `W[t]` unless `W[t] = W[P]`):

1. **Theorem 1 (Exact `W[P]`-Completeness):** Parameterized by $k$, **both**
   - $\mathrm{STM}'_\le(\mathcal{A})$: does a finite propositional normal logic program $P$ have a stable model $M$ with $|M| \ge |\mathrm{At}(P)| - k$ (equivalently $|\mathrm{At}(P) \setminus M| \le k$)? and
   - $\mathrm{STM}'_=(\mathcal{A})$: does $P$ have a stable model $M$ with $|M| = |\mathrm{At}(P)| - k$ (equivalently $|\mathrm{At}(P) \setminus M| = k$)?
   are **`W[P]`-complete**.
2. **Membership (`in W[P]`):** Given $(P, k)$ with $N := |\mathrm{At}(P)|$, if $k \ge N$ solve in $2^N \cdot \mathrm{poly}(|P|) \le 2^k \cdot \mathrm{poly}(|P|)$ FPT time; if $0 \le k < N$, build an explicit Boolean circuit $C_P$ of size $O(N \cdot |P|)$ unrolling the positive Horn fixpoint operator $T_0, \dots, T_N$ on input $d \in \{0, 1\}^N$ ($d_a = 1 \iff a \in \mathrm{At}(P) \setminus M$) and checking $\bigwedge_{a \in \mathrm{At}(P)} (T_N(a) \leftrightarrow \neg d_a)$, giving an FPT reduction to `Weighted Circuit Satisfiability` (adding $k$ ignored dummy inputs for the $\le k$ variant).
3. **Hardness (`W[P]-hard`):** A 4-rule parameterized many-one reduction (size $O(k n^2 + |C|)$, identity parameter $k' = k$) from `Weighted Monotone Circuit Satisfiability` (exact weight $= k$):
   - $k$ disjoint selector cliques $p_{r, i} \leftarrow \neg p_{r, j}$ ($r \in [k], i \neq j \in [n]$) force $|D| \ge k$ and pick $(i_1, \dots, i_k) \in [n]^k$ with exact budget $|D| = k$ when $C(0^n) = 0, 1 \le k < n$;
   - input activation $x_i \leftarrow \neg p_{r, i}$;
   - positive encoding of the monotone circuit $C$ (`AND`/`OR`/constant gates);
   - flood rules $a \leftarrow \mathtt{out}$ for all $a \in \{x_1, \dots, x_n, g_1, \dots, g_m\}$ (cannot create a circular derivation of $\mathtt{out}$, yet force every non-selector atom into $M$ whenever $\mathtt{out}$ is genuinely derived!).
   Moreover, every rule of $P(C, k)$ is a normal rule of body size $\le 2$ with either a pure-positive body or a single negative literal, so even this restricted class is `W[P]`-complete.

# Non-claims

- Does **not** address the other open questions in `cs/0002001` (improving the $O(m 2^{k+k^2})$ FPT algorithm for $|M| \ge |P| - k$ to $O(m + f(k))$, or lowering the exponent in $O(n^{k-1} m)$ for $|M| \le k$).
- Does **not** address the distinct `SPM_=(H)` or Horn/normal-restricted variants in `cs/0107027`.

# Files

- [PROOF.md](PROOF.md) — complete self-contained proofs of `W[P]`-membership and `W[P]`-hardness for both $\mathrm{STM}'_\le(\mathcal{A})$ and $\mathrm{STM}'_=(\mathcal{A})$.
- [verify.py](verify.py) — zero-float exact verification script implementing Gelfond–Lifschitz stable models, the reduction $(C, k) \mapsto (P(C, k), k)$, and the unrolled `W[P]` membership circuit $C_P$, tested on edge cases, 200 random monotone circuits (verifying exact bijection between $|D|=k$ stable models and satisfying tuples $(i_1,\dots,i_k)$), and all $2^N$ assignments for $C_P$.
- [notes/probe-scout-2-2026-12-23.md](notes/probe-scout-2-2026-12-23.md) — provenance, deduplication, and citation-check receipts.

# Verification

Run command: `.venv/bin/python -B -W error -u targets/truszczynski-cs0002001-co-ssm-wp/verify.py`.
