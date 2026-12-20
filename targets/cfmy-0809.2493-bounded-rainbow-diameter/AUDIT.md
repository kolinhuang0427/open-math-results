# Blind Adversarial Pro Audit — `cfmy-0809.2493-bounded-rainbow-diameter`

- **Auditor:** `audit-2` (Gemini Pro Next, blind adversarial audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-4.md`, and unpacked primary sources `0809.2493.src`, `0902.1255.src`, `1101.5747.src`)
- **Verdict:** **`PASS`** (zero mathematical, logical, statement-fidelity, or verification gaps)
- **Target:** S. Chakraborty, E. Fischer, A. Matsliah, and R. Yuster, *"Hardness and Algorithms for Rainbow Connection"*, `arXiv:0809.2493v1` (15 Sep 2008, **18.26 yrs**, §4 `rainbow_jv.tex` L143–149, L991–1005); identical in `arXiv:0902.1255v2` (§6 `new.tex` L846–860), *STACS 2009*, *J. Comb. Optim.* **21**:330–347 (2011, `doi:10.1007/s10878-009-9250-9`); restated as Conjecture `\ref{thm152}` in X. Li & Y. Sun, `arXiv:1101.5747v2` (`Li-Sun_20110130_.tex` L1471–1474, *Graphs Combin.* **29**:1–38, 2013) and Li–Sun 2017 dynamic survey (`10.20429/tag.2017.000103`).

---

## 1. Primary-Source & `CHARTER.md` L15 Verification

Verified verbatim against unpacked cached primary `.src` sources (`0809.2493.src`, `0902.1255.src`, `1101.5747.src`):
- **`0809.2493.src` (`rainbow_jv.tex` L143–149 & L991–1005):** Theorem `\ref{thm:main}` states that for every $\epsilon > 0$, $\exists C = C(\epsilon)$ such that every connected $n$-vertex graph $G$ with $\delta(G) \ge \epsilon n$ satisfies $\mathrm{rc}(G) \le C$; §4 L1002–1005 conjectures the same boundedness for rainbow diameter $\mathrm{rd}(G) = \mathrm{src}(G)$ (minimum colors so every pair has a rainbow *shortest* path). Confirmed verbatim in `0902.1255.src` L846–860 and `1101.5747.src` L1471–1474.
- **Full exact-statement settlement:** Unconditionally refutes the conjecture (**FALSE**) for every $\varepsilon \in (0, 1/4)$ by a completely self-contained elementary split-graph family (Theorem 1, zero external theorems) and for every $\varepsilon \in (0, 1/2)$ by a Kneser split-graph family via Lovász's theorem (Theorem 2). Non-claims (Dirac threshold $\delta(G) \ge (n - 1)/2$ and regular graphs) are transparently disclosed.

---

## 2. Line-by-Line Mathematical Audit

1. **Theorem 1 (Self-contained disproof for every $\varepsilon \in (0, 1/4)$, `PROOF.md` L17–99):**
   - **Construction & Step 1:** $m \ge 2, b \ge 1$, $V = \{w\} \sqcup U \sqcup B$ with $|U| = \binom{2m}{2} = m(2m - 1)$, $|B| = b\binom{2m}{m}$, $n = 1 + |U| + |B|$, universal $w$, clique $B$, independent $U$, $(i, j) \sim (S, r) \iff i \in S \land j \notin S$. Simple, undirected, connected, $\mathrm{diam}(G_{m,b}) = 2$ since $(1, 2), (2, 3) \in U$ are distinct and non-adjacent for $m \ge 2$. **Sound.**
   - **Step 2 (Exact $\delta$):** $\deg(w) = n - 1$, $\deg((S, r)) \ge |B|$, and $\deg((i, j)) = 1 + b\binom{2m-2}{m-1}$ via bijection $S \mapsto S \setminus \{i\} \in \binom{[2m]\setminus\{i,j\}}{m-1}$. Identity $\binom{2m-2}{m-1} = \frac{m}{2(2m-1)}\binom{2m}{m}$ satisfies $\frac{1}{4} < \frac{m}{2(2m-1)} \le \frac{1}{3}$ for $m \ge 2$ and $|B| \ge 6$, giving $1 + |B|/3 < |B|$ and hence $\delta(G_{m,b}) = 1 + b\binom{2m-2}{m-1}$. **Sound.**
   - **Step 3 ($\delta > \varepsilon n$ & $b = 1$):** For $\varepsilon \in (0, 1/4)$, $b = \lceil \frac{4\varepsilon(1+|U|)}{(1-4\varepsilon)\binom{2m}{m}} \rceil \ge 1$ yields $4\varepsilon n \le |B| < 4 + \frac{2m}{2m-1}|B| = 4\delta \implies \delta > \varepsilon n$. For $b = 1$, induction $\binom{2m}{m} \ge m(2m - 1)$ ($3m^2 - 4m - 1 \ge 3 > 0$ for $m \ge 2$) yields $n \le 1 + 2\binom{2m}{m} < 8 + \frac{4m}{2m-1}\binom{2m}{m} = 8\delta \implies \delta > n/8$. **Sound.**
   - **Step 4 ($\kappa = \lambda = \delta$):** For $|X| < \delta$, if $w \notin X$ then $w$ dominates $V \setminus X$; if $w \in X$ then $|X \setminus \{w\}| < b\binom{2m-2}{m-1} < |B|$, leaving $B \setminus X$ a nonempty clique with every $u \in U \setminus X$ retaining a neighbor in $B \setminus X$. **Sound.**
   - **Steps 5–6 (Unique shortest path & $\mathrm{rd} \ge \lceil \log_2(2m) \rceil$):** For $1 \le i < j < k \le 2m$, $(i, j)$ and $(j, k)$ are non-adjacent and share no neighbor $(S, r) \in B$ (which would require $j \notin S$ and $j \in S$), so $(i, j) - w - (j, k)$ is the unique shortest path. Thus $f(i, j) := c(\{w, (i, j)\})$ satisfies $f(i, j) \neq f(j, k)$, forcing the $2m$ subsets $C_j := \{f(i, j) : 1 \le i < j\} \subseteq [t]$ to be pairwise distinct ($f(j, k) \in C_k \setminus C_j$ for $j < k$), whence $2m \le 2^t$ and $t \ge \lceil \log_2(2m) \rceil$. Taking $m = 2^C \ge 2$ gives $\mathrm{rd}(G_{m,b}) \ge C + 1 > C$. **Sound.**
2. **Theorem 2 (Sharp threshold strengthening to every $\varepsilon \in (0, 1/2)$, L103–116):**
   - For $\varepsilon \in (0, 1/2)$ and $C \ge 1$, $k = C$, $s = \lfloor \frac{\varepsilon k}{1 - 2\varepsilon} \rfloor + 1 \ge 1$, $r = 2s + k > 2s$ satisfies $s - \varepsilon r > 0$, $b = \lceil \frac{\varepsilon(1+\binom{r}{s})}{s - \varepsilon r} \rceil \ge 1$, $(r-s)b = (s+k)b \ge 2 > 1 \implies \delta = 1 + sb < rb \le \deg((i,j))$, $\delta = 1 + sb > \varepsilon n$, $\mathrm{diam} = 2$, $\kappa = \delta$.
   - Any disjoint $A, A' \in \binom{[r]}{s}$ satisfy $A \neq A'$ ($s \ge 1$) and $N(A) \cap N(A') = \{w\}$, so $A \mapsto c(\{w, A\})$ properly colors $KG(r, s)$; Lovász (1978) gives $\chi(KG(r, s)) = r - 2s + 2 = C + 2 > C$. **Sound.**

---

## 3. Computational Verification & Independent Blind Audit

1. **Author `verify.py` (`358` lines):**
   - External AST check: `IMPORTS=['ast', 'collections', 'itertools', 'math', 'pathlib']`, `AST_BAD=[]` (`0` float/complex literals, `0` `ast.Div`, `0` `ast.Pow`, `0` `float`/`pow` calls; L325 is benign `isinstance(node.value, float)` inside `verify_self_purity`).
   - Executed `.venv/bin/python -B -W error -u targets/cfmy-0809.2493-bounded-rainbow-diameter/verify.py`: exit `0`, `ALL CHECKS PASSED (ast.Div=0, ast.Pow=0, floats=0)`.
2. **Independent clean-room blind script (`scratch/audit_cfmy0809.py`, does NOT import `verify.py`, zero floats/`Div`/`Pow`, exit `0`):**
   - **[A1]** Shift family $G_{2,1}, G_{2,2}, G_{3,1}, G_{3,2}$: simplicity, $\mathrm{diam}=2$, exact $\delta$, all $\binom{2m}{3}$ unique shortest paths, and exhaustive vertex-cut $\kappa = \delta$ on $G_{2,1}, G_{2,2}$: `PASS`.
   - **[A2]** Exact chromatic backtracking checks: $\chi(\mathrm{Sh}(5)) = \chi(\mathrm{Sh}(6)) = 3$, $\chi(KG(3,1)) = 3$, $\chi(KG(5,2)) = 3$, $\chi(KG(6,2)) = 4$: `PASS`.
   - **[A3]** Kneser family $H_{3,1,1}, H_{3,1,2}, H_{5,2,1}, H_{6,2,1}$: simplicity, $\mathrm{diam}=2$, exact $\delta = 1 + sb < rb$, all Kneser unique shortest paths, AND exhaustive vertex-cut $\kappa = \delta$ on $H_{3,1,1}, H_{3,1,2}, H_{5,2,1}$ (extending `verify.py`): `PASS`.
   - **[A4]** Extreme exact integer parameter sweeps ($C = 1..10$, $\varepsilon \in \{1/1000, 9999/40000\}$ for Thm 1 and $\{1/1000, 9999/20000\}$ for Thm 2; $b = 1$ for $m = 2..100$): `PASS`.

---

## 4. Minor Non-Blocking Notes

- None (clean proof and verifier; flip `TARGET.md` `status: verifying` → `status: reported` upon Gate 3 promotion).
