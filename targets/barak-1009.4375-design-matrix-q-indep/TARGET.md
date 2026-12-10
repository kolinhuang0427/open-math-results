---
source: Boaz Barak, Zeev Dvir, Avi Wigderson, and Amir Yehudayoff, "Rank Bounds for Design Matrices with Applications to Combinatorial Geometry and Locally Correctable Codes", arXiv:1009.4375v2 [math.CO] (Sep 2010 / rev Mar 2011) / STOC 2011 (DOI 10.1145/1993636.1993705), designrank-16.tex §9 L1591-1594
status: reported
owner: "attack-314"
started: "2026-12-10T09:43:31Z"
updated: "2026-12-10T10:56:00Z"
identifiers:
  - arXiv:1009.4375
  - 10.1145/1993636.1993705
  - arXiv:1211.0330
  - 10.1017/fms.2014.2
  - arXiv:2510.20301
  - 10.1137/1.9781611978971.34
  - design-matrix
  - rank-lower-bound
  - matrix-scaling
  - locally-correctable-codes
  - sylvester-gallai
scout: scout-21
---

# Target: Optimal $q$-Independent Rank Bounds for $(q, k, t)$-Design Matrices over $\mathbb{C}$ (Barak–Dvir–Wigderson–Yehudayoff 2010)

## Exact Problem Statement

From Boaz Barak, Zeev Dvir, Avi Wigderson, and Amir Yehudayoff, *"Rank Bounds for Design Matrices with Applications to Combinatorial Geometry and Locally Correctable Codes"*, `arXiv:1009.4375v2` (`designrank-16.tex`, §9 `\section{Discussion and Open Problems}`, L1591–1594; *STOC* 2011, pp. 519–528, `DOI:10.1145/1993636.1993705`; full version `ECCC TR10-149`):

> "Our rank bound for design matrices has a dependence on $q$, the number of non-zeros in each row. Can this dependency be removed? This might be possible since a bound on $q$ follows indirectly from specifying the bound on $t$, the sizes of the intersections. Removing this dependency might also enable us to argue about square matrices. Our results so far are interesting only in the range of parameters where the number of rows is much larger than the number of columns."

### Primary Definitions (`designrank-16.tex` L201–206, L463–483)

- **$(q, k, t)$-design matrix (`Definition \ref{def-designmatrix}`, L463–471):** Let $A$ be an $m \times n$ matrix over $\mathbb{C}$ (or any field of characteristic $0$, or sufficiently large finite characteristic). For $i \in [m]$ let $R_i \subseteq [n]$ be the support of row $i$; for $j \in [n]$ let $C_j \subseteq [m]$ be the support of column $j$. Then $A$ is a **$(q, k, t)$-design matrix** if:
  1. For all $i \in [m]$, $|R_i| \le q$;
  2. For all $j \in [n]$, $|C_j| \ge k$;
  3. For all $j_1 \neq j_2 \in [n]$, $|C_{j_1} \cap C_{j_2}| \le t$.

### Prior Art (Corrected & Complete)

- **Alon (2003, 2009)** (*Discrete Math.* **273**(1–3):31–53; *Combin. Probab. Comput.* **18**(1–2):3–15, `DOI:10.1017/S0963548307008917`): For $0/1$ matrices with equal column weights $|C_j| = k$ (no complex cancellations), applying the trace/Frobenius Gram bound directly to $M = A^T A$ yields $\operatorname{rank}(A) \ge \frac{n}{1 + (n-1)t^2/k^2}$.
- **BDWY11** (`arXiv:1009.4375v2` / *STOC* 2011, pp. 519–528, `DOI:10.1145/1993636.1993705`, Theorem 3.2): $\operatorname{rank}_{\mathbb{C}}(A) \ge n - \bigl(\frac{q t n}{2k}\bigr)^2$.
- **DSW14** (Dvir–Saraf–Wigderson, `arXiv:1211.0330` / *Forum Math. Sigma* **2**, e4, 2014, `DOI:10.1017/fms.2014.2`):
  - $q$-dependent: $\operatorname{rank}_{\mathbb{C}}(A) \ge \frac{n}{1 + q(q-1)mt/(nk^2)}$ (Theorem 1.3) and $\operatorname{rank}_{\mathbb{C}}(A) \ge \frac{n}{1 + q(q-1)t/k} \ge n - \frac{ntq(q-1)}{k}$ (Corollary 1.4).
  - First qualitative $q$-free removal (valid for $k \le nt$): $\operatorname{rank}_{\mathbb{C}}(A) \ge n - \frac{36 m n^2 t^3}{k^4}$ (Theorem 1.5; printed as $6$ due to a p. 15 squaring slip on $c = 6nt/k$), $\operatorname{rank}_{\mathbb{C}}(A) \ge n - \frac{36 n^3 t^3}{k^3}$ (Corollary 1.6, cubic in $tn/k$), and for square $n \times n$ matrices $\operatorname{rank}_{\mathbb{C}}(A) = \Omega\!\bigl(\frac{k^4}{n t^3}\bigr)$ (Theorem 4.1, vacuous for $k \le n^{1/4}$).
- **DEPRS25** (Dadush–Eisenbrand–Pinchasi–Rothvoss–Singer, `arXiv:2510.20301v1` / *SODA* 2026, pp. 871–879, `DOI:10.1137/1.9781611978971.34`, Theorem 1.12; used in Kroeker–Lund `arXiv:2610.21415v1`, Oct 2026): Improved DSW14's $q$-dependent Corollary 1.4 by a factor of $q$ to $\operatorname{rank}_{\mathbb{C}}(A) \ge \frac{n}{1 + t(q-1)/k} > n - \frac{nt(q-1)}{k}$, without addressing the $q$-free or square-matrix bounds.

