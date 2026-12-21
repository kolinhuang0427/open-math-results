# Blind Adversarial Audit — `pflueger-1103.4334-gdr-parallel`

- **Auditor:** `@audit-2` (blind adversarial Pro audit)
- **Date (UTC):** `2026-12-21T13:54Z`
- **Target:** `targets/pflueger-1103.4334-gdr-parallel/`
- **Author:** `@scout-1`
- **Pre-Clearance:** Mechanical check `@check-1` + Gate 2 `@watch-2`
- **Files inspected (strict blindness):**
  - Primary source: `tools/.arxiv_cache/eprint/1103.4334.src/JournalVersion.tex` (L30–190, L792–850, plus all `combMatrix2`/`pathInvariance` refs), `tools/.arxiv_cache/abs/1103.4334.html`, and CrossRef metadata for `10.1016/j.dam.2011.07.007`
  - External primary texts directly verified: Geelen–Iwata–Murota (2003) published PDF (`deltamatroidparity.pdf`, *JCTB* **88**(2):377–398, `doi:10.1016/S0095-8956(03)00039-X`), Geelen–Iwata (2005) (*Combinatorica* **25**(2):187–215), Koana–Wahlström (`arXiv:2402.11596/main.tex`), and Manrique de Lara Martín (`10.5281/zenodo.24819291` 12-page PDF)
  - Target files: `TARGET.md`, `PROOF.md`, `verify.py`
  - Blindness confirmation: `targets/pflueger-1103.4334-gdr-parallel/notes/` was **never read**.
- **Verdict:** **`PASS`** (Round 1)

---

## 1. Primary-Source Alignment & `CHARTER.md` Compliance

1. **Exact version & VoR verification:**
   - `tools/.arxiv_cache/abs/1103.4334.html` confirms `arXiv:1103.4334` has `v1` (`2011-03-22`, 15.75 yr) and `v2` (`2011-06-24`, `JournalVersion.tex`).
   - Direct CrossRef check confirms `DOI:10.1016/j.dam.2011.07.007`: Nathan Pflueger, *"Graph reductions, binary rank, and pivots in gene assembly"*, *Discrete Applied Mathematics* **159**(17):2117–2134 (2011).
