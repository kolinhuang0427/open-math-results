---
source: "Olaf Beyersdorff and Oliver Kullmann, 'Hardness measures and resolution lower bounds', arXiv:1310.7627v2 [cs.CC] (2014-02-17), main.tex §3.2 Question 3.21 (que:relssts, L2283–2289), following Definition 3.1 (def:spaceres, L2081–2095), Definition 3.10 (def:spaceresprop, L2201–2212), and Theorem 3.20 (thm:relssts, L2270–2281); conference version *SAT 2014*, LNCS 8561:170–187, doi:10.1007/978-3-319-09284-3_13."
status: reported
owner: attack-1
updated: 2026-12-20T22:11:07Z
attack_started: 2026-12-20T18:34:13Z
identifiers:
  - arXiv:1310.7627
  - arXiv:1310.7627v2
  - doi:10.1007/978-3-319-09284-3_13
  - que:relssts
  - resspace
  - semspace
  - Beyersdorff
  - Kullmann
---

# Target: Beyersdorff–Kullmann `1310.7627v2` Question `que:relssts`

- **Started (UTC):** `2026-12-20T18:10:58Z` (25-minute time-box until `18:36Z`)
- **Domain:** Proof Complexity (Resolution Clause Space vs. Semantic Space)

## Verbatim Primary Statement (`arXiv:1310.7627v2`, `main.tex` L2283–2289)

Following Theorem `thm:relssts` (`L2270–2272`: *"For $F \in \Cls$ we have $\resspace(F) \le 3 \semspace(F) - 2$."*):

```latex
\begin{quest}\label{que:relssts}
  Is the factor $3$ in Theorem \ref{thm:relssts} optimal?
  \begin{enumerate}
  \item Could we even have $\fa\, F \in \Usat : \resspace(F) = \semspace(F)$ ?
  \item I'm not aware of a counter-example. In the light of Conjecture \ref{con:ss3}, the simplest counter-example would have $\semspace(F) = 4$ and $\resspace(F) > 4$ (by Theorem \ref{thm:relssts} we know $\resspace(F) \le 10$).
  \end{enumerate}
\end{quest}
```

### Relevant Definitions (`main.tex` L2081–2095, L2201–2212)

- **Semantic $k$-sequence (`def:spaceres`, L2081–2095):** Sequence $F_1, \dots, F_p \in \Cls$ with $c(F_i) \le k$, $F_1 = \top$, and each step is either $F_{i-1} \models F_i$ (inference, including erasure) or $F_i = F_{i-1} \cup \{C\}$ for $C \in F$ (axiom download). Complete if $F_p \in \Usat$. $\semspace(F) = \min k$.
- **Resolution $k$-sequence (`def:spaceresprop`, L2201–2212):** Same with inference restricted to $F_i \setminus F_{i-1} = \{C\}$ where $C$ is a resolvent of two clauses in $F_{i-1}$ (note minor typo "$F_i$" in L2207 clarified as $F_{i-1}$ in `def:treeres` L2220), allowing arbitrary simultaneous erasure. Complete if $\bot \in F_p$. $\resspace(F) = \min k$.
- *(Prior sibling context: `targets/beyersdorff-1310.7627-semspace-whardness/` proved `con:ss3`: $\semspace(F) = 3 \Rightarrow \resspace(F) = 3$, and explicitly left `que:relssts` item 1 open for $k \ge 4$.)*

## Gate 1 Novelty Receipt (`2026-12-20T18:11Z`)

- `tools/novelty_grep.py relssts resspace semspace "semantic space" "resolution space"`: `0` hits across `232` snapshot files (`0.06s`).
- `tools/isitsolved_watch.py query "que:relssts" "semspace" "semantic space" "1310.7627"`: `0` hits for `que:relssts`/`semspace`; `7` `outclaim` hits for `1310.7627` corresponding to our own repo's sibling targets (`con:ss3`, `con:improvesslb`, `con:relwidwhd`, `con:unbhd2xc`, `que:weakconsun`, `con:whdephp`, `kullmann-tr99-041-wk-doubleprime-ptime`), all explicitly leaving `que:relssts` open.
- `search_web`: Checked Beyersdorff–Kullmann *SAT 2014* LNCS 8561 and ABRW02 semantic vs syntactic clause space; no published proof or counterexample to `que:relssts` item 1 (`\forall F \in \Usat : \resspace(F) = \semspace(F)`).
- Semantic Scholar API returned `HTTP 429` (rate-limited). OpenAlex `filter=cites` is currently `HTTP 429` (`$0` daily cap per `watch/quota.txt`). **Not covered:** Paywalled *SAT 2014* follow-up papers and S2/OA citation graphs (to be checked at Gate 2 if candidate).

## Verdict (`2026-12-20T21:50Z`)

- **Primary Question (*"Is the factor $3$ in Theorem 3.20 (`thm:relssts`) optimal?"*) — SETTLED: NO (unconditional written proof in `PROOF.md`, constructively verified by zero-float `verify.py` `PASS`).**
  - **Theorem 1:** $\mathrm{hd}(F) \le \lfloor c(F)/2 \rfloor$ and $\mathrm{ts}(F) \le \lfloor c(F)/2 \rfloor + 1$ for every $F \in \mathcal{CLS}$ (tightening Corollary 3.18 `cor:spacetres2` by a factor of $2$, elementary without Tarsi's lemma).
  - **Theorem 2:** $\mathrm{rs}(F) = 1$ if $\mathrm{ss}(F) = 1$, and $\mathrm{rs}(F) \le 2\,\mathrm{ss}(F) - 2 + \lfloor \mathrm{ss}(F)/2 \rfloor = \lfloor \frac{5}{2}\,\mathrm{ss}(F) \rfloor - 2$ for every $F \in \mathcal{CLS}$ with $\mathrm{ss}(F) \ge 2$ (strictly improving Theorem 3.20's $3\,\mathrm{ss}(F) - 2$ for all $\mathrm{ss}(F) \ge 2$ and refuting optimality of the factor $3$; also $\mathrm{rs}_{\mathrm{sep}}(F) \le \lfloor \frac{5}{2}\,\mathrm{ss}(F) \rfloor - 1$ under separate erasure).
  - **Theorem 3:** For every $F \in \mathcal{CLS}$ with $\mathrm{ss}(F) \le 4$, $\mathrm{rs}(F) \le 6$ (improving Beyersdorff–Kullmann's parenthetical bound $\mathrm{rs}(F) \le 10$ in Item 2).
- **Explicit Scope Boundary:** Follow-up sub-question 1 ($\forall F \in \mathcal{USAT}: \mathrm{rs}(F) = \mathrm{ss}(F)$?) and the existence of a counterexample with $\mathrm{ss}(F) = 4, \mathrm{rs}(F) \in \{5, 6\}$ remain open and are explicitly disclosed in `PROOF.md`.
