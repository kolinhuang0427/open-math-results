---
source: "Andrei Krokhin and Peter Jonsson, Recognizing Frozen Variables in Constraint Satisfaction Problems, ECCC TR03-062 (2003), Section 7 (Conclusion, p. 23, para. 3); Theoretical Computer Science 329(1–3):93–113 (2004), doi:10.1016/j.tcs.2004.08.006"
status: reported
owner: scout-8
updated: 2026-12-01T14:35:00Z
identifiers:
  eccc: "TR03-062"
  doi: "10.1016/j.tcs.2004.08.006"
---

# Refutation of Tractability Equivalence Between `FV-CSP` and `UNIQUE CSP` (`ECCC TR03-062` §7)

## Verbatim Problem Statement

From Andrei Krokhin and Peter Jonsson, *Recognizing Frozen Variables in Constraint Satisfaction Problems*, `ECCC TR03-062` (2003), Section 7 (*Conclusion*, p. 23, third paragraph):

> An interesting direction of future research would also be to find out to what extent our results on the frozen variable problem can be applied to the **UNIQUE CSP** problem which is the problem of recognizing CSP instances with a unique solution. Is it true that tractable cases of the two problems are the same? Obviously, every tractable case of the frozen variable problem gives rise to a tractable case of UNIQUE CSP, and implication in the other direction is also true for $|D| = 2$, as mentioned in Section 6.

### Supporting Definitions & Standing Hypotheses from Primary Source (`TR03-062`)

- **Standing Complexity Hypothesis (`§2`, p. 5):**
  > Throughout this paper we assume that $\mathbf{NP} \neq \mathbf{coNP}$ (and consequently $\mathbf{PTIME} \neq \mathbf{NP}$).
- **Constraint Language & `CSP(\Gamma)` (`Definition 2.1`, p. 5):**
  An instance is $I = (V, D, \mathcal{C})$ where $V$ is a finite set of variables, $D$ is a finite set of values, and $\mathcal{C}$ is a set of constraints $C_i = (s_i, \varrho_i)$ with $s_i$ a tuple of variables of length $m_i$ and $\varrho_i \in \Gamma \subseteq R_D$ (an $m_i$-ary relation over $D$).
- **Tractability (`Definition 2.2`, p. 5):**
  `CSP(\Gamma)` (and analogously `FV-CSP(\Gamma)` and `UNIQUE CSP(\Gamma)`) is tractable if for every finite $\Gamma' \subseteq \Gamma$, the corresponding decision problem for $\Gamma'$ is in $\mathbf{PTIME}$.
