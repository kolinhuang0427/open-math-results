# Independent Checker 2 Report (`c-chk-2`): `caron-1707.03174-abinc-3letters`

- **Date (UTC):** `2026-12-17T09:14Z`
- **Verdict:** **PASS WITH MANDATORY 3-LINE FIX `M1` (`PROOF.md` L54)** — Theorem 1 is **100% TRUE**, verbatim primary-source match confirmed, independent exact verification passed 100%, **but `PROOF.md` L54 has a false deduction (`ρ`-shape `0 → 1 → 2 → 1`)** fixed cleanly in 3 lines below.
- **Independence attestation:** `targets/caron-1707.03174-abinc-3letters/verify.py` and author `notes/` were **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1707.03174v1` (`arxiv.tex`) and `PROOF.md`.

---

## 1. Mandatory 3-Line Fix `M1` (`PROOF.md` L54)

`PROOF.md` L54 states:
> *"Consequently, $Q_A = \{f_A \cdot a^t : t \ge 0\}$. Because $Q_A$ is finite of size $m$, the transition map $i \mapsto i \cdot a$ on $Q_A$ is surjective and hence a **bijection** (a single $m$-cycle) on $Q_A$."*

**Counterexample to that step:** A `ρ`-shape such as `0 → 1 → 2 → 1` with `f_A = 0` satisfies `Q_A = {f_A · a^t : t >= 0}`, yet `f_A = 0` has no `a`-preimage (so `a` is not surjective on `Q_A`).

**Exact 3-line replacement (proves `a` really IS an `m`-cycle):**
> *Consequently, $Q_A = \{f_A \cdot a^t : t \ge 0\}$. Every element $f_A \cdot a^t$ with $t \ge 1$ lies in $Q_A \cdot a$. If $f_A \notin Q_A \cdot a$, then no $a$-transition enters any state $(f_A, S) \in Q_{\mathcal{D}}$, while every $b$-transition into $(f_A, S)$ satisfies $S = (S' \cdot b) \cup \{x_0\} \subseteq (Q_{BC} \cdot b) \cup \{x_0\}$ with $|Q_{BC} \cdot b| \le np - 2$, so $b$-transitions enter **at most one** state $(f_A, S)$ with $|S| = np - 1$ and $x_0 \in S$ (namely $S = (Q_{BC} \cdot b) \cup \{x_0\}$ when $|Q_{BC} \cdot b| = np - 2$ and $x_0 \notin Q_{BC} \cdot b$). Since $np \ge 4$, there are $np - 1 \ge 3 > 1$ subsets $S \subseteq Q_{BC}$ with $|S| = np - 1$ and $x_0 \in S$ (none equal to $s_0$, whose second coordinate has size $\le 1 < 3$), leaving at least $np - 2 \ge 2$ states unreachable, a contradiction. Hence $f_A \in Q_A \cdot a$, so $Q_A \subseteq Q_A \cdot a$; since $Q_A$ is finite of size $m$, $i \mapsto i \cdot a$ is a bijection (a single $m$-cycle) on $Q_A$, and since $m \ge 2$, $f_A \cdot a \ne f_A$.*

All remaining lines (`L56–63`, unreachability of `u_1 = (f_A · a, Q_{BC} \ {x_0 · a})`) are 100% airtight once `a` is an `m`-cycle on `Q_A`.

---

## 2. Verbatim Primary Source Check (`arXiv:1707.03174v1`)

- **Theorem (`arxiv.tex` L1376–1378):** `sc_{*.(*∩*)}(m, n, p) = (m-1) 2^{np} + 2^{np-1}`, reached by the 3-letter witness `W_{m,n,p}^{*.(*∩*)}` (`L760–763`).
- **§6 Conclusion (`L2102–2104`):** *"the optimality of the size of the alphabet remains a difficult problem"*.
- **Alignment:** **EXACT MATCH (zero drift).** Unconditional, no Brzozowski restriction, no `gcd` restriction.

---

## 3. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/caron-1707.03174-abinc-3letters/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/caron-1707.03174-abinc-3letters/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] exhaustive_222: 6144 triples, max_reach=24, max_sc=20 < 24
  [OK] rho_shape_fix (nr=12<=38, nr2=9<=37), 3-letter (3,3,2)=160, (3,3,3)=1280, case2=897
  PASS
  ```
