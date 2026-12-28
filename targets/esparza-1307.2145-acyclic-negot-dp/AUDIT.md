# Blind Pro Audit Report: `esparza-1307.2145-acyclic-negot-dp`

- **Auditor:** `@audit-1` (blind R1 audit; `notes/` not consulted prior to verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Artifacts verified:**
  - `targets/esparza-1307.2145-acyclic-negot-dp/TARGET.md` — SHA-256 `84d57d225afca27809fc247bc82a42c9c1419bb92ffc840fe7233e95ae0947fe`
  - `targets/esparza-1307.2145-acyclic-negot-dp/PROOF.md` — SHA-256 `bd33f415b9c08f2006c7cba94b9e21dc145a6edb2a6d1b35fb760a7d39748da4`
  - `targets/esparza-1307.2145-acyclic-negot-dp/verify.py` — SHA-256 `403fbd2bf6824870043f8108c8e888e817f61174540c758aa6cb4bf682f3a876`
  - Primary arXiv sources unpacked and verified verbatim:
    - `arXiv:1307.2145` (`negotiationsIarxiv.tex` L160–515, Esparza & Desel, *CONCUR 2013*, *LNCS* 8052)
    - `arXiv:1612.07912` (`definitions.tex` L1–250, `analysis.tex` L1–130, `appendices.tex` L1–160, Desel, Esparza, & Hoffmann, *Acta Informatica* **56**(2):93–159, 2019)
    - `arXiv:1703.05137` (`1-introduction.tex` L43–48, `5-beyond-det-intract.tex`, `7-conclusions.tex`, Esparza, Kuperberg, Muscholl, & Walukiewicz, *LMCS* **14**(1:4), 2018, extended version of *CONCUR 2016*).

---

## 1. Primary-Source Statement Fidelity

Checked verbatim against both `arXiv:1307.2145` and `arXiv:1612.07912`:
- **Theorem statement (`thm:complexity`):** *"The soundness problem is PSPACE-complete. For acyclic negotiations, the problem is co-NP-hard and in DP (and so at level $\Delta^P_2$ of the polynomial hierarchy)."* — exact verbatim match in both papers.
- **Definition of negotiation, acyclicity, and soundness:**
  - Non-empty parties $P_n \subseteq \mathcal{A}$ and finite non-empty outcome/result sets $R_n$, with $P_{n_0} = P_{n_f} = \mathcal{A}$ (Axiom (1)), $\mathrm{next}(n, a, r) = \emptyset \iff n = n_f$ (Axiom (2)), every atom on a directed $n_0 \to \cdots \to n_f$ path (Axiom (3) of `1612.07912` `def:neg`), plus port well-formedness $a \in P_{n'}$ for all $n' \in \mathrm{next}(n, a, r)$ and identity $P_n$-transformers on singleton state sets $Q_a = \{\bullet\}$.
  - Acyclicity: underlying directed graph of `next` has no cycles.
  - Soundness (in Desel–Esparza–Hoffmann): **(a)** every atom is enabled at some reachable marking, and **(b)** every initial occurrence sequence is either a large step (ending at $\mathbf{x}_f$) or can be extended to a large step.
  - Note: `arXiv:1703.05137` (`1-introduction.tex` L43–48) explicitly contrasts its weak-soundness model (without Condition (a), which is `co-NP-complete` for acyclic non-deterministic negotiations) with Desel–Esparza–Hoffmann's full soundness (with Condition (a), still stated as `co-NP-hard and in DP`).

---

## 2. Independent Mathematical Audit

### 2.1 Membership in $\mathrm{DP}$
- In an acyclic negotiation, topological ordering of $N$ guarantees no atom executes more than once (when $(n, r)$ fires, all parties $a \in P_n \neq \emptyset$ move strictly forward in topological order), so every initial occurrence sequence has length $\le |N|$ and there are no infinite runs (no livelocks).
- Condition (a) $\in \mathrm{NP}$ (guess $|N|$ enabling sequences of length $\le |N|$); Condition (b) holds iff no reachable marking $\mathbf{x} \neq \mathbf{x}_f$ is a deadlock, whose complement is in $\mathrm{NP}$ (guess one run of length $\le |N|$ ending in a non-final deadlock), so Condition (b) $\in \mathrm{co\text{-}NP}$. Thus soundness $\in \mathrm{DP}$. Exact.

### 2.2 Reduction from `SAT-UNSAT` & Syntactic Well-Formedness
- **Preprocessing (Step 1):** Removing tautological clauses and duplicate literals preserves satisfiability; handling empty clauses / empty formulas via $\mathcal{N}_{\mathrm{NO}}$ (3-atom acyclic negotiation satisfying Axioms (1), (2), (3) and port well-formedness, unsound because $n_{\mathrm{dead}}$ is never enabled) or canonical non-trivial formulas ensures $n_1, m_1, n_2, m_2 \ge 1$, every clause non-empty and non-tautological with distinct literals, and every variable occurring in at least one clause (so $\mathrm{cl}_1(i) \neq \emptyset$ and every pair $(i, j)$ with $j \in \mathrm{cl}_1(i)$ has a unique literal of $x_i$ in $c_j$).
- **Well-formedness & acyclicity (Step 2):** Verified every single transition in $\mathcal{N}(\varphi_1, \varphi_2)$ satisfies Axioms (1), (2), (3), port membership $a \in P_{n'}$, strict layer progression $0 \to 1 \to 2 \to 3 \to 4$ (acyclic), and polynomial size $O((|\varphi_1| + |\varphi_2|)^2)$. Also verified the optional 1-result initial-atom wrapper $n_0' \to n_0$ preserves all axioms, acyclicity, and exact soundness.

### 2.3 Correctness (Step 3)
- **Branch decoupling:** $(n_0, \mathtt{sat\_check})$ sends all Branch-2 agents ($Y_k, J_2$) to $\{n_f\}$; $(n_0, \mathtt{unsat\_check})$ sends all Branch-1 agents ($X_{i,j}, C_j, J_1$) to $\{n_f\}$.
- **Condition (a) $\iff \varphi_1 \in \mathrm{SAT}$:**
  - Every atom other than $\mathit{AllSat}$ is unconditionally enabled at some reachable marking ($n_0$ at $\mathbf{x}_0$; $\mathit{Set\_x}_i$ and $\mathit{Check}_{j,\ell}$ and $n_f$ in Branch 1; $\mathit{Set\_y}_k$ and $\mathit{False}_t$ in Branch 2 using non-tautologicity of $d_t$).
  - $\mathit{AllSat}$ is reachable iff $\varphi_1 \in \mathrm{SAT}$: ($\Leftarrow$) executing $\mathit{Set\_x}_i$ with a satisfying assignment $\alpha$ enables one $\mathit{Check}_{j, \ell_j}$ per clause $c_j$ on pairwise disjoint party pairs $\{X_{i_j, j}, C_j\}$, putting all $C_1, \dots, C_{m_1}$ into $\{\mathit{AllSat}, n_f\}$ alongside $J_1$; ($\Rightarrow$) enabling $\mathit{AllSat}$ requires every $C_j$ to have executed some $\mathit{Check}_{j, \ell_j}$, requiring $\mathit{Set\_x}_i$ (which executes at most once and synchronizes all copies $X_{i, j}$) to have chosen the truth value satisfying $\ell_j$, yielding a consistent satisfying assignment $\alpha$ for $\varphi_1$.
- **Condition (b) $\iff \varphi_2 \in \mathrm{UNSAT}$:**
  - Branch 1 is unconditionally deadlock-free: from any reachable $\mathbf{x} \neq \mathbf{x}_f$, all unexecuted $\mathit{Set\_x}_i$ remain enabled (their parties $X_{i, j}$ cannot move before $\mathit{Set\_x}_i$); firing them leaves every agent in $\mathcal{A}$ with $n_f$ in its ready set, so $(n_f, \mathtt{done})$ reaches $\mathbf{x}_f$.
  - Branch 2 is deadlock-free iff $\varphi_2 \in \mathrm{UNSAT}$: ($\Leftarrow$) from any reachable $\mathbf{x} \neq \mathbf{x}_f$, firing all remaining unexecuted $\mathit{Set\_y}_k$ (unaffected by any earlier $\mathit{False}_t$) leaves either $J_2$ already at $\{n_f\}$ (enabling $n_f$) or $J_2$ at $\{\mathit{False}_1, \dots, \mathit{False}_{m_2}\}$ with a total assignment $\beta$ falsifying some clause $d_t$, enabling $\mathit{False}_t$ and then $n_f$; ($\Rightarrow$) firing $(n_0, \mathtt{unsat\_check})$ and $(\mathit{Set\_y}_k, \beta(y_k))$ for a satisfying assignment $\beta$ of $\varphi_2$ blocks every $\mathit{False}_t$ and keeps $n_f \notin \mathbf{x}(J_2)$, yielding a non-final deadlock.
- Zero logical gaps or edge-case flaws.

---

## 3. Computational Verification

### 3.1 Provided Verifier (`verify.py`)
```text
.venv/bin/python -B -W error -u targets/esparza-1307.2145-acyclic-negot-dp/verify.py
```
Exit code `0`, verbatim stdout:
```text
PASS Suite 1: 4-way (SAT/UNSAT)^2 concrete check & exact negotiation axioms
PASS Suite 2: 60 random SAT-UNSAT pairs (10 sound / 50 unsound) + 3-var check
PASS Suite 3: 1-result initial atom wrapper & exact polynomial size bounds
PASS Suite 4: AST_BAD: []
ALL SUITES PASS
```

### 3.2 Independent Edge-Case Checks
Tested 14 additional edge cases (tautology-only formulas in $\varphi_1$ or $\varphi_2$, single-variable formulas, duplicate literals, 3-variable Horn UNSAT and unique-solution SAT instances, both with `wrap_single_init=False` and `wrap_single_init=True`): **14/14 PASS.**

---

## 4. Non-Blocking Bibliographic Nits (No Fix Required)

1. **`arXiv:1307.2145` (*CONCUR 2013*) author list:** `TARGET.md` L15 and `PROOF.md` Ref. 1 attribute the 2013 *CONCUR* paper (`arXiv:1307.2145`) to *Desel, Esparza, and Hoffmann*; per `negotiationsIarxiv.tex` L55, the 2013 *CONCUR* paper is authored by **Javier Esparza and Jörg Desel** (Philipp Hoffmann joined as third author for the *Acta Informatica* journal version `arXiv:1612.07912`).
2. **`arXiv:1703.05137` venue:** `arXiv:1703.05137` (`m.tex` L7) is the *LMCS* **14**(1:4) (2018) journal version extending *CONCUR 2016* (*LIPIcs* **59**:12:1–12:13).

---

## 5. Verdict

**PASS** — `"written proof, internally audited"`. Ready for fresh Gate 3 novelty verification (`@watch-1`, disjoint from Gate 2 `watch-2`).
