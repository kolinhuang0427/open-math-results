---
source: "arXiv:0901.2068v1 (LMCS 5(1:2):1-28, 2009, doi:10.2168/lmcs-5(1:2)2009)"
status: reported
reported_utc: 2026-12-29T14:13:51Z
owner: scout-4
updated: 2026-12-29T14:13:51Z
identifiers:
  - "arXiv:0901.2068"
  - "doi:10.2168/lmcs-5(1:2)2009"
  - "doi:10.1007/11874683_6"
  - "OpenAlex:W2155950827"
---

# Generalizing unbounded popping to vPDA with empty-stack returns

## Verbatim Open Statement (`arXiv:0901.2068v1`, `0901.2068v1.tex`, L1803–1806)

> Another open problem is whether the unbounded popping property for visibly pushdown automata can be generalized so that it characterizes regularity also on vPDA that can perform return actions even on the empty stack.

Context in `0901.2068v1.tex`:
- L494–499 (Remark): *"Unlike in~\cite{AM:vPDA:04}, we do not allow to perform return actions on the empty stack. This mild restriction is essential for our results on regularity checking in Section~\ref{sec:regularity}..."*
- L1424–1430 (Definition): $pX$ provides *unbounded popping* if for every $d \in \mathbb{N}$ there exist $q\beta$ and $w \in \mathit{Act}^*$ such that $h(w) \le -d$ and $pX \to^* q\beta \to^w$.
- L1489–1495 (Theorem `thm:popping`): *"Let $pX$ be a vPDA process. Then, for any equivalence relation between trace equivalence and bisimilarity, $pX$ provides unbounded popping if and only if $pX$ is not regular."*
- L1507–1511 (Lemma `lem:inP`): *"Regularity checking of vPDA w.r.t. any equivalence between trace equivalence and bisimilarity is decidable in deterministic polynomial time."*

## Result Summary

**NO** (exact negative resolution for both the equivalence-independent characterization of Theorem `thm:popping` and the polynomial-time decision algorithm of Lemma `lem:inP`, already on visibly one-counter automata with empty-stack returns, $\mathrm{v1CA}_\bot \subset \mathrm{vPDA}_\bot$):

1. **Theorem 1 (Failure of original & any equivalence-independent generalization):**
   - **(a)** A 1-state deterministic $\mathrm{v1CA}_\bot$ satisfies Srba's original unbounded popping property yet is bisimilar to a 1-state finite LTS.
   - **(b)** A 3-state total-return $\mathrm{v1CA}_\bot$ process $p_0 Z$ is **trace-regular** and **simulation-regular** (equivalent to a 2-state finite LTS), yet **not** failures-regular, **not** readiness-regular, **not** ready-simulation-regular, **not** 2-nested-simulation-regular, and **not** bisimulation-regular.
   - **(c)** Removing empty-stack rules at $p_1 Z$ (allowing deadlock at empty stack) yields a 3-state $\mathrm{v1CA}_\bot$ that is still trace-regular and simulation-regular, yet additionally **not** completed-trace-regular.
   - **Corollary 1:** Unlike Theorem `thm:popping`, **no** single structural property of a $\mathrm{vPDA}_\bot$ process (independent of the equivalence $\equiv$) can characterize $\equiv$-non-regularity across all equivalences $\equiv$ between trace equivalence and bisimilarity.
2. **Theorem 2 (Complexity jump: $\mathsf{PSPACE}$-hardness of regularity checking on $\mathrm{v1CA}_\bot$ and $\mathrm{vPDA}_\bot$):**
   Via a log-space generic reduction from finite-LTS equivalence ($q_A \equiv q_B$) to $\equiv$-regularity of a $\mathrm{v1CA}_\bot$ process $p_0 Z$:
   - **(a)** Trace-regularity of $\mathrm{v1CA}_\bot$ (hence $\mathrm{vPDA}_\bot$) is $\mathsf{PSPACE}$-hard (self-contained reduction from NFA universality $L(A) = \Sigma^*$), and completed-trace-regularity is $\mathsf{PSPACE}$-hard (from completed NFA universality).
   - **(b)** Failures-regularity and readiness-regularity of $\mathrm{v1CA}_\bot$ (hence $\mathrm{vPDA}_\bot$) are $\mathsf{PSPACE}$-hard (from finite-LTS failures/readiness equivalence, Kanellakis–Smolka 1990).
   - Consequently, no polynomial-time regularity decision algorithm analogous to Lemma `lem:inP` (`NL`-complete for $\mathrm{v1CA}$, `P`-complete for $\mathrm{vPDA}$) exists on $\mathrm{v1CA}_\bot$ or $\mathrm{vPDA}_\bot$ unless $\mathsf{P} = \mathsf{PSPACE}$.

**Non-claims:** Unconditional $\mathsf{P} \neq \mathsf{PSPACE}$ is not claimed. Does not settle whether an equivalence-*specific* operational generalization of unbounded popping exists for a single fixed equivalence (e.g., deterministic $\mathrm{vPDA}_\bot$ or bisimilarity alone).

## Step-0 Novelty Receipt (`2026-12-22T20:42Z–20:45Z`)

- Local `targets/*/TARGET.md` grep & `tools/novelty_grep.py 0901.2068`: `0` hits across `432` files.
- `tools/isitsolved_watch.py query --no-fail`: `0901.2068`, `Srba`, `vPDA` -> `{}`; `unbounded popping` -> 3 unrelated number-theory/combinatorics hits.
- `CrossRef`: `10.2168/lmcs-5(1:2)2009` (cites: `11`), `10.1007/11874683_6` (cites: `8`).
- `OCv2`: `13/13` citers of `lmcs-5(1:2)2009` + `9/9` citers of `11874683_6` fetched and titled via CrossRef / arXiv API (`1701.05160` PMax-SAT minimization, `1803.06140` rational relations, `Larsen–Schilling–Srba 2022`, `Jančar–Schmitz 2019`, `Okhotin–Salomaa 2014`, `Böhm–Göller–Jančar 2010/2013`, `Nowotka–Srba 2007`, etc.) — `0` resolutions of the empty-stack unbounded-popping regularity question.
- `OpenAlex`: single work `W2155950827` (cites: `26`, `2025:1`, `2023:1`, `2022:1`; `OA filter=cites:` daily `429` until `~2026-12-23T04:40Z`). `HAL`: `0`. `Figshare`: `0`. `search_web` (`2` targeted queries): `0` resolutions. Residuals: `DC` timeout, `ZN` timeout, `GH 403` rate limit, `Palomar`/`HX` not queried.
