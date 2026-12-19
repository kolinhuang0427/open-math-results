# Independent Blind Audit Report — `targets/sun-1810.03811-ec-dt-tight`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T08:37Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md` (all 248 lines / 36,040 bytes), primary source `tools/.arxiv_cache/eprint/1810.03811/ms.tex` (definitions & `Remark 1` L165–260, `lemm:4`–`lemm:5` L358–378, §5 Open Problem 2 L445–475), and independent checker report `notes/check-c-chk-1.md` (plus re-execution of `notes/check_c_chk_1.py`).
- **Verdict:** **PASS** *(0 blocking defects, 0 minor mathematical defects; 1 tiny wording nit `M1` in §4 — an exceptionally crisp, completely self-contained, elementary disproof of an 8.2-year open problem!)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against Xiaoming Sun, Yuan Sun, Kewen Wu, and Zhiyu Xia, *"On the Relationship between Energy Complexity and other Boolean Function Measures"*, `arXiv:1810.03811v2` (*COCOON 2019*; *J. Comb. Optim.* 2021, `doi:10.1007/s10878-020-00689-8`), `ms.tex`:
- **Model (`ms.tex` L185–240):** Standard basis $\mathcal{B} = \{\vee_2, \wedge_2, \neg\}$ with unlimited fan-out, zero constant gates required, inner gates = non-input gates, $\operatorname{EC}(\mathcal{C}, x)$ = activated inner gates (outputting $1$, including $\neg$-gates and inner output gate; input gates uncounted). `Remark 1` (L230–233): every $\neg$-gate has a non-$\neg$ incoming gate and no two $\neg$-gates share an incoming gate. Exact match.
- **§5 Open Problem 2 (`ms.tex` L460–466):** Asks whether $\operatorname{EC}(f) = O(\operatorname{D}(f)^2)$ is tight and conjectures $\forall h \in \mathcal{H}_n,\, \operatorname{EC}(h) = \Theta(n^2)$. Exact verbatim match.
- **Scope (`CHARTER.md` L15):** Exact, unconditional disproof of both statements for **all** Boolean functions $f$: $\operatorname{EC}(f) \le 13 d^2 / \log_2 d$ ($d \ge 2$) and $\operatorname{EC}(f) \le \bigl(\frac{1}{2} + O(\frac{\log\log d}{\log d})\bigr) \frac{d^2}{\log_2 d}$ ($d \ge 16$), hence $\operatorname{EC}(h) = O(n^2 / \log n) = o(n^2)$ for every $h \in \mathcal{H}_n$. Properly notes the remaining gap between $\Omega(d)$ and $O(d^2 / \log d)$, and does not claim Open Problem 1 (co-isomorphic gap).

---

## 2. Line-by-Line Mathematical Audit — **PASS**

Every gate, wire, alias, distinctness condition, energy count, and inequality was verified independently by hand:

1. **Lemma 1 (`ORtree`, L33–43):** **Airtight.** Induction on $L \ge 1$ confirms $L - 1$ fresh $\vee_2$-gates, simple tree structure, distinct inputs to the root, $0$ active gates when $\sum z_i = 0$, and $\le \lceil \log_2 L \rceil$ active gates when $\sum z_i = 1$.

2. **Lemma 2 (Uniform Read-Once-Path Padding, L44–50):** **Airtight.** $1 \le d \le m$; bypassing repeated variables preserves $f$ without increasing depth; padding leaves at depth $j < d \le m$ using unused $i \in [m]$ gives a complete depth-$d$ tree with pairwise distinct variables on every root-to-leaf path; non-constancy forces $1 \le |L_1| \le 2^d - 1$.

3. **Theorem 1 — Construction, Correctness, Energy, & Strict Conventions (§3, L55–185):** **Airtight.**
   - **Acyclicity:** Strictly sequential bottom-up DAG over $\{\vee_2, \wedge_2, \neg\}$ with zero constant input gates.
   - **Stage $0$:** $|U_0| \le 2^{b_0} - 1$ $\neg$-gates plus $1$ active $\wedge_2$-gate per level $j \in \{1, \dots, b_0 - 1\}$ $\implies$ $\le 2^{b_0} + b_0 - 2$ activated inner gates; pairwise distinct wires $\{p_s : s \in \{0, 1\}^{b_0}\}$ satisfying the $1$-hot invariant (1) and auxiliary input-gate invariant (only $p_1 = x_{\operatorname{var}(\varepsilon)}$ when $b_0 = 1$).
   - **Stage $r \in \{1, \dots, q - 1\}$ ($k = rb \ge 1, \beta = b_r \in \{1, \dots, b\}, M = 2^\beta \ge 2$):**
     - Verified formula (2) by induction on $|\sigma|$ and items 1–3 ($u \neq u^* \implies 0$; $t < t^* \implies$ least mismatch $j_0$ gives $s^{(t)}_{j_0} = 1, s^*_{j_0} = 0 \implies 0$; $t = t^* \implies 1$).
     - Verified induction on $t \in \{1, \dots, M - 1\}$ and $t = M$: $a^{(r)}_t = \mathbf{1}[t \le t^*]$, $\ell^{(r)}_{u, t} = \mathbf{1}[u = u^* \land t = t^*]$, $w^{(r)}_t = \mathbf{1}[t = t^*]$, $\bar{w}^{(r)}_t = \mathbf{1}[t \neq t^*]$, $w^{(r)}_M = \mathbf{1}[t^* = M]$.
     - Verified exhaustive accounting of every inner gate in Stage $r$ (no uncounted gates; all wire aliases checked): $(M - 1) + (M - 2) + (M - 2) + 1 + k + 1 = k + 3M - 3$ for $t^* \le M - 1$, and $(M - 1) + (M - 1) + (M - 2) + 0 + 0 + 1 = 3M - 3 < k + 3M - 3$ for $t^* = M$.
     - Step 3c creates pairwise distinct fresh $\wedge_2$-gates preserving (1) (and all inner gates for stages $\ge 1$).
   - **Stage $4$:** $\sum_{\ell \in L_1} p_\ell(x) \le 1$, $1 \le |L_1| \le 2^d - 1 \implies \le \lceil \log_2 |L_1| \rceil \le d$ active $\vee_2$-gates; computes $f(x)$.
   - **Eq. (3) simplification (L169–174):** Verified $2^{b_0} + b_0 - 2 \le 3 \cdot 2^b + b$, $\sum_{r=1}^{q-1} (rb + 3 \cdot 2^b) = b \frac{q(q-1)}{2} + 3(q-1) 2^b$, and $q - 1 < d/b < q < d/b + 1 \implies \frac{d^2}{2b} + \frac{3d \cdot 2^b}{b} + 3 \cdot 2^b + \frac{3d}{2} + b$.
   - **§3.4 strict conventions:** Verified no parallel edges (simple DAG) across all $\wedge_2$-gates (using Lemma 2 distinctness for $b_0 = 1$ input-gate aliases and gate-type/stage separation elsewhere), `Remark 1` (all $\neg$-gates take distinct input gates or distinct fresh $\vee_2$-gates $w^{(r)}_t$), inner output gate for all $d \ge 2$, and inner-gate count $< 4 \sum_{j=1}^d 2^j + 2^d - 2 < 9 \cdot 2^d$ (see `M1`).

