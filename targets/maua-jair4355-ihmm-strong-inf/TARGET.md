---
slug: maua-jair4355-ihmm-strong-inf
title: "NP-Completeness of Generic STRONG-INF in Imprecise Hidden Markov Models"
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-26T21:23:04Z"
source: "D. D. Maua, C. P. de Campos, A. Benavoli, & A. Antonucci, Probabilistic Inference in Credal Networks: New Complexity Results, Journal of Artificial Intelligence Research 50 (2014), 603-637, Section 4 (p. 633) and Table 2 (p. 632)"
doi: "10.1613/jair.4355"
vor_url: "https://jair.org/index.php/jair/article/view/10893"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10893/25979"
vor_pdf_sha256: "347fe6f26fc2fed4deaaba3a812cc38fed8c4983e4deb213242ffc8763317a76"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2014 AI Access Foundation; all rights reserved)"
identifiers: ["doi:10.1613/jair.4355", "jair:10893/25979"]
tags: ["complexity-theory", "credal-networks", "imprecise-hmm", "strong-independence", "probabilistic-inference", "diamond-oa"]
---

# Target: Complexity of Generic `STRONG-INF` in Imprecise Hidden Markov Models (Mauá et al., *JAIR* 2014)

- **Source:** Denis Deratani Mauá, Cassio Polpo de Campos, Alessio Benavoli, and Alessandro Antonucci, *Probabilistic Inference in Credal Networks: New Complexity Results*, *Journal of Artificial Intelligence Research* **50** (2014), 603–637 (submitted 02/14; published 07/14; age `12.4` years as of Dec 2026), §3.7 (pp. 627–630 / PDF pp. 25–28), Table 2 (p. 632 / PDF p. 30), and §4 (p. 633 / PDF p. 31).
- **PDF checked (publisher VoR):** `35` pages (matching `pp. 603–637`), SHA-256 `347fe6f26fc2fed4deaaba3a812cc38fed8c4983e4deb213242ffc8763317a76`, zero errata on publisher page.

## Verbatim Problem Statement

**§4 Conclusion** (p. 633 / PDF p. 31; summarized as `Imprecise HMMs | Unknown | P` in Table 2, p. 632 / PDF p. 30):
> "A notable exception is the computation of probability bounds on the value of the last variable in a imprecise hidden Markov models, in which case we have shown that inferences under epistemic irrelevance and strong independence coincide, which implies that the latter is polynomial-time computable. We leave as an open question the complexity of generic inferences in imprecise HMMs under strong independence."

An imprecise HMM (§3.7, p. 627) is a separately specified credal tree whose hidden nodes form a directed chain with manifest (observed leaf) children attached to hidden nodes (each node has its own finite state space and local credal sets). Theorem 3 (p. 629) shows `STRONG-INF` $=$ `EPISTEMIC-INF` (in $\mathsf{P}$) when no evidence lies farther from the root than the target node, whereas Example 5 (p. 628) shows they can strictly differ when evidence lies downstream of the target.

## Result

**Proved ($\mathsf{NP}$-complete for decision `STRONG-INF`, $\mathsf{NP}$-hard for optimization `STRONG-INF`)** — complete self-contained proof in [PROOF.md](PROOF.md), verified computationally by [verify.py](verify.py).

We prove that the decision version of `STRONG-INF` ($\max_{p \in K_S} P_p(X_t = \tilde{x}_t \mid X_O = \tilde{x}_O) \ge \mu$, equivalently $\min_{p \in K_S} P_p(X_t = \tilde{x}_t \mid X_O = \tilde{x}_O) \le 1 - \mu$) on separately specified imprecise HMMs (and simultaneously on imprecise Markov chains) is **$\mathsf{NP}$-complete** — and the strict variants $\max > \mu$ and $\min < \mu$ are $\mathsf{NP}$-complete for rational $\mu \in (0, 1)$, while $\max < \mu$ and $\min > \mu$ are $\mathrm{coNP}$-complete — even with:
1. only $4$ nodes $H_0 \to H_1 \to H_2 \to O_2$ (optionally with unobserved uniform binary leaves $O_0, O_1$ on $H_0, H_1$), binary target $H_0$, and binary observed leaf $O_2$ ($\min_{p \in K_S} P_p(O_2 = 0) > 0$);
2. **strictly positive rational probabilities** of $O(\log(n + m))$ bits;
3. every local credal set a singleton or closed line segment ($\le 2$ extreme points), polynomial-size in **both** vertex-based and constraint-based form.

