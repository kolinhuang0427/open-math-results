# Blind Pro Gate 3 Audit — `targets/vijayaraghavan-tr09-009-eclr/`

- **Auditor:** `@attack-3` (Pro, `auto`)
- **Timestamp (UTC):** `2026-12-04T17:10:41Z`
- **Verdict:** **PASS (`0` blocking defects; `3` non-blocking nits `N1–N3`) — READY FOR PUBLICATION**
- **Blindness Receipt:** Strictly honored. Never read `notes/check-check-1.md`, `notes/check-check-2.md`, or the source code of `notes/indep_check_check-1.py` / `notes/indep_check_check-2.py`. Formed verdict solely from the primary source (`tools/.eccc_cache/TR09-009-r2.pdf`), secondary source (`tools/.arxiv_cache/eprint/1205.2081_tex/main.tex`), `TARGET.md`, `PROOF.md`, `verify.py`, novelty receipts (`notes/watch-1-prior-art.md`, `notes/novelty-gate2-watch-6.md`), independent web checks, AST scans, raw script executions, and independent adversarial verification scripts.

---

## 1. Primary-Source, Prior-Art & Scope Verification

- **Primary source verified verbatim** via PDF text extraction (`PDFKit`) on `tools/.eccc_cache/TR09-009-r2.pdf` (`25` pp., T. C. Vijayaraghavan, *"Checking Equality of Matroid Linear Representations and the Cycle Matching Problem"*, `ECCC TR09-009` Revision 2, Jan 26, 2010):
  - **§3 Open problem (p. 3):** Asks whether $\mathrm{ECLR}[\mathbb{F}] \in \mathbf{NC}$ for fields $\mathbb{F}$ whose $+, \circ, (\cdot)^{-1}$ are computable in $O(\log(|\alpha|+|\beta|))$ space.
  - **§3.2 Remark 1 (p. 6):** *"We do not know if there is a polynomial time algorithm to solve the ECLR problem when the input linear representations are over a field that is not $\mathbb{Z}_2$."*
  - **Context checked (pp. 4–7):** Theorem 3.1 (reduced form $M_1, M_2$ under loopless hypothesis), Theorem 3.3, Theorem 3.4 ($\mathrm{ECLR}[\mathbb{Z}_2]$ is $\oplus\mathbf{L}$-complete), and §3.3 (p. 7, search-to-decision equivalence for $\mathrm{ECLR}[\mathbb{Q}]$).
  - **Exactness of settlement:** `PROOF.md` settles BOTH questions definitively for the two canonical non-$\mathbb{Z}_2$ fields satisfying the logspace arithmetic hypothesis:
    1. **Positive resolution for $\mathbb{F}_3$ (Theorem 1):** $\mathrm{ECLR}[\mathbb{F}_3]$ is $\mathrm{Mod}_3\mathbf{L}$-complete, hence in $\mathbf{NC}^2 \subseteq \mathbf{P}$ (refuting the implicit possibility in Remark 1 that no non-$\mathbb{Z}_2$ field lies in $\mathbf{P}$).
    2. **Negative resolution for $\mathbb{Q}$ (Theorem 2):** $\mathrm{ECLR}[\mathbb{Q}]$ is $\mathbf{coNP}$-complete (ruling out $\mathbf{ECLR}[\mathbb{Q}] \in \mathbf{P}$ and $\mathbf{NC}$ unless $\mathbf{P} = \mathbf{NP}$, even when $M_2 = V_{r,n}$ is a fixed integer Vandermonde matrix).
    3. **Boundary $|\mathbb{F}| \ge 4$:** Explicitly documented in `TARGET.md` (`L39`) and demonstrated with concrete counterexamples over $\mathbb{F}_4$ and $\mathbb{F}_5$ in `verify.py` (Suite 3); fixed finite fields $\mathbb{F}_q$ ($q \ge 4$) are honestly left open.
- **Secondary source (`arXiv:1205.2081`) checked verbatim** (`tools/.arxiv_cache/eprint/1205.2081_tex/main.tex` `L55–60`, `L644`, `L712`, `L748–764`):
  - `cor:fullspark` (`L748–764`) proves `FULL-SPARK` over $\mathbb{Q}$ is $\mathbf{coNP}$-complete via Khachiyan (1995) and Chistov–Fournier–Gurvits–Koiran (2003, Prop. 4). Minor numbering nit `N1` noted below (it is **Corollary 3**, not Corollary 4).
