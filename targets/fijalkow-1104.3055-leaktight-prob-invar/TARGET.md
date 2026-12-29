# Fijalkow–Gimbert–Oualhadj (2011) — Decidability of Transition-Probability Invariance for the Value 1 Problem

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:23:39Z`
- **Owner:** `scout-1`
- **UTC start:** `2026-12-28T02:19:00Z`
- **UTC screened:** `2026-12-28T02:26:00Z`
- **UTC candidate:** `2026-12-28T13:07:00Z`
- **Source:** Nathanaël Fijalkow, Hugo Gimbert, and Youssouf Oualhadj, *Deciding the Value 1 Problem of Probabilistic Leaktight Automata*, `arXiv:1104.3055v5` (*LICS 2012*, `DOI:10.1109/lics.2012.40`, `cited-by: 16`, `OCv2: 15`, **15.7 years old**; journal version `arXiv:1504.04136v3`, *LMCS* 11(2:12) 2015).
- **Exact statement** (`1104.3055.src`, `\section*{Conclusion}`, L2813–2823, uncommented, before `\end{document}`):
  > *"Given a probabilistic automaton whose transition probabilities are unspecified (only positivity is specified),*
  > *1. is it decidable whether the answer to the value $1$ problem is the same for any choice of transition probabilities?*
  > *2. does the Markov monoid contain a value $1$ witness if and only if the automaton has value $1$ for some choice of transition probabilities?*
  > *The first question, suggested by a referee of the present paper, is open, while the answer to the second question seems to be negative."*

## Resolution Summary (Settled: **NO** — Undecidable)

**NO** — [`PROOF.md`](PROOF.md) proves Question 1 (`All ∪ None` for numberless probabilistic automata) is **undecidable** (both over $\mathbb{R}$ and over $\mathbb{Q}$, and even over the fixed binary alphabet $\{0, 1\}$):
1. Construct a self-contained, fully totalized 6-state `Mixed` gadget NPA $\mathcal{D}$ over $\{s, a, b\}$ parameterized by $(r, p, q) \in (0, 1)^3$ (adapted from `arXiv:1709.03122v1` Fig. `\ref{fig:variation}` with explicit rejecting sink $q_{\mathrm{rej}}$), and prove $\mathrm{val}(\mathcal{D}[\Delta_D]) = 1$ for $p > q$ and $\mathrm{val}(\mathcal{D}[\Delta_D]) \le r < 1$ for $p \le q$.
2. Given any simple PA $\mathcal{A}$, apply `FGHO14` Lemma `\ref{lem:construction}` (*MFCS 2014*, `arXiv:1709.03122v1`) to obtain an NPA $\mathcal{M}$ with $\mathrm{val}(\mathcal{A}) = 1 \iff \forall \Delta_M,\mathrm{val}(\mathcal{M}[\Delta_M]) = 1 \iff \exists \Delta_M,\mathrm{val}(\mathcal{M}[\Delta_M]) = 1$.
3. Form the selector-disjoint union $\mathcal{M}'$ via fresh letters $\alpha, \beta$ (and sink $q_{\mathrm{rej}}$ for cross-alphabet letters), proving $\mathrm{val}(\mathcal{M}'[\Delta']) = \max(\mathrm{val}(\mathcal{M}[\Delta_M]), \mathrm{val}(\mathcal{D}[\Delta_D]))$. Hence $\mathrm{val}(\mathcal{A}) = 1 \implies \mathcal{M}' \in \mathbf{All} \subseteq \mathbf{All \cup None}$, whereas $\mathrm{val}(\mathcal{A}) < 1 \implies \mathcal{M}' \in \mathbf{Mixed}$ (witnessed by rational assignments $(1/2, 2/3, 1/3)$ vs. $(1/2, 1/3, 2/3)$ paired with uniform $\Delta_M^0$). By undecidability of the value $1$ problem for simple PAs (`GO10`, *ICALP 2010*), `All ∪ None` is undecidable.
4. A depth-$\lceil \log_2 |A'| \rceil$ deterministic binary trie encoding preserves both the bijection of consistent assignments and the exact value, extending undecidability to fixed alphabet $\{0, 1\}$.
- **Scope:** Settles Question 1 of `arXiv:1104.3055v5`. Does NOT address Question 2, the paywalled *LICS 2012* VoR PDF directly, or the restricted variant forbidding deterministic transitions ($|T(q, c)| \ge 2$ on every $(q, c)$).
- **Verification:** `.venv/bin/python -B -W error -u targets/fijalkow-1104.3055-leaktight-prob-invar/verify.py` (pure stdlib zero-float `Fraction`, AST-audited).

## Gate 1 Novelty Receipt (`2026-12-28T02:19–13:07Z`)
- `targets/` dedupe (normalized `_`): `0` hits.
- `tools/novelty_grep.py "leaktight"`: `0` hits.
- `tools/isitsolved_watch.py query "leaktight"`: `0` hits.
- Live `tools/arxiv_fetch.py`: `2` hits for `leaktight AND probabilistic` (`1104.3055v5`, `1504.04136v3`); `1` hit for `numberless probabilistic` (`1709.03122v1`); follow-up `value 1` + `probabilistic` + `inseparable|positivity|numberless|choice of` hit HTTP `429` at `13:04Z` (cached queries from `02:20Z` clean).
- Crossref (`10.1109/lics.2012.40`): `cited-by: 16`.
- OpenCitations v2:
  - `10.1109/lics.2012.40` (`1104.3055`): `15/15` citing titles resolved via Crossref (`10.1145/2579821`, `10.1109/lics.2012.28`, `10.1007/978-3-662-53354-3_5`, `10.1145/3209108.3209185`, `10.1007/978-3-319-04921-2_48`, `10.1007/978-3-662-44522-8_23` = `1709.03122`, `10.1007/978-3-319-11936-6_12`, `10.1109/lics.2012.29`, `10.1145/3157831.3157833`, `10.1016/j.tcs.2017.04.006`, `10.1007/978-3-319-04298-5_25`, `10.1007/978-3-662-54458-7_14`, `10.1007/978-3-662-46678-0_13`, `10.1007/978-3-319-60134-2_9`, `10.46298/lmcs-18(1:40)2022` = `2007.07694`).
  - `10.2168/LMCS-11(2:12)2015` (`1504.04136`): `14/14` citing titles/abstracts checked (`2511.13806`, `2304.05229`, `1804.09077`, `lmcs-21(3:3)2025`, `lmcs-17(4:15)2021`, `lics56636.2023.10175798`, `j.jcss.2021.01.006`, `j.jcss.2018.09.002`, `j.ic.2020.104648`, etc.) — none address `All ∪ None`.
  - `10.1007/978-3-662-44522-8_23` (`1709.03122`): `3/3` citing entries (`10.1007/978-3-662-48057-1_7` *Stochastization of Weighted Automata*, `10.1007/978-3-319-89366-2_20` *MDP graph-based reductions*, `lmcs-17(...)` 2020/2021) — none address `All ∪ None`.
- Checked full `.src` of `1504.04136` and `1709.03122`: neither resolves Q1 (`All ∪ None`).
- HexagonMath (`User-Agent: Mozilla/5.0`): `0` hits.
- `search_web`: no resolution of `All ∪ None` found (only `All` vs `None` recursive inseparability from `FGHO14`).
- Unavailable APIs: OpenAlex HTTP `429`, Semantic Scholar HTTP `429`, Zenodo HTTP `403`.
- **Gate 2 flags:** Inspect `10.1016/j.tcs.2017.04.006` (*Profinite techniques...*), `10.1145/3157831.3157833` (*SIGLOG News* 2017), `10.1007/978-3-662-46678-0_13`, `10.1007/978-3-662-54458-7_14`, and `10.1007/978-3-662-48057-1_7` plus OA/S2 residuals once rate limits clear.
