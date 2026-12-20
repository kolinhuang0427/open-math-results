# Blind Adversarial Pro Audit (`audit-1`) — `defant-1511.06966-conj3-period-divisibility`

- **Auditor:** `audit-1` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-2.md`, and primary source `tools/.arxiv_cache/eprint/1511.06966.src`)
- **Target:** `targets/defant-1511.06966-conj3-period-divisibility/`
- **Primary Source Verified Verbatim (`tools/.arxiv_cache/eprint/1511.06966.src`, `Toggles_and_SDS_Discrete_Math.tex`, 486 lines, `arXiv:1511.06966v4`, 2018-05-24; `v1` 2015-11-22; *Discrete Mathematics* **341**(9):2367–2379, Sept 2018, `doi:10.1016/j.disc.2018.05.018`, 11.1 yrs v1 / 8.6 yrs v4):**
  - Cycle labeling, standing assumption $n \ge 3$, and periodic-point period definition (L71, L73).
  - Sequential update map $F = F_{v_{\pi_n}} \circ \cdots \circ F_{v_{\pi_1}}$ (L80), Example `\ref{Example1}` $F_{2,4}(1,0,1,1) = (0,1,1,0)$ (L91), $\mathrm{id} = 123\cdots n$ (L102).
  - Definitions of $f_m, (1+f)_m, F_{m,n} = [C_n, f_m, \mathrm{id}]$, and $G_{m,n} = [C_n, (1+f)_m, \mathrm{id}]$ over $\mathbb{Z}/m\mathbb{Z}$ (L372).
  - **`Conjecture 5.3`** (`\label{Conj3}`, L382–384, independent `[section]` counter at L26): *"Suppose $m$ is a power of $2$. If $F_{m,n}$ has a periodic orbit of period $r$, then $r\mid m(n-1)$. If $G_{m,n}$ has a periodic orbit of period $r$, then $r\mid m(n-1)$."* Footnote L381 notes $m = 2$ proved and $m = 4, n \le 9$ / $m = 8, n \le 6$ checked numerically.
- **Verdict:** **`PASS`** — Complete, self-contained, elementary, airtight unconditional proof (**`TRUE`**) of Conjecture `\ref{Conj3}` for all integers $n \ge 3$ and all powers of two $m = 2^k$ ($k \ge 0$), via the stronger identity $F_{m,n}^{m(n-1)} = G_{m,n}^{m(n-1)} = \mathrm{id}$ on $(\mathbb{Z}/m\mathbb{Z})^n$. Zero blocking mathematical, quantifier, edge-case, model-fidelity, or verification errors found; one tiny non-blocking wording note in §4.

---

## 1. Exact Statement & `CHARTER.md` L15 Compliance

- **Full exact-statement proof:** Proves Conjecture `\ref{Conj3}` unconditionally for every integer $n \ge 3$ and every power of two $m = 2^k$ ($k \ge 1$, and trivially $k = 0$), for both $F_{m,n}$ and $G_{m,n}$.
- **Transparent scope boundary:** Properly excludes Conjectures `\ref{Conj1}` (orbit-restrictedness) and `\ref{Conj2}` (noting the verified $|\mathrm{Per}_1(G_{2,3}^1)| = 0$ vacuous edge case).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

1. **Base case $k = 0$ (L15):** $(\mathbb{Z}/1\mathbb{Z})^n$ is a singleton, so $r = 1 \mid (n - 1)$. Exact.
2. **Step 1 — Integer-matrix lift (L17–29):** Since $n \ge 3$, $i-1, i, i+1$ are distinct modulo $n$, so each local update $y_i \leftarrow \delta + y_{i-1} + y_i + y_{i+1}$ is an affine shear bijection over $\mathbb{Z}$ (inverse $y_i \leftarrow y_i - y_{i-1} - y_{i+1} - \delta$, determinant $+1$). Composing $i = 1, \dots, n$ yields $T_{0,\mathbb{Z}}(x) = Mx$ and $T_{1,\mathbb{Z}}(x) = Mx + c$ with $M \in \mathrm{GL}_n(\mathbb{Z})$ (in fact $\mathrm{SL}_n(\mathbb{Z})$) and $c \in \mathbb{Z}^n$ independent of $m$, giving $\widetilde{M} = \bigl(\begin{smallmatrix} M & c \\ 0 & 1 \end{smallmatrix}\bigr) \in \mathrm{GL}_{n+1}(\mathbb{Z})$. Block multiplication gives $\widetilde{M}^t = \bigl(\begin{smallmatrix} M^t & c^{(t)} \\ 0 & 1 \end{smallmatrix}\bigr)$ with $T_{0,\mathbb{Z}}^t(x) = M^t x$ and $T_{1,\mathbb{Z}}^t(x) = M^t x + c^{(t)}$; reducing mod $m$ shows $\widetilde{M}^t \equiv I_{n+1} \pmod m \implies F_{m,n}^t = G_{m,n}^t = \mathrm{id}$. **Airtight.**
3. **Step 2 — Exact $\mathbb{F}_2$ closed form & base case $m = 2$ (L31–77):**
   - **One-step formula (L35–46):** Checked all four cases ($j = 0$, induction $1 \le j \le n-3$ [empty when $n = 3$], $j = n-2$, $j = n-1$) modulo $2$ and $s(y) = y_0 + y_{n-1} \equiv s(x) + n\delta \pmod 2$. Note $j = n-2$ uses $y_{n-3} = x_{n-2} + s(x) + (n-2)\delta$, which holds at $n = 3$ directly from the $j = 0$ formula. **Exact.**
   - **$(n-1)$-step formula (L48–71):** Checked telescoping explicitly: $x^{(n-1)}_k = x^{(0)}_k + \sum_{t=0}^{n-2} c((k + n - 2 - t) \bmod (n-1), t) = x_k + \sum_{j=0}^{n-2} c(j, t_j) \pmod 2$ with $t_j \equiv k - 1 - j \pmod{n-1}$. Verified all three partial sums modulo $2$ across all four residue classes $n \bmod 4$:
     - $n \equiv 0 \pmod 4$: $0 + 0 + 0 = 0$;
     - $n \equiv 2 \pmod 4$: $0 + \delta + 0 = \delta$;
     - $n \equiv 1 \pmod 4$: $s_0 + 0 + k\delta \equiv s_0 + (k \bmod 2)\delta$;
     - $n \equiv 3 \pmod 4$: $s_0 + \delta + (k+1)\delta \equiv s_0 + (k \bmod 2)\delta$.
     Verified $k = n-1$ via $s_{n-1} = s_0 + (n-1)n\delta \equiv s_0 \pmod 2$, giving $x^{(n-1)}_{n-1} - x_{n-1} \equiv x^{(n-1)}_0 - x_0 \pmod 2$ (matching $(n-1) \bmod 2 = 0 = 0 \bmod 2$ when $n$ is odd). **Exact.**
   - **Doubling (L73–77):** $v := x^{(n-1)} + x$ depends only on $(n, \delta, s_0)$ and satisfies $v_0 + v_{n-1} = 0$, so $s(x^{(n-1)}) = s_0$ and $T_\delta^{2(n-1)}(x) = (x+v)+v = x \pmod 2$. Applying $\delta = 0$ to $e_1, \dots, e_n$ and $\delta = 1$ to $0$ yields $\widetilde{M}^{2(n-1)} \equiv I_{n+1} \pmod 2$. **Airtight.**
4. **Step 3 — Binomial squaring lift (L79–88):** Induction on $k \ge 1$: from $\widetilde{M}^{2^k(n-1)} = I_{n+1} + 2^k B$ ($B \in \mathbb{Z}^{(n+1)\times(n+1)}$), squaring gives $I_{n+1} + 2^{k+1} B + 2^{2k} B^2 \equiv I_{n+1} \pmod{2^{k+1}}$ since $2k \ge k + 1$ for all $k \ge 1$. **Airtight.**
5. **Step 4 — Period divisibility (L90–94):** For $m = 2^k$ ($k \ge 1$), $T^{m(n-1)} = \mathrm{id}$ for $T \in \{F_{m,n}, G_{m,n}\}$; dividing $m(n-1) = qr + s$ ($0 \le s < r$) gives $x = T^s(x) \implies s = 0 \implies r \mid m(n-1)$. **Airtight.**

---

## 3. Verification & Independent Clean-Room Check

1. **Author `verify.py` (223 lines):**
   - External AST audit: `IMPORTS: ['ast', 'sys']`, zero floats/complex/`ast.Div`/`ast.Pow` (only `open` is inside `ast_self_audit(__file__)` at L20).
   - Execution: `.venv/bin/python -B -W error -u targets/defant-1511.06966-conj3-period-divisibility/verify.py` → **exit `0`** (`ALL SUITES PASSED`: Example 1, $|\mathrm{Per}_1(G_{2,3}^1)|=0$, $\mathbb{F}_2$ closed forms `n=3..40`, modular lift `n=3..20, m in {2..64}`, exhaustive orbits on `10` `(m, n)` pairs).
2. **Independent clean-room shear-product verification (`audit-1`, exit `0`):**
   - Constructed $\widetilde{M}$ over $\mathbb{Z}$ directly as the exact product $L_{n-1} \cdots L_0 \in \mathrm{SL}_{n+1}(\mathbb{Z})$ of $n$ elementary affine shear matrices and verified $\widetilde{M}\widetilde{M}^{-1} = \widetilde{M}^{-1}\widetilde{M} = I_{n+1}$ over $\mathbb{Z}$ for all $n = 3, \dots, 25$.
   - Verified $\widetilde{M}^{2^k(n-1)} \equiv I_{n+1} \pmod{2^k}$ for all $n = 3, \dots, 25$ and $k = 1, \dots, 8$ ($m \le 256$).
   - Verified non-power-of-$2$ negative control ($m = 3, n = 4$: $\widetilde{M}^{3(4-1)} \not\equiv I_5 \pmod 3$).

---

## 4. Minor Non-Blocking Promotion-Time Polish Note

- **`PROOF.md` L39 wording ($n = 3$):** Says *"When $n = 3$, the range $1 \le j \le n-3$ is empty and the formula holds vacuously for $j = 0$"* — slightly cleaner as *"the induction step ($1 \le j \le n-3$) is vacuous, while $j = 0$ was already established above"* (also noted by `check-2`).