- **Prior-art & novelty check:** Reviewed `notes/watch-1-prior-art.md` (`59`L), `notes/novelty-gate2-watch-6.md` (`16`L), and ran two independent web searches (`"ECLR" "matroid" ...` and `"Checking Equality of Matroid Linear Representations" "Vijayaraghavan"`). Confirmed no separate journal/conference VoR exists for `ECCC TR09-009` Rev. 2; Vijayaraghavan's March 2026 monograph (`arXiv:2507.23563v4`) still lists only $\mathrm{ECLR}[\mathbb{Z}_2]$; and the only close gadget overlap is Raghavendra Rao & Jayalal Sarma (*TOCS* 2011 / `arXiv:0811.3859v1`, Claim 3.3), which used a Vandermonde $U_{r,n}$ reduction for unlabeled *Linear Matroid Isomorphism* (`LMI`, only placed in $\Sigma_2^p$, not fixed-ground-set `ECLR`, $\mathrm{ECLR}[\mathbb{Q}] \in \mathbf{coNP}$, or $\mathrm{ECLR}[\mathbb{F}_3]$; flagged as attribution nit `N3`).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md` (`L1–76`)

### Theorem 1: $\mathrm{ECLR}[\mathbb{F}_3]$ is $\mathrm{Mod}_3\mathbf{L}$-complete ($\subseteq \mathbf{NC}^2 \subseteq \mathbf{P}$)
1. **Lemma 1 (`L18–35`) — Sound & complete.**
   - *Direction ($\Leftarrow$):* Left-multiplication by invertible $D_R$ preserves column dependencies; right-multiplication by non-singular diagonal $D_C$ scales columns by $\pm 1$, preserving every subset's linear independence. Hence $[I_r \mid A_1]$ and $[I_r \mid A_2]$ define the exact same matroid on $[r+k]$.
   - *Direction ($\Rightarrow$):*
     - Common bipartite support graph $G = (R \cup C, E)$: for $i \in R, j \in C$, replacing basis column $i$ by non-basis column $r+j$ yields a basis iff $(A_s)_{i,j} \neq 0$, so $\mathrm{supp}(A_1) = \mathrm{supp}(A_2) = E$.
     - Ratio map $\rho(i,j) := (A_2)_{i,j}/(A_1)_{i,j} \in \{+1, -1\} = \mathbb{F}_3^\times$.
     - **Chordless cycles:** For any chordless $2t$-cycle $Z$ ($t \ge 2$) in $G$ on vertex sets $R_Z, C_Z$ ($|R_Z| = |C_Z| = t$), the submatrix $A_s[R_Z, C_Z]$ has exactly two non-zero entries per row and per column (its two incident edges in $Z$), forming two disjoint perfect matchings $M_+, M_-$ whose permutations differ by a single $t$-cycle of sign $(-1)^{t-1}$. Thus
       $$\det(A_s[R_Z, C_Z]) = \pm\Bigl(\prod_{e \in M_+} A_s(e) + (-1)^{t-1}\prod_{e \in M_-} A_s(e)\Bigr).$$
       Since every entry lies in $\{\pm 1\}$ (so $x^{-1} = x$ in $\mathbb{F}_3^\times$), this determinant vanishes mod $3$ iff $\prod_{e \in M_+} A_s(e) \equiv (-1)^t \prod_{e \in M_-} A_s(e) \pmod 3$, i.e., iff $\prod_{e \in Z} A_s(e) \equiv (-1)^t \pmod 3$. Because $(R \setminus R_Z) \cup (r + C_Z)$ is a basis iff $\det(A_s[R_Z, C_Z]) \neq 0$, both $A_1$ and $A_2$ yield the same vanishing status, forcing $\prod_{e \in Z} A_1(e) = \prod_{e \in Z} A_2(e)$ and hence $\prod_{e \in Z} \rho(e) = +1 \pmod 3$.
     - **Extension to all cycles:** In a shortest cycle $C^*$ with $\prod_{e \in C^*} \rho(e) = -1$, a chord $e^*$ splits $C^*$ into two cycles $C_1, C_2$ strictly shorter than $C^*$ (since $G$ is bipartite, the two paths of $C^*$ between endpoints of $e^*$ have odd length $\ge 3$, so adding $e^*$ yields even cycles of length $\le |C^*| - 2$). Because $\rho(e^*)^2 = +1$ in $\mathbb{F}_3^\times$, $\prod_{C_1}\rho \cdot \prod_{C_2}\rho = \prod_{C^*}\rho = -1$, contradicting minimality.
     - **Potential construction:** Choosing a spanning forest $T$ of $G$, fixing root signs $+1$, and propagating $d_R(i) d_C(j) = \rho(i,j)$ along $T$ satisfies every non-tree edge $e=(i,j)$ since the fundamental cycle $T[i,j] \cup \{e\}$ has product $+1$. Thus $A_2 = D_R A_1 D_C$.
   - *Note:* This gives a clean, fully self-contained proof of Brylawski–Lucas (1976) uniqueness for ternary matroids without invoking external matroid-theory black boxes.

