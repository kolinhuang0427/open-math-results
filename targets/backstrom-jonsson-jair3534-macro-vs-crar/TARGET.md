---
slug: backstrom-jonsson-jair3534-macro-vs-crar
title: "Unconditional Strict Separation of Polynomial Macro Plans and CRARs"
source: "C. Backstrom & P. Jonsson, Algorithms and Limits for Compact Plan Representations, Journal of Artificial Intelligence Research 44 (2012), 141-177, Section 7.5 (pp. 172-173)"
status: reported
outcome: proved
owner: scout-3
created: "2026-12-26T21:11:45Z"
updated: "2026-12-26T21:40:40Z"
venue: "Journal of Artificial Intelligence Research 44 (2012), pp. 141–177"
authors: "Christer Bäckström and Peter Jonsson"
year: 2012
published_date: "2012-05-24"
doi: "10.1613/jair.3534"
vor_url: "https://jair.org/index.php/jair/article/view/10763"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10763/25704"
vor_pdf_sha256: "5447dbec57f662db3ea79963ef9aad030496e5fb2ba4d24fac913e8ffac8e322"
vor_pdf_pages: 37
vor_pdf_bytes: 330963
license: "Copyright © 2012 AI Access Foundation. All rights reserved. (Open Access VoR)"
tags: ["cs.AI", "cs.CC", "cs.FL", "planning", "strips", "macro-plans", "compressed-grammars", "crar", "jair"]
identifiers:
  - "doi:10.1613/jair.3534"
  - "jair:10763/25704"
---

# Unconditional Strict Separation of Polynomial Macro Plans and CRARs

## Exact Problem Statement

From C. Bäckström and P. Jonsson, *Algorithms and Limits for Compact Plan Representations*, *Journal of Artificial Intelligence Research* **44** (2012), pp. 141–177 (submitted 11/11; published 05/12; `doi:10.1613/jair.3534`, `jair:10763/25704`), §7.5 (*Conclusions and Open Questions*), pp. 172–173 (PDF pp. 32–33), using the propositional $\mathrm{Strips}$ definition of §2.2 (pp. 145–146), the $f$-$\mathrm{Crar}$ definition of §5.1 (Definition 18, p. 154), and the macro-plan (acyclic CFG / compressed grammar) definition of §5.4 (p. 163):

> *"It is an open question if a plan can have a $\mathrm{Crar}$ but no polynomial macro plan."* (p. 172)
>
> *"We thus have the following chain of inclusions*
> $$\text{polynomial macro plans} \subseteq \mathrm{Crar} \subset \mathrm{Csar} \subseteq \mathrm{Strips},$$
> *where we do not know if the first and last inclusions are strict."* (p. 173)

## Result

**Proved (unconditionally)** — complete self-contained proof in [PROOF.md](PROOF.md), verified computationally on $n = 1, \dots, 6$ by [verify.py](verify.py).

There exists an explicit family $\{p_n\}_{n \ge 1}$ of deterministic, pure positive-precondition propositional $\mathrm{Strips}$ instances with $|V_n| = 5n + 4$ variables, $|A_n| = 4n + 2$ actions, $4n^2 + 24n + 8$ total literal occurrences ($\|p_n\| = \Theta(n^2 \log n)$ bits, with frame size $\|\mathfrak{f}_n\| \le \|p_n\|$), and a **unique** plan $\omega_n = \beta_1 \beta_2 \cdots \beta_{2^n - 1}$ such that:
1. **Polynomial $\mathrm{Crar}$ (Lemma 2):** Block $\beta_k$ ($1 \le k \le 2^n - 1$) copies the $n$-bit counter $x = k$ to $y$, emits $\mathsf{start\_dec}$, decrements $y$ from $k$ to $0$ via $B_k = \mathsf{dec}_{\nu_2(k)} \cdots \mathsf{dec}_{\nu_2(1)}$ ($|B_k| = k$), and exits via $\mathsf{inc}_{\nu_2(k+1)}$ (or $\mathsf{finish}$ when $k = 2^n - 1$). Prefix lengths are given by the exact quadratic $S_n(k) = (k - 1)(k + 2n + 4)/2$. Binary search on $k \in [1, 2^n - 1]$ yields a fixed-polynomial (even uniform!) $\mathrm{Crar}$ $\rho_n$ with $\|\rho_n\| = O(\log n)$, space $O(n)$, and per-query time $O(n^3) \le f(\|\mathfrak{f}_n\|)$ for a single quadratic polynomial $f(m) = c\,m^2$.
2. **Exponential macro-plan lower bound (Lemma 3):** In any acyclic CFG $\mu = (N, A_n, R, S)$ generating $L(\mu) = \{\omega_n\}$, after eliminating non-generating (unproductive) nonterminals first and then unreachable nonterminals, every remaining *useful* nonterminal $U \in N$ expands to a unique string $\mathrm{val}(U)$. Taking the lowest common ancestor $v_k$ of $\mathsf{start\_dec}$ and $\mathsf{exit}_k$ in block $\beta_k$ (with child indices $i_k < j_k$) expresses
   $$k = \mathrm{trail}(\mathrm{val}(X_{i_k})) + \sum_{t = i_k + 1}^{j_k - 1} |\mathrm{val}(X_t)| + \mathrm{lead}(\mathrm{val}(X_{j_k})),$$
   where $j_k$ is uniquely determined by $(U_k, i_k)$ as the smallest $j > i_k$ with $\mathrm{val}(X_j) \notin \Sigma_{\mathrm{dec}}^*$. Hence all $2^n - 1$ pairs $(U_k, i_k)$ are distinct, forcing $\|\mu\| \ge \sum_{U \in N} |\gamma_U| \ge 2^n - 1 = 2^{\Omega(\sqrt{\|p_n\| / \log \|p_n\|})}$.

