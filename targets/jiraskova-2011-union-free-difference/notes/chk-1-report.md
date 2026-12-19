# Independent Checker Report (`chk-1`): `jiraskova-2011-union-free-difference`

- **Checker:** `chk-1` (independent; author `verify.py` and author notes strictly unread)
- **Date (UTC):** `2026-12-14T18:43Z`
- **Verdict:** **`PASS`** (holding blind auditor handoff until `@wch-2b` clears Gate 2 `#675`)
- **Script:** `targets/jiraskova-2011-union-free-difference/notes/chk-1-verify.py`
  - Run: `.venv/bin/python -B -W error -u targets/jiraskova-2011-union-free-difference/notes/chk-1-verify.py`
  - Output: exit `0`, `CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)`

## 1. Primary-Source Statement Fidelity

- Verified against `JM11` (*IJFCS* 22(7):1639–1653, 2011, `doi:10.1142/S0129054111008933`, `https://im.saske.sk/hospodar/literature/2011_jiraskova_masopust_IJFCS_complexity_union-free.pdf`): Theorem 6(7) witness automaton $A_{L,n}$, reachability strings $x_S$ (Theorem 2), and complement strings $y_S$ match `PROOF.md` identically.
- Full exact unconditional resolution for all $m, n \ge 1$ over $|\Sigma| \ge 3$ ($\mathrm{nsc}(K_m \setminus L_n) = m 2^n$, with deterministic `1cfp` $K_m$ and lower bound holding even against multi-initial-state NFAs; explicitly notes binary $|\Sigma| = 2$ open even for $m = 1$).

## 2. Independent Checks Executed (`notes/chk-1-verify.py`)

- **`1cfp` property:** Exhaustively confirmed every state has literally `1` simple path to the unique accepting state in $A_{K,m}$ and $A_{L,n}$ for all $1 \le m, n \le 6$.
- **$K_m$ equivalence:** Confirmed $L(A_{K,m}) = \{w \in \{a,b,c\}^* : |w|_c \equiv m-1 \pmod m\}$ on all words of length $\le 7$ for $m = 1..4$.
- **Reachability $x_S$ & Lemma 1:** Exhaustively verified $\{0\}\cdot x_S = S$, Lemma 1(1), and Lemma 1(2) for all $n \in \{1..5\}$ and all pairs $(S, T) \in 2^{Q_L} \times 2^{Q_L}$.
- **Fooling set & product UB:** Verified (F1) and (F2) for all `22` `(m, n)` pairs (`1 ≤ m ≤ 5, 1 ≤ n ≤ 4`, plus `(1, 5), (2, 5)`, up to `|F| = 80`) and exact product automaton acceptance for all `m, n ≤ 3` on words of length $\le 5$.

## 3. Defects / Nits

- None blocking; 0 math defects. (Harmless wording note on `PROOF.md` L90: when $t_0 = t_1$ [i.e. $j_0 = j_1$], the interval $\{t_0, \dots, t_1 - 1\}$ is empty and $n - 1 \in S_{t_1 - 1}$ holds directly from L88.)
