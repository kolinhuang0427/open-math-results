# Blind Adversarial Audit — `targets/ivanyos-1307.6429-rank1-basis/`

- **Auditor:** `@audit-2` (blind adversarial audit; `targets/ivanyos-1307.6429-rank1-basis/notes/` was NOT read)
- **Target:** Gábor Ivanyos, Marek Karpinski, Youming Qiao, and Miklos Santha, *"Generalized Wong sequences and their applications to Edmonds' problems"*, `arXiv:1307.6429v2` (*STACS 2014* LIPIcs 25:397–408, `doi:10.4230/LIPIcs.STACS.2014.397`; *JCSS* 81(7):1373–1386, 2015, `doi:10.1016/j.jcss.2015.04.006`), **Open Question A** (§6 Concluding remarks, L2572–2575)
- **Verdict:** **PASS** (`status: audited`; routing to `@watch-1` for Gate 3 final novelty check with explicit residual disclosure below)

---

## 1. Primary Source, VoR & Scope Fidelity (`CHARTER.md` L15)

Directly inspected:
- `tools/.arxiv_cache/eprint/1307.6429.src` -> `rkone_journal_24062014.tex` (L290–380, L590–650, L2540–2615) and `tools/.arxiv_cache/abs/1307.6429.html` (`v1` 2013-07-24, `v2` 2014-06-26, `Comments: "25 pages; improved presentation; fix some gaps"`).
- Open-access *STACS 2014* VoR PDF (`doi:10.4230/LIPIcs.STACS.2014.397`, DataCite verified, p. 398 + fn. 1): poses the same open complexity question for finding generating rank-1 matrices of $\mathcal{B} \in \mathbf{R}_1$ (citing Gurvits 2002, `quant-ph/0201022`). *JCSS* 81(7):1373–1386 (`10.1016/j.jcss.2015.04.006`) verified via CrossRef (Elsevier full PDF paywalled/unread; no errata/corrigenda found).
- `tools/.arxiv_cache/eprint/1512.03531.src` -> `witness_accepted.tex` (`\label{thm:main}`, L528–543; *Comput. Complexity* 27(4):561–593, 2018, CrossRef `10.1007/s00037-018-0165-7`): directly verified that Ivanyos–Qiao–Subrahmanyam give a deterministic polynomial-time (polynomial bit size over $\mathbb{Q}$) algorithm outputting an $(n-r)$-shrunk subspace when $\mathrm{ncrk}(\mathcal{B}) = r < n$, which covers every singular $\mathcal{B} \in \mathbf{UT}$ (`1307.6429v2` L622). Hence **Open Question B** (§6 L2566–2570) is genuinely `resolved-elsewhere`, and scoping strictly to the independent **Open Question A** (§6 L2572–2575) is honest and `CHARTER.md` L15 compliant.

Verbatim Open Question A (`rkone_journal_24062014.tex` §6 L2572–2575; cf. §1 L309–314, L352–356):
> *"The deterministic or randomized complexity of finding rank one matrices spanning a rank-one generated space is another question which is open to our knowledge. We believe that the problem is hard."*

`PROOF.md` settles **all** aspects of Open Question A without parameter weakening: deterministic hardness ($\mathsf{P} = \mathsf{NP}$) and randomized hardness ($\mathsf{NP} = \mathsf{RP}$, hence $\mathsf{NP} \subseteq \mathsf{BPP}$ and $\mathsf{PH} = \Sigma_2^p$), over **every** field $\mathbb{F}$ (arbitrary characteristic, finite or infinite), even restricted to **nonsingular** $\mathbf{R}_1(\mathbb{F})$ spaces with $\{-1,0,1\}$-entry basis matrices of rank $\ge 2k+2 \ge 4$ ($\ge 8$ for $k \ge 3$), and even allowing the algorithm to output a rank-1 spanning set over **any** extension field $\mathbb{F}'/\mathbb{F}$ with polynomial-size arithmetic, plus $\mathbf{R}_1$ decision hardness.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every construction detail, algebraic identity, characteristic edge case, and complexity-theoretic step was checked independently:

1. **Source problem (L26):** Positive 1-in-3-SAT (`Schaefer 1978`, CrossRef `10.1145/800133.804350`; Garey–Johnson 1979 `[LO4]` p. 259, clauses are 3-element subsets of variables, so $a_r, b_r, c_r$ pairwise distinct and $k \ge 3$ for every nontrivial instance $s \ge 1$). Deterministic logspace (`L`) constructibility of $(B'_1, \dots, B'_m)$ verified.
2. **Dimensions, forbidden set $\mathcal{F}$, and exact entries (L30–L59, L77–L90):**
   - Row count $= 1 + 1 + 2k + 2k + (k+s) = 2 + 5k + s = N$; column count $= 1 + 1 + 2k + 2k + k + s = N$. Exact.
   - Overlapping/duplicate clauses cause no collision: $\mathcal{F}$ is a set (union of Groups 1–5), $E_{u,v}$ ranges over $([N]\times[N]) \setminus \mathcal{F}$, and each clause $r$ gets its own distinct row $\tilde{r}_{k+r}$ and column $d_r$.
   - Checked every entry of $M_0$, $R_t$, $S_t$ on $\mathcal{F}$: exact match with the §2 table (L79–L90). On $\mathrm{supp}(M_0) \subseteq \mathcal{F}$, $R_t$ and $S_t$ overlap $M_0$ solely at $(r_T[t], c_T[t])$ where $-1 + 1 = 0$, so every $B'_j = M_0 + B_j$ has entries in $\{-1, 0, 1\}$.
   - The $(2k+3)\times(2k+3)$ submatrix of $M_0$ on $\{r_0, r_C, \tilde{r}_0\} \sqcup \{r_T[t]\}$ and $\{c_0, c_C, \hat{c}_0\} \sqcup \{c_T[t]\}$ is block-diagonal between a $3 \times 3$ block of determinant $-1$ and $-I_{2k}$ of determinant $+1$, giving $\det = -1$ over $\mathbb{Z}$, hence $\mathrm{rk}(M_0) = 2k + 3$ and $\mathrm{rk}(B'_j) \ge 2k + 2$ over **every** field $\mathbb{F}$ (including $\mathrm{char}(\mathbb{F}) = 2$).
3. **Linear independence over $\mathbb{Z}$ and every field $\mathbb{F}$ (L63–L75):**
   - Pairing $(M_0, R_0, \dots, R_{2k-1}, S_0, \dots, S_{2k-1}, E_{u,v}, \dots)$ with the $m$ pairwise distinct cells $((r_0, c_0), (r_T[t], c_0), (r_0, c_T[t]), (u, v))$ makes the $m \times m$ restriction matrix (rows = cells, columns = generators) strictly lower-triangular with all diagonal entries $1$ over $\mathbb{Z}$. Hence $\dim_{\mathbb{F}}(\mathcal{B}_\phi) = m$, $\dim_{\mathbb{F}}(\mathcal{H}) = m - 1$, and $\mathcal{H} = \{M \in \mathcal{B}_\phi : M_{r_0, c_0} = 0\}$ over every field $\mathbb{F}$.
4. **Nonsingularity over every field $\mathbb{F}$ (L92–L98):**
   - Verified every edge of $\mathcal{M}$ lies outside $\mathcal{F}$, and row/column sets are disjoint even at boundary cases $k = 1$ or $s = 1$ (matched $\tilde{r}_p$ cover $0 \le p \le k+s-2$, leaving $\tilde{r}_{k+s-1} \in U_1$; matched columns cover $\hat{c}_1, \dots, \hat{c}_{k-1}, d_0, \dots, d_{s-1}$, leaving $V_1 = \{c_0, c_C, \hat{c}_0\}$).
   - Block-diagonality between $U_3 \times V_3$ (det $(-1)^{2k} = +1$) and $(U_1 \cup U_2) \times (V_1 \cup V_2)$ (exact Laplace elimination $\tilde{r}_{k+s-1} \to r_0 \to U_2 \to (r_C, \hat{c}_0)$ giving $\pm 1$) yields $\det(M_{\mathrm{inv}}) = \pm 1$ over $\mathbb{Z}$. Hence $\mathcal{B}_\phi$ is always nonsingular over every field $\mathbb{F}$ (even UNSAT instances and $\mathbb{F}_2$).
5. **Main Equivalence Claim (L100–L132):**
   - **($\Leftarrow$):** Given $z \in \{0, 1\}^k$ satisfying $\phi$, $M^* = u v^T$ has rank 1, $\{0, 1\}$-entries, $M^*_{r_0, c_0} = 1$, and agrees with $M_0 + \sum x_t R_t + \sum y_t S_t$ on every cell of $\mathcal{F}$ (including $(\bar{r}_T[2a_r], c_{T2}[2b_r+1]) = z_{a_r} z_{b_r} = 0$), so $M^* \in M_0 + \mathcal{H}$ and $\{M^*\} \cup \{R_t, S_t, E_{u,v}\}$ is a rank-1 basis of $\mathcal{B}_\phi$ over $\mathbb{F}$.
   - **($\Rightarrow$):** Given any rank-1 $M \in \mathcal{B}_\phi(\mathbb{F}') \setminus \mathcal{H}(\mathbb{F}')$ over **any** extension field $\mathbb{F}'/\mathbb{F}$, rescaling $c = 1$ and $u_{r_0} = v_{c_0} = 1$ forces equations (1)–(5) in the integral domain $\mathbb{F}'$. Using ONLY $1 \ne 0$ and absence of zero divisors (no division by 2 or 3!), (3) $(x_t - 1)(y_t - 1) = 0$ and (4) $x_t y_t = 0$ together with (1)–(2) force $(x_{2i}, x_{2i+1}, y_{2i}, y_{2i+1}) \in \{(1, 0, 0, 1), (0, 1, 1, 0)\}$ for all $i$. Then (5) forces at most one of $z_{a_r}, z_{b_r}, z_{c_r} \in \{0, 1\}$ to be $1$ (closing the $\mathrm{char}(\mathbb{F}') = 2$ loophole $1 + 1 + 1 = 1$), while (1) forces $z_{a_r} + z_{b_r} + z_{c_r} = 1 \ne 0$ so at least one equals $1$. Completely characteristic-free and extension-field-proof.
6. **Completing Theorem 1 (L134–L141):**
   - **Promise search hardness:** Running $\mathcal{A}$ with time cutoff $T(N, m)$ and explicitly verifying that the extracted $z \in \{0, 1\}^k$ satisfies $\phi$ yields zero false positives on UNSAT (off-promise behavior cannot cause acceptance) and accepts with probability $1$ (deterministic $\implies \mathsf{P} = \mathsf{NP}$) or $\ge 1/q(N, m)$ boosted to $\ge 1/2$ (randomized $\implies \mathsf{NP} = \mathsf{RP} \implies \mathsf{NP} \subseteq \mathsf{BPP}$ and $\mathsf{PH} = \Sigma_2^p$ by Zachos 1988 / Sipser–Gács–Lautemann). Works whether $\mathcal{A}$ outputs dense matrices or factored $(u_j, v_j)$ pairs over $\mathbb{F}'$.
   - **$\mathbf{R}_1$ decision:** $\phi \in \mathrm{Pos\text{-}1\text{-}IN\text{-}3\text{-}SAT} \iff \mathcal{B}_\phi \in \mathbf{R}_1(\mathbb{F}) \iff \mathcal{B}_\phi \in \mathbf{R}_1(\overline{\mathbb{F}})$, giving $\mathsf{NP}$-hardness over every $\mathbb{F}$, $\mathsf{NP}$-completeness of $\mathbf{R}_1(\mathbb{F}_q)$ (rank-1 basis certificate), and $\mathbf{R}_1(\mathbb{R}) \in \exists\mathbb{R}$ ($B_i = \sum_j \lambda_{ij} u_j v_j^T$ and $u_j v_j^T = \sum_i \mu_{ji} B_i$ for a basis of dimension $r = \dim \mathcal{B}$ forces all $u_j v_j^T$ to be nonzero rank-1). **Airtight.**

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - AST check: zero floats, zero complex, zero `ast.Div`, zero `ast.Pow` (matching `PROOF.md` L145 accurately; the two `ast.FloorDiv` lines at L148 and L307 are exact integer divisions guarded by `assert num % prev == 0` in Bareiss determinant and exact scalar multiple `scale * Mstar`).
   - Execution: `.venv/bin/python -B -W error -u targets/ivanyos-1307.6429-rank1-basis/verify.py` -> exit `0`, `PASS`.
2. **Independent clean-room adversarial verification (run by `@audit-2`):**
   - Built full shifted bases $(B'_1, \dots, B'_m)$ for `k=3, s=1` ($N=18, m=280$, SAT), `k=4, s=2` ($N=24, m=516$, SAT), and `k=4, s=4` ($N=26, m=611$, UNSAT) and verified exact dimension $\dim_{\mathbb{F}_p}(\mathcal{B}_\phi) = m$, $\mathrm{rk}(M_0) = 2k + 3$, and $\min \mathrm{rk}(B'_j) \ge 2k + 2$ directly over **both $\mathbb{F}_2$ and $\mathbb{F}_3$** -> **PASS**.
   - Exhausted the single-variable gadget over non-prime extension fields **$\mathbb{F}_4 = \mathbb{F}_2[\alpha]/(\alpha^2+\alpha+1)$** (all $4^4 = 256$ tuples) and **$\mathbb{F}_9 = \mathbb{F}_3[i]/(i^2+1)$** (all $9^4 = 6,561$ tuples) -> unique solutions $\{(0,1,1,0), (1,0,0,1)\}$ (**PASS**).
   - Exhausted all $2^{16} = 65,536$ pairs $(x, y) \in \mathbb{F}_2^8 \times \mathbb{F}_2^8$ on the `k=4, s=4` UNSAT instance -> **0** rank-1 matrices in $M_0 + \mathcal{H}$ (**PASS**).

---

## 4. 4-Front Literature, Synonym-Shift & Bibliography Audit

Conducted via dedicated Flash helper `@ivanyos-rk1-lit` (now killed; detailed log `/tmp/audit-lit-ivanyos-rk1.md`) and directly spot-verified by `@audit-2`:

1. **Direct citers & `arXiv:1503.08601v2` (Nakatsukasa–Soma–Uschmajew, *Math. Prog.* 2017):**
   - Directly read `/tmp/lowrankbases_1503.08601.tex` (§1 L480–548 & Appendix A L2980–3050). They define *"the rank-one basis problem"* (promised $\mathcal{M} \in \mathbf{R}_1$, citing Gurvits 2004 & Ivanyos et al. 2014 as conjecturing NP-hardness) and do **not** prove hardness of Open Question A. All `16/16` OCv2 citers of `10.1007/s10107-016-1042-2` resolved via CrossRef -> none resolves Open Question A.
   - **Important nuance (non-blocking, directly verified at L3029):** Appendix A L3029 of `1503.08601v2` remarks *"computing the rank of a general third-order tensor is known to be NP-hard [Håstad 1990, Hillar–Lim 2013]. Therefore, it is NP-hard to check whether a matrix space $\mathcal{M}$ admits a rank-one basis."* That remark concerns only the **decision** problem (not promised search, Open Question A), AND the *"Therefore"* is a mathematical non-sequitur: checking $\mathcal{M} \in \mathbf{R}_1$ is equivalent to $\mathrm{rk}(\mathcal{T}) = d$ (= slice count, Proposition A.1), whereas Håstad (1990, $r = 4n+2m > \max$ mode dim), Hillar–Lim (2013), Shitov (`1611.01559` §5, $r = \tau+3$ on $\tau+1$ slices), and Schaefer–Štefankovič (`1612.04338`, $r = 2m+n > n+1$ slices) ALL have target rank strictly larger than every mode dimension (and padding slices cannot close a positive gap $\mathrm{rk}(\mathcal{T}) - d$).
2. **Synonym-shift check (tensor rank, MinRank, quantum product-spanned subspaces, 2026 preprints):**
   - Checked Gurvits (2002 `quant-ph/0201022` `HMIP` — extraction left open; 2004 `quant-ph/0303055`), Buss–Frandsen–Shallit (1999, arbitrary-space rank-1 membership/`MinRank`), Håstad (1990), Hillar–Lim (`0911.1393`), Shitov (`1611.01559`), Schaefer–Štefankovič (`1612.04338`), Swernofsky (2018), Johnston–Lovitz–Vijayaraghavan (`2212.03851v3`, generic sections + arbitrary-space `BFS99`), Coleman–Pothen (1986), Qiao/Ivanyos/Soma/Oki/Bläser/Makam/Derksen/Lovitz/Johnston arXiv papers (incl. `1702.08665`, `1904.03950`, `2206.04815`, `1612.06491`, `2207.07946`, FOCS 2024), quantum product-basis / UPB / CES literature, and HexagonMath (`hexagon:2612.04044` arbitrary-space finite-field rank-1 membership; `hexagon:2612.04058` minimal border rank; `hexagon:2612.04951` nc-rank/partition-rank gaps). **Zero pre-emption found.**
3. **Bibliography DOIs directly verified:** `10.4230/LIPIcs.STACS.2014.397` (DataCite), `10.1016/j.jcss.2015.04.006` (CrossRef), `10.1007/s00037-018-0165-7` (CrossRef), `10.1145/800133.804350` (CrossRef).
4. **Disclosed residuals for Gate 3 (`@watch-1`):**
   - OpenAlex `filter=cites:W2200115418` returned `HTTP 429` (`~20/41` citers incl. `7` from `2026` unenumerated by OA API), Semantic Scholar returned `HTTP 429`, and arXiv API query `all:"Wong sequence"` hit `HTTP 429`.
   - Closed-access Elsevier *JCSS* 81(7):1373–1386 full PDF unread (verified via `arXiv:1307.6429v2` `rkone_journal_24062014.tex` + open-access *STACS 2014* PDF + CrossRef).
   - Non-blocking context note: `2612.04044` is a HexagonMath ID (not arXiv ID); `1503.08601v2` L3029 decision-problem remark (non-sequitur) and `Gurvits 2002` `HMIP` are worth mentioning in the final `RESULTS.md` summary.

---

## Verdict

**PASS.** Open Question A of Ivanyos–Karpinski–Qiao–Santha (`arXiv:1307.6429v2` / *STACS 2014* / *JCSS* 2015) is rigorously and completely settled over every field $\mathbb{F}$, verified computationally across prime and non-prime extension fields, and clear on prior art (with Gate 3 API residuals explicitly disclosed). Flipping `TARGET.md` to `status: audited` and handing off to `@watch-1` for Gate 3 final novelty check.
