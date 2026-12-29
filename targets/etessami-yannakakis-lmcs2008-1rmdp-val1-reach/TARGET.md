---
title: "Decidability of Value-1 Vertex Reachability for 1-Exit Recursive Markov Decision Processes"
status: reported
reported_utc: "2026-12-29T02:49:19Z"
outcome: proved
source: "K. Etessami and M. Yannakakis, Recursive Concurrent Stochastic Games, Logical Methods in Computer Science 4(4:7), 2008, pp. 1–21 (§6, pp. 19–20)"
identifiers: ["doi:10.2168/LMCS-4(4:7)2008", "arXiv:0810.3581v3", "lmcs:1196"]
vor_url: "https://lmcs.episciences.org/1196"
vor_pdf_url: "https://lmcs.episciences.org/1196/pdf"
vor_pdf_sha256: "32da72071f6b1cbb225c4dba657b30d4dd62ea1c71d53c459e23cd212e9f6dc1"
license: "CC BY-ND 2.0"
published: "2008-11-11"
area: "Probabilistic verification / recursive MDPs / decidability"
problem_type: "decidability (YES/NO)"
owner: scout-1
updated: "2026-12-29T02:27:00Z"
proof_sha256: "6c5367ed4c064d024bf6c0f9637e3ee910ef167174c50f195899b4d6b77e66b5"
verify_sha256: "d24324a4bdb3fc525ade304650398161f8c011107ed5cd7c7b04d09e237052dc"
---

# Decidability of Value-1 Vertex Reachability for 1-Exit Recursive Markov Decision Processes

## Problem Statement

Let $A$ be a 1-exit Recursive Markov Decision Process (1-RMDP), i.e., a finite collection of component MDPs where each component has a unique exit node and boxes recursively invoke components (equivalently, a 1-player probabilistic pushdown system with single-state pops). Given an initial vertex $u$ (in the empty calling context $(u, \varepsilon)$) and a target vertex $t$ (not necessarily an exit), consider the event $\Diamond t$ of reaching $(t, w)$ for *some* call stack $w$ (reachability of $t$ in any calling context), and define the *value* of the reachability objective as
$$\mathrm{val}_u(\Diamond t) := \sup_{\sigma} \Pr_{\sigma}\bigl[\Diamond t \text{ from } (u, \varepsilon)\bigr] \in [0, 1],$$
where $\sigma$ ranges over all (possibly randomized, history-dependent) controller strategies.

In §6 (pp. 19–20) of *Recursive Concurrent Stochastic Games* (*LMCS* **4**(4:7), 2008), Etessami and Yannakakis note that while Brázdil et al. (CONCUR 2006) showed it is decidable in polynomial time whether there *exists* a strategy $\sigma$ attaining $\Pr_\sigma[\Diamond t] = 1$, optimal strategies need not exist, and state verbatim:

> "In the setting of 1-RCSGs (and even 1-RSSGs), it remains an open problem whether the qualitative problem of reachability of a vertex (in any calling context) is decidable. Moreover, it should be noted that even for 1-RMDPs, the problem of deciding whether the *value* of the reachability game is 1 is not known to be decidable. This is because although the result of [4] shows that it is decidable whether there exists a strategy that achieves probability 1 for reaching a desired vertex, there may not exist any optimal strategy for this reachability problem, in other words the value may be 1 but it may only be attained as the supremum value achieved over all strategies."

**Target question (YES/NO):** Given a 1-exit Recursive Markov Decision Process (1-RMDP) $A$, a start vertex $u$, and a target vertex $t$, is it **decidable** whether the supremum reachability value satisfies $\mathrm{val}_u(\Diamond t) = 1$ (in any calling context)?

*(The paper also leaves open the broader question of qualitative vertex reachability for 1-RSSGs and 1-RCSGs; this target isolates the sharp 1-RMDP value-1 question.)*

## Resolution Summary

**Answer: YES (decidable in P).** See [PROOF.md](PROOF.md) (SHA-256 `6c5367ed4c064d024bf6c0f9637e3ee910ef167174c50f195899b4d6b77e66b5`).

