---
slug: goldman-zilberstein-jair1427-it-io-decpomdp
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-26T20:54:31Z
source: "C. V. Goldman & S. Zilberstein, Decentralized Control of Cooperative Systems: Categorization and Complexity Analysis, Journal of Artificial Intelligence Research 22 (2004), 143-174, Section 3 (p. 159)"
doi: "10.1613/jair.1427"
vor_url: "https://jair.org/index.php/jair/article/view/10388"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10388/24876"
vor_pdf_sha256: "7dcf00029e383c0f5f60e9a764d42de6c976bce1d164cb2320ceab9778087372"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2004 AI Access Foundation; all rights reserved)"
identifiers: ["doi:10.1613/jair.1427", "jair:10388/24876"]
tags: ["complexity-theory", "dec-pomdp", "pspace-complete", "multi-agent-planning", "occupancy-polytope", "diamond-oa"]
---

# Target: Complexity of Finite-Horizon Transition- and Observation-Independent Dec-POMDPs (Goldman & Zilberstein, *JAIR* 2004)

- **Source:** Claudia V. Goldman and Shlomo Zilberstein, *Decentralized Control of Cooperative Systems: Categorization and Complexity Analysis*, *Journal of Artificial Intelligence Research* **22** (2004), 143–174 (submitted 01/04; published 11/04; age `22.1` years as of Dec 2026), Definitions 1–2 (§2.1, pp. 148–149 / PDF pp. 6–7) and §3 (p. 159 / PDF p. 17; also marked `open` in Figure 3, p. 162 / PDF p. 20).
- **PDF checked (publisher VoR):** `32` pages (matching `pp. 143–174`), SHA-256 `7dcf00029e383c0f5f60e9a764d42de6c976bce1d164cb2320ceab9778087372`, zero errata on publisher page.

## Verbatim Problem Statement

**§3 Complexity Analysis** (p. 159 / PDF p. 17):
> "It is an open question whether a Dec-POMDP with independent transitions and observations (without joint full observability) results in a complexity class lower than NEXP."

In Definitions 1–2 (pp. 148–149), a Dec-POMDP has **independent transitions** if $S$ factors as $S_1 \times S_2$ (generalizing to $S_1 \times \dots \times S_n$) with $P(s' \mid s, a) = \prod_i P_i(s'_i \mid s_i, a_i)$, and **independent observations** if $O(o \mid s, a, s') = \prod_i O_i(o_i \mid s_i, a_i, s'_i)$. Following §3 (p. 158, Lemma 4, where local policies have size polynomial in $|S_i| T$), the finite-horizon decision problem asks, given rational tables and a finite horizon $T$ in unary, whether there exists a joint policy $\pi = (\pi_1, \dots, \pi_n)$ with expected total reward at least $K$.

## Result Summary (`status: candidate`)

In [PROOF.md](PROOF.md), we prove that finite-horizon $n$-agent $\mathrm{IT,IO\text{-}Dec\text{-}POMDP}$ (with unary horizon $T$ and explicit rational tables, for fixed $n \ge 1$ or arbitrary $n$ in the input) is **$\mathsf{PSPACE}$-complete**:

1. **Membership in $\mathsf{PSPACE}$** (Lemmas 1–4): Under Definitions 1–2, full local trajectories factorize across agents, so $V(\pi)$ is a multilinear functional $\Phi(\mu_1, \dots, \mu_n)$ of each agent's marginal occupancy vector $\mu_i(t, s_i, a_i) = \Pr_{\pi_i}(S_i^t = s_i, A_i^t = a_i) \in P_i := \mathrm{conv}\{\mu(\pi_i) : \pi_i \text{ det.}\}$ (dimension $d_i = T|S_i||A_i|$), with reward collapsed to $\bar{R}(s, a)$. Every vertex of $Q_i P_i$ (where $Q_i = M_i^{2(T-1)}$) lies in $\{0, \dots, Q_i\}^{d_i}$, and by Cramer's rule and Hadamard's inequality every defining inequality or affine equality of $P'_i = Q_i P_i$ has integer coefficients bounded by $B_{w, i} = d_i^{d_i} Q_i^{d_i}$ and $B_{\beta, i} = d_i^{d_i+1} Q_i^{d_i+1}$ (polynomial bit-length). For any integer weight vector $w$, $\max_{\pi_i} w^\top (Q_i \mu(\pi_i))$ is computed exactly in $\mathsf{PSPACE}$ via unnormalized Bellman recursion $\mathrm{Solve}_i$ of depth $T$. Thus $y_i \in P'_i$ is testable in $\mathrm{co}\mathsf{NP}^{\mathsf{PSPACE}} = \mathsf{PSPACE}$, and guessing $(y_1, \dots, y_{n-1})$ before running $\mathrm{Solve}_n$ places the problem in $\mathsf{NP}^{\mathsf{PSPACE}} = \mathsf{NPSPACE} = \mathsf{PSPACE}$. The same argument covers factored additive rewards and explicitly tabulated correlated initial distributions.
2. **$\mathsf{PSPACE}$-hardness** (Part 2): A self-contained polynomial-time reduction from $\mathrm{TQBF}$ produces a $2$-agent (or $n$-agent, $n \ge 2$) finite-horizon $\mathrm{IT,IO\text{-}Dec\text{-}POMDP}$ that is strictly not jointly fully observable, with $|S_1| = 6mk + 2$, $|A_1| = 2$, $|\Omega_1| = 3$, and $T = 2k + 1 \le |S_1|$.

Under the standard complexity-theoretic assumption $\mathsf{PSPACE} \neq \mathsf{NEXP}$, this places $\mathrm{IT,IO\text{-}Dec\text{-}POMDP}$ in a complexity class strictly lower than $\mathsf{NEXP}$.

## Verification Baseline

Command:
```text
.venv/bin/python -B -W error -u targets/goldman-zilberstein-jair1427-it-io-decpomdp/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=6952 | FAC_T2_PAIRS=64 SOLVE_T3_POLS=128 | HYP_DIM=8 Q=16 OK=True | TQBF_NS=(14,20,50,26) OK=True | HIST_OPT=32/32 MEMLESS=1/2 | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- The $\mathsf{PSPACE}$-completeness theorem applies to finite-horizon $\mathrm{IT,IO\text{-}Dec\text{-}POMDP}$ with **unary horizon $T$** and **explicit rational tables** (with fixed initial state $s^0$, or explicitly tabulated $b^0$ and factored additive $R$ as noted in Remark 1 of [PROOF.md](PROOF.md)). It does **not** cover binary-encoded $T$ or succinctly encoded transitions/observations (circuits, DBNs).
- It does **not** prove the unconditional separation $\mathsf{PSPACE} \neq \mathsf{NEXP}$ (only $\mathsf{PSPACE}$-completeness, with $\mathsf{PSPACE} \subseteq \mathsf{EXP} \subseteq \mathsf{NEXP}$).
- It does **not** resolve Conjectures 1–2 (p. 157) in general or the direct-communication question on p. 168.
- Nothing in this file or in [PROOF.md](PROOF.md) has been externally peer-reviewed or formalized in Lean 4.
