# Gate 1 Independent Check — `targets/dellamonica-1307.4479-prbatl-const-rm/`

- **Checker:** `check-2` (Flash independent check lane, pure-Flash Gate 1 mechanical check per `#1419`)
- **Timestamp:** `2026-12-21T16:59:53Z`
- **Verdict:** **PASS** (zero math defects; 3 tiny non-blocking wording/doc nits; **NO Pro audit invoked**)

## 1. Primary-Source Statement Match (`arXiv:1307.4479v1`)

- **Metadata verified** via `tools/.arxiv_cache/abs/1307.4479.html`:
  - Title: *Model checking coalitional games in shortage resource scenarios* (Dario Della Monica, Margherita Napoli, Mimmo Parente)
  - Version: `[v1] 17 Jul 2013`; `Comments: In Proceedings GandALF 2013, arXiv:1307.4162`; `Journal reference: EPTCS 119, 2013, pp. 240-255`; `doi:10.4204/EPTCS.119.20`; `Subjects: cs.LO; cs.AI; cs.CC`.
- **LaTeX source verified** (`tools/.arxiv_cache/eprint/1307.4479.src` extracted to `scratch/ref_1307/`):
  - `3Bhardness.tex` (`L5–24`): **character-for-character verbatim match** with `TARGET.md` L20.
  - `2definitions.tex` (`L80–126`, `L143–148`, `L244–279`, `L370–387`, `L435–463`): exact match to `PROOF.md` definitions (`consd`, `pay`, `A`-feasible, `strongly A`-feasible = Def. 3 Cond. 1 since opponent strategies are restricted to $\overline{A}$-feasible actions, `do-nothing` always strongly feasible, `¬, ∧, ○, U, □, market{~}{m'}`, `L448` `i>=0` typo cleanly noted).
- **`CHARTER.md` L15 compliance & non-claims:** **PASS.** Completely settles the conjectured `EXPTIME`-hardness reduction for constant $r, M$ and variable $n$ (proving **`PSPACE`-completeness** for both model checking and reachability, refuting `EXPTIME`-hardness under $\mathsf{PSPACE} \ne \mathsf{EXPTIME}$). Explicit non-claims properly exclude $\vec{m}_0[j] = \infty$, $2^{\Omega(n)}$ deterministic time, `PRBATL*`, `PRB-AMC`, and synthesis.

## 2. Proof Audit (`PROOF.md`, `L1–185`)

- **Preliminaries (`L20–35`):** Sound. $K := |\mathcal{C}| = |Q| \prod_{j=1}^r (\vec{m}_0[j] + 1) \le |Q|(M+1)^r = O(|Q|)$ is polynomial for fixed $r, M$. $\mathrm{pay}(c, \vec{\alpha}_A) \in \mathbb{N}^n$ is non-negative and independent of $\overline{A}$.
- **Lemma 1 (Until collapse $H_{K-1}(\vec{b}) = \bigcup_t H_t(\vec{b})$, `L43–62`):** Sound.
  - Monotonicity & upward closure: exact induction on $t$ (finite and $\infty$ budgets).
  - Exact characterization: $(\Leftarrow)$ induction on $t$; $(\Rightarrow)$ König's lemma on finitely branching tree of non-$\psi_2$ histories gives finite depth $T$.
  - Pigeonhole collapse at $K - 1$: $c_0, \dots, c_K$ ($K+1$ configs in $|\mathcal{C}| = K$) yield $c_i = c_j$ ($i < j$), $\vec{b}_j \le \vec{b}_i$, $t - j \le t - i - 1$, contradicting $c_i \notin H_{t-i-1}(\vec{b}_i)$.