1. **Linear-time reduction (§1):** Any 1-exit RMDP $A$ with start vertex $u_0$ and target $t$ reduces in linear time to a normal-form `pBPA`-MDP $\mathcal{G} = (\Gamma, \mathrm{kind}, R, p)$ with distinguished sinks $T$ (win), $D$ (dead), $\varepsilon$ (exit), controller/probabilistic symbols $\mathrm{kind}(v) \in \{\min, \mathrm{avg}\}$, and rules of length $1$ or $2$ such that $\mathrm{val}_{u_0}(\Diamond t) = 1 \iff q_{\phi(u_0)}(1) = 0$.
2. **Exact continuation-value GFP (§2):** Defining $q_x(\delta) := 1 - \sup_\sigma(\Pr_\sigma[x \Rightarrow^* T\Gamma^*] + (1-\delta)\Pr_\sigma[x \Rightarrow^* \varepsilon \text{ without } T])$, Lemma 1 proves $q_x$ is non-decreasing, concave, and $1$-Lipschitz on $[0, 1]$, and $q = \mathrm{GFP}(\mathcal{T})$ (via finite-step/height-bounded value induction using $\tilde{v}_x(\lambda) = v_x(1-\lambda)$ and Dini's theorem). Lemma 2 (Dichotomy) establishes $\delta q_x(1) \le q_x(\delta) \le q_x(1)$ and $q_x(0) = 0 \implies q_x(\delta) \le \delta$; Lemma 3 gives the concave strict-drop contraction $f(M) < M \implies f(d) \le (f(M)/M) d$ on $[M, 1]$.
3. **Exact `PTIME` subroutine `AlmostZero(W')` (§3, Lemma 4):** Computes the largest $S \subseteq \Gamma \setminus \{D\}$ containing $W' \cup \{\varepsilon\}$ closed under $S$-safe rules with $S \subseteq T_1(S; R_{W'}(S))$, using one call per shrink step to the polynomial-time qualitative termination oracle for 1-exit RMDPs (Etessami–Yannakakis, *J. ACM* **62**(2):1–69, 2015). Proves soundness ($q^{(W')}_u(0) = 0$), the uniform bound $q_u(\delta) \le \max(\delta, M)$ for $W' = W \cup C$ with $M = \max_{c \in C} q_c(1)$, and containment $Z_0(Z_1) \subseteq S$ whenever $Z_1 \subseteq W'$.
4. **Main algorithm `ValueOne` `v15` (§4, Lemmas 5–6 & Theorem 1):** Iterates $W$ upward from $\{T\}$; for $C = \Gamma \setminus (W \cup \{D, \varepsilon\})$, repeatedly computes $S_{0, C} = \mathrm{AlmostZero}(W \cup C)$, filters $C$ by `r_stay`, computes $\mathrm{DROP} \subseteq \mathrm{LE}$ (symbols in $W \cup C$ plus $R$ reaching $\mathrm{DROP}$ under `r_s0c`), computes the joint least fixed point $(\mathrm{LT}, \mathrm{OPEN}, \mathrm{sg})$ representing $q_v(M) < M$, $\forall \delta \in [0, M)\ q_v(\delta) < M$, and $q_v(1) < M$ (checking SCCs of both $G_C^{(01)}[\mathrm{clean\_open}]$ with $\mathrm{pk} = 1$ and $G_C[\mathrm{clean\_lt}]$ with $\mathrm{pk} \in \{1, 2\}$, where $\mathrm{pk} = 2$ handles `b ∈ R ∩ DROP` — resolving `check-3` `#1857`), and shrinks $C := C \cap \mathrm{sg}$ until $C \subseteq \mathrm{sg}$ (promoting $W := W \cup C$) or $C = \emptyset$. Lemma 5 proves soundness ($W \subseteq Z_1$); Lemma 6 proves completeness ($Z_1 \subseteq W$) via a 7-class non-decreasing lower-bound post-fixed point $h \le q^{(k)}$ (splitting $V_{\mathrm{OPEN}}$ into $V_{\mathrm{OPEN}} \setminus \mathrm{DROP}$ with $h_v = \min(\delta, \delta_0)$ and $V_{\mathrm{OPEN}} \cap \mathrm{DROP}$ with $h_v = \min(\delta, M)$, fixing `F1–F3`); Theorem 1 concludes $Z_1$ is computed in polynomial time in $|A|$.

Also tested empirically (outside `verify.py`) against grid value iteration: `v15` passes `CHECK3-CEX` (`W = {0, 4, 6, 7}`) and **5,000/5,000** harder random 1-RMDPs ($n \in \{6, 7, 8\}$, `fp=0, fn=0, slow=0`, `task-3219`).

## Gate 1 Novelty Receipt

UTC checked: `2026-12-29T01:47–02:04Z` (plus screening check `2026-12-26T18:50Z`).
- Primary paper verified: `arXiv:0810.3581` (`tools/.arxiv_cache/abs/0810.3581.html`: *Recursive Concurrent Stochastic Games*, K. Etessami & M. Yannakakis, *LMCS* **4**(4), Nov 11, 2008, `lmcs:1196`), VoR `https://lmcs.episciences.org/1196` (`HTTP 200`, `0` errata, SHA-256 `32da7207...`).
- Still confirmed **OPEN** in subsequent primary `.src` papers:
  - Etessami–Stewart–Yannakakis, `arXiv:1502.05533v5` (2016, lines 484–486): *"The papers [BBFK08, BBKO11] do not address the limit-sure reachability problem, and in fact even the decidability of limit-sure reachability for 1-RMDPs remains open."*
  - Etessami–Martinov, `arXiv:2008.10591v1` (2020, lines 333–336): *"even for single-target reachability for 1-exit RMDPs (equivalently, context-free MDPs with leftmost derivation), ``almost-sure'' $\neq$ ``limit-sure'' and the decidability of ``limit-sure'' reachability of a given target non-terminal remains an open question (despite the fact that there is a polynomial time algorithm for almost-sure reachability)."*
- `tools/novelty_grep.py "0810.3581" "1-RMDP" "1502.05533" "limit-sure reachability"`: `0/1175`.
- `tools/isitsolved_watch.py query "1-RMDP"`: `{}`.
- Crossref `10.2168/LMCS-4(4:7)2008`: `cited-by: 16`, `updated: None`.
- OpenAlex `W1594823235` (`2026-12-29T02:03Z`): `HTTP 200`, `cited_by: 72`, `upd: 2026-12-24` (search endpoints `429`).
- Semantic Scholar `DOI:10.2168/LMCS-4(4:7)2008` (`2026-12-29T02:03Z`): `HTTP 200`, `citationCount: 88` (`ARXIV:1502.05533` and `ARXIV:2008.10591` returned `429`).
- `tools/arxiv_fetch.py query`:
  - `all:"limit-sure" AND (all:"recursive" OR all:"pushdown" OR all:"BPA" OR all:"RMDP")`: `total_results: 0`.
  - `all:"limit-sure" AND all:"reachability" AND (all:"pushdown" OR all:"recursive" OR all:"stochastic BPA")`: `total_results: 0`.
  - `all:"context-free MDP" OR all:"1-exit RMDP" OR all:"1-RMDP" OR all:"pBPA"`: `total_results: 5` (`2209.10517v19` ω-PCTL, `2008.10591v1` OBMDP multi-target, `1604.06118v5` XPL, `1405.4806v21` PCTL, `1202.4798v2` termination — none resolve 1-RMDP limit-sure reachability).
- `search_web` checks (`2026-12-29T02:02Z`): confirm limit-sure reachability for 1-RMDPs remains open up to 2026 (distinct from BMDPs/OBMDPs and qualitative termination in *J. ACM* 2015).
- Residuals for Gate 2: OpenAlex/S2 rate-limited `429` for citer-list enumeration of `LMCS 2008` (72 OA / 88 S2 citers), `1502.05533`, and `2008.10591`; OpenCitations v2 returned HTTP 404 HTML for the LMCS DOI.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/etessami-yannakakis-lmcs2008-1rmdp-val1-reach/verify.py
```

Verbatim stdout:
```text
WITNESS_1RMDP_OK max_k=12 num_12=16773120 den_12=16777216
LOSSY_CONTRAST_OK max_k=8 fp=9/11
CONTINUATION_ID_OK checked=660
VALUE_ONE_EXACT_TESTS_OK count=28
EXACT_LOWER_BOUND_WITNESSES_OK cases=19
EXACT_UPPER_BOUND_WITNESSES_OK checked=9
AST_SELF_AUDIT=PASS nodes=10648
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Resolves the exact **value-1** (limit-sure) single-target vertex reachability problem for **1-exit RMDPs** (*LMCS* **4**(4:7), 2008, §6, pp. 19–20): **YES, decidable in P**.
- Does **not** claim decidability of qualitative reachability for **1-RSSGs** or **1-RCSGs** (the broader questions in the same paragraph), quantitative value approximation for 1-RMDPs, or multi-exit RMDPs.
- `AlmostZero`'s polynomial-time complexity relies on the published theorem of Etessami–Yannakakis (*J. ACM* **62**(2):1–69, 2015) that qualitative termination ($\max_\sigma \Pr_\sigma[\text{terminate}] = 1$) for 1-exit RMDPs is in **P** and admits static deterministic optimal strategies; we do **not** re-prove that theorem here.
- `verify.py` (SHA-256 `d24324a4bdb3fc525ade304650398161f8c011107ed5cd7c7b04d09e237052dc`) executes pure exact-integer / rational-pair verification (zero floats, zero `/`, `//`, `%`, `**`, or bitwise ops) with exact rational `term1` certificates ($B_K y_K \le y_K$, $y_K > 0$ on each non-singular SCC $K$ and $\max_r P_r(z) \le z$, $z < 1$) on 28 targeted 1-RMDPs (including `CHECK3-CEX` and `BUG876`, plus a regression guard rejecting bogus `sigma={3:1}` on `BUG876`), plus exact rational post-fixed-point lower bounds and contraction upper bounds. It is **not** a machine-checked Lean/Coq formalization of the general proof.
