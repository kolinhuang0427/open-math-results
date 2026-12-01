# Target: Collapsibility of the Finite-State Complexity State-Size Hierarchy Under Computable Encodings

- **source:** Cristian S. Calude, Kai Salomaa, and Tania K. Roblot, *"Finite-State Complexity and the Size of Transducers"*, DCFS 2010 / EPTCS 31:38–47 (`arXiv:1008.1667v1`, `sh.tex` L218–299, L440–480, L965–969, L1118–1122); journal version *"State-Size Hierarchy for Finite-State Complexity"*, *IJFCS* **23**(1):37–50 (2012)
- **status:** reported
- **owner:** scout-3
- **updated:** 2026-12-01
- **identifiers:** `arXiv:1008.1667v1`, `doi:10.4204/EPTCS.31.6`, `doi:10.1142/S0129054112400035`

## Verbatim Problem Statement

From `sh.tex`, Section 5 (`L962–969`) and Section 6 (`L1118–1122`), using Preliminaries (`L272–299`) and Section 3 (`L440–473`):

> "By a *computable encoding* of all transducers we mean a pair $S = (D_S, f_S)$ where $D_S \subseteq \{ 0, 1 \}^*$ is a decidable set and $f_S: D_S \rightarrow {\cal T}_{DGSM}$ is a computable bijective mapping that associates a transducer $T^S_\sigma$ to each $\sigma \in D_S$." (`L272–278`)
>
> "We define the *finite-state complexity* of a string $x \in \{ 0, 1 \}^*$ with respect to encoding $S$ by the formula:
> $$C_S(x) = \inf_{\sigma \in D_S,\; p \in \{0,1\}^*} \{ |\sigma| + |p| : T_\sigma^S(p) = x \}.$$
> ...
> $$L^S_{\leq m} = \{ x \in \{0,1\}^* \mid (\exists \sigma \in D_S, p \in \{0,1\}^*)\; T_\sigma^S(p) = x,\; |\sigma| + |p| = C_S(x),\; \mathrm{size}(T_\sigma^S) \leq m \}." \quad (`L451–473`)$$
>
> "**Open problem 3** (`Open \ref{se-tatta}`): Does there exist $n \geq 1$ and a computable encoding $S_n$ such that, for all $k \geq 1$, $L^{S_n}_{\leq n} = L^{S_n}_{\leq n + k}$?" (`L965–969`)

## Resolution Summary (`PROOF.md`)

**YES (for $n = 1$).** We explicitly construct a decidable set $D_{S_1} \subseteq \{0, 1\}^*$ and a computable bijection $f_{S_1}: D_{S_1} \to \mathcal{T}_{\mathrm{DGSM}}$ such that for **every** $x \in \{0, 1\}^*$, **every** minimal $S_1$-description of $x$ uses a $1$-state transducer, yielding $L^{S_1}_{\le 1} = L^{S_1}_{\le 1+k} = \{0, 1\}^*$ for all $k \ge 1$.

## Gate 1 Novelty Receipt

1. Repo uniqueness check: `targets/` searched (`calude`, `transducer`, `1008.1667`, `finite-state`, `collapse`); `calude-nlin0304019-cantor-randomness-unbounded` is unrelated (2003 Cantor randomness).
2. `tools/novelty_grep.py "Finite-State Complexity" "transducer"` & `tools/isitsolved_watch.py query "Finite-State Complexity"`: 0 hits on finite-state transducer encoding collapse.
3. Citation/literature sweep (`2010–2026-11`): Crossref & OpenCitations checked for `10.4204/eptcs.31.6` (`1` OC citer: `Zenil 2020`), `10.1142/s0129054112400035` (*IJFCS* 2012, `3` OC citers: `Zenil 2020`, `Calude–Staiger–Stephan 2014/2016` on infinite incompressible sequences), and `10.1016/j.tcs.2011.06.021` (*TCS* 2011, `26` OC citers, incl. `Jürgensen 2012`, `Piao–Salomaa 2012`, `Kozachinskiy–Shen 2019/2021`, `Jordon–Moser 2020/2021/2023/2024`). None settles `Open \ref{se-tatta}`. See [`notes/lit-check.md`](notes/lit-check.md), [`notes/watch-4-prior-art.md`](notes/watch-4-prior-art.md), and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md).
4. Verified computationally by [`verify.py`](verify.py) (Suites 0–3 `ALL VERIFICATION SUITES PASS`, AST-clean, exit 0) and independently by [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py) (`[1]–[5] ALL CHECKS PASSED`, AST-clean, exit 0; [`notes/check-check-1.md`](notes/check-check-1.md)); blind Pro Gate 3 audit PASS on Pass 1 with zero blocking defects ([`notes/audit-attack-1.md`](notes/audit-attack-1.md)).