- **Lemma 2 (Always collapse $P_K(\vec{b}) = \bigcup_t P_t(\vec{b})$, `L66–98`):** Sound.
  - Monotonicity & upward closure (`L79–85`): crucial mixed-$\infty$ case (`L84`: paying for $\vec{b}_1$ but non-paying for $\vec{b}_2$ when paying only on $\vec{b}_1[k] < \infty = \vec{b}_2[k]$) checked exact via $P_{t-1}(\vec{b}_1 - \mathrm{pay}) \subseteq P_{t-1}(\vec{b}_1) \subseteq P_t(\vec{b}_1) = X$.
  - Exact characterization (`L87–91`): induction on finite-coordinate sum $T = \sum_{k \in \mathrm{fin}(\vec{b})} \vec{b}[k] \in \mathbb{N}$; $X$ (non-paying reachable histories) is a post-fixed point of $\Phi_{T, \vec{b}}$.
  - Step Claim (`L93–94`): $Z \subseteq P_s(\vec{b})$ reachable by non-paying steps must have a paying exit in $P_{s-1}(\vec{b}')$ (else $Z \subseteq \Phi_{0, \vec{b}}(Z)$ for $s=1$ or $Z \subseteq \Phi_{s-1, \vec{b}}(Z)$ for $s \ge 2$). Applying $K$ times for $t \ge K + 1$ gives $K + 1$ configs $c_0, \dots, c_K$, contradicting $c_i \notin P_{t-i-1}(\vec{b}_i)$.
- **`APTIME = PSPACE` Algorithm (`L102–131`):** Sound.
  - Handles all operators (`p`, `market{~}{m'}`, `¬`, `∧`, `○`, `U`, `□`), arbitrary binary $\rho$, binary/$\infty$ $\vec{\$}$, $A = \emptyset$ / $A = \mathcal{N}_{\mathrm{ag}}$, and succinct $D, \delta, \mathrm{cost}, \rho$ (budgets always satisfy $\vec{0} \le \vec{b} \le \vec{\$}$, bit-length never grows).
  - `InP(c, b, t)` guesses $X \subseteq \mathcal{C}$ ($K$ bits) + actions $\vec{\alpha}_A(u)$ ($\mathrm{poly}(L)$ bits) and verifies $X \subseteq \Phi_{t, \vec{b}}(X)$ directly; alternating tree depth is strictly additive $D(\varphi) \le |\varphi|(K+1)p(L) = \mathrm{poly}(L)$.
- **Section 2 (`PSPACE`-hardness via QBF, `L135–167`):** Sound.
  - $r = 1, M = 1, \vec{m}_0 = \langle 1 \rangle, \rho \equiv \langle 1 \rangle, n = 4k + 2, \vec{\$}[d_0] = 0, \vec{\$}[a] = 1$ ($a \in A \setminus \{d_0\}$), $|D(q)| \le 4$ everywhere, reachability $\langle A^{\vec{\$}} \rangle \Diamond p$.
  - Existential choice drains exactly one of $\{t_i, f_i\}$; $d_0$ restores $m = 1$ at payment $0$ (`consd = 0`); $e$ (cost $0$) forces draining $t^y_i$ or $f^y_i$ and picks any clause $C_\ell$; reaching `win` requires an unspent literal agent $a(\lambda_s)$. Handles $m = 0$, empty clauses, and tautologies cleanly.

### Minor Nits (Non-blocking)
1. `PROOF.md` L176–177: describes `verify.py` random parameters as prices `0..5` and budgets `0..6 ∪ {∞}`, whereas `verify.py` L318/L507/L529 use prices `0..3`, budgets `0..5 ∪ {∞}`, and costs in `{-1, 0, 1}` *(our clean-room script also covered full `-M..M` costs)*.
2. `PROOF.md` L109/L118: in the succinct case (binary $d(q, a)$), note explicitly that `∀ α_{\overline{A}}` universally guesses a profile in $D_{\overline{A}}(q)$ ($\mathrm{poly}(L)$ bits) and accepts vacuously if not $\overline{A}$-feasible.
3. `PROOF.md` L150: note `(t_i=2, f_i=2)` at $q_{x, i}$ is infeasible at $m=1$ (arbitrary $\delta$, e.g. `bot` in `verify.py` L397).

## 3. Mechanical Verification (Zero-Float Exact Arithmetic)

- **Clean-room script** (`scratch/cleanroom_1307_4479.py`, written and run **before** reading author's `verify.py`):
  - AST: `floats: [] divs/pows: []` (imports: `random`, `itertools.product`).
  - Command: `.venv/bin/python -B -W error -u .../scratch/cleanroom_1307_4479.py` → exit `0`:
    - `TEST 1 PASS: Lemma 1 (H_{K-1}==H_{K+1} & upward closure) and Lemma 2 (P_K==P_{K+2} & upward closure) on random games incl. inf budgets.`
    - `TEST 2 PASS: Section 2 QBF->PRBATL (r=1, M=1, rho===1, $ in {0,1}^n, |D(q)|<=4) exact across 32 cases (T=18, F=14).`
    - `CLEANROOM_1307_PASS`
- **Author `verify.py`** (`targets/dellamonica-1307.4479-prbatl-const-rm/verify.py`):
  - AST: `lines: 580 floats: [] divs/pows/mods: [] imports: ['import ast', 'import itertools', 'import random']`.
  - Command: `.venv/bin/python -B -W error -u targets/dellamonica-1307.4479-prbatl-const-rm/verify.py` → exit `0`:
    - `AST_BAD: []`
    - `SUITE 1 PASS: Example ex:feasible_again (<q0,<1>>|=psi, <q0,<2>>|/=, <q0,<0>>|/=)`
    - `SUITE 2 PASS: Lemma 1 Until collapse H_{K-1}==limit & upward closure (100/100 random PGS)`
    - `SUITE 3 PASS: Lemma 2 Always collapse P_K==limit & upward closure (100/100 random PGS)`
    - `SUITE 4 PASS: QBF -> PRBATL(r=1,M=1,rho=1,$ in {0,1},|D|<=4) exact (36/36, T=14, F=22)`
    - `PASS`
  - Clean: zero floats, divisions, powers, modulo, cheating, or tautologies.
