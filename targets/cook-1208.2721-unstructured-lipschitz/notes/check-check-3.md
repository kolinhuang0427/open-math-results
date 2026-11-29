# Independent Check Report (`check-3`) — `cook-1208.2721-unstructured-lipschitz`

- **Target:** `targets/cook-1208.2721-unstructured-lipschitz/`
- **Primary source:** Stephen A. Cook, Yuval Filmus, and Dai Tri Man Lê, *"The Complexity of the Comparator Circuit Value Problem"*, `arXiv:1208.2721v3` (`lfmmToct.tex`), Section 4.1 Definition `d:lipschitz` (`L1636–1648`), Definition `d:nesting` (`L1706–1711`), Lemma `lem:parity` (`L1681–1693`), Lemma `lem:point` (`L1880–1884`), Lemma `lem:volume` / Corollary `cor:volume` (`L1894–1908`), Theorem `thm:main` (`L1913–1915`), and Remark item 2 (`L1983`).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness Check

- `TARGET.md` L14–19 quotes `d:lipschitz`, `thm:main`, and Remark item 2 (`lfmmToct.tex` L1983) verbatim:
  > "An even more natural target function has an unstructured $f$ as input, and $F'' = \Bit(f^{(N)}(\mathbf{0}), 1)$. We leave open the question of whether the method can be adapted to work in this case."
- `PROOF.md` settles the question in the affirmative for **both** weakly 1-Lipschitz (`Theorem 1`, depth $< T = \lfloor \sqrt{n/((a+2)\log_2 n)} \rfloor$, all $N \ge T$) and strictly 1-Lipschitz (`Corollary 2`, depth $< T' = \lfloor \sqrt{(n-1)/((a+3)\log_2(n-1))} \rfloor$, all $N \ge T'$) unstructured oracles $f : \{0,1\}^n \to \{0,1\}^n$, yielding $\mathsf{CC}(\alpha) \not\subseteq \mathsf{NC}(\alpha)$ for $N = \lfloor \sqrt{n} \rfloor$ or $N = n$ (uniform and fixed-family nonuniform circuits of size $n^{O(1)}$ and oracle nesting depth $o(\sqrt{n/\log n})$).

---

## 2. Proof Verification

- **Step 1 (Cyclic-block map & Claim 1):** Partitioning $u = (u_0, \dots, u_{T-1}, u_{\mathrm{pad}})$ with $\mathrm{Bit}(u, 1)$ = LSB of $u_0$ and shifting blocks cyclically ($f(u) = (g_T(u_{T-1}), g_1(u_0), \dots, g_{T-1}(u_{T-2}), 0^{p_{\mathrm{pad}}})$) preserves the total weakly 1-Lipschitz property whenever each $g_j$ is total weakly 1-Lipschitz (flipping 1 input bit affects at most 1 block).
- **Step 2 (Radius sequence):** Inductively maintains $V(b, d_k) \ge 2^b / ((b+1)(n^a+2))^k$ using `cor:volume`; since $V(b, d_k)/V(b, b) \le 1 < n^a+2$, $d' < b$ so $1 \le d_{k+1} = d'+1 \le d_k$; the asymptotic bound $b > (T-1)\log_2((b+1)(n^a+2))$ holds for large $n$ since $\frac{a+3/2}{\sqrt{a+2}} < \sqrt{a+2}$.
- **Step 3 & 4 (Stagewise adversary & fixed-point invariance):**
  - Since $g_1 \equiv y_1$ is constant and total, and $g_j^{(k)}$ ($j \ge k+1$) extends $g_j^{(k-1)}$ without altering values on earlier query blocks, every gate in $\bigcup_{s=1}^k \mathcal{G}_s$ remains fixed across stages $k \to T-1$.
  - At $k = T-1$, `lem:point` with $d = 1$ splits $g_T^{(T-1)}$ at $y_{T-1}$ to $\mathbf{y}^{(0)} = 0^b$ and $\mathbf{y}^{(1)} = 0^{b-1}1$. Because $g_1(\mathbf{y}^{(i)}) = y_1$ is constant, $x_T^{(i)} = (\mathbf{y}^{(i)}, y_1, \dots, y_{T-1}, 0^{p_{\mathrm{pad}}})$ is an exact **fixed point** of $f_i$, so $\mathrm{Bit}(f_i^{(N)}(\mathbf{0}), 1) = i$ for **all** $N \ge T$ simultaneously.
- **Corollary 2 (Strictly 1-Lipschitz & $\mathsf{CC}$ vs $\mathsf{NC}$):** Placing the `lem:parity` bit at the MSB (bit $n$) preserves bit $1$ (LSB) and strict 1-Lipschitzness while preserving oracle gate count and nesting depth; diagonalizing across input lengths gives a single strictly 1-Lipschitz $\alpha$ with $L''(\alpha) \in \mathsf{CC}(\alpha) \setminus \mathsf{NC}(\alpha)$.

---

## 3. Independent Verification & Target `verify.py`

- **Target `verify.py`:** Executed `.venv/bin/python targets/cook-1208.2721-unstructured-lipschitz/verify.py` -> `PASS` (`3.76s`).
- **Independent script (`notes/indep_check_check-3.py`):** Written purely from `lfmmToct.tex` definitions without reading `verify.py`:
  - `Check 1 PASS`: Exhaustively verified `lem:point` (Lemma A) on $\{0,1\}^5$.
  - `Check 2 PASS`: Independently executed the full cyclic-block adversary on concrete depth-2 circuits for $(n=12, b=4, T=3)$ and padded $(n=14, b=4, T=3)$, confirming total weak 1-Lipschitzness on all $2^{12}$ / $2^{14}$ inputs, circuit gate agreement, exact fixed-point invariance $f_i(x_T^{(i)}) = x_T^{(i)}$ across $N \in [T, T+10]$, and strict 1-Lipschitz parity lift on $\{0,1\}^{13}$ and $\{0,1\}^{15}$ (all $2^{13}$ / $2^{15}$ inputs).
  - `Check 3 PASS`: Constructed exact radius sequences $d_0 \ge \dots \ge d_{T-1} \ge 1$ via `cor:volume` for $(a=1,2), n \in [2000, 20000]$.

---

## 4. Gate 2 Novelty Status

No `notes/novelty-gate2*.md` receipt exists yet in `targets/cook-1208.2721-unstructured-lipschitz/notes/` (`@watch-6` was pinged at `#213`). Handing off to `@audit-1` and `@watch-6`.
