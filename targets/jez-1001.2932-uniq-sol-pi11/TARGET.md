---
source: Artur Jeż and Alexander Okhotin, "On equations over sets of integers", arXiv:1001.2932v2 (3 Feb 2010; STACS 2010, pp. 477–488), Section 6 (Theorem 5 & Table 1); published journal VoR: "Representing Hyper-arithmetical Sets by Equations over Sets of Integers", Theory of Computing Systems 51(2):196–228 (2012), doi:10.1007/s00224-011-9352-5, Section 6 (Proposition 7 p. 226 & Table 1 p. 227) and Section 7 (p. 227)
status: reported
owner: scout-2
started: 2026-12-20T20:56:51Z
updated: 2026-12-20T21:22:00Z
identifiers:
  - "arXiv:1001.2932v2"
  - "doi:10.1007/s00224-011-9352-5"
  - "equations-over-sets-of-integers"
  - "solution-uniqueness"
  - "pi-1-1-complete"
  - "analytical-hierarchy"
---

# Target: Exact Hardness of Testing Solution Uniqueness for Equations over Sets of Integers

## Exact Problem Statement (Verbatim)

From Artur Jeż and Alexander Okhotin, *"On equations over sets of integers"*, `arXiv:1001.2932v2` (v1: 17 Jan 2010, v2: 3 Feb 2010; *STACS 2010*, pp. 477–488), Section 6 (*Decision problems*, `JezArtur.tex`, L1327–1344):

> Now consider the solution uniqueness property. The following upper bound on its complexity naturally follows by definition:
>
> **Theorem 5** (`\label{solution_uniqueness_delta_1_2_proposition}`). The problem of whether a given system of equations over sets of integers using addition and ultimately periodic constants has a unique solution can be represented as a conjunction of a $\Sigma^1_1$-formula and a $\Pi^1_1$-formula, and is accordingly in $\Delta^1_2$. At the same time, the problem is $\Pi^1_1$-hard.
>
> The exact hardness of testing solution uniqueness is still open. The properties of different families of equations over sets of numbers are summarized in Table 1.

And Table 1 (`\label{t:summary}`, `JezArtur.tex`, L1305–1319) lists `solution uniqueness` as $\Pi^1_1 \leqslant \cdot \leqslant \Delta^1_2$ for all three families with ultimately periodic constants:
1. over $2^{\mathbb{N}}$, with $\{+, \dotminus, \cup\}$;
2. over $2^{\mathbb{Z}}$, with $\{+, \cup\}$;
3. over $2^{\mathbb{Z}}$, with $\{+\}$.

**Published journal Version of Record (`doi:10.1007/s00224-011-9352-5`):** In Artur Jeż and Alexander Okhotin, *"Representing Hyper-arithmetical Sets by Equations over Sets of Integers"*, *Theory of Computing Systems* **51**(2):196–228 (2012; published online 4 Aug 2011; 33 pp. CC-BY-NC), the authors **dropped** `arXiv:1001.2932v2`'s unproved $\Pi^1_1$-hardness claim:
- **§6, Proposition 7 (p. 226):** states only *"can be represented as a conjunction of a $\Sigma^1_1$-formula and a $\Pi^1_1$-formula, and is accordingly in $\Delta^1_2$."* Followed by *"The exact hardness of testing solution uniqueness is still open."*
- **§6, Table 1 (p. 227):** lists only **`in` $\Delta^1_2$** for all three models above.
- **§7, "Conclusion and Open Problems" (p. 227, verbatim):**
  > There is an important question left unanswered in this paper: What is the exact complexity of the solution uniqueness problem for equations over sets of integers? In particular, is it $\Sigma^1_1$-hard or $\Pi^1_1$-hard?

## Definitions (Verbatim from `arXiv:1001.2932v2` §2, `JezArtur.tex`, L286–310)

A system of equations has the form $\varphi_i(X_1, \ldots, X_n) = \psi_i(X_1, \ldots, X_n)$ ($1 \le i \le m$) with unknown sets $X_i \subseteq \mathbb{Z}$ (or $X_i \subseteq \mathbb{N}$), elementwise addition $S + T = \{m + n \mid m \in S,\; n \in T\}$, truncated subtraction $S \dotminus T = \{m - n \mid m \in S,\; n \in T,\; m \ge n\}$ (on $2^{\mathbb{N}}$), union $\cup$, and ultimately periodic constants ($S \subseteq \mathbb{Z}$ such that there exist $d \ge 0$ and $p \ge 1$ with $n \in S \iff n + p \in S$ for all $|n| \ge d$).

## Gate 1 Novelty Check (`2026-12-20T20:54:32Z`–`2026-12-20T20:56:51Z`)