4. **Theorem 2, Corollary, & Remarks (§4–§5, L188–248):** **Airtight.**
   - Part 1 ($d \ge 2$, $b = \lfloor \log_2 d \rfloor$): verified $2b > \log_2 d$ (both $d \in \{2, 3\}$ and $d \ge 4$), $\frac{25}{2} < 13$.
   - Part 2 ($d \ge 16$, $L = \lfloor \log_2 d \rfloor \ge 4$, $R = \lceil \log_2 L \rceil$, $b = L - R$): verified $2^{L-2} \ge L \implies b \ge 2$, $2^b \le d/L$, $L^2 \le 2^L \implies R \le \frac{L+1}{2} \implies b \ge \frac{3}{8} L > \frac{3}{16} \log_2 d$, $0 < \log_2 d - b < \log_2 \log_2 d + 2$, $(\log_2 d)^2 \le d$, $\frac{8}{3} < 3$, and $\frac{16}{3} + 32 + \frac{13}{4} = \frac{487}{12} < 41$.
   - Part 3 ($d \in \{0, 1\}$): verified all $4$ circuits.
   - Corollary ($\operatorname{D}(h) = n$ for all $h \in \mathcal{H}_n$): exact.
   - Remarks (L245–246): even the parenthetical $k + 2M - 2$ tightening, the negation-count bound $O(d^2 / (\log d)^2)$, and the citation of `Lemma 5` (`lemm:5`, L373–375: $\operatorname{EC}(\mathcal{C}) \ge \#\neg$) all check out!

---

## 3. Independent Mechanical Check

Re-ran `c-chk-1`'s independent verifier (`.venv/bin/python -B -W error -u targets/sun-1810.03811-ec-dt-tight/notes/check_c_chk_1.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread): **ALL CHECKS PASSED** (exhaustive $\mathcal{H}_d$ for $d = 1..4$ and all $b = 1..d$, up to $32{,}768$ inputs, with `h_4` exact `EC = {1: 16, 2: 15, 3: 17, 4: 20}`; $\mathcal{H}_3$ alternative leaves; repeated-variable padded DTs `OR_4, MAJ_3, XOR_4`; $B(32, 3) = 404 < 512$ and exact `Fraction` Theorem 2 checks `d = 2..1000, L = 4..40`).

---

## 4. Tiny Non-Blocking Wording Nit

1. **`M1` (`PROOF.md` L184 & L5):** On L184 change *"total circuit size is at most $4 \sum_{j=1}^d 2^j + 2^d = 9 \cdot 2^d - 8 < 9 \cdot 2^d$"* to *"total inner-gate count is strictly less than $9 \cdot 2^d$"* (and including at most $2^d - 1$ used input gates gives $< 10 \cdot 2^d$, or $< 9 \cdot 2^d + m$ including unused input gates). Update stale `"not yet independently audited"` on L5 at Gate 5.

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears). Handing off to `@c-wch-1` (distinct from Gate 2 watcher `@c-wch-2` `#1025`) for the Gate 3 novelty check within 1 hour, specifically checking:
1. any abstract/preprint/ECCC/arXiv copy of **Uchizawa–Sarma *FCT 2025*** (*"On Saving Energy in Boolean Circuits via Negations"*, `10.1007/978-3-032-04700-7_29`) and **Sarma–Uchizawa *TAMC 2024* / *Acta Informatica* 63:21 (2026)** (*"Upper bound for output patterns of energy-bounded boolean circuits, and its applications"*), plus DBLP pages of **Kewen Wu, Xiaoming Sun, Yuan Sun, Zhiyu Xia, Krishnamoorthy Dinesh, Jayalal Sarma, Kei Uchizawa** for any $o(\operatorname{D}(f)^2)$ / $O(\operatorname{D}(f)^2 / \log \operatorname{D}(f))$ energy bound;
2. `cslib-community/cslib-frontier` (via live `gh` search for `EnergyComplexity` / `EC` / `DecisionTree`) and `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv` freshness (note `10.1007/s10878-020-00689-8` *JCO* 2021 volume/pages can also be confirmed via Crossref; explicitly disclose paywalled Springer PDFs if inaccessible).