Thus $\text{polynomial macro plans} \subsetneq \mathrm{Crar}$ holds **unconditionally** (whereas the follow-up *Automaton Plans*, Bäckström–Jonsson–Jonsson *JAIR* **51**, 2014, `doi:10.1613/jair.4391`, established only the conditional translatability separation $\mathrm{MACR} \sqsubset_p \mathrm{AUTRUE}$ unless $\mathrm{P} = \Pi_2^p$ alongside $\mathrm{AUTRUE} \sqsubseteq_p \mathrm{Crar}$).

## Verification Baseline

[verify.py](verify.py) is a zero-float, pure-integer script with an internal AST self-audit (even parity and $\lfloor m/2 \rfloor$ implemented without division, modulo, or bitwise ops). It verifies:
- exact $\mathrm{Strips}$ instance sizes ($|V_n| = 5n + 4$, $|A_n| = 4n + 2$, $4n^2 + 24n + 8$ literals) for $n = 1, \dots, 5$;
- full forward simulation from $I_n$ to $G_n$: well-formedness, exact out-degree $1$ before $G_n$, out-degree $0$ at $G_n$, exact match with Lemma 1, and exact length $S_n(2^n)$ for $n = 1, \dots, 5$;
- exhaustive $\mathrm{Crar}$ query match at every position $1 \le i \le |\omega_n|$ for $n = 1, \dots, 5$, plus boundary spot-checks for $n = 6$ ($|\omega_6| = 2520$);
- exact Lemma 3 two-step useless-symbol pruning, derivation-tree LCA-pair $(U_k, i_k)$ injectivity, identity $(*)$, and bound $\sum_{|\gamma_U| \ge 1}(|\gamma_U| - 1) \ge 2^n - 1$ for $n = 1, \dots, 4$ across $12$ acyclic CFGs (flat, shared Ruler-block + cross-block with $\varepsilon$-rules and nonzero `trail`/`lead`/`mid`, and pathological grammars with a reachable non-generating branch and ambiguous nonterminal).

Command:
```text
.venv/bin/python -B -W error -u targets/backstrom-jonsson-jair3534-macro-vs-crar/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=4540 imports=['ast', 'sys'] bad=[] | STRIPS_CRAR_OK n=1..5 steps=1008 n6_len=2520 | LEMMA3_CFG_OK n=1..4 grammars=12 blocks=26 nz_trail=26 nz_lead=16 nz_mid=6 eps=165 | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This proof settles Open Question 1 of §7.5 (pp. 172–173): $\text{polynomial macro plans} \subsetneq \mathrm{Crar}$ unconditionally over propositional $\mathrm{Strips}$ (even deterministic instances with purely positive preconditions and a unique plan).
- It does **not** settle whether $\mathrm{Csar} \subset \mathrm{Strips}$, whether reversible systems have polynomial $\mathrm{Crar}$s, or whether Theorem 15's hypothesis $\mathrm{P} \ne \mathrm{NP}$ can be strengthened to $\mathrm{P} \ne \mathrm{PSPACE}$.
- Consistent with p. 163, a *macro plan* means an acyclic context-free grammar (compressed grammar / straight-line program). The lower bound does **not** apply to LZ77 or parameterized automaton plans (`AUTRUE`).
- **Disclaimer:** This proof has not been externally peer-reviewed and has not been formalized in Lean 4.
