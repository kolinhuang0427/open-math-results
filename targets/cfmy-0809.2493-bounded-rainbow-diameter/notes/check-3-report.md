# `check-3` Independent Verification Report — `cfmy-0809.2493-bounded-rainbow-diameter`

**Verdict:** **`PASS`** (zero defects, zero blocking or non-blocking errors)  
**Target:** `targets/cfmy-0809.2493-bounded-rainbow-diameter` (`arXiv:0809.2493v1` §4 L991–1005; `arXiv:0902.1255v2` §6 L846–860; *STACS 2009*; *J. Comb. Optim.* **21**:330–347, 2011, `doi:10.1007/s10878-009-9250-9`; Li–Sun `arXiv:1101.5747v2` Conj. `\ref{thm152}` L1471–1474)  
**Claim:** **FALSE** — disproved for all $\varepsilon \in (0, 1/4)$ (Theorem 1, 100% self-contained, zero external theorems) and all $\varepsilon \in (0, 1/2)$ (Theorem 2, Kneser graph family via Lovász 1978).

---

## 1. Exact Statement & `CHARTER.md` L15 Verification

Verified verbatim against extracted cached sources:
- **`tools/.arxiv_cache/eprint/0809.2493.src` (`rainbow_jv.tex`):**
  - Theorem `\ref{thm:main}` (L143–149): *"For every $\epsilon > 0$ there is a constant $C=C(\epsilon)$ such that if $G$ is a connected graph with $n$ vertices and minimum degree at least $\epsilon n$, then $rc(G) \le C$."*
  - Conjecture (L991–1005): *"A parameter related to rainbow connection is the rainbow diameter. In this case we ask for an edge coloring so that for any two vertices, there is a rainbow shortest path connecting them. The rainbow diameter, denoted $rd(G)$ is the smallest number of colors used in such a coloring. ... It would be interesting to prove a version of Theorem \ref{thm:main} for rainbow diameter. We conjecture that, indeed, if $G$ is a connected graph with minimum degree at least $\epsilon n$ then it has a bounded rainbow diameter."*
- **`tools/.arxiv_cache/eprint/0902.1255.src` (`new.tex`, L846–860):** Identical conjecture with *"rainbow connectivity"* / *"rainbow diameter number"*.
- **`tools/.arxiv_cache/eprint/1101.5747.src` (`Li-Sun_20110130_.tex`, L1471–1474):** Identical conjecture stated with *strong rainbow connection number* (`\mathrm{src}(G)`).
- **`CHARTER.md` L15 scope:** Disproves the universal quantification over $\varepsilon > 0$ completely (for every $\varepsilon \in (0, 1/4)$ self-contained, and every $\varepsilon \in (0, 1/2)$ via Lovász 1978), with finite simple undirected connected graphs of $\mathrm{diam} = 2$ and $\kappa = \lambda = \delta > \varepsilon n$. Non-claims (Dirac $\delta \ge (n-1)/2$, regular graphs) transparently disclosed.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Theorem 1 (L17–99):**
  - Construction: $m \ge 2, b \ge 1$, $V = \{w\} \sqcup U \sqcup B$, $|U| = \binom{2m}{2} = m(2m-1)$, $|B| = b\binom{2m}{m}$, $n = 1 + |U| + |B|$, $w$ universal, $B$ clique, $U$ independent, edge $(i,j)-(S,r)$ iff $i \in S, j \notin S$. Simple, undirected.
  - Step 1: $w$ universal $\implies$ connected, $\mathrm{diam} \le 2$; $(1,2), (2,3) \in U$ non-adjacent for $m \ge 2 \implies \mathrm{diam} = 2$. **Exact.**
  - Step 2: $\deg(w) = n-1$, $\deg((S,r)) \ge |B|$, $\deg((i,j)) = 1 + b\binom{2m-2}{m-1}$. Identity $\binom{2m-2}{m-1} = \frac{m}{2(2m-1)}\binom{2m}{m}$, bounds $\frac{1}{4} < \frac{m}{2(2m-1)} \le \frac{1}{3}$ for $m \ge 2$, $|B| \ge 6 \implies 1 + |B|/3 < |B| \implies \delta = 1 + b\binom{2m-2}{m-1}$. **Exact.**
  - Step 3: For $\varepsilon \in (0,1/4)$, $b = \lceil \frac{4\varepsilon(1+|U|)}{(1-4\varepsilon)\binom{2m}{m}} \rceil \ge 1$ gives $4\varepsilon n \le |B| < 4 + \frac{2m}{2m-1}|B| = 4\delta \implies \delta > \varepsilon n$. Special case $b=1$: induction $\binom{2m}{m} \ge m(2m-1)$ ($3m^2-4m-1 \ge 3 > 0$ for $m \ge 2$) yields $8\delta > 8 + 2\binom{2m}{m} > 1 + 2\binom{2m}{m} \ge n \implies \delta > n/8$. **Exact.**
  - Step 4: $|X| < \delta$: if $w \notin X$, $w$ dominates; if $w \in X$, $|X \setminus \{w\}| < b\binom{2m-2}{m-1} < |B|$, so $B \setminus X$ is a nonempty clique and every $u \in U \setminus X$ keeps a neighbor in $B \setminus X$. Hence $\kappa = \lambda = \delta$. **Exact.**
  - Step 5: For $1 \le i < j < k \le 2m$, $(i,j)$ and $(j,k)$ are non-adjacent in $U$, and any common neighbor $z = (S,r) \in B$ must satisfy both $j \notin S$ and $j \in S$, contradiction. Hence $N(i,j) \cap N(j,k) = \{w\}$ and $(i,j)-w-(j,k)$ is the unique shortest path. **Exact.**
  - Step 6: $f(i,j) := c(\{w,(i,j)\}) \in [t]$ satisfies $f(i,j) \neq f(j,k)$ for all $1 \le i < j < k \le 2m$. Sets $C_j := \{f(i,j) : 1 \le i < j\} \subseteq [t]$ satisfy $f(j,k) \in C_k \setminus C_j$ for all $1 \le j < k \le 2m$, hence are $2m$ distinct subsets of $[t] \implies 2m \le 2^t \implies t \ge \lceil \log_2(2m) \rceil$. Taking $m = 2^C \ge 2$ gives $\mathrm{rd}(G_{m,b}) \ge C + 1 > C$. **Exact.**