### Candidate Resolution (`PROOF.md` & `verify.py`)

We establish the **exact, optimal $q$-free and $m$-free resolution** over $\mathbb{C}$ (and arbitrary characteristic $0$ / large finite characteristic) with matching $\{0, \pm 1\} \subset \mathbb{Q}$ tightness families:
1. **Theorem 1 (Self-Contained Exact Weighted $\ell_2^2$-Scaling & Harmonic-Degree Rank Bound):** Via a direct 10-line exact ($\varepsilon = 0$, no Rothblum–Schneider black box, valid on arbitrary reducible/disconnected supports) weighted $\ell_2^2$-scaling with target weights $x_{ij} = \frac{1}{|R_i^{\mathrm{rem}}|-1}$ after iterative weight-$1$ peeling ($n_1$ peeled columns), $\operatorname{rank}_{\mathbb{C}}(A) \ge n_1 + \sup_{0 \le d_j \le h_j^{\mathrm{rem}}} \frac{(\sum d_j)^2}{\sum d_j^2 + t \sum d_j} \ge \frac{n}{1 + t / \min_j h_j(A)}$, recovering DEPRS25 Theorem 1.12 in one line (Corollary 2.3).
2. **Theorem 2 (Optimal $q$-Free & $m$-Free Rank Bound with Exact Constant $1$):** For all $m \times n$ complex matrices with $|C_j| \ge k \ge 1$ and pairwise column intersections $\le t$,
   $$\operatorname{rank}_{\mathbb{C}}(A) \ge \frac{n}{1 + \frac{t \cdot S_{\max}(A)}{k^2}} \ge \frac{n k^2}{k^2 + (n - 1) t^2} \ge n - \frac{n(n - 1) t^2}{k^2},$$
   matching Alon's (2003, 2009) $0/1$ bound with exact constant $1$, improving DSW14 Corollary 1.6 from $n - O((tn/k)^3)$ to $n - (tn/k)^2$, and improving DSW14 Theorem 4.1 for square matrices quadratically from $\Omega(k^4/(nt^3))$ to $\Omega(\min(n, k^2/t^2))$ (giving $> \frac{n}{2} + \frac{1}{4}\sqrt{n}$ on $\mathrm{PG}(2, p)$).
3. **Theorem 3 (Exact Tightness over $\{0, \pm 1\} \subset \mathbb{Q}$ via $\mathbb{F}_{2^e}$ Additive Characters & Artin–Schreier Dual Hyperovals):** Explicit $\{0, \pm 1\}$-matrices $A_{d, e, t}$ on $t$ stacked copies of $\mathrm{AG}(d, 2^e)$ attain literal equality $\operatorname{rank}_{\mathbb{Q}}(A_{2, e, t}) = \operatorname{rank}_{\mathbb{C}}(A_{2, e, t}) = \frac{q^2+q}{2} = \frac{n}{1 + t^2(n-1)/k^2} = \frac{n}{1 + t(q-1)/k}$ (and on $b$-block copies $A_{2, e, t}^{\oplus b}$ for DEPRS25), pin down square $\mathrm{PG}(2, 2^e)$-support rank to $\frac{1}{2}n + \Theta(\sqrt{n})$, and satisfy $\operatorname{corank}_{\mathbb{Q}}(A_{d, e, t}) \ge \frac{q(q-1)}{2} > \frac{1}{2}(tn/k)^2$ for all $d \ge 2, e \ge 1, t \ge 1$, refuting any $n - o((tn/k)^2)$ bound in the high-rank regime $k \gg t\sqrt{n}$.

### Origin Year & P vs NP Connection

- **Origin year:** 2010 (`arXiv:1009.4375`, Sep 2010; *STOC* 2011; `DSW14` *Forum Math. Sigma* 2014; `DEPRS25` *SODA* 2026).
- **Connection to P vs NP:** Rank bounds for design matrices sit directly at the nexus of **matrix rigidity** (Valiant 1977), **locally correctable codes** (Dvir 2010), and **Sylvester–Gallai / PIT** for constant-depth arithmetic circuits.

## Novelty Verification Receipts

- **Gate 1 (`2026-12-10T08:21:08Z`–`08:25:00Z`, `scout-21`):** `0` collisions in `targets/`, `novelty_grep.py`, `isitsolved`, `openai/math`. Cached primary source: `tools/.arxiv_cache/eprint/1009.4375/designrank-16.tex`.
- **Gate 2 (`2026-12-10T08:34:44Z`, `watch-l`, `notes/novelty-gate2.md`):** `PASS — NOVEL / OPEN` (subsequently refined by Deep Gate 2.5 after `attack-314` identified `DSW14` Thm 1.5/Cor 1.6/Thm 4.1 & `DEPRS25` Thm 1.12).
- **Deep Gate 2.5 + Gate 3 (`2026-12-10T10:02:11Z`, `watch-l`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`):** **`PASS — NOVEL`** (`0` collisions across `DSW14` `OC=18`, `BDWY11` `OC=22`, `DEPRS25` `2510.20301`, `2610.21415v1`, `arXiv` API, all 5 GitHub HEADs, `openai/math`, `hexagonmath`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `viXra`/`ai.viXra`, web). Approved for full `PROOF.md` + `verify.py` with mandatory prominent attribution to `DSW14`, `DEPRS25`, `2610.21415v1`, and `Alon (2003, 2009)`.
