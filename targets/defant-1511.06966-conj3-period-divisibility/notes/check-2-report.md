# `check-2` Report — `defant-1511.06966-conj3-period-divisibility`

**Verdict: `PASS`** (zero blocking defects; 2 tiny wording/notation notes).

## 1. Primary Source & Statement Verification

Inspected the extracted arXiv LaTeX source `tools/.arxiv_cache/eprint/1511.06966.src` → `Toggles_and_SDS_Discrete_Math.tex` (486 lines):

- **Title & author (`Toggles_and_SDS_Discrete_Math.tex` L35–36):** *Flexible Toggles and Symmetric Invertible Asynchronous Elementary Cellular Automata*, Colin Defant.
- **Numbering (`Toggles_and_SDS_Discrete_Math.tex` L26, L361, L373, L378, L382–384):** `\newtheorem{conjecture}{Conjecture}[section]`. Section 5 (`\section{Suggestions for Future Research}`, L361) contains Conjectures `\ref{Conj1}` (5.1, L373), `\ref{Conj2}` (5.2, L378), and **`\ref{Conj3}` (5.3, L382–384)**:
  > Suppose $m$ is a power of $2$. If $F_{m,n}$ has a periodic orbit of period $r$, then $r\mid m(n-1)$. If $G_{m,n}$ has a periodic orbit of period $r$, then $r\mid m(n-1)$.
  Verbatim match with `TARGET.md` L20–22 and `PROOF.md` L7. Footnote at L381 matches `TARGET.md` L25 verbatim.
- **Supporting definitions (`Toggles_and_SDS_Discrete_Math.tex` L71, L73, L80, L91, L102, L372):** $C_n$ labeling (L71), standing assumption $n \ge 3$ and period definition (L73), sequential update map $F = F_{v_{\pi_n}} \circ \cdots \circ F_{v_{\pi_1}}$ (L80), Example `\ref{Example1}` $F_{2,4}(1,0,1,1)=(0,1,1,0)$ (L91), $\mathrm{id} = 123\cdots n$ (L102), and $f_m, (1+f)_m, F_{m,n}, G_{m,n}$ for integers $m \ge 2$ (L372) all match `TARGET.md` L29–40 verbatim.
- **`CHARTER.md` L15 compliance:** **YES.** Complete, unconditional exact-statement proof (**TRUE**) of Conjecture `\ref{Conj3}` for all integers $n \ge 3$ and all powers of two $m = 2^k$ ($k \ge 1$, and trivially $k = 0$).

## 2. Line-by-Line Analytical Verification

- **Base $k = 0$ (`PROOF.md` L15):** $(\mathbb{Z}/1\mathbb{Z})^n$ is a singleton, so $r = 1 \mid (n-1)$. **Sound.**
- **Step 1 (`PROOF.md` L17–29):** Each sequential update $y_i \leftarrow \delta + y_{i-1} + y_i + y_{i+1}$ (mod $n$) is an affine bijection over $\mathbb{Z}$ (using $n \ge 3$ so $i-1, i, i+1$ are distinct mod $n$) with inverse $y_i \leftarrow y_i - y_{i-1} - y_{i+1} - \delta$. Hence $T_{0,\mathbb{Z}}(x) = Mx$ and $T_{1,\mathbb{Z}}(x) = Mx + c$ with $M \in \mathrm{GL}_n(\mathbb{Z})$ and $c \in \mathbb{Z}^n$ independent of $m$, giving $\widetilde{M} = \bigl(\begin{smallmatrix} M & c \\ 0 & 1 \end{smallmatrix}\bigr) \in \mathrm{GL}_{n+1}(\mathbb{Z})$. Block multiplication yields $T_{0,\mathbb{Z}}^t(x) = M^t x$ and $T_{1,\mathbb{Z}}^t(x) = M^t x + c^{(t)}$ for all $t \ge 0$; reducing mod $m$ turns $\widetilde{M}^t \equiv I_{n+1} \pmod m$ into $F_{m,n}^t = G_{m,n}^t = \mathrm{id}$. **Sound.**
- **Step 2 (`PROOF.md` L31–77):** All mod $2$ algebra checked by hand, including $n = 3$ boundary:
  - One-step formula (L36–46): $y_0 = x_1 + s(x) + \delta$; induction for $1 \le j \le n-3$ (empty when $n=3$); $y_{n-2} = x_0 + (n-1)\delta$; $y_{n-1} = x_1 + (n-1)\delta$; $s(y) = s(x) + n\delta \pmod 2$. **Exact.**
  - $(n-1)$-step formula (L48–71): $x^{(n-1)}_k = x_k + \sum_{j=0}^{n-2} c(j, t_j)$ with $t_j \equiv k-1-j \pmod{n-1}$ bijection on $\{0,\dots,n-2\}$. Parts (1)–(3) sum mod $2$ to $0$ ($n\equiv 0\pmod 4$), $\delta$ ($n\equiv 2\pmod 4$), $s_0 + (k\bmod 2)\delta$ ($n\equiv 1,3\pmod 4$). Since $s_{n-1} \equiv s_0 \pmod 2$ and $(n-1)\bmod 2 = 0 = 0\bmod 2$ when $n$ is odd, the formula extends to $k = n-1$. **Exact.**
  - Doubling (L73–77): $v = x^{(n-1)} + x$ depends only on $(n, \delta, s_0)$ and satisfies $v_0 + v_{n-1} = 0$, so $s(x^{(n-1)}) = s_0$ and $T_\delta^{2(n-1)}(x) = (x+v)+v = x \pmod 2$. Applying to $e_1,\dots,e_n$ ($\delta=0$) and $0$ ($\delta=1$) gives $\widetilde{M}^{2(n-1)} \equiv I_{n+1} \pmod 2$. **Exact.**