- **Theorem 2 (L103–116):**
  - $\varepsilon \in (0, 1/2), C \ge 1, k = C, s = \lfloor \frac{\varepsilon k}{1-2\varepsilon} \rfloor + 1 \ge 1, r = 2s + k > 2s$. Check $s - \varepsilon r > 0$ and $(r-s)b = (s+k)b \ge 2 > 1 \implies \delta = 1 + sb < rb \le \deg((i,j))$; $\delta = 1 + sb > \varepsilon n$; $\kappa = \delta$; disjoint $A, A' \in \binom{[r]}{s}$ satisfy $A \neq A'$ and $N(A) \cap N(A') = \{w\}$; Lovász (1978) gives $\chi(KG(r, s)) = r - 2s + 2 = C + 2 > C$. (Edge case $s=1, k=1, r=3$ also holds.) **Exact.**

---

## 3. Raw Verification Outputs

### Author `verify.py`
Command: `.venv/bin/python -B -W error -u targets/cfmy-0809.2493-bounded-rainbow-diameter/verify.py` (exit `0`):
```text
G_{2,1}: n=13 delta=3 triples=4 t=2 kappa==delta verified
G_{2,2}: n=19 delta=5 triples=4 t=2 kappa==delta verified
G_{3,1}: n=36 delta=7 triples=20 t=3
Sh(5) odd-cycle witness (not 2-colorable): edge (3, 4)-(4, 5) from (1, 2)
Shift parameter table (m=2..50 b=1 + 4 epsilons): OK (4 epsilon rows)
  eps=1/5 C=10 => m=1024 b>=1 (1 digits) delta/n>1/5
  eps=2/9 C=10 => m=1024 b>=1 (1 digits) delta/n>2/9
  eps=24/100 C=10 => m=1024 b>=1 (1 digits) delta/n>24/100
  eps=249/1000 C=10 => m=1024 b>=1 (1 digits) delta/n>249/1000
H_{5,2,1} (KG(5,2)=Petersen): n=16 delta=3 kg_edges=15
H_{7,2,1} (KG(7,2)): n=29 delta=3 kg_edges=105
Kneser parameter table (4 epsilons up to 99/200): OK
  eps=1/3 C=10 => r=32 s=11 b(9 digits) chi(KG)=12
  eps=2/5 C=10 => r=52 s=21 b(15 digits) chi(KG)=12
  eps=49/100 C=10 => r=502 s=246 b(152 digits) chi(KG)=12
  eps=99/200 C=10 => r=1002 s=496 b(302 digits) chi(KG)=12
ALL CHECKS PASSED (ast.Div=0, ast.Pow=0, floats=0)
```
AST audit note: `EXT_AST_BAD= [('Name', 325, 'float')]` (benign `isinstance(node.value, float)` inside `verify_self_purity`; zero float arithmetic/literals/divisions/exponentiations).

### Independent clean-room `check3_cfmy_verify.py`
Script: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_cfmy_verify.py` (bitmask graph construction + cut-set BFS + `Sh(5), Sh(6)` non-2-colorability + `H_{3,1,1}, H_{5,2,1}, H_{6,2,1}` + `C=1..12` parameter sweeps at `999/4000` and `999/2000`).  
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_cfmy_verify.py` (exit `0`):
```text
[OK] Shift: G21=(13, 3), G22=(19, 5), G31=(36, 7); Sh(5)=((3, 4), (2, 3)), Sh(6)=((4, 5), (2, 4)).
[OK] Kneser: H311=(7, 2, 3), H521=(16, 3, 15), H621=(22, 3, 45); C=1..12 sweeps @ 999/4000 & 999/2000 exact.
[OK] Self-AST clean (Div=0, Pow=0, float=0).
```