Proof summary:
- **$\mathsf{NP}$-hardness (`MAX-CUT` reduction):** For $G = (V, E)$ with $|V| = n$, $|E| = m$, max degree $C$, and threshold $K$, define $H_1 = V \cup \{s\}$, $H_2 = \{(e_i, \pm)\} \cup \{\mathrm{sink}, \mathrm{top}\}$, $D = 12m + 2K - 1$, $\gamma = D/(4Cn)$, $\mu = D/(4Cn + D)$. Unperturbed $\mathcal{N}_0$ gives $\max_{p_0 \in \mathrm{ext}\,K_S} 2Cn\,F_0(p_0) = (2(\mathrm{MAX\text{-}CUT}(G) - K) + 1)/4$ ($\ge +1/4$ vs. $\le -1/4$). Uniform convex-mixing perturbation $\alpha = 1/(40(Cn + 4m))$ yields strictly positive rational $\mathcal{N}_\alpha$ with exact telescoping bound $2Cn\,|F_\alpha(p_\alpha) - F_0(p_0)| < 1/8$, preserving the sign gap ($> +1/8$ vs. $< -1/8$).
- **$\mathsf{NP}$ membership:** Guess one extreme distribution per local credal set (eq. (7), p. 611; verifiable by lookup in vertex form or basic-feasible-solution feasibility + rank check in constraint form), run exact chain forward-backward message passing in polynomial time, and check the inequality (or $P_p(X_O = \tilde{x}_O) = 0$ per p. 613) via exact integer cross-multiplication.

## Verification Baseline

[verify.py](verify.py) is a zero-float, pure-integer script with an internal AST self-audit verifying:
- Example 5 (p. 628): `STRONG-INF` $= 64/112 = 4/7 > 1/2 > 13/28 = 52/112 =$ `EPISTEMIC-INF`;
- Theorem 3 (p. 629) vs. root-node smoothing on all $128$ extreme points of a $2$-slice binary imprecise HMM;
- Ternary sign-mixing on a $3$-state chain (`TERN_MIX_S=-4` vs. `TERN_MIX_E=-16`);
- Exact denominator-cleared `MAX-CUT` $\to$ strictly-positive $4$-node imprecise HMM reduction (both vertex and constraint-form linear equations) across $25$ instances ($20$ YES, $5$ NO) on $7$ graphs (`K2, K3, P4, C4, K4, C5, K3_iso` including an isolated vertex $d_v = 0$), plus exact unperturbed extreme-point enumeration for $m \le 3$.

Command:
```text
.venv/bin/python -B -W error -u targets/maua-jair4355-ihmm-strong-inf/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=4621 imports=['ast', 'sys'] bad=[] | EX5_S=64/112 EX5_E=52/112 | THM3_EXT=128 X2_MATCH=True X0_EPI_AT_SMIN=-144 | TERN_MIX_S=-4 TERN_MIX_E=-16 | MAXCUT_HMM_STRICT_POS_OK instances=25 yes=20 no=5 graphs=7 | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Resolves generic `STRONG-INF` in Table 2 (p. 632) and §4 (p. 633) for separately specified imprecise HMMs (and imprecise Markov chains) with arbitrary finite hidden-state cardinalities.
- Does **not** resolve bounded constant hidden-state cardinality (e.g., $|H_t| = 3$ with growing chain length $T$; binary polytrees are already in $\mathsf{P}$ via `2U`).
- Does **not** address time-homogeneous (stationary) imprecise HMMs where all transitions share a single repeated credal set independent of $t$.
- **Disclaimer:** This proof has not been externally peer-reviewed and has not been formalized in Lean 4.
