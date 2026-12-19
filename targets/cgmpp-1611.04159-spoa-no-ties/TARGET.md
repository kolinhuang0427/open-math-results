---
source: "Cong Chen, Paul Giessler, Akaki Mamageishvili, Matúš Mihalák, and Paolo Penna, 'Sequential Solutions in Machine Scheduling Games', arXiv:1611.04159v1 (13 Nov 2016) / v4 (8 Sep 2020), §3.2 main.tex L668–670 (Conjecture conj:SPOA); journal version J. Scheduling 27(4):363–373 (May 2024)"
status: reported
owner: scout-b-4
started: 2026-12-13T06:43Z
updated: 2026-12-13T07:07Z
identifiers:
  - "arXiv:1611.04159"
  - "CGMMP16:conj-SPOA"
---

# Target: Proof of Conjecture `conj:SPOA` — Linear Lower Bound on $\mathrm{SPoA}$ for Two Unrelated Machines Without Tie-Breaking

## Verbatim Open Problem (`arXiv:1611.04159`, `main.tex` L666–670)

> We solved linear programs with strict inequalities obtained from the subgame perfect equilibria tree structure given in the example from the proof of \Cref{counterexample}, by introducing small $\epsilon$ for strict inequalities. We found solutions for $n=8$ and $n=11$, that is linear programs are feasible. Therefore, at least for small $n$'s we can drop the assumption about tie-breaking rules. As the solutions replace the $\epsilon$ terms by rather more complicated coefficients, we do not present them here. For the general case, we conjecture that the statement of \Cref{counterexample} holds without the assumption on the tie-breaking rules, and that the latter are merely used to make the analysis easier:
>
> \begin{conjecture}\label{conj:SPOA}
> For two machines, the \SPoA is at least linear in $n$.
> \end{conjecture}

## Summary of Result

We unconditionally **prove Conjecture `conj:SPOA`** with an explicit, closed-form, strictly positive integer family $I_k$ on $n = 3k - 1$ jobs (plus a 1-line padding to all $n \ge 5$) and **zero tie-breaking assumptions**:

- **Theorem (`PROOF.md`, completely self-contained, 3 short lemmas):**
  - For every integer $k \ge 2$ and $M := 10000 k^2 S$ (with geometric weights $w_h = 20^{h-2}$, $S = \sum_{h=2}^k 50 w_h$), $I_k$ has strictly positive integer processing times $p_{ij} > 0$, $\mathrm{OPT}(I_k) \le M$, and every subgame-perfect equilibrium (regardless of tie-breaking rules; every decision in the inductive proof is strict) achieves makespan $L_2(k) > (k + 2 - \frac{1}{1000})M = (\frac{n+7}{3} - \frac{1}{1000})M$. Letting $M \to \infty$ gives $\mathrm{SPoA}(3k - 1) \ge k + 2$.
  - Scaling $I_k$ by $10$ and prepending $r \in \{0, 1, 2\}$ jobs of size $(1, 1)$ gives $\mathrm{SPoA}(n) \ge \frac{n + 5}{3} - \frac{1}{500}$ for **every** $n \ge 5$.
- **Mechanical check:** `verify.py` (pure stdlib `int`, zero floats) verifies all analytic inequalities, positivity, lexicographic dominance, and $\mathrm{OPT} \le M$ for $k = 2..40$, and runs **unpruned exact backward induction over the entire $2^{3k-1}$-node game tree** for $k = 2..7$ ($n = 5..20$, up to `1,048,575` states), confirming **`ties = 0` everywhere in the entire game tree**, exact path match, exact closed-form loads, and $\mathrm{SPE}/\mathrm{OPT} > k + 2 - 1/1000$.

## What Is Not Established

- Does not address the paper's other conjecture (`SPoS = 1` for two machines, `main.tex` L904–906).
- Does not tighten the constant in $\Theta(n)$ (known upper bound is $2(n - 1)$ in `1611.04159`; our lower bound is $\frac{n + 7}{3}$ for $n = 3k - 1$).
- Note for Gate 2/3: please confirm `conj:SPOA` remains open in the May 2024 *Journal of Scheduling* 27(4):363–373 published version (web search snippets confirm the abstract still reads *"assuming arbitrary tie-breaking rules"*, and `0` follow-up papers were found).

## Gate 1 Novelty Check (`2026-12-13T06:43Z`)

- `origin/main` and local `targets/`: `0` collisions (prior to claiming `cgmpp-1611.04159-spoa-no-ties`).
- `tools/novelty_grep.py 1611.04159`: `0` hits across `275` snapshot files.
- Google Search (`"For two machines, the SPoA is at least linear in n"`, `"conj:SPOA"`, `"Journal of Scheduling" "Sequential solutions in machine scheduling games" "tie-breaking"`, `"sequential price of anarchy" "unrelated" "two machines" "linear" "no ties"`): `0` follow-up proofs found.
- Coverage gap (flagged for Gate 2/3): `gh api search/code` for `1611.04159` and full S2/OpenAlex citer list + *Journal of Scheduling* 2024 PDF check.
