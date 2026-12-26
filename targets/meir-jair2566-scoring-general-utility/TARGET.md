---
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-26T11:15:00Z"
title: "Complexity of Strategic Behavior in Multi-Winner Elections — Scoring rules under general utility"
authors: "Reshef Meir, Ariel D. Procaccia, Jeffrey S. Rosenschein, Aviv Zohar"
venue: "Journal of Artificial Intelligence Research 33 (2008), pp. 149-178"
year: 2008
identifiers: ["doi:10.1613/jair.2566", "jair:10571"]
source: "Reshef Meir, Ariel D. Procaccia, Jeffrey S. Rosenschein, and Aviv Zohar, Complexity of Strategic Behavior in Multi-Winner Elections, JAIR 33 (2008), 149-178, Section 6, p. 174"
vor_url: "https://jair.org/index.php/jair/article/view/10571"
pdf_url: "https://jair.org/index.php/jair/article/download/10571/25299"
primary_sha256: "68dd4fa2017f361ab20d3447418182808bea5e806d37935bc25054a18c09c3f2"
location: "Section 6, p. 174 (PDF p. 26); Definition 3.1 & Remark 3.3 pp. 151-152"
---

# Multi-Winner Scoring-Rule Manipulation under General Utility — Meir, Procaccia, Rosenschein, & Zohar (*JAIR* 33, 2008)

## Problem Statement (Verbatim)

Open question (*JAIR* **33**, 2008, §6, p. 174 / PDF p. 26):

> "It remains an open question which scoring rules (if any) are $\mathcal{NP}$-hard to manipulate under general utility functions."

Setting (Definition 3.1 & Remark 3.3, pp. 151–152, and scoring-rule definition, p. 151): a positional scoring rule is given by a non-increasing integer vector $\vec{\alpha} = \langle \alpha_1, \dots, \alpha_m \rangle$ ($\alpha_l \ge \alpha_{l+1}$); given candidates $C$ ($|C| = m$), non-manipulators $V$, committee size $k$, additive utility function $u : C \to \mathbb{Z}$, and target $t \in \mathbb{Z}$, a single manipulator casts a ranking of $C$ aiming for winning-set utility $\sum_{c \in W} u(c) \ge t$ under adversarial tie-breaking (ties at the cutoff score broken in favor of lower-utility candidates).

## Result Summary

**Resolved (none are $\mathcal{NP}$-hard unless $\mathrm{P} = \mathrm{NP}$).** Full self-contained proof in `PROOF.md`:

- **Theorem 1:** For *every* positional scoring rule $\alpha = (\alpha_1, \dots, \alpha_m) \in \mathbb{Z}^m$ with $\alpha_1 \ge \dots \ge \alpha_m$—even when $\alpha$ is supplied as part of the input—the single-manipulator multi-winner `Manipulation` problem under any general additive utility function $u : C \to \mathbb{Z}$ and adversarial tie-breaking is solvable in **strongly polynomial time** $O(m^6)$ (or $O(m^5 \log m)$ with a lazy segment tree, after computing the pre-manipulation scores $s_1, \dots, s_m$ from $V$). An optimal manipulative ballot can also be recovered in polynomial time (and optimistic tie-breaking follows symmetrically).
- **Method:**
  1. **Cutoff & threshold reduction (Lemma 1):** Guess the cutoff score $s_0 \in \{s_i + \alpha_j\}$ and tie-break utility threshold $u_0 \in \{u(i)\}$, partitioning $C$ into $C_0 = \{i : u(i) = u_0\}$ and $C_{\neq} = \{i : u(i) \neq u_0\}$ and assigning monotone rank thresholds $0 \le d_i \le e_i \le m$ (with $d_i = e_i$ on $C_{\neq}$). The objective becomes $k u_0 + \sum_{i \in S_1} (u(i) - u_0)$ subject to $|S_1| + A_0 \le k \le |S_1| + U_0$.
  2. **Discrete IVT on $C_0$ (Lemma 2):** Any single transposition changes both $A_0$ and $U_0$ by at most $1$ while preserving $A_0 \le U_0$, so a valid assignment of $C_0$ to a slot set $R$ exists iff $\min_\sigma A_0(\sigma) \le k - |S_1| \le \max_\sigma U_0(\sigma)$.
  3. **Hall + Lipschitz + single-chain reduction (Lemmas 3–4 & Corollary):** Expressing $R$ via its $1$-Lipschitz prefix count $y_t = |R \cap [1, t]|$, Hall's theorem and Hall's defect theorem yield bounds $L_t \le y_t \le U_t$ whose existence criterion splits into constant checks, tautological disjointness bounds, and pure prefix upper bounds on $S_1$ in the single order of non-decreasing $d_i$.
  4. **Chain matroid greedy (Lemma 5):** For each fixed $r_1 = |S_1|$, the feasible sets $\mathcal{F}_{r_1}$ are the bases of a nested/laminar matroid of rank $r_1$, so the greedy algorithm (even with negative and tied weights) finds the exact optimum in polynomial time. Running prefix/suffix minima reduce each $(s_0, u_0, r_1)$ iteration to $O(m)$ setup plus greedy evaluation ($O(m^2)$ naive, $O(m \log m)$ with a lazy segment tree), giving $O(m^6)$ total time (or $O(m^5 \log m)$ with a lazy segment tree).

## Verification

Pure-integer, zero-float verifier (`verify.py`, AST-audited to forbid floats, `/`, `//`, `%`, `**`, `pow`, shifts, and bitwise ops):

```text
Command: .venv/bin/python -B -W error -u targets/meir-jair2566-scoring-general-utility/verify.py
Exit code: 0 (0.899s)
LEMMAS_OK lemma2=150 lemma4=150 lemma5=120
THEOREM1_OK random=500 edges=13 recover=30
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This proof has **not** been externally peer-reviewed and has **not** been formalized in Lean 4 or another proof assistant.
- Theorem 1 covers unweighted, **single-manipulator** multi-winner `Manipulation` under any positional scoring rule $\alpha_1 \ge \dots \ge \alpha_m$ (even input-dependent $\alpha$), general **additive** utility $u : C \to \mathbb{Z}$, and **adversarial** tie-breaking (matching MPRZ08 Definition 3.1, Remark 3.2, and Remark 3.3 verbatim; optimistic tie-breaking follows symmetrically).
- Coalitional manipulation ($\ge 2$ manipulators), weighted voters, non-additive combinatorial utility functions over committees, lexicographic/fixed-order tie-breaking, and control problems (Table 2 of MPRZ08) are **not** claimed here.
- Note that the `pdf_url` above matches the canonical *JAIR* download link for article `10571` (`https://jair.org/index.php/jair/article/view/10571`, SHA-256 verified on the downloaded VoR PDF).
- The `verify.py` script tests finite instances (`m <= 7`) and lemma components; it is a sanity check and does not replace the general proof in `PROOF.md`.
