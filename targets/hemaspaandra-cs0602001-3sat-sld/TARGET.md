---
source: arXiv:cs/0602001v1 §§6–7 (pp. 35–40) / Theor. Comput. Sci. 383(2–3) (2007)
status: reported
owner: attack-49
updated: 2026-12-07T07:02:00Z
identifiers:
  arxiv: cs/0602001v1
  doi: 10.1016/j.tcs.2007.04.014
  conf_doi: 10.1007/11533719_90
---

# Hemaspaandra–Thakur (2006/2007) — `3-SAT` Closure under Strongly Length-Decreasing Turing Reductions (`≤^p_{s-ld-T}`) and Sections 6–7 Open Issues

## Exact Primary-Source Statements

From Lane A. Hemaspaandra and Mayur Thakur, *"Query-Monotonic Turing Reductions"*, `arXiv:cs/0602001v1` (`cs.CC`, 31 Jan 2006; *COCOON 2005* LNCS 3595; *Theoretical Computer Science* 383(2–3), 2007), Section 6 ("Tight Padding and NP", pp. 33–39) and Section 7 ("Conclusion and Open Problems", p. 40):

> **Definition 6.2** (p. 35): Let $h_{\mathrm{bool}}$ map a 3CNF boolean formula $\phi$ over variables $x_1, x_2, \ldots$ to $\langle w_{1,1}, w_{1,2}, w_{1,3}, \dots, w_{m,1}, w_{m,2}, w_{m,3}\rangle$ where literals $x_i$ and $\overline{x_i}$ are represented as $1 s_i$ and $0 s_i$ ($s_i$ the $i$-th string in shortlex `rank` order, $|s_i| = \lfloor \log_2 i \rfloor$), with displayed formula $|h_{\mathrm{bool}}(\phi)| = 2 \sum_{1 \le i \le n} N_i(1 + |s_i|)$ (exact §2 pairing length $2 \sum_{1 \le i \le n} N_i(2 + |s_i|)$; see `PROOF.md` Lemma 1.1). Define
> $$\text{3-SAT} = \{ x \in \Sigma^* \mid \text{there is a satisfiable 3CNF boolean formula } \phi \text{ such that } x = h_{\mathrm{bool}}(\phi) \}.$$

> **Definition 2.3** (p. 6): $\rho_{s\text{-}ld} = \Sigma^* \cup \{ (x, q_1, \dots, q_k) \mid k \ge 1 \land |x| > |q_1| > |q_2| > \dots > |q_k| \}$. A language $A$ reduces to $B$ via $\le_{s\text{-}ld\text{-}T}^p$ if there is a deterministic polynomial-time oracle TM $M$ with $L(M^B) = A$ such that on every input $x$, $(x, q_1, \dots, q_k) \in \rho_{s\text{-}ld}$ (robustness is free by Theorem 3.2).

> **Q1 — Tight Paddable Sets under $\le_{s\text{-}ld\text{-}T}^p$ (Section 6, p. 35, after Theorem 6.1):**
> "It is interesting to note that, for the same sets [tight paddable sets], it is not clear whether strong query-decreasing Turing reductions are equivalent to Turing reductions (and, to the other three query-monotonic reductions proved, in Theorem 6.1, to be equivalent on tight paddable sets)."

> **Q2 — `3-SAT` under $\le_{s\text{-}ld\text{-}T}^p$ (Section 6, p. 36, with Theorem 6.4 p. 37):**
> "Theorem 6.1 and Theorem 6.3 together imply that the reduction closures of $\text{3-SAT}$ with respect to $\le_{li\text{-}T}^p$, $\le_{s\text{-}li\text{-}T}^p$, and $\le_{ld\text{-}T}^p$ reductions are all exactly $\mathrm{P}^{\mathrm{NP}}$. However, we do not know whether the reduction closure of $\text{3-SAT}$ with respect to $\le_{s\text{-}ld\text{-}T}^p$ reductions is identical to $\mathrm{P}^{\mathrm{NP}}$. In other words, we do not know whether $\le_{s\text{-}ld\text{-}T}^p$ reductions are more restrictive than Turing reductions."
> *(Theorem 6.4, p. 37: "If $\mathrm{R}_T^p(\text{3-SAT}) = \mathrm{R}_{s\text{-}ld\text{-}T}^p(\text{3-SAT})$, then $\mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{NP}[n]}$", with improvement remark $\mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{NP}[n - k \log n \log \log n]}$.)*

> **Q3 — Necessary Structural Conditions for $\mathrm{R}_T^p(S) = \mathrm{R}_{li\text{-}T}^p(S) = \mathrm{R}_{ld\text{-}T}^p(S)$ (Section 7, p. 40):**
> "It would be interesting to find interesting structural conditions on a set that are necessary to ensure that query-increasing and query-decreasing Turing reductions are equivalent to Turing reductions to that set."

> **Q4 — Lexicographically-Monotonic Turing Reductions (Section 7, p. 40):**
> "We leave as an open issue the study of a different notion: requiring each query to be lexicographically greater than (less than) the previous query. This notion allows up to a polynomial number of 'hits' of the information at each length (in contrast to the one 'hit' of query-increasing/query-decreasing reductions), yet retains a stronger notion of progress through the information source than do query-nondecreasing/query-nonincreasing reductions."

## Candidate Resolution (`PROOF.md`, `verify.py`)

