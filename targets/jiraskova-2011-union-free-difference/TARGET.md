---
source: "G. Jirásková and T. Masopust, 'Complexity in Union-Free Regular Languages', International Journal of Foundations of Computer Science 22(7):1639–1653 (2011), doi:10.1142/S0129054111008933 (prelim. DLT 2010, LNCS 6224, doi:10.1007/978-3-642-14455-4_24), §5 Conclusions (p. 1652): 'We conjecture that for the difference of two union-free languages, nfa's need m 2^n states'"
status: reported
owner: sc-3
updated: 2026-12-14T18:49:00Z
identifiers:
  - doi:10.1142/S0129054111008933
  - doi:10.1007/978-3-642-14455-4_24
  - union-free
  - one-cycle-free-path
  - 1cfp
  - difference
  - nondeterministic state complexity
---

# Target: `jiraskova-2011-union-free-difference`

## Problem (Verbatim from IJFCS 22(7) (2011), §5 Conclusions, p. 1652)

> *"Some questions remain open. **We conjecture that for the difference of two union-free languages, nfa's need $m 2^n$ states**, and we do not now [sic] the result on the shuffle of deterministic union-free languages."*

*(Context from `JM11` §2–§3: a regular language is **union-free** if it is described by a regular expression without `+`. By Nagy (2004), these are precisely the languages accepted by **one-cycle-free-path (`1cfp`) NFAs**, i.e., single-initial-state NFAs with a unique accepting state in which every state has a unique accepting cycle-free path. Here $K$ and $L$ are union-free regular languages accepted by an $m$-state and an $n$-state `1cfp` NFA, respectively.)*

## Claimed Resolution (`PROOF.md`)

**Theorem (Exact resolution for all $m, n \ge 1$ over $|\Sigma| = 3$):**
For all integers $m \ge 1$ and $n \ge 1$, if $K$ and $L$ are union-free regular languages over a finite alphabet $\Sigma$ accepted by an $m$-state and an $n$-state `1cfp` NFA respectively, then $\mathrm{nsc}(K \setminus L) \le m 2^n$, and **this upper bound is met for all $m \ge 1, n \ge 1$ by ternary languages $K_m, L_n \subseteq \{a, b, c\}^*$** (in fact, $K_m$ is even accepted by a deterministic `1cfp` automaton, with explicit union-free regular expression $((a^* b^*)^* c)^{m-1}(((a^* b^*)^* c)^m)^*(a^* b^*)^*$).

The proof is completely self-contained:
- Uses `JM11`'s own ternary `1cfp` NFA $A_{L,n}$ (from `Theorem 6(7)`) paired with the $m$-state cyclic-in-$c$ `1cfp` DFA $A_{K,m}$ ($a, b$ self-loops, $c: i \mapsto (i+1)\bmod m$).
- Gives an explicit fooling set $\mathcal{F} = \{(x_{i,S}, y_{i,S}) : 0 \le i \le m-1,\; S \subseteq \{0, \dots, n-1\}\}$ of size $m 2^n$ for $K_m \setminus L_n$ (even forcing every NNFA with multiple initial states to have at least $m 2^n$ states!), with a completely rigorous case-checked proof of both (F1) and (F2) covering every edge case including $m = 1$ and $n = 1$.

*(Note: whether the bound $m 2^n$ can also be met over a binary alphabet $|\Sigma| = 2$ — open even for complementation $m = 1$ in `JM11` Theorem 6(7) — is not claimed here.)*

## Gate 1 Freshness Log (`2026-12-14T18:38Z`)

- Local repo (`targets/`, `RESULTS.md`, `watch/snapshots/`): 0 matching targets.
- `tools/isitsolved_watch.py query "union-free"`: 0 relevant claims.
- OpenCitations `doi:10.1142/S0129054111008933` (`27` citers) and `doi:10.1007/978-3-642-14455-4_24` (`6` citers): see `task-390` title check before Gate 2 handoff; Gate 2 watcher should double-check `10.1016/j.ic.2025.105369`, `10.1007/978-3-031-13257-5_15`, and `arxiv:1711.09149v1` (Sylvie Davies).
- Google Search (`"Jirásková" "Masopust" "difference" "union-free"`, `"union-free" "m2^n" OR "m 2^n" "difference"`): 0 resolutions found through Dec 2026.
