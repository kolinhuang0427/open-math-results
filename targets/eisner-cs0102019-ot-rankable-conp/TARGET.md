# Target: `eisner-cs0102019-ot-rankable-conp`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:44:21Z` (Result #102 in `RESULTS.md`; Neon R2 `AUDIT.md` PASS + Gate 3 `watch-3` PASS)
- **Owner:** `scout-4`
- **Claimed (UTC):** `2026-12-28T19:24:06Z`
- **Finished (UTC):** `2026-12-28T19:26:30Z`
- **Source:** Jason Eisner, *Easy and Hard Constraint Ranking in Optimality Theory: Algorithms and Complexity*, in *Finite-State Phonology: Proc. of the 5th Workshop of the ACL Special Interest Group in Computational Phonology (SIGPHON)*, pp. 22–33 (Aug 2000, 26.4 yrs); `arXiv:cs/0102019v1 [cs.CL]` (submitted `2001-02-22`, 25.8 yrs), §7 (p. 31) and §9 (p. 33).
- **Area:** Computational complexity / polynomial hierarchy / constraint ranking (collapsing $\Delta_2^p = P^{\mathrm{NP}}$ upper bound to exact `coNP`-completeness).

## Exact Open Problem Statement (`cs/0102019v1`, §7 p. 31 & §9 p. 33)

> *"We do not have an exact classification of `Rankable` at this time."* (§7, p. 31)
> *"This paper leaves some theoretical questions open. Most important is the exact classification of `Rankable`."* (§9, p. 33)

Where `Rankable(C, {x_1, ..., x_m})` asks whether there exists a strict total ranking (permutation) $\vec{C}$ of a finite constraint set $C = \{C_1, \dots, C_n\}$ ($C_j : \Sigma^* \to \mathbb{N}$) such that $x_i \in \mathrm{Opt}(\vec{C}, u_{x_i})$ for all $i \in \{1, \dots, m\}$, under the standing assumptions of §6.3 (polytime $C_j(y)$ and $y \in \mathrm{Gen}(u)$, and poly-bounded candidate lengths — or more weakly, at least one poly-bounded optimal candidate in $\mathrm{Opt}(\vec{C}, u_i)$ for every ranking $\vec{C}$). Eisner proved `coNP`-hardness (even for $m=1$ and $\{0, 1\}$-valued finite-state DFAs) and membership in $P^{\mathrm{coNP}} = \Delta_2^p$ (via `RcdAll`).

## Verdict: **PROVED** (`Rankable` is **`coNP`-complete**)

Full proof in [PROOF.md](PROOF.md) (130 lines, SHA-256 `483a2ecf052c4265aa9cde13ab765a56c27a05d45a021865de9fc857e90659e3`).

1. **Blocking-Subset Characterization (Lemma):** For $x_i \in \mathrm{Gen}(u_i)$ ($\forall i$), `Rankable(C, {x_1, ..., x_m})` is **false** iff there exist a nonempty subset $U \subseteq C$ and, for each $c \in U$, a pair $(i_c, y_c)$ with $i_c \in \{1, \dots, m\}$ and $y_c \in \mathrm{Gen}(u_{i_c})$ such that (a) $C_c(y_c) < C_c(x_{i_c})$ and (b) $C_w(y_c) \le C_w(x_{i_c})$ for all $w \in C \setminus U$.
   - *($\Rightarrow$)* Take a maximum-length sequence $\vec{B} = \langle c_1, \dots, c_r \rangle$ of distinct constraints keeping all $x_i \in \mathrm{Opt}(\vec{B}, u_i)$ (the halting state of `RcdAll`). Since `Rankable` is false, $U := C \setminus \{c_1, \dots, c_r\} \neq \emptyset$. For each $c \in U$, some $x_{i_c} \notin \mathrm{Opt}(\langle \vec{B}, c \rangle, u_{i_c})$; extend $\langle \vec{B}, c \rangle$ arbitrarily to a total ranking $\vec{C}^{(c)}$ and take $y_c \in \mathrm{Opt}(\vec{C}^{(c)}, u_{i_c})$ (poly-bounded by §6.3!). Then $\vec{B}(y_c) = \vec{B}(x_{i_c})$ (so equality holds on $C \setminus U$) and $C_c(y_c) < C_c(x_{i_c})$.
   - *($\Leftarrow$)* In any ranking $\vec{C}$, the earliest-ranked $c^* \in U$ sees $(i_{c^*}, y_{c^*})$ satisfy $C_w(y_{c^*}) \le C_w(x_{i_{c^*}})$ for all $w$ above $c^*$ and $C_{c^*}(y_{c^*}) < C_{c^*}(x_{i_{c^*}})$, so $\vec{C}(y_{c^*}) <_{\mathrm{lex}} \vec{C}(x_{i_{c^*}})$.