- **Proof:** [`PROOF.md`](PROOF.md) (Theorems 1–5; completely self-contained, honest scope).
  - **Theorem 1 (Q2 — `3-SAT` sharpenings, self-inclusion & bidirectional barrier):** Uniformly for both $c_{\mathrm{enc}} \in \{1, 2\}$ (identifying the `+12` vs. `+6` Definition 6.2 / Theorem 6.3 constant slip): (b) halves Theorem 6.4's query bound to $\mathrm{P}^{\mathrm{NP}[\max(0, \lfloor(n-1)/2\rfloor - k\lfloor\log_2 n\rfloor\lfloor\log_2\log_2 n\rfloor)]}$; (c) proves unconditionally $\mathrm{R}_{s\text{-}ld\text{-}T}^p(\text{3-SAT}) \subseteq \mathrm{R}_{s\text{-}lni\text{-}T}^p(\text{3-SAT}) \subseteq \mathrm{DTIME}[2^{(\frac{\log_2 \rho}{2} + o(1)) n/\log_2 n}] \subseteq \mathrm{DTIME}[2^{\frac{9}{80} n / \log_2 n}]$ ($\rho^5 = \rho + 1$, $2^{2/9} < \rho < 2^{9/40}$) via 6-rule Davis–Putnam simplification + $(4, 5)$-branching; (d) proves unconditionally $\text{3-SAT} \in \mathrm{R}_{s\text{-}ld\text{-}T}^p(\text{3-SAT})$ with $\le 2$ nonadaptive queries; (e) establishes the exact bidirectional barrier ($\mathrm{R}_{s\text{-}ld\text{-}T}^p(\text{3-SAT}) \neq \mathrm{P}^{\mathrm{NP}} \implies \mathrm{P} \neq \mathrm{NP}$, while equality implies the $\mathrm{DTIME}[2^{\frac{9}{80} n/\log_2 n}]$ collapse and fails relative to an explicit oracle $W$).
  - **Theorem 2 (Q1 — Unconditional negative resolution for tight Z-paddable sets):** Explicit $\mathrm{EXP}$-complete and $\mathrm{QP}_2$-complete tight Z-paddable sets satisfy $\mathrm{R}_{s\text{-}lni\text{-}T}^p(S) \subsetneq \mathrm{R}_T^p(S)$ unconditionally, and a single computable tight Z-paddable set realizes the strict 5-tier hierarchy $\mathrm{R}_{s\text{-}ld\text{-}T}^p(S) \subsetneq \mathrm{R}_{s\text{-}lexd\text{-}T}^p(S) \subsetneq \mathrm{R}_{s\text{-}lexni\text{-}T}^p(S) \subsetneq \mathrm{R}_{s\text{-}lni\text{-}T}^p(S) \subsetneq \mathrm{R}_T^p(S)$.
  - **Theorems 3–4 (Q4 — Complete resolution of `lexi-T`/`lexd-T`):** Free robustness, non-strict collapse (`lexnd = lexi`, `lexni = lexd`) vs. strong non-strict separation (`s-lexi ⊂ s-lexnd`, `s-lexd ⊂ s-lexni`), complete **$17 \times 17$ stronger-than dichotomy** (76 true implications, 213 unconditional separations), sharp 1-round vs. 2-round threshold, downward-closed class closures via single-length $O(\log n)$-overhead prefix tagging, tight-paddable closures, and optimal relativized $\mathrm{NP}^W$ separation (`2-rtt ∧ s-lnd ∧ s-lni ⊈ lexi ∪ lexd`).
  - **Theorem 5 (Q3 — Necessary vs. sufficient length-support conditions & three-tier `NP`-complete spectrum):** Strictly generalizes Theorem 6.1 to $(d, c)$-gap paddable sets (proving tight paddability is not necessary even for $\mathrm{NP}$-complete / $\mathrm{EXP}$-complete sets), establishes the length-support counting necessary bound $\mathrm{R}_{li\text{-}T}^p(S) \cup \mathrm{R}_{ld\text{-}T}^p(S) \subseteq \bigcup_{c \ge 1} \mathrm{P}^{S[\pi_S(n^c+c)]}$, proves the exact three-tier $\mathrm{NP}$-complete spectrum ($S_{\mathrm{dexp}}(\text{3-SAT})$: $\mathrm{BH}$ for `s-li-T`; $S_{\mathrm{pow2}}(\text{3-SAT})$: $\Theta_2^p$; $S_{\mathrm{sq}}(\text{3-SAT})$: $\Delta_2^p$; all three give $\Delta_2^p$ under `s-lexi-T`/`lexi-T`/`lexd-T`), and gives an unconditional set $S^* = S_{\mathrm{pow2}}(\mathrm{TZ}(D))$ separating all three lex-monotonic closures from all three length-monotonic closures.
- **Verification:** `.venv/bin/python -W error -u targets/hemaspaandra-cs0602001-3sat-sld/verify.py` (`ALL_CHECKS_PASS`, `EXIT=0`, pure stdlib, zero floats, zero `ast.Div`, Suites 0–6).

## Gate 1 & Gate 2 Novelty Receipts

- **Gate 1 (`2026-11-29T05:20:00Z`, `scout-3`):** 0 hits in `targets/`, `watch/TRIAGE_QUEUE.md`, `novelty_grep.py`, `isitsolved_watch.py`, CrossRef/OpenCitations (`0` citations to `10.1016/j.tcs.2007.04.014` and `10.1007/11533719_90`), and web search.
- **Gate 2 (`2026-12-06T10:04:00Z`, `watch-d`, [`notes/novelty-gate2.md`](notes/novelty-gate2.md)):** **PASS — GATE 2 NOVEL** (`0` hits in `novelty_grep.py`, `0` settlements in `isitsolved_watch.py`, `0` OpenCitations for both DOIs, `0` resolutions in arXiv/ECCC 2026/web search through `2026-12-06`).
