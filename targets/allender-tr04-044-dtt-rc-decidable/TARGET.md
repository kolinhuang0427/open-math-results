# Target: Allender–Buhrman–Koucký (2004) — Is Every Language $\le_{\mathrm{dtt}}^{\mathrm{P}}$-Reducible to Every $R_{C_U}$ in $\mathrm{P}$ (or Decidable)?

- **Status**: reported
- **Owner**: attack-379
- **Started (UTC)**: 2026-12-10T15:05:03Z
- **Updated (UTC)**: 2026-12-11T01:51:00Z
- **Source**: Eric Allender, Harry Buhrman, and Michal Koucký, *"What Can be Efficiently Reduced to the Kolmogorov-Random Strings?"*, ECCC TR04-044 (June 1, 2004), §5 *"Conclusions and Open Problems"*, p. 16; conference version *STACS 2004*, pp. 584–595 (`doi:10.1007/978-3-540-24749-4_51`, titled *"What Can be Efficiently Reduced to the K-Random Strings?"*); journal version *Annals of Pure and Applied Logic* 138(1–3):2–19 (2006), `doi:10.1016/j.apal.2005.06.003`.
- **Identifiers**: ECCC TR04-044, doi:10.1016/j.apal.2005.06.003, doi:10.1007/978-3-540-24749-4_51, Allender, Buhrman, Koucký, Kolmogorov-random strings, plain complexity, disjunctive truth-table reduction, `cat:cs.CC`.

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eccc/tr04-044.pdf`, §5 *"Conclusions and Open Problems"*, p. 16:

> *"Can one improve Theorem 5, to show that $\mathrm{P}$ is equal to $\bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$? (I.e., is every set in this intersection already decidable?)"*

**Context & Definitions** (`tr04-044.pdf`, §1.1 p. 4, §2 pp. 5–6, §2.1 pp. 6–7, and §5 p. 16): For any universal plain Turing machine (decompressor) $U$, let $C_U(x) = \min\{|p| : U(p) = x\}$ be the plain Kolmogorov complexity of $x$, and let $R_{C_U} = \{x \in \{0,1\}^* : C_U(x) \ge |x|\}$ be the set of $C_U$-random strings. A polynomial-time *disjunctive truth-table* reduction $A \le_{\mathrm{dtt}}^{\mathrm{P}} B$ computes on input $x$ in polynomial time a list of queries $q_1, \dots, q_m$ such that $x \in A \iff \exists i \in [m],\, q_i \in B$. Theorem 5 of TR04-044 (§1.1, p. 4; proved as Theorem 13 in §3.2, pp. 12–13) proves:
$$\mathrm{P} = \mathrm{REC} \cap \bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\},$$
where $\mathrm{REC}$ is the class of decidable (computable) sets and the intersection runs over all universal plain Turing machines $U$. Thus showing $\mathrm{P} = \bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$ is *equivalent* to showing that every language in $\bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$ is decidable.

*(Companion §5 question, p. 16, also open: *"Can one show that not every decidable set is $\le_{\mathrm{tt}}^{\mathrm{P}}$-reducible to $R_C$ (at least for some choice of universal machine)? Can one improve Theorem 8 to show that every set $\le_{\mathrm{tt}}^{\mathrm{P}}$-reducible to $R_C$ is in $\mathrm{P/poly}$?"* — and *"can one prove that for any universal machine: $\{A \in \mathrm{REC} : A \le_{\mathrm{T}}^{\mathrm{P}} R_C\} \subseteq \mathrm{EXP/poly}$?"*)*

## Origin Year & Complexity Connection

- **Origin**: 2004 (ECCC TR04-044; APAL 2006), building on Kummer (STACS 1996) and Allender–Buhrman–Koucký–van Melkebeek–Ronneburger (FOCS 2002 / SICOMP 2006).
- **Complexity Connection**: Bridges algorithmic randomness and classical complexity classes via universal-machine-independent reductions to Kolmogorov-random strings (meta-complexity). For prefix-free complexity $K_U$, Allender–Friedman–Gasarch (2013) proved upper bounds showing $\bigcap_U \mathrm{P}^{R_{K_U}} \subseteq \mathrm{EXPSPACE}$ contains no undecidable set; for plain complexity $C_U$, even the much weaker disjunctive truth-table intersection $\bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$ is not known to avoid undecidable sets (such as the complement of the halting problem, which is $\mathrm{dtt}$-reducible to every $R_{C_U}$ in computable — non-polynomial — time by Kummer 1996).

## Gate 1 Novelty Receipt

Checked `2026-12-10T14:48Z`–`14:51Z`:
- `targets/` collision grep for `TR04-044`, `dtt`, `R_C`: 0 matches.
- `.venv/bin/python tools/novelty_grep.py "TR04-044" "dtt" "R_C"`: 0 hits on TR04-044 or this question.
- `.venv/bin/python tools/isitsolved_watch.py query "TR04-044"`: 0 hits.
- Crossref + OpenCitations on `doi:10.1016/j.apal.2005.06.003` (18 citations through 2025, inspected top 12 including Milovanov CiE 2025 `10.1007/978-3-031-95908-0_23`, Milovanov 2023, Hirahara STOC 2020, Allender–Friedman–Gasarch I&C 2013):
  - `arXiv:2409.04448` (Milovanov, CiE 2025) proves $\exists U$ with $H \in \mathrm{P}^{R_{C_U}}$ (showing dependence on $U$ for Turing reductions).
  - `arXiv:2605.16261` (May 2026, *"Limit on the computational power of C-random strings"*) proves $\exists U$ with $H \notin \mathrm{P}^{R_{C_U}}$ (resolving whether the halting problem $H$ is always in $\mathrm{P}^{R_{C_U}}$) AND explicitly states in §1: *"For prefix complexity, ... it is known that the intersection does not contain any undecidable language. For plain complexity, even this remains unknown."*
- Thus the exact question $\mathrm{P} \stackrel{?}{=} \bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$ (equivalently, whether the intersection contains any undecidable language) is explicitly confirmed OPEN as of May 2026.

## Triage Verdict

Exceptionally clean, self-contained, and directly verified open by a May 2026 paper (`arXiv:2605.16261`). Unlike the Turing-reduction halting-problem question (now resolved in both directions across $U$ by Milovanov 2025 and `arXiv:2605.16261`), the plain-complexity *intersection* question under $\le_{\mathrm{dtt}}^{\mathrm{P}}$ only requires either: (a) showing no undecidable set lies in $\bigcap_U \{A : A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}\}$ (which immediately gives $= \mathrm{P}$ by TR04-044 Theorem 5), or (b) exhibiting a single undecidable set $A$ with $A \le_{\mathrm{dtt}}^{\mathrm{P}} R_{C_U}$ for every universal plain machine $U$. Note that for $\overline{H}$ (co-halting), Kummer (1996) gave a *computable* dtt reduction, so ruling out *polynomial-time* dtt reductions uniformly across $U$ (or constructing one) is the crisp boundary.
