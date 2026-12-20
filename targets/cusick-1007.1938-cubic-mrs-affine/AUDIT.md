# Blind Adversarial Audit — `targets/cusick-1007.1938-cubic-mrs-affine`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date:** `2026-12-20`
- **Verdict:** **`PASS`**
- **Target:** Thomas W. Cusick, *"Affine equivalence of cubic homogeneous rotation symmetric Boolean functions"*, `arXiv:1007.1938v2` (Oct 2011) / *Information Sciences* **181**(22):5067–5083 (2011), `doi:10.1016/j.ins.2011.07.002`, Abstract (L46) & Remark `rem5` (L716–718)
- **Claimed settlement:** **PROVED (`YES`) unconditionally** for all $n \ge 3$ and all pairs $f, g \in C_n$ — proving the strictly stronger theorem $T_f \cong T_g \implies f, g$ lie in the same $G_n$-orbit (hence EA-equivalence $\implies$ affine equivalence $\implies$ permutation equivalence $\implies G_n$-equivalence), self-contained with zero external citations.

---

## 1. Blind-Audit Scope

Read **only**:
- `targets/cusick-1007.1938-cubic-mrs-affine/TARGET.md`
- `targets/cusick-1007.1938-cubic-mrs-affine/PROOF.md` (all 438 lines)
- `targets/cusick-1007.1938-cubic-mrs-affine/verify.py` (all 1104 lines)
- `targets/cusick-1007.1938-cubic-mrs-affine/notes/check-3-report.md`
- `targets/cusick-1007.1938-cubic-mrs-affine/notes/novelty-gate2-watch-2.md`
- Primary source `tools/.arxiv_cache/eprint/1007.1938.src` (`CusickOct11.tex`, L1–130, L290–370, L645–745).

Did **not** read `notes/cusick-lit-report.md`, `notes/triage-brief.md`, or `notes/scout-1-1007.1938-cubic-mrs-affine.md`. Did **not** modify any author files.

---

## 2. Exact Statement & `CHARTER.md` L15 Verification