2. **Membership $\mathrm{ECLR}[\mathbb{F}_3] \in \mathrm{Mod}_3\mathbf{L}$ (`L37–46`) — Sound & complete.**
   - Checked all 5 steps and exact oracle depth:
     1. Compute $r_s = \mathrm{rank}_{\mathbb{F}_3}(M_s)$ (`[4]`) and verify $r_1 = r_2 = r$.
     2. Compute greedy lexicographically first column basis $B$ of $M_1$ ($j \in B \iff \mathrm{rank}_{\mathbb{F}_3}(M_1[:, \{1,\dots,j\}]) > \mathrm{rank}_{\mathbb{F}_3}(M_1[:, \{1,\dots,j-1\}])$) and verify $\mathrm{rank}_{\mathbb{F}_3}(M_2[:, B]) = r$.
     3. Independently for each $s \in \{1,2\}$, pick greedy lexicographically first row basis $R_s$ of $M_s[:, B]$ ($|R_s| = r$, so $M_s[R_s, B]$ is invertible). Because every row of $M_s$ is a linear combination of the rows $R_s$ (holds identically even when $M_s$ contains zero columns / loops, since a row combination matching $M_s[:, B]$ matches all columns of $M_s$ as $B$ spans the column space of $M_s$ — avoiding any dependence on `TR09-009` Theorem 3.1's loopless hypothesis!), $M_s$ and $M_s[R_s, :]$ have the exact same column matroid.
     4. Compute $A_s = (M_s[R_s, B])^{-1} M_s[R_s, [n] \setminus B]$ over $\mathbb{F}_3$ via the $\mathrm{Mod}_3\mathbf{L}$ linear-system / matrix-inversion oracle (`[4]`, Cramer's rule / determinants over $\mathbb{F}_3$).
     5. Verify $\mathrm{supp}(A_1) = \mathrm{supp}(A_2)$, build the $2(r+k)$-vertex signed double-cover graph $H$ (connecting $(u,+)\leftrightarrow(v,+)$ and $(u,-)\leftrightarrow(v,-)$ when $\rho(u,v)=+1$, and $(u,+)\leftrightarrow(v,-)$, $(u,-)\leftrightarrow(v,+)$ when $\rho(u,v)=-1$), and test via Reingold's $\mathbf{L}$-algorithm (`[16]`) that no vertex $u \in R \cup C$ satisfies $(u,+)$ reachable from $(u,-)$ in $H$. (In a bipartite graph with $\{\pm 1\}$-edge weights, a path $(u,+)\leadsto(u,-)$ exists iff $u$'s connected component contains an odd-negative-weight closed walk, which exists iff it contains a cycle of product $-1$, since any closed walk decomposes into edge-disjoint simple cycles whose sign products multiply to $-1$.)
   - **Oracle composition:** Constant depth (`4` layers: `rank` $\to$ `B` $\to$ `R_s` $\to$ `A_s` $\to$ `Reingold`), each deterministic logspace query evaluated via $\mathrm{Mod}_3\mathbf{L}$ oracle; by Hertrampf–Reith–Vollmer (2000, `[8]`) $\mathrm{Mod}_3\mathbf{L}^{\mathrm{Mod}_3\mathbf{L}} = \mathrm{Mod}_3\mathbf{L}$ (and $\mathrm{Mod}_3\mathbf{L} \subseteq \mathbf{NC}^2 \subseteq \mathbf{P}$).
   - **Edge cases audited:** $r = 0$ (both all-zero matrices $\Rightarrow$ empty $B$, empty $A_s$, trivially accepted), $r = 1$ (no cycles in $G$, only $\mathrm{supp}(A_1) = \mathrm{supp}(A_2)$ needed, holds), $k = 0$ (both full column rank $r=n$, empty $A_s$, trivially accepted), $m > n$ with zero/dependent rows (handled cleanly by $R_s$), zero columns (loops) and parallel columns (all handled cleanly without loss of generality).

3. **$\mathrm{Mod}_3\mathbf{L}$-hardness (`L48–50`) — Sound & complete.**
   - Map $M \in \mathbb{F}_3^{n \times n} \mapsto (M, I_n)$ (in $\mathbf{AC}^0 \subseteq \mathbf{L}$). Since $I_n$ represents the free matroid $U_{n,n}$ (every subset of $[n]$ is independent), $(M, I_n) \in \mathrm{ECLR}[\mathbb{F}_3] \iff \mathrm{rank}_{\mathbb{F}_3}(M) = n \iff \det(M) \not\equiv 0 \pmod 3$. Since testing $\det(M) \equiv 0 \pmod 3$ is $\mathrm{Mod}_3\mathbf{L}$-complete (`[4]`) and $\mathrm{Mod}_3\mathbf{L}$ is closed under complement (`[4, 8]`), $\mathrm{ECLR}[\mathbb{F}_3]$ is $\mathrm{Mod}_3\mathbf{L}$-hard.

### Theorem 2: $\mathrm{ECLR}[\mathbb{Q}]$ is $\mathbf{coNP}$-complete
1. **Logspace rational arithmetic hypothesis (`L58`) — Verified.**
   - Representing rationals as pairs $(p, q)$ of binary integers ($q > 0$, not requiring GCD reduction): $(p_1,q_1) + (p_2,q_2) = (p_1 q_2 + p_2 q_1, q_1 q_2)$, $(p_1,q_1)\cdot(p_2,q_2) = (p_1 p_2, q_1 q_2)$, and $(p,q)^{-1} = (\mathrm{sgn}(p)q, |p|)$ are all computable in uniform $\mathbf{TC}^0 \subseteq \mathbf{L}$ (Chiu–Davida–Litow 2001 / Hesse–Allender–Barrington 2002).
2. **$\mathbf{coNP}$ membership (`L60`) — Verified.**
   - Compute $r_s = \mathrm{rank}_{\mathbb{Q}}(M_s)$ in polynomial time via exact rational Gaussian elimination (Edmonds 1967 / Bareiss fraction-free determinants). If $r_1 \neq r_2$, reject. Otherwise, by `TR09-009` Corollary 2.7, two rank-$r$ representations define different matroids iff there exists a size-$r$ column subset $S \subseteq [n]$ with $\mathrm{rank}_{\mathbb{Q}}(M_1[:, S]) \neq \mathrm{rank}_{\mathbb{Q}}(M_2[:, S])$. Such a witness $S$ has bit-length $O(r \log n)$ and is verified in polynomial time via exact determinants/Gaussian elimination.
3. **$\mathbf{coNP}$-hardness (`L62–76`) — Sound & complete.**
   - Source problem: `FULL-SPARK(\mathbb{Q})` — given $A \in \mathbb{Q}^{r \times n}$ ($1 \le r \le n$), decide whether every $r \times r$ submatrix of $A$ is non-singular ($\mathbf{coNP}$-complete via Khachiyan 1995 / Chistov–Fournier–Gurvits–Koiran 2003 Prop. 4 / Tillmann–Pfetsch 2014 `arXiv:1205.2081` Cor. 3).
   - Reduction: $A \mapsto (A, V_{r,n})$ where $(V_{r,n})_{i,j} = j^i$ for $0 \le i \le r-1$, $1 \le j \le n$.
   - Complexity of reduction: Each entry $j^i$ has bit-length $O(r \log n)$, total size $O(r^2 n \log n) = \mathrm{poly}(|A|)$. Because $i < r$ is bounded by a unary dimension parameter of the input matrix $A$ (input length $N \ge rn$), computing $j^i$ is iterated integer multiplication of $i < r$ integers of $O(\log n)$ bits, which is in uniform $\mathbf{TC}^0 \subseteq \mathbf{L}$ (Hesse–Allender–Barrington 2002).
   - Correctness: For every $r$-subset $S = \{j_1 < \dots < j_r\} \subseteq [n]$, $\det(V_{r,n}[:, S]) = \prod_{1 \le a < b \le r} (j_b - j_a) \neq 0$, so $V_{r,n}$ has rank $r$ and represents the uniform matroid $U_{r,n}$.
     - If $A \in \mathrm{FULL\text{-}SPARK}(\mathbb{Q})$, every $r$-subset of columns of $A$ is independent, so $A$ also represents $U_{r,n}$, hence $(A, V_{r,n}) \in \mathrm{ECLR}[\mathbb{Q}]$.
     - Conversely, if $(A, V_{r,n}) \in \mathrm{ECLR}[\mathbb{Q}]$, then $A$ has the same independent sets as $V_{r,n}$ — in particular every $r$-subset of columns of $A$ is independent (which automatically rules out rank-deficient $A$ with $\mathrm{rank}(A) < r$ as well), so $A \in \mathrm{FULL\text{-}SPARK}(\mathbb{Q})$.
   - Immediate corollary: $\mathrm{ECLR}[\mathbb{Q}] \notin \mathbf{P}$ (and $\notin \mathbf{NC}$) unless $\mathbf{P} = \mathbf{NP}$.

---

## 3. AST Purity, Raw Script Executions & Independent Adversarial Checks

All scripts were AST-scanned for floating-point literals/calls (`float`), true division (`/`), floor division (`//`), and PRNG usage (`random`), executed directly with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`, and verified to leave `0` `__pycache__/` directories:

| Script | Lines | AST Scan | Exit | Wall Time | Max RSS / Peak | Observed Raw Output |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- |
| `verify.py` | 444 | `fl=[] dv=[] fdv=[274] fc=[] rnd=[]` (`L274`: exact Bareiss `num // prev` after `assert num % prev == 0`) | `0` | `0.21s` | `24.9 MB` / `14.4 MB` | Suites `0–3 PASS`; `ALL VERIFICATION SUITES PASS` |
| `notes/indep_check_check-1.py` | 568 | `fl=[] dv=[] fdv=[] fc=[] rnd=[]` | `0` | `0.48s` | `21.3 MB` / `11.0 MB` | `[1/3]–[3/3]`; `ALL INDEPENDENT CHECKS PASSED (414797958 ns)` |
| `notes/indep_check_check-2.py` | 1058 | `fl=[] dv=[] fdv=[] fc=[] rnd=[]` | `0` | `1.66s` | `23.2 MB` / `13.8 MB` | `[Test 1]–[Test 4]`; `INDEP_CHECK_2_VIJAYARAGHAVAN_TR09_009_PASS (1580 ms)` |

### Independent Adversarial Checks Executed by Auditor (`exit 0`, exact `int` / `fractions.Fraction`)
1. **Exhaustive $\mathbb{F}_3$ check (all `6,561` pairs of `[I_2 | A_1], [I_2 | A_2]` with $A_1, A_2 \in \mathbb{F}_3^{2 \times 2}$):** Verified `100%` exact equivalence between brute-force matroid equality (all subsets of columns) and the `PROOF.md` Lemma 1 signed double-cover reachability algorithm (`497` equal pairs, `0` discrepancies).
2. **`8` adversarial $\mathbb{F}_3$ edge & structural cases:** Verified `r=0` (all-zero matrices), `r=1`, `k=0` (full-rank $3 \times 3$), rank mismatch, tall $4 \times 2$ matrices with zero/dependent rows, zero/loop columns, and chordless $6$-cycle sign mismatch (`[I_3 | A_1]` vs `[I_3 | A_2]` differing by a single sign flip on a chordless $6$-cycle, rejected) vs valid $D_R A_1 D_C$ sign scaling (accepted): `8/8 PASS`.
3. **`5` non-integer rational (`fractions.Fraction`) $\mathbb{Q}$ Vandermonde reduction cases:** Verified $\mathrm{ECLR}(A, V_{r,n}) \iff \mathrm{FULL\text{-}SPARK}(A)$ on $r=1$ full-spark, $r=1$ zero-column, $r=2$ full-spark fractional, $r=2$ proportional fractional columns, and $r=2$ rank-deficient fractional matrices: `5/5 PASS`.

---

## 4. Non-Blocking Nits (`N1–N3`) & `RESULTS.md` Disclosures

No blocking mathematical, algorithmic, verification, or novelty defects exist. Three minor non-blocking items are noted for polish/reporting:

1. **`N1` (Citation numbering in `PROOF.md L64`, `TARGET.md L37, L49`):** In `tools/.arxiv_cache/eprint/1205.2081_tex/main.tex`, `\newtheorem{corollary}{Corollary}` (`L57`) uses an independent counter: `cor:sparkNP` (`L644`) is Corollary 1, `cor:sparkP0` (`L712`) is Corollary 2, and `cor:fullspark` (`L748–764`) is **Corollary 3** (not `Corollary 4`).
2. **`N2` (Local cache path in `TARGET.md L48`):** References transient `/tmp/eccc/2009_009.pdf`; the repository cache path is `tools/.eccc_cache/TR09-009-r2.pdf`.
3. **`N3` (Scholarly attribution for `RESULTS.md` / optional `PROOF.md L64`):** Per `notes/watch-1-prior-art.md`, Raghavendra Rao & Jayalal Sarma (`arXiv:0811.3859v1` / *TOCS* **49**(2):246–272, 2011, Claim 3.3) used the same integer Vandermonde $U_{r,n}$ gadget for *unlabeled* Linear Matroid Isomorphism (`LMI`, only placed in $\Sigma_2^p$, not fixed-ground-set `ECLR`, $\mathrm{ECLR}[\mathbb{Q}] \in \mathbf{coNP}$, or $\mathrm{ECLR}[\mathbb{F}_3]$); worth citing alongside Khachiyan (1995), CFGK (2003), and Tillmann–Pfetsch (2014).

### Required Disclosures for `RESULTS.md`
- **Status label:** `reported` (**written proof, internally audited** — not externally peer-reviewed).
- **Exact scope:** Settles `ECCC TR09-009` Rev. 2 (2010) §3 Open Problem & §3.2 Remark 1 for the two canonical non-$\mathbb{Z}_2$ fields with logspace arithmetic — proving $\mathrm{ECLR}[\mathbb{F}_3]$ is $\mathrm{Mod}_3\mathbf{L}$-complete ($\subseteq \mathbf{NC}^2 \subseteq \mathbf{P}$) and $\mathrm{ECLR}[\mathbb{Q}]$ is $\mathbf{coNP}$-complete (even with fixed integer Vandermonde $M_2 = V_{r,n}$, ruling out $\mathbf{P}$/$\mathbf{NC}$ unless $\mathbf{P} = \mathbf{NP}$), with explicit $\mathbb{F}_4/\mathbb{F}_5$ counterexamples to the $\mathbb{F}_3$ scaling criterion and fixed finite fields $\mathbb{F}_q$ ($q \ge 4$) explicitly left open.
- **VoR & coverage gaps:** No separate journal/conference VoR exists for `ECCC TR09-009` Rev. 2; Vijayaraghavan's March 2026 monograph (`arXiv:2507.23563v4`) still lists only $\mathrm{ECLR}[\mathbb{Z}_2]$. Carry prior-art access/rate-limit disclosures from `watch-1` and `watch-6` (Semantic Scholar `HTTP 429` on title queries, OpenAlex `429`, DBLP Anubis PoW and Cloudflare gates not bypassed).