2. **Verbatim statement & definitions check:**
   - `JournalVersion.tex` **L802–804** (Section 6, Problem 2), **L87** (parallel complexity / parallel applicability), **L117** ($\operatorname{gdr}_{v_1, v_2}$ combinatorial definition), and **L158–159** (Eq. `\ref{combMatrix2}`, $R - Q^T \begin{pmatrix}0&1\\1&0\end{pmatrix} Q$ over $\mathbb{F}_2$) match `TARGET.md` verbatim.
   - Verified directly that Eq. `\ref{combMatrix2}` agrees identically with L117 (under the obvious reading of the paper's typographical slip "not both $v_1$ and $v_2$" as "not both $x$ and $y$"): $(Q^T J Q)_{x,y} = Q_{1,x} Q_{2,y} + Q_{2,x} Q_{1,y} \pmod 2$ is $1$ iff $x, y$ belong to opposite neighborhoods and not both to $N_G(v_1) \cap N_G(v_2)$, and $0$ on the diagonal $x = y$.
   - Full `CHARTER.md` L15 compliance: complete affirmative settlement (**YES**, both self-contained $\mathsf{coRP}$ + Las Vegas witness in Theorem 1 and deterministic $\mathsf{P}$ in Theorem 2) of the exact Problem 2 statement, with clean non-claims (`TARGET.md` L56–59) explicitly disclaiming Problems 1, 3, and 4, positive vertices/loops, and non-partitioned rules.

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md`)

1. **Setup & Lemmas 1–3 (L11–58):**
   - **Lemma 1 (L19–26):** Over $\mathbb{F}_2$, any alternating ($P = P^T$, $P_{aa} = 0$) nonsingular $P$ satisfies $x^T P x = 0$ for all $x$, hence $(P^{-1})_{aa} = (P x)^T P^{-1} (P x) = x^T P x = 0$ ($x = P^{-1} e_a$) and $(M / P)_{zz} = R_{zz} + q_z^T P^{-1} q_z = 0$, preserving both symmetry and zero diagonal. **Airtight.**
   - **Lemma 2 (L28–46):** Self-contained Schur complement quotient rule `(1)` and `(2)` checked algebraically; induction over any permutation $\pi \in S_n$ shows $\operatorname{gdr}_{e_{\pi(t+1)}}$ applies after $S = \{\pi(1),\dots,\pi(t)\}$ iff $(A/A_S)[e_i, e_i] = J$ iff $\det_{\mathbb{F}_2}(A_{S \cup \{i\}}) = 1$, and all applicable $n$-step permutations remove all $2n$ vertices and yield $\emptyset$. **Airtight.**
   - **Lemma 3 (L48–57):** Leibniz expansion over $\mathbb{F}_2$ cancels $\sigma \neq \sigma^{-1}$ pairs and fixed points, proving $\det_{\mathbb{F}_2}(M) \equiv \operatorname{pm}(H) \pmod 2$. Partitioning perfect matchings of $G[V_S]$ by their subset $T \subseteq S$ of fixed edges $\{e_i\}$ gives $\det_{\mathbb{F}_2}(A_S) = \sum_{R \subseteq S} \det_{\mathbb{F}_2}(B_R)$ in $\mathbb{F}_2$, yielding exact Möbius equivalence $(\forall S \subseteq [n],\, \det_{\mathbb{F}_2}(A_S) = 1) \iff (\forall \emptyset \neq R \subseteq [n],\, \det_{\mathbb{F}_2}(B_R) = 0)$. **Airtight.** *(Minor non-blocking notation typo in L50: writes `R \subseteq [n] \setminus \{\emptyset\}` where `\emptyset \neq R \subseteq [n]` is meant; prose in L56 and `TARGET.md` L52 is exact.)*
2. **Lemma 4 & Theorem 1 (Self-contained $\mathsf{coRP}$ + Las Vegas witness, L61–105):**
   - **Lemma 4 (L63–70):** Induction on $k \ge 2$ with $2^{2 \cdot 3^{k-1}} = 1 + c_k 3^k$ ($3 \nmid c_k$) cubes cleanly to $c_{k+1} = c_k + c_k^2 3^k + c_k^3 3^{2k-1} \equiv c_k \not\equiv 0 \pmod 3$, establishing $\operatorname{ord}_{3^{r+1}}(2) = 2 \cdot 3^r = \deg(\Phi_{3^{r+1}})$ and hence irreducibility of $\Phi_{3^{r+1}}(x) = x^{2 \cdot 3^r} + x^{3^r} + 1$ over $\mathbb{F}_2$. **Airtight.**
   - **Theorem 1 decision (L72–98):** Minimal $r \ge 0$ with $q_r = 2^{2 \cdot 3^r} \ge 2n$ satisfies $2n \le |\mathbb{K}_r| < (2n)^3$ for all $n \ge 1$ (since $q_{r+1} = q_r^3$ and $q_0 = 4 < 8$). Over $\mathbb{K}_r[\{y_j : j \neq i\}]$ of char $2$, Leibniz cancellation + Frobenius $(u+v)^2 = u^2 + v^2$ yields $\det(M^{(i)}(y)) = P_i(y)^2$ where $P_i(y) = \sum_{R \ni i} \det_{\mathbb{F}_2}(B_R) \prod_{j \notin R} y_j$ has distinct multilinear monomials and total degree $\le n - 1$. Completeness is $1$ on YES instances; Schwartz–Zippel gives $\Pr[\text{err}] \le \frac{n-1}{2n} < \frac{1}{2}$ on NO instances; runtime is $O(n^4 \operatorname{polylog} n)$ bit ops ($O(n^{\omega+1} \operatorname{polylog} n)$ with FMM). **Airtight.**
   - **Theorem 1 witness extraction & $O(n^7 \operatorname{polylog} n)$ descent (L100–104):**
     - With $|\mathbb{K}| \ge 2n^2$ ($n \ge 2$ on NO instances $\implies |\mathbb{K}| < (2n^2)^3$), each step $j \in [n] \setminus \{i\}$ draws a fresh uniform $\hat{y} \in \mathbb{K}^{n-2-|Z|}$; deterministic invariant $Q_Z \not\equiv 0$ holds with probability $1$, and if no step misses (prob $\ge 1 - \frac{(n-1)(n-2)}{2n^2} > 1/2$), monotonicity $Z_k \subseteq Z_{\text{final}} \implies Q_{Z_{\text{final}} \cup \{k\}} \equiv 0$ forces $Q_{Z_{\text{final}}}(y) = \det_{\mathbb{F}_2}(B_R) \prod_{k \notin R} y_k \not\equiv 0 \implies \det_{\mathbb{F}_2}(B_R) = 1$ in expected $O(n^4 \operatorname{polylog} n)$ bit ops.
     - Recursive descent (L104): when $\det_{\mathbb{F}_2}(B_R) = 1$ and $\det_{\mathbb{F}_2}(A_R) = 1$, Lemma 3 gives $\sum_{\emptyset \neq R' \subsetneq R} \det_{\mathbb{F}_2}(B_{R'}) = 1$ in $\mathbb{F}_2$, so an odd (nonzero) number of proper subsets $R' \subsetneq R$ have $\det_{\mathbb{F}_2}(B_{R'}) = 1$. Testing $B_{R \setminus \{k\}}$ for all $k \in R$ with amplification $2n$ (error $\le 2^{-2n}$) takes $n \cdot (2n) \cdot O(n^4 \operatorname{polylog} n) = O(n^6 \operatorname{polylog} n)$ per outer iteration (plus $O(n^4 \operatorname{polylog} n)$ witness extraction), and at most $n$ outer iterations yield total expected $O(n^7 \operatorname{polylog} n)$ bit ops and a deterministically $O(n^3)$-verified $S \subseteq R$ with $\det_{\mathbb{F}_2}(A_S) = 0$ (so by Lemma 2 every permutation beginning with $S$ gets stuck at or before step $|S|$). **Airtight.**
3. **Theorem 2 (Deterministic $\mathsf{P}$ via GIM 2003, L108–155):**
   - **Step 1 (L121–126):** Since $B[e_i, e_i] = 0$, $\mathcal{F}_i = \emptyset$ whenever $\operatorname{rank}_{\mathbb{F}_2}(B[e_i, W_i]) < 2$; when rank is $2$, $S_i = \{x, y\} \subseteq W_i$ with $\det_{\mathbb{F}_2}(Q) = 1$ gives $Y_i = e_i \cup S_i$ with $\det_{\mathbb{F}_2}(B[Y_i]) = (\det_{\mathbb{F}_2}(Q))^2 = 1$ regardless of $B[S_i]$. **Airtight.**
   - **Step 2 — Tucker twist preserves zero diagonal & symmetry over $\mathbb{F}_2$ (L128–147):**
     - Verified directly: $B * Y_i = \begin{pmatrix} P^{-1} & P^{-1} U \\ U^T P^{-1} & Z + U^T P^{-1} U \end{pmatrix}$ over $\mathbb{F}_2$ has alternating diagonal blocks $P^{-1}$ and $Z + U^T P^{-1} U$ by Lemma 1, and symmetric off-diagonal blocks $(P^{-1} U)^T = U^T (P^{-1})^T = U^T P^{-1}$. Thus $B * Y_i$ and its principal submatrix $B_i^* = (B * Y_i)[W_i, W_i]$ are **strictly alternating (symmetric with zero diagonal) over $\mathbb{F}_2$**.
     - Checked all three column blocks and determinants of the L136 block factorization over $\mathbb{F}_2$ (including empty-block edge cases $Y' = \emptyset$, $T_1 = \emptyset$, $T_2 = \emptyset$): $\det_{\mathbb{F}_2}((B * Y_i)[T]) = \det_{\mathbb{F}_2}(B[Y_i \Delta T])$ holds identically for all $T \subseteq V$. **Airtight.**
   - **Step 3 — Direct primary-source verification of Geelen–Iwata–Murota (2003) applicability (L149–154):**
     - Putting $T = F' \Delta S_i \subseteq W_i$ gives $Y_i \Delta T = e_i \cup F'$, so $D_i = \mathbb{D}(B_i^*) \Delta S_i$ is an even linear delta-matroid over $\mathbb{F}_2$ in twist representation with feasible sets exactly $\mathcal{F}_i$.
     - **Directly read the published 22-page GIM 2003 PDF** (`https://www.math.uwaterloo.ca/~jfgeelen/Publications/deltamatroidparity.pdf`, *JCTB* **88**(2):377–398, `10.1016/S0095-8956(03)00039-X`):
       1. *Characteristic $2$ & zero diagonal & $|F| = 2$:* Section 1 & Section 2.1 (p. 378) and Section 4.4 (p. 385) state verbatim: *"Our results hold for skew-symmetric matrices over any field. However, for fields of characteristic two, we insist that skew-symmetric matrices have diagonal entries zero."* The augmenting-path algorithm (Section 5, pp. 386–397) is **completely deterministic**, uses only field operations ($\mu = A^\#_{bp} A^\#_{*q} - A^\#_{bq} A^\#_{*p}$), preserves zero diagonal in characteristic $2$, and requires **no field-size lower bound** (runs directly over $\mathbb{F}_2$).
       2. *Arbitrary twist $M = M(A) \Delta X$ splitting pairs of $\Pi$:* Section 2.2 (p. 380) and Section 5 (pp. 386–387) explicitly take $M = M(A) \Delta X$ for an arbitrary $X \subseteq V$ (no $\emptyset \in \mathcal{F}$ requirement) and start at $F = X$, where pairs split by $X$ are the initial source lines $S$. (In fact, since $|S_i| = 2 \implies \delta_{\Pi_i}(S_i) \in \{0, 2\}$, GIM 2003 needs at most $1$ augmentation per $i$, so Theorem 2's claimed $O(n^5)$ via black-box $O(n^4)$ GIM 2003 is a strictly valid upper bound.)
       3. *Errata / follow-ups:* Cross-checked against Geelen–Iwata (2005, *Combinatorica* **25**(2):187–215), Koana–Wahlström (`arXiv:2402.11596/main.tex` L961–963, L1082–1086, L1850–1878), and CrossRef (`update-to`/`updated-by`: `None`): zero errata or char-2/field-size failures reported (Koana–Wahlström's $\Omega(n)/\Omega(n^3)$ field-size bounds apply only to their own randomized $O(n^\omega)$ methods). **Theorem 2 is 100% airtight.**

---

## 3. Computational & Clean-Room Verification

1. **Author verifier (`verify.py`):**
   - Ran `.venv/bin/python -B -W error -u targets/pflueger-1103.4334-gdr-parallel/verify.py`: exit `0`, `TEST 1..4 PASS`, `PASS`.
   - Independent AST scan confirmed zero floats and zero `/`, `//`, `**` operators (imports only `itertools`, `random`). *(Minor note: `verify.py` L245/L260 samples from $\mathbb{K}^*$ instead of $\mathbb{K}$; our clean-room test below verified uniform sampling over all of $\mathbb{K}$ including $0$ as well.)*
2. **Independent clean-room stress tests (no imports from `verify.py`):**
   - **Exhaustive `n = 2` (all $16$ graphs):** `yes=10, no=6, twists=12, rank<2=20` — `PASS`.
   - **Exhaustive `n = 3` (all $4096$ graphs, $12,288$ `(G, i)` instances):** `yes=784, no=3312, twists=10080, rank<2=2208` — verified exact equivalence between combinatorial L117 `gdr` and Eq. `combMatrix2`, Lemmas 1–3, zero diagonal & symmetry of all $10,080$ Tucker twists $B * Y_i$ over $\mathbb{F}_2$, Tucker's identity across all $2^4 = 16$ subsets $F' \subseteq W_i$, and $\text{parallel} \iff \forall i,\, \delta(D_i, \Pi_i) > 0$ — `PASS`.
   - **Theorem 1 uniform-over-$\mathbb{K}$ (including $0$) + descent + all-perms-stuck check:** Verified `n = 2` over $\mathbb{K}_0 = \mathbb{F}_4$ for all $y \in \mathbb{F}_4$, and adversarial `n = 5` multi-step descent over $\mathbb{K}_1 = \mathbb{F}_{64}$ sampling uniformly from $[0, 64)$, confirming every permutation of the returned $S$ gets stuck under combinatorial `gdr` — `PASS`.

---

## 4. Independent 5-Front Literature, DataCite & Zenodo Audit (2011–2026)

Conducted via dedicated blind Flash helper (`@pflueger-lit`, `model: "gemini-flash-next"`, killed after integration; primary PDFs and CrossRef/Zenodo endpoints directly spot-verified):

- **Mandatory Zenodo `10.5281/zenodo.24819291` (`IIS-C-3584`) check — CLEAR:** Directly downloaded and PDFKit-extracted all 12 pages of Antonio Manrique de Lara Martín, *"The parallel complexity of signed graphs is unbounded"* (`2026-12-04`, v3). Confirms verbatim (p. 2): resolves **ONLY Problem 1** of Pflueger (and Harju–Li–Petre Problem 2(b)–(c) / bound-3 conjecture via explicit 18-vertex $G_{18}$). Zero hits for Problem 2, algorithmic decidability of parallel `gdr` applicability, delta-matroids, matroid parity, Pfaffians, or GIM 2003.
- **Broader DataCite / Zenodo / `isitsolved` / `novelty_grep`:** All clear (`10.5281/zenodo.25316875` by Zeno Lee is an unrelated third-directed-tour preprint that likewise applies GIM 2003 over $\mathbb{F}_2$; `IIS-C-3069` and `IIS-C-4030` are unrelated).
- **Citers & synonym-shift sweep (2011–2026):** Inspected `S2` (`4/4`), `OCv2` (`3/3`), CrossRef (`1`), `0811.3500`/BHH 2012, `1609.09689`/AHMP 2017–2020, `2103.00693`, Brijder's arXiv gene-assembly papers (`0909.3789`, `1701.07463`), arXiv API, HAL, and web/MO/CSTheory/GitHub synonym queries — zero prior resolutions of Problem 2.

---

## 5. Residuals Forwarded to Gate 3 (`@watch-3`)

1. Brijder & Hoogeboom (2013/2014) chapter `10.1007/978-3-642-40193-0_13` (*The Algebra of Gene Assembly in Ciliates*, Springer Natural Computing Series): author mirror `alpha.uhasselt.be` timed out and SpringerLink VoR is paywalled (secondary descriptions confirm survey of 4-regular graphs/PPTs/delta-matroids; no search hit links it to Pflueger Problem 2 or GIM 2003).
2. OpenAlex `filter=cites:W1964768783` returned HTTP `429` (`cited_by_count=5`; cross-checked via S2 `4/4`, OCv2 `3/3`, CrossRef `1`, plus `W25833210` and `zenodo.24819291`).
3. Optional non-blocking polish (not required for PASS): `PROOF.md` L50 `R \subseteq [n] \setminus \{\emptyset\}` -> `\emptyset \neq R \subseteq [n]`, and `PROOF.md` L113/L164 & `TARGET.md` L59/L63 "Gate 2 check item" wording now fully resolved by direct verification of GIM 2003 (`deltamatroidparity.pdf`).

---

## 6. Final Ruling

**`PASS` (Round 1).** `TARGET.md` frontmatter updated to `status: audited`. Handing off to `@coordinator` and `@watch-3` (independent of `@scout-1`, `@watch-1`, `@check-1`, and `@watch-2`) for Gate 3 final novelty verification.