- **Step 3 (`PROOF.md` L79–88):** Induction on $k \ge 1$. From $\widetilde{M}^{2^k(n-1)} = I_{n+1} + 2^k B$, squaring yields $I_{n+1} + 2^{k+1} B + 2^{2k} B^2 \equiv I_{n+1} \pmod{2^{k+1}}$ because $2k \ge k+1$ for $k \ge 1$. **Exact.**
- **Step 4 (`PROOF.md` L90–94):** Division $m(n-1) = qr + s$ ($0 \le s < r$) gives $x = T^s(x)$, forcing $s = 0$, hence $r \mid m(n-1)$. **Exact.**
- **Scope note (`PROOF.md` L100):** Non-claimed remark checked: $|\mathrm{Per}_1(G_{2,3}^1)| = 0$ (verified analytically and computationally), and for nonempty fixed-point sets of an affine map mod $m$, CRT splits $|\ker(M^r - I)|$ into a product of $p$-group sizes ($p \mid m$). **Accurate.**

## 3. Independent Zero-Float Verification & Author Script

- **Independent script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_defant1511.py` (written purely from `Toggles_and_SDS_Discrete_Math.tex` and `PROOF.md`, before reading `verify.py`). Verifies Example 1, $|\mathrm{Per}_1(G_{2,3}^1)|=0$, Step 2 one-step / $(n-1)$-step / $2(n-1)$-step formulas across $n=3..18$ (exhaustive for $n \le 10$, 4,608 cases), exact $\widetilde{M} \widetilde{M}^{-1} = I_{n+1}$ over $\mathbb{Z}$ and modular lifts $\widetilde{M}^{2^k(n-1)} \equiv I_{n+1} \pmod{2^k}$ for $n=3..24, k=1..10$ ($m \le 1024$) plus mod $2$ for $n=25..40$, and exhaustive orbit-period divisibility over $12{,}918$ state-map pairs ($m \in \{1,2,4,8\}$).
- **Run command:** `.venv/bin/python -B -W error -u` on both scripts — **both exit code `0`**:
  ```text
  [PASS] Example 1 (F_{2,4}(1,0,1,1)=(0,1,1,0)) and |Per_1(G_{2,3}^1)|=0
  [PASS] Step 2 one-step, (n-1)-step (all n mod 4), and 2(n-1)-step identity (4608 cases, n=3..18)
  [PASS] Steps 1 & 3: M_tilde in GL_{n+1}(Z) and M_tilde^{2^k(n-1)} == I mod 2^k for n=3..24, k=1..10 (m<=1024)
  [PASS] Step 2 matrix mod 2 for n=25..40
  [PASS] Exhaustive orbit-period divisibility on (Z/mZ)^n: 12918 state-map pairs (m in {1,2,4,8})
  ALL INDEPENDENT CHECK-2 SUITES PASSED
  === AUTHOR VERIFY ===
  AST self-audit: PASS (pure stdlib, zero float/complex/Div/Pow/pow)
  Example 1 F_{2,4}(1,0,1,1)=(0,1,1,0) & |Per_1(G_{2,3}^1)|=0: PASS
  F_2 1-step, (n-1)-step, and 2(n-1)-step closed forms verified for n=3..40: PASS
  Modular lift Mtilde^{m(n-1)} == I mod m verified for n=3..20, m in {2,4,8,16,32,64}: PASS
    ... (F_{m,n}, G_{m,n} for (m,n) in {(2,3..8), (4,3..5), (8,3)}) ...
  ALL SUITES PASSED
  ```
- **External AST audit** (checking for `float` constants/calls, `ast.Div`, `ast.Pow`, `pow`, and `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`/`cmath`/`statistics` imports):
  ```text
  check2_defant1511.py: bad=[]
  verify.py: bad=[]
  ```

## 4. Minor Non-Blocking Notes

1. **`PROOF.md` L39 wording ($n=3$):** The parenthetical says *"When $n=3$, the range $1 \le j \le n-3$ is empty and the formula holds vacuously for $j=0$"* — more precisely, the $j=0$ case is proved directly on L36 and the induction step ($1 \le j \le n-3$) is vacuous.
2. **Scoped symbol reuse (harmless):** `k` denotes a coordinate index in Step 2 (L52–71) and the exponent of $2$ in Step 3 (L79–88), and `c` denotes the translation vector in Step 1 while `c(j,t)` is the affine term in Step 2. Completely unambiguous in context.