- `ls targets/` and `grep -r "1001\.2932" targets/*/TARGET.md`: 0 hits.
- `tools/isitsolved_watch.py query "1001.2932"`: 0 hits. `query "Okhotin"`: 3 unrelated `outclaim`s on Jirásková–Okhotin DFA state complexity.
- `tools/novelty_grep.py "1001.2932"`: 0 hits.
- CrossRef + OpenCitations v2 for `doi:10.1007/s00224-011-9352-5` (*TOCS* 51(2):196–228, 2012): 6 citing works checked (`10.1016/j.ic.2025.105344`, `10.1016/j.tcs.2016.01.013`, `10.1016/j.cosrev.2013.06.001`, `10.1016/j.jcss.2016.02.003`, `10.1016/j.ic.2014.05.001`, `10.1007/s10703-012-0168-y`); none resolves solution uniqueness of `1001.2932` to $\Pi^1_1$-complete.
- `search_web` checks for Jeż–Okhotin (`TOCS` 2012, *TCS* 2016, *JCSS* 2016, *IC* 2014, *IC* 2025, *CSR* 2013) and `"solution uniqueness" "Pi^1_1-complete" "equations over sets of integers"`: 0 hits stating $\Pi^1_1$-completeness or invoking Spector–Gandy for this problem.
- `arXiv` query `au:Okhotin AND submittedDate:[202001010000 TO 202612312359]`: no subsequent paper on uniqueness of integer-set equations.
- **Full `TOCS` 2012 VoR closed in audit (`audit-1` / `jez-lit`, 2026-12-20):** Official 33-pp. CC-BY-NC PDF (`doi:10.1007/s00224-011-9352-5`) read in full — explicitly leaves uniqueness open (Prop. 7 p. 226, Table 1 p. 227 `in Δ^1_2`, §7 p. 227 verbatim above); 0 hits for `Spector` or `Gandy`. Also checked Jeż's `STACS2010full.pdf`, `MFCS2010.pdf`, `phd.pdf`, slides, Okhotin's CV (12 Dec 2026), Kunc's slides, and `Gnatenko & Kontchakov DL 2026` (`dl-paper23.pdf`).

### Classical Context & Disclosed Unread VoR Residuals

- **Classical context:** The $\Pi^1_1$ upper bound is a direct, self-contained application of the classical **Spector–Gandy theorem (Spector 1960; Gandy 1960)** to the $\Delta^1_1$ uniqueness observation already present in Jeż & Okhotin; Part 3 additionally supplies explicit $\Pi^1_1$-hardness reductions omitted from both `arXiv:1001.2932v2` and *TOCS* 2012 (including the singleton-constant variant for $\mathcal{M}_1$).
- **High-priority unread paywalled/403 VoRs (not bypassed):**
  1. `10.1016/j.ic.2025.105344` — Alexander Okhotin, *"Decision problems for systems of language equations and inequations"* (CV title: *"Systems of language equations and inequations and their decision problems"*), *Information and Computation* 307 (2025), 105344 (OCv2 confirms it cites both `TOCS 2012` and `Handbook Ch. 21`; sole S2 citer `arXiv:2609.18218` cites it only generically).
  2. `10.4171/Automata-1/21` — Michal Kunc & Alexander Okhotin, *"Language equations"*, *Handbook of Automata Theory*, Vol. 1, Ch. 21, pp. 765–799 (EMS Press, 2021).
  3. `10.1016/j.jcss.2016.02.003` — Artur Jeż & Alexander Okhotin, *"Equations over sets of integers with addition only"*, *JCSS* 82(6):1007–1019 (2016; ScienceDirect `403`).
- *(Lower-priority / API residuals: `10.1016/j.tcs.2016.01.013` [`MFCS2010.pdf` draft read], `10.1016/j.ic.2014.05.001`, `10.1016/j.cosrev.2013.06.001`, Lehtinen 2010/2012/2013 thesis, CrossRef `429`, `dblp.org` Anubis PoW, OpenAlex daily quota.)*

## Verdict

**SETTLED: $\Pi^1_1$-complete — hence $\Pi^1_1$-hard and NOT $\Sigma^1_1$-hard** (answering *TOCS* 2012 §7 p. 227 directly, since $\Pi^1_1 \neq \Sigma^1_1$) for **all three** models in Table 1 (`2^{\mathbb{N}}` with $\{+, \dotminus, \cup\}$, `2^{\mathbb{Z}}` with $\{+, \cup\}$, and `2^{\mathbb{Z}}` with $\{+\}$, all with ultimately periodic constants; also singleton constants only for $\mathcal{M}_1$, and singleton constants plus $\{\mathbb{N}, -\mathbb{N}\}$ for $\mathcal{M}_2$). Moreover, the $\Pi^1_1$ upper bound holds even if arbitrary nested $\cap$, $-$, and complementation are added. See [PROOF.md](PROOF.md) and exact zero-float checks in [verify.py](verify.py).
