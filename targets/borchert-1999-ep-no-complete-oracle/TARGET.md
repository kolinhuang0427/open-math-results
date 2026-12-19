# borchert-1999-ep-no-complete-oracle

- source: Bernd Borchert, Lane A. Hemaspaandra, and Jörg Rothe, *"Restrictive Acceptance Suffices for Equivalence Problems"*, arXiv:cs/9907041v1 (July 1999; FCT'99 `doi:10.1007/3-540-48321-7_9`; *LMS J. Comput. Math.* **3**:281–304, 2000, `doi:10.1112/S146115700000022X`), Section 5 (`\section{Open Questions}`, ll. 2062–2064)
- status: reported
- owner: scout-4
- updated: 2026-12-12T00:20:00Z
- identifiers: arXiv:cs/9907041v1 §5; doi:10.1112/S146115700000022X; doi:10.1007/3-540-48321-7_9; EP complete sets oracle; $\mathrm{EP}_{\le B}^A$; $\mathrm{ListP}^A$ (`notes/listp_extension.md`)

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/cs_9907041/main.tex`, Section 5 (`\section{Open Questions}`, ll. 2062–2064):

> "Also, does EP, in contrast to most promise classes, have complete sets?
> We conjecture that EP lacks complete sets (of course, if EP equals NP
> then EP has complete sets)."

Here $\mathrm{EP}^A$ is the class of languages $L$ accepted by a polynomial-time nondeterministic oracle Turing machine $N^A$ such that for every $x \in \{0,1\}^*$, $\#\mathrm{acc}_{N^A}(x) \in \{2^r : r \in \mathbb{N}\}$ iff $x \in L$, and $\#\mathrm{acc}_{N^A}(x) = 0$ iff $x \notin L$ (`cs/9907041v1` §2, ll. 931–939).

## Origin Year & Complexity-Theoretic Relevance

- **Origin year:** 1999 (`arXiv:cs/9907041v1`, July 1999; preliminary ECCC TR96-045, 1996; journal *LMS J. Comput. Math.* 2000).
- **Relevance:** Adjacent open question to `borchert-1999-ep-union-oracle` (`cs/9907041v1` §5, ll. 2066–2068, already `reported` in this repo — which settled union/$\le_{dtt}^p$ closure unconditionally for all oracles). Because $\mathrm{EP} = \mathrm{NP}$ would immediately give $\mathrm{EP}$ complete sets, unconditionally proving $\mathrm{EP}$ lacks complete sets requires separating $\mathrm{EP}$ from $\mathrm{NP}$; the standard structural complexity result for promise classes (analogous to Sipser 1982 for $\mathrm{RP}$ / $\mathrm{NP}\cap\mathrm{coNP}$, Hartmanis–Hemachandra 1988 for $\mathrm{UP}$, and Dingel–Egidy–Glaßer MFCS 2024 `arXiv:2404.19104`) is a recursive oracle relative to which $\mathrm{EP}$ lacks complete sets. This theorem covers $\le_m^{p,A}$, $\le_{ctt}^{p,A}$, and $\le_{dtt}^{p,A}$ (and their unrelativized counterparts), NOT $\le_T^{p,A}$ or general $\le_{tt}^{p,A}$ reductions.

## Resolution (Relativized, Affirmative Confirmation of Conjecture)

We construct a single **recursive** oracle $A \subseteq \{0,1\}^*$ relative to which:
1. **$\mathrm{EP}^A$ has no $\le_m^{p,A}$-, $\le_{ctt}^{p,A}$-, or $\le_{dtt}^{p,A}$-complete sets** — in fact, no language in $\mathrm{EP}^A$ is even $\mathrm{UP}^A$-hard under $\le_{ctt}^{p,A}$ or $\le_{dtt}^{p,A}$ reductions (which both include $\le_m^{p,A}$).
2. More generally, for every $B \ge 1$, letting $\mathrm{EP}_{\le B}^A$ be the $B$-smooth acceptance class ($\#\mathrm{acc} \in S_B := \{m \ge 1 : \text{all prime factors of } m \text{ are } \le B\}$ on YES instances, $0$ on NO instances), **no language in $\mathrm{EP}_{\le B}^A$ (and in particular no language in $\mathrm{EP}_k^A$ for any $k \ge 2$, nor in $\mathrm{UP}^A = \mathrm{EP}_{\le 1}^A$) is $\mathrm{UP}^A$-hard under $\le_{ctt}^{p,A}$ or $\le_{dtt}^{p,A}$ reductions**.
3. The same oracle $A$ simultaneously ensures that **no language in $\mathrm{FewP}^A$ is $\mathrm{UP}^A$-hard under $\le_{ctt}^{p,A}$ or $\le_{dtt}^{p,A}$ reductions** (so $\mathrm{FewP}^A$ also lacks $\le_m^{p,A}$-, $\le_{ctt}^{p,A}$-, and $\le_{dtt}^{p,A}$-complete sets).

The key new ingredient is a 3-line **Fermat mod-$p$ degree lemma** (`PROOF.md` Lemma 1): on a greedy independent set $I$ of size $(p-1)q + 1$, if $c(S) = \#\mathrm{acc}_{N_i^{B \cup S}}(y)$ satisfies $c(\emptyset) = 0$, $c(S) \ge 1$ for all nonempty $S \subseteq I$, and $p \nmid c(S)$ for all nonempty $S \subseteq I$, then $c(x)^{p-1} \equiv \mathrm{OR}_{|I|}(x) \pmod p$ on $\{0,1\}^{|I|}$, contradicting $\deg_{\mathbb{F}_p}(c^{p-1}) \le (p-1)q < |I| = \deg_{\mathbb{F}_p}(\mathrm{OR}_{|I|})$. (For $\mathrm{EP}^A = \mathrm{EP}_{\le 2}^A$, $p = 3$ suffices because $(2^r)^2 \equiv 1 \pmod 3$ for all $r \ge 0$.)

Also note (contrasting with $\mathrm{UP}$ and $\mathrm{FewP}$): the standard Köbler–Messner–Torán (2003) deduction "if $p$-optimal proof systems exist then complete sets exist" does not directly apply to $\mathrm{EP}$ because checking $\#\mathrm{acc}_N(x) \in \{0\} \cup \{2^r\}$ is not manifestly a $\mathrm{coNP}$ predicate.

## Gate 1 Novelty Receipt

- Checked `2026-12-11T23:48:15Z`–`23:50:47Z`.
- `targets/`: only `borchert-1999-ep-union-oracle` (ll. 2066–2068, union/$\le_{dtt}^p$ closure — distinct question).
- `watch/PRIOR_UNSYNCED_SLUGS.txt`: zero matches.
- `tools/novelty_grep.py "EP-complete" "EP complete" "no EP-complete" "EP lacks" "EP has no" "lacks complete sets"`: 0 hits across 391 watch snapshots.
- `tools/isitsolved_watch.py query "9907041"`: only `IIS-C-2421` (which is `borchert-1999-ep-union-oracle`, our repo's union closure proof).
- Google search (`"EP" "complete" "powers-of-two" "Hemaspaandra"`, `"EP" "many-one complete" "oracle"`, `"An Oracle with no UP-Complete Sets"`, `"FewP" "complete sets" "oracle"`): no paper proves an oracle relative to which $\mathrm{EP}$ lacks complete sets (Dingel–Egidy–Glaßer `arXiv:2404.19104` MFCS 2024 proves `NP = PSPACE` with no `UP`-complete sets, without addressing `EP` or smooth-acceptance classes; note our proof uses the disjoint tower-level scheme $H_\alpha$ inspired by `2404.19104` plus our new Fermat mod-$p$ degree lemma).
- Gate 2 requested (independent forward-citer check of `cs/9907041` / `LMS J. Comput. Math. 3:281-304 (2000)` and `2404.19104`).