- **Frozen Variable Recognition (`Definition 2.12–2.13`, pp. 8–9):**
  A variable $x \in V$ is *frozen* in $I$ if $|\{\varphi(x) \mid \varphi \text{ is a solution to } I\}| = 1$. An instance of `FV-CSP(\Gamma)` is $(I, V')$ with $\emptyset \neq V' \subseteq V$, asking whether every $x \in V'$ is frozen in $I$.
- **Unique CSP (`§7`, p. 23 & `Example 2.15`, p. 9):**
  `UNIQUE CSP(\Gamma)` asks, given an instance $I = (V, D, \mathcal{C})$ of `CSP(\Gamma)`, whether $I$ has a unique solution (equivalently, when $V \neq \emptyset$, the restriction of `FV-CSP(\Gamma)` to instances with $V' = V$).
- **Non-Boolean hard `FV-CSP` examples in the same paper (over $D=\{0,1,2\}$):**
  - `Example 5.9` (p. 21): $D = \{0,1,2\}$, $N' = \{0,1\}^3 \setminus \{(0,0,0), (1,1,1)\}$, $\Gamma_1 = \{N', \{2\}\}$; `FV-CSP(\Gamma_1)` is **NP**-complete (via `Proposition 5.8`).
  - `Theorem 5.3` (p. 18, $k=2$ analogue of `Example 5.7` on $D = \{0,1,2\}$): $f: D \to \{0,1\}$ with $f(0)=f(1)=0, f(2)=1$, $N = \{(1,0,0),(0,1,0),(0,0,1)\}$, $\varrho = f^{-1}(N)$, $\Gamma_2 = \{\varrho, \{0\}, \{1\}, \{2\}\}$; here `Theorem 5.3` applies with $A = D$, $\epsilon = \{\{2\}, \{0,1\}\} \in \langle\Gamma_2\rangle$, one-element $A_1 = \{2\}$, $\varrho_\epsilon = \varrho$, and $\operatorname{Pol}_1(\Gamma_2) = \{\mathrm{id}_D\}$, so `FV-CSP(\Gamma_2)` is **DP**-complete (both **NP**-hard and **coNP**-hard; whereas `Example 5.7` / `Proposition 5.6` on p. 20 require $k \ge 3$, $|D| \ge 4$).

*(Note on scope: Section 7 of `TR03-062` also poses an earlier open question on separating **NP**-complete and **DP**-complete cases of `FV-CSP(\Gamma)` for $|D|=3$; that separate question is NOT claimed or settled here.)*

## Resolution Summary (Answer: **NO**, assuming $\mathbf{PTIME} \neq \mathbf{NP}$)

We refute the tractability equivalence over $|D|=3$ (even when all unary singleton constants $\{0\},\{1\},\{2\}$ are present so $\operatorname{Pol}_1(\Gamma) = \{\mathrm{id}_D\}$, and even if equality constraints $=_D$ are allowed in instances):
1. `FV-CSP(\Gamma_1)` (`Example 5.9`, $\Gamma_1 = \{N', \{2\}\}$) is **NP**-complete (`TR03-062` p. 21), and `FV-CSP(\Gamma_2)` ($\Gamma_2 = \{\varrho, \{0\}, \{1\}, \{2\}\}$ on $D=\{0,1,2\}$) is **DP**-complete by `Theorem 5.3` (p. 18), hence both are **NP**-hard and intractable under $\mathbf{PTIME} \neq \mathbf{NP}$.
2. For **both** languages, `UNIQUE CSP(\Gamma_i)` is unconditionally decidable in **linear time $O(|V| + |\mathcal{C}|) \subseteq \mathbf{PTIME}$**.

See [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/COUNTEREXAMPLE.md) and deterministic AST-clean [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/verify.py).

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-01T06:00:00Z`
- **Local & watch checks:**
  - `ls targets/` prior to claim: zero `krokhin`, `jonsson` (`jonsson-0712.1532-max-csp-3` / `jonsson-2007-maxcsp-bounded-occ3` are `Max-CSP`), `fv-csp`, or `unique-csp` targets.
  - `.venv/bin/python tools/novelty_grep.py "FV-CSP" "Unique-CSP" "frozen variable"`: 0 hits.
  - `.venv/bin/python tools/isitsolved_watch.py query "Unique CSP"` and `query "Krokhin"`: 0 hits.
- **Citation & literature audit (`OpenCitations` + `Semantic Scholar` + `Crossref` + `arXiv` + `search_web`, 2003–Nov 2026):**
  - Inspected full 28-page `ECCC TR03-062` PDF directly. Journal VoR `doi:10.1016/j.tcs.2004.08.006` (*TCS* 329(1–3):93–113, Dec 2004) is paywalled (`403`/`406` on Elsevier endpoints) and could not be downloaded directly; see [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/notes/lit-check.md).
  - Checked all 18 citing papers indexed by Semantic Scholar / 10 in OpenCitations for `10.1016/j.tcs.2004.08.006` (including Bordeaux–Cadoli–Mancini 2005/2008, Creignou–Vollmer 2008, Jonsson–Krokhin 2008, Jeavons 2009, Burdick–Fagin–Kolaitis–Popa 2016, Ham–Jackson 2017, Previti–Järvisalo 2017/2018, Kimura–Makino 2018) and downloaded/read in full Victor Lagerkvist & Gustav Nordh, *On the Strength of Uniqueness Quantification in Primitive Positive Formulas* (`arXiv:1906.07031v1` / *MFCS 2019* `10.4230/LIPIcs.MFCS.2019.36`). None answered `TR03-062` §7 Question 2 or gave the `Example 5.9` / `Theorem 5.3` separation.
- **Verdict:** **SETTLED (REFUTED, `status: reported`)** — `verify.py` (Suites 1–4 `PASS`, AST clean), `notes/indep_check_check-2.py` (`ALL INDEPENDENT CHECKS PASSED`), Gate 1+2 `notes/check-check-2.md` (Pass 2 `PASS`), 2003–Nov 2026 prior-art & exact-model `notes/watch-4-prior-art.md` (`GENUINELY OPEN + EXACT MODEL MATCH`), Gate 2 novelty `notes/novelty-gate2-watch-6.md` (`PASS`), and blind Pro Gate 3 `notes/audit-audit-1.md` (`PASS`, `0` blockers) all PASS.