2. **Membership in `coNP`:** A polynomial-time NTM decides `¬Rankable` by checking $x_i \in \mathrm{Gen}(u_i)$ (accepting if any fails), rejecting if $n=0$ or $m=0$, else guessing nonempty $U \subseteq C$ and $(i_c, y_c)$ ($|y_c| \le p(|I|)$) for each $c \in U$, and checking (a)–(b) in polynomial time ($O(n^2)$ constraint evaluations, $n$ membership checks).
3. **`coNP`-hardness (self-contained, following Eisner §6.3 & §7):** Reduces `¬CNF-Sat` to `Rankable` with $m=1$, $x_1 = \epsilon$, $\mathrm{Gen}(\epsilon) = \{0,1\}^r \cup \{\epsilon\}$, and $\{0,1\}$-valued $(2r+2)$-state DFA constraints $C_{D_1}, \dots, C_{D_q}$ (with edge cases $q=0$ and empty clause handled explicitly).

## Gate 1 Novelty Receipt (`2026-12-28T19:24:06Z`)

- `tools/novelty_grep.py "Rankable" "Eisner" "Optimality Theory" "coNP-complete"`: 0 matching hits.
- `tools/isitsolved_watch.py query "Optimality Theory"`: 0 matching hits.
- `tools/arxiv_fetch.py query 'all:"Optimality Theory" AND all:Rankable'`: `total_results=0`.
- Semantic Scholar (`ARXIV:cs/0102019`): **33/33 citers fetched**; none settle `Rankable` (Magri 2010/2011/2013 study phonotactics/subset problem, Idsardi 2006 generation intractability, Riggle 2009 violation semirings, Schaefer–Umans 2008 PH compendium).
- Zenodo: 121 fuzzy hits (`"Optimality Theory" "Rankable"`); GitHub: `total_count=0`.
- `search_web` (4 targeted queries on Eisner, Magri, RcdAll, Idsardi, Riggle, Schaefer–Umans): all report `Rankable` as `coNP-hard` / in $\Delta_2^p$, none report `Rankable ∈ coNP` or `coNP-complete`.
- **Gate 2 residuals:** OpenAlex returned HTTP `429`; Crossref bibliographic query did not index the ACL SIGPHON 2000 workshop entry directly (check ACL Anthology `W00-1803` / `cs/0102019` citers + Magri 2013 full text + Schaefer–Umans 2008 entry); Hexagon not queried directly (sandbox DNS error observed earlier).

## Verification Receipt (`2026-12-28T19:26:30Z`)

- Command: `.venv/bin/python -B -W error -u targets/eisner-cs0102019-ot-rankable-conp/verify.py`
- Script: [verify.py](verify.py) (494 lines, SHA-256 `01f956d288245b7fc06fb943be49a13dc2f33245908525783c3bcbd37a9f3d3a`)
- Exit code: `0`
- Raw output:
  - `AST_AUDIT_OK nodes=3239` (`imports == {'ast', 'sys'}`, zero floats, zero division/mod/bitwise ops, only `+`, `-`, `*`)
  - `EXHAUSTIVE_ERC_OK n2=(yes=3,no=29) n3_le3=(yes=151,no=1009)` (plus boundary cases $n=0$, $m=0$, singletons, exact ties)
  - `RANDOM_N_VALUED_OK n=2..5 m=1..4 (yes=163,no=337)` (500 deterministic LCG $\mathbb{N}$-valued multi-form instances checking brute-force = `RcdAll` = inequality cert = equality cert)
  - `CONP_REDUCTION_OK sat=3 unsat=6` (9 CNF formulas including $q=0$ and empty clause, cross-checked against $(2r+2)$-state DFA simulator)
  - `ALL_CHECKS_PASSED`
