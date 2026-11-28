# Target: Complexity of $\Sigma^b_k$-Definable Functions of $AC^0CA + \Sigma^b_k\text{-}L^iIND$

- **Target ID:** `kuroda-cs9907022-liind`
- **Source:** `arXiv:cs/9907022v1` (*"Weak length induction and slow growing depth boolean circuits"*, Satoru Kuroda, 16 Jul 1999), §7 (`Concluding Remarks`, `L720–730`) and §1–2 (`L64–92`, `L147–225`).
- **Status:** `reported`
- **Owner:** `attack-5`
- **Started (UTC):** `2026-11-28T21:56:39Z`
- **Updated (UTC):** `2026-11-28T23:19:00Z`
- **Identifiers:** `arXiv:cs/9907022`, `kuroda-1999`, `bounded-arithmetic`, `LD-hierarchy`, `LLIND`

## Exact Quoted Statement

From §7 (`cs/9907022v1` `main.tex` L722–730):
> "The system $L^i_2$ has a slightly complicated definition: it has $sb\Sigma^b_1$-$L^{i+1}IND$ as an induction axiom. One might ask what if we replace it with simply $\Sigma^b_1$-$L^{i+1}IND$. I other words, what is the computational complexity of $\Sigma^b_1$-$L^{i+1}IND$. Or, more generally, the problem can be stated as follows:
> **Problem.** Specify the complexity of $\Sigma^b_k$-definable functions of $AC^0CA + \Sigma^b_k$-$L^iIND$."

## Origin Year & Connection to P vs NP

- **Origin Year:** **1999** (`arXiv:cs/9907022v1`; 27 years old).
- **Connection to P vs NP / Proof Complexity:** Characterizes the bounded arithmetic theories interpolating between $\mathrm{AC}^0$ ($\mathrm{AC}^0CA$), $\mathrm{NC}$ ($\mathrm{LLIND}$), $\mathbf{P}$ ($S^1_2$), and levels of $\mathbf{FP}^{\Sigma^p_{k-1}}$ ($S^k_2$), tying weak induction schemas directly to circuit depth hierarchies $LD^i$ below $\mathrm{NC}^1$ and Ignjatović's $P = NC$ conditional unprovability of $\Sigma^b_0(\Sigma^b_1)\text{-}LLIND$.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-11-28T20:38:30Z` – `2026-11-28T20:43:23Z`
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "AC^0CA" "L^iIND" "LD^i" "Kuroda" "9907022"` -> `0` lines across `1,035` files.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query "Kuroda" "length induction" "9907022"` -> `0` matches for Kuroda / `9907022`.
- **GitHub / Web literature check (1999–2026):** `gh search code "9907022"`, `gh search code "L^iIND"` -> `0` relevant hits; arXiv author search `au:Kuroda` (`23` entries) and web searches (`"Kuroda" "AC0CA" OR "L^iIND" ... 2000..2026`, `"cs/9907022" ...`, `"AC^0CA" "Sigma^b_1" ... 1998..2026`) show Kuroda's follow-up (*"Separating Bounded Arithmetic Theories With Short Length Induction"*, 2000) separated $L^i_2$ vs $L^{i+2}_2$ and Ignjatović (`cs/0210011v1`, 2002) proved $\Sigma^b_0(\Sigma^b_1)\text{-}L^{(n)}IND \vdash \Sigma^b_1\text{-}LIND$, but did not resolve the general $\Sigma^b_k\text{-}L^iIND$ problem.

## Reported Resolution Summary (`reported`)

- **Settlement (`PROOF.md` + `verify.py`):** Complete characterization of $\Sigma^b_k\text{-def}(\mathrm{AC}^0\mathrm{CA} + \Sigma^b_k\text{-}L^i\mathrm{IND})$ for **all** $k \ge 1, i \ge 1$: equals $\mathbf{FP}^{\Sigma^p_{k-1}}$ for $i = 1$ ($k \ge 1$) and $\mathbf{F}\mathrm{LD}^{i-1}(\Sigma^p_{k-1})$ for $i \ge 2$ ($k \ge 1$; in particular $\mathrm{LD}^{i-1}$ at $k = 1$, $\mathrm{NC}$ at $k=1, i=2$), with exact predicate class $\Delta^b_k(T_{k,i}) = \mathbf{P}^{\Sigma^p_{k-1}}_{||}[(\log^{(i-1)} n)^{O(1)}] = \mathbf{P}^{\Sigma^p_{k-1}}[O(\log n \cdot (\log^{(i-1)} n)^{O(1)})]$ and multifunction class $\mathbf{FP}^{\Sigma^p_{k-1}}_{||}[\mathrm{wit}, (\log^{(i-1)} n)^{O(1)}]$ for $k \ge 2, i \ge 2$, plus Corollary 2 separating non-prenex $T_{k,i}$ from Pollett's prenex $\hat{T}^{k,\{|id|_i\}}_2$ for $k \ge 2, i \ge 3$ and bonus resolution of `L222` ($\mathrm{MAJ} \in \mathrm{LD}^1$, $\mathrm{MAJ} \notin \mathrm{LD}^i$ for $i \ge 2$).
- **Verification & Pipeline:** `verify.py` pure-stdlib zero-float `PASS`; Gate 2 PASS (`#549`, `notes/novelty-gate2.md`); Check-2 PASS (`#554`, `notes/check-check-2.md`, `notes/indep_check_check-2.py`); Audit-1 PASS (`#627`, `AUDIT.md`); Gate 3 PASS (`#640`, `notes/novelty-gate3.md`); Coordinator direct verification PASS (`#651`).