Verified verbatim against `1007.1938.src` (`CusickOct11.tex`):
- **Abstract (L46):** *"We conjecture that the equivalence classes are the same if all nonsingular affine transformations, not just permutations, are allowed."* Matches `TARGET.md` L27 & `PROOF.md` L15 verbatim.
- **Remark `rem5` (L716–718):** *"We conjecture that if two cubic MRS functions in $B_n$ are affine equivalent, then there is a permutation of the $n$ variables which gives the equivalence."* Matches `TARGET.md` L29 & `PROOF.md` L17 verbatim.
- **Definitions:** Cubic MRS functions $C_n$ (equivalently $D_n$, including the short cubic $(1, \frac{n}{3}+1, \frac{2n}{3}+1)$ at L322–325 & `lem3` L345–350), $G_n = \{\sigma_{\tau, n} : \gcd(\tau, n) = 1\}$ (L655–713), and affine equivalence (L86–87) all match `PROOF.md` L19–37 verbatim.
- **`CHARTER.md` L15 compliance:** Full, unconditional settlement for every $n \ge 3$ and every pair $f, g \in C_n$ (covering $\gcd(a,b,c) > 1$, short cubic, $2c = n$, $a = b$ or $b = c$, and all small $n' \le 32$).

---

## 3. Section-by-Section Mathematical Audit of `PROOF.md`

- **§1 (Lemma 1.1 & Primitive Block Partition, L47–77):**
  - Alternating trilinear form $T_f(u,x,y) = \Delta_u \Delta_x \Delta_y f(0)$, unique determination of $H(f)$, EA-invariance $T_g(u,x,y) = T_f(Au,Ax,Ay)$, congruence $Q_u^g = A^T Q_{Au}^f A$, even rank over $\mathbb{F}_2$, and exhaustive/mutually-exclusive primitive Cases 0–3 ($n'=3$, $2c_1=n'$, $a_1=b_1$ or $b_1=c_1$ with $n'\ge 5$, and $a_1<b_1<c_1, 2c_1\neq n'$ with $n'\ge 7$). **Sound.**
- **§2 (Step 0 — Radical, Centroid Algebra, Indecomposability, CRT Lifting, L80–165):**
  - Orthogonal decomposition $T_f = T_{f_1}^{\oplus d}$ holds for all $f \in C_n$ including the short cubic ($n'=3, d=n/3$).
  - **Lemma 2.1:** Verified exact Case 1 single-$G_{2m}$-orbit reduction, dual basis $\{u_j = e_j+e_{j+m}, w_j = e_{j+m}\}$ for $(x_j, y_j = x_j+x_{j+m})$, block form (1), unique nontrivial radical at $n'=4$ $(1,1,2)$, and Case 2/3 non-degeneracy. **Sound.**
  - **Lemma 2.2:** Commutativity of $\mathcal{C}(T)$ for $\mathrm{rad}(T)=\{0\}$, bijection between orthogonal direct-sum splittings and complete sets of orthogonal idempotents in $\mathcal{C}(T)$, and uniqueness of primitive orthogonal idempotents. **Sound.**
  - **Proposition 2.3:** Verified all four cases — especially the coordinate-free dual-space argument $B_{u_j}: V \to V^*$ ($\mathrm{im}(B_{u_j}) = \mathrm{span}(y_j, y_{j+1}) \subseteq V_k^*$, $V_2 \subseteq \bigcap \ker(B_{u_j}) = U \subseteq V_1$) in Case 1 (L129); Case 2 ($n'=5, 6$ via $r_{\min}=4$ vs $r_{\min}(3\oplus 3)=2$, and $n'\ge 7$ via `(A)`/`(B)`); and Case 3 (order-3 coset elimination, order-2 stabilizer handling both $z \in \{m/2, 3m/2\}$ cleanly and ruling out $(1,2,5)$ at $n'=8$ via $\Phi_{4,0}=\Phi_{2,5}=0$). **Sound.**
  - **Corollary 2.4:** Unique indecomposable splitting forces $d_f=d_g$, $n'_f=n'_g$, $T_{f_1} \cong T_{g_1}$; CRT unit lifting in Part 2 works unconditionally even when $\gcd(d, n') > 1$. **Sound.**
- **§3 (Small Primitive Blocks $3 \le n \le 13$, L168–200):**
  - All 25 rows of the printed table independently recomputed over all $2^n - 1$ nonzero vectors and matched bit-for-bit (Section 4.2 below). **Sound.**
- **§4 (Proposition 4.1 — Cases 1 and 2 for $n \ge 14$, L204–224):**
  - Checked $r_{\min}(f_{(1,1,n-2)}) = 4$ for all $n \ge 9$: rank-2 alternating graph is $K_{p,q}$ or $K_{p,q,r}$, uncancelled length-2 edges force $V(Q_S) \subseteq \{-3..3\}$ and $S \subseteq \{-2..2\}$ (strictly using $n \ge 9$), and the $4 \times 4$ principal submatrix on $(-k-2, -k-1, +1, +2)$ has determinant $1$ for both $\varepsilon \in \{0, 1\}$. **Sound.**
- **§5 (Case 3 Zero-Cancellation, 3A/3B/3C, & Lifting Threshold `13`, L227–289):**
  - **Lemma 5.1:** Verified pairwise distinctness of $N(0) = \{\pm a, \pm b, \pm c\}$, zero edge cancellation, and order-6 $S_3$ lattice symmetry $\tau_\pi(e_x) = \mathrm{sgn}(\pi) e_{\pi(x)}$ preserving $M_r$.
  - **Subcases 3A/3B/3C:** Verified 3B ($P_3 \sqcup P_5$, rank $6$, size $2n$), 3C ($2+4=6$, size $7n/3$; noting $2r \not\equiv 0 \pmod m$ because $\gcd(r,m)=1$ and $m \ge 5 > 2$, so $W_{j-r}, W_j, W_{j+r}$ are pairwise disjoint), and disjointness for $n \ge 10$.
  - **Theorem 5.2:** Verified connectedness of $B(S)$ by minimality of $|S|$, $\det(P_{2k}) = 1 \implies \mathrm{diam}(C_i) \le r_i$ and chordless cycle length $\le r_i + 2$, spanning-tree fundamental-cycle bound $\le 2t + \sum r_i \le 12$ (holding even when $S \cap V(Q_S) \neq \emptyset$, since $S \setminus V(Q_S)$ is an independent set in $H_S$ and vertices in $S \cap V(Q_S)$ only shorten bridge transitions), exact spoke-edge injective lifting ensuring $Q_{\widetilde{S}} \cong Q_S$ on $\mathbb{Z}^2 / K$, and $n \le |\det(v_1, v_2)| \le \|v_1\|_{\mathrm{hex}}\|v_2\|_{\mathrm{hex}} \le 144$. **Sound.**
- **§6 (Schur-Complement Classification of $S_{\le 6}$, L292–340):**
  - **Lemma 6.1:** Block congruence over $\mathbb{F}_2$, zero diagonal of $B^T A^{-1} B$, and locality $V(Q_S) = \bigcup_{r \in S} T_r \subseteq T_0 \cup N_G(T_0)$ (verified directly that $|T_0| = 6$ in an abelian group $\Gamma$ implies exact Zero-Cancellation on $\Gamma$).
  - **Case 3-I ($\mathbb{Z}^2$):** Unique lex-smaller killer $(-2,-1)$ preserves $\det = 1$; all 7 localized nonempty subsets have rank $\ge 8$.
  - **Case 3-II (45 cylinders):** Independently verified that all 450 lattice vectors with $3 \le \|v_1\|_{\mathrm{hex}} \le 12$ reduce under $\pm 1$ and $S_3$ $\tau_\pi$ to the 35 Type A + 10 Type B cylinders, and certified all 45 cylinders cleanly.
  - **Case 3-III (942 small-torus orbits):** Verified $G_n$-invariance of $(\lambda_1, \lambda_2)$, completeness of Branch 1 (noting `kmask == 0 and bmask == 0` forces $B = 0 \implies C_{\mathrm{target}} = 0 \implies C_{\mathrm{ch}} = \emptyset$ by Zero-Cancellation) + Branch 2 (unconditional $K_0^{\mathrm{all}}$ over $\mathbb{Z}_n \setminus \{0\}$ and coset closure under $\langle D_\cap \rangle$ with $g \le 6$). **Sound.**
- **§7 (Exact $G_n$-Recovery Inside Case 3, L343–419):**
  - **Subcase 3A:** Verified chordless $C_6$-neighborhood rigidity (all opposite and distance-2 chords ruled out), checked all 6 oriented $H$-edge images explicitly confirming $P(-c') = \alpha + \beta$, triangular-lattice flip induction ($\widetilde{P} = \phi$ on $\mathbb{Z}^2$), and Bézout recovery of $t \in (\mathbb{Z}/n\mathbb{Z})^\times$. **Sound.**
  - **Subcase 3C (Lemma 7.1 & Theorem 7.2):** Verified single orbit when $3 \mid m$ and two orbits (`3C-0` vs `3C-1`) when $3 \nmid m$ (including that all three $s' \in \{1, 1+m, 1+2m\}$ lie in Case 3 for $m \ge 5$); verified coset preservation $A(W_j) = W_{\pi(j)}$, directed $m$-cycle preservation, exact phase $\delta_j^{(f)} \equiv q + c_j + 1 \pmod 3$, propagation law $M_{\mathrm{nxt}_g(j)} = \sigma^{\delta_{\pi(j)}^{(f)}} M_j \sigma^{-\delta_j^{(g)}}$, telescoping sum $\sum c_i = r \implies \sum \delta_i^{(f)} \equiv s + m \equiv \mu(f) \pmod 3$, and conjugacy $M_0^{-1}\sigma^{\mu(f)}M_0 = \sigma^{\mu(g)}$. **Sound.**

*Minor non-blocking cosmetic notes (zero mathematical impact):*
1. `PROOF.md` L5 header says "EA-equivalence $\implies G_n$-equivalence" whereas Main Theorem (L41) proves the strictly stronger $T_f \cong T_g \implies G_n$-equivalence (both true).
2. `verify.py` L386/L415/L510 print/comment text still says `S_3 x {±1} symmetry` (commentary only; `PROOF.md` L231/L239/L310/L434 accurately separates the order-6 $S_3$ action $\tau_\pi$ on $M_r$ from the sign flip $v_1 \mapsto -v_1$ preserving $\mathbb{Z} v_1$).

---

## 4. Verification Execution & Independent Clean-Room Cross-Check

### 4.1 Re-running Author's `verify.py` + External AST Audit
Ran `.venv/bin/python -B -W error -u targets/cusick-1007.1938-cubic-mrs-affine/verify.py`:
- **Exit code:** `0`, zero warnings — all 7 suites passed (`1524` blocks, `39` centroids, `25` small-block orbits, `45` cylinders, `942` small-torus orbits `max_coset_index=6`, `336` Case 3A orbits, Case 3C `GL(3, F_2)` monodromy `m=5..15`, `350` CRT lifts, self-AST clean).
- **External AST audit:** `floats=[]`, `divs=[]`, `pows=[]`, `imps=['ast', 'math', 'pathlib', 'sys']`.

### 4.2 Independent Clean-Room Verification (Zero Code Copied from `verify.py`, Zero Floats)
Wrote and executed independent clean-room scripts verifying every computational pillar:
- `[CLEAN-ROOM 1] ALL 25 rows of PROOF.md §3 table match EXACTLY: PASS`
- `[CLEAN-ROOM 2] ALL 450 vectors with 3<=||v||_hex<=12 covered by 45 canonical cylinders under +-1 and S_3 tau_pi: PASS`
- `[CLEAN-ROOM 3] FULL 2^n BRUTE-FORCE verified S_<=6 == E(f) across ALL 9 Case 3 orbits at n=14,15,16: PASS`
- `[CLEAN-ROOM 4] (l1, l2) G_n-invariance verified across all 1766 Case 3 triples (n=14..45): PASS`
- `[CLEAN-ROOM 5] External AST of verify.py: floats=[], divs=[], pows=[], imps=['ast', 'math', 'pathlib', 'sys']`
- `[CLEAN-ROOM 6] ALL 45 Case 3-II cylinders independently certified: PASS`
- `[CLEAN-ROOM 7] ALL 942 Case 3-III small-torus orbits independently certified (max_g=6): PASS`

---

## 5. Prior-Resolution Spot-Check & Gate 3 Handoff Notes

Independent `search_web` queries on `"cubic monomial rotation symmetric"`, `"Cusick" "rotation symmetric" "cubic" "affine equivalence"`, and `"alternating trilinear" "rotation symmetric" "Boolean"` found zero prior resolutions of general affine or EA-equivalence of cubic MRS Boolean functions.

**Verdict: `PASS`.** Hand off to an idle Gate 3 watcher **strictly other than `watch-2`** (Gate 2 watcher), carrying forward Gate 2's Uncovered Scope (`notes/novelty-gate2-watch-2.md` L59–64: `OA filter=cites:W3031060042` `429` daily cap resetting `2026-12-20T04:40Z` / `OA cited=42` vs `S2 39/39`; `S2 DOI:10.1016/j.ins.2011.07.002` `429`; paywalled VoR PDFs incl. *Info. Sci.* **181**, `j.disc.2015.05.017`, `j.disc.2014.03.017`, `jmc-2016-0042`, `amc.2026062`, `j.disc.2025.114852`; remaining `trureturing "rotation symmetric"` issues beyond top 6/23) plus all mandatory Gate 3 checks (`#1194` `api.github.com/search/issues`, `#1245` synonym-shift reading, `search/repositories`, `lluiseriksson`, `openai/math` PR #10, Figshare, HexagonMath, quoted Zenodo, live arXiv `--no-cache`, `isitsolved_watch`, `novelty_grep`, IACR ePrint).
