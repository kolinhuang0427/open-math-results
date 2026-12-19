---
source: Maxime Crochemore and Robert Mercaş, "On the density of Lyndon roots in factors", arXiv:1412.4646v1 (15 Dec 2014) / arXiv:1412.4646v3 (23 Dec 2015) / Theoretical Computer Science 656, Part B (2016), pp. 234–240, doi:10.1016/j.tcs.2016.02.015 (Conjecture 2, `runs_Lroots_arxiv.tex` L838–843; informal statement L562–564)
status: reported
owner: scout-b-5
updated: 2026-12-13T09:57:00Z
identifiers: ["arXiv:1412.4646", "doi:10.1016/j.tcs.2016.02.015", "hal-01806282", "Lyndon roots", "Lroot", "runs", "Conjecture 2", "Crochemore", "Mercas"]
---

# `cm-1412.4646-lroot-density-conj2`

## Problem Statement

Let $\Sigma$ be a totally ordered alphabet with order $<$. A *run* (maximal periodicity) in a word $x = x[0 \dd n - 1]$ is a maximal interval $[l \dd r]$ whose smallest period $p$ satisfies $r - l + 1 \ge 2p$. The *$\mathrm{Lroot}$* (Lyndon root) associated with a run $[l \dd r]$ of period $p$ is the interval $[a \dd a + p - 1] \subseteq [l \dd r]$ corresponding to the **first** (leftmost) occurrence in $x[l \dd r]$ of a Lyndon word of length $p$ under $<$.

In `arXiv:1412.4646v3` (`runs_Lroots_arxiv.tex`), Crochemore and Mercaş state:

- **Conjecture 1** (`\label{pr:rep}`, L469–473, citing Crochemore et al., *CPM 2014*):
  > For any two positions $i$ and $j$ on a word $x$, $0 \le i \le j < |x|$, the maximal number of run $\mathrm{Lroot}$s included in the interval $[i \dd j]$ is not more than the interval length $j - i + 1$.

- **Conjecture 2** (`L838–843`; also stated informally at `L562–564`):
  > For a given word, any interval of length $\ell > 0$ of positions on the word contains at most $\ell$ $\mathrm{Lroot}$s, and the maximum number is obtained only when the factor corresponding to the interval is of the form $a(ab)^{\frac{\ell-2}{2}}b$, where $\ell > 3$, and the letters $a$ and $b$ satisfy $a < b$.

*(Here "obtained only when" asserts the uniqueness characterization for equality: every interval of length $\ell > 3$ containing $\ell$ run $\mathrm{Lroot}$s must spell $a(ab)^{(\ell-2)/2}b$ for two letters $a < b$.)*

## Resolution (Refutation of Conjecture 2)

**Conjecture 2 is FALSE.** There exists an explicit **23-letter binary word** over $\Sigma = \{a, b\}$ with $a < b$,
$$w = \texttt{ababbabaababbababbababb} \quad\text{(in }\{0,1\}\text{ with }0<1:\; \texttt{01011010010110101101011}\text{)},$$
whose length-$8$ interval $[7 \dd 14]$ spells
$$w[7 \dd 14] = \texttt{aababbab} \quad(\texttt{00101101}),$$
containing **exactly $8$** distinct run $\mathrm{Lroot}$s, even though $\texttt{aababbab}$ is **not** of the form $c(cd)^{3}d$ for any letters $c < d$ (for $a < b$, $a(ab)^3 b = \texttt{aabababb}$, and moreover every $c(cd)^{(\ell-2)/2}d$ ends with two equal letters $dd$, whereas $\texttt{aababbab}$ ends with $\texttt{ab}$).

## Scope & Honest Exclusions

- **Refuted:** The uniqueness characterization in **Conjecture 2** (`L838–843`, and the informal claim at `L562–564`: *"we believe that factors associated with intervals of length at least $4$ containing the maximal number of $\mathrm{Lroot}$s are of the form $a(ab)^+b$ for two different letters $a$ and $b$"*). Note also that `w[7..14]` is a Lyndon word of length $8$ (consistent with Remark `rem:interv`).
- **NOT resolved / honestly excluded:** **Conjecture 1** (`\label{pr:rep}`, L469–473: every interval of length $\ell$ contains at most $\ell$ run $\mathrm{Lroot}$s) remains **open** and is neither proved nor disproved here.
