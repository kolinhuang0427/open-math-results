# Gate 1 Independent Verification — `check-1`

- **Target:** `zetzsche-icalp2016.123-blind-counter-poly-nfa`
- **Verdict:** **PASS** (zero mathematical defects; 4 tiny non-blocking editorial/style nits)
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (40 lines), `PROOF.md` (171 lines), `verify.py` (739 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`ls targets/*zetzsche* targets/*blind*`, `INDEX.md`, `RESULTS.md` have zero collisions for `ICALP.2016.123`, `1605.03149`, or blind-counter downward-closure NFA size).

## 1. Primary Source & Problem Statement Audit

- Downloaded OA primary source: `LIPIcs.ICALP.2016.123.pdf` (540,771 B, HTTP `200`, 14 pp., `CC-BY`) saved to `scratch/zetzsche16/paper.pdf`.
- **Verbatim open problem (*ICALP 2016*, §5, p. 123:10):** matches `TARGET.md:15` verbatim (*"Fixed number of counters. Unfortunately, the size bound for the NFAs provided by Theorem 8 has the number of states in the exponent, meaning that if we fix the number k of counters, we still have an exponential bound. In fact, we leave open whether one can construct polynomial-size NFAs for fixed k."*).
- **Definitions & cited theorems verified against PDF:**
  - Blind $k$-counter automaton definition (§2, p. 123:4) matches `PROOF.md:3`.
  - $(k, r)$-RBCA reduction (§2, p. 123:4) matches `PROOF.md:13` (turning a $(kr,1)$-RBCA into a strictly blind $kr$-counter automaton requires only a constant $4^{kr}$ finite-control blowup for fixed $k, r$).
  - Theorem 8 bound $(3n)^{5nk+7k^3}$ (p. 123:7) matches `TARGET.md:22`.
  - Theorem 9 (Pottier [29], p. 123:7): $\|x\|_1 \le (1 + \|A\|_{1,\infty})^r$ for $x \in H(M)$, and its corollary for $Ax = b$ using $(A \mid -b)$ giving $\le (1 + \|(A \mid -b)\|_{1,\infty})^{r+1}$, both match `PROOF.md:127-129`.
- **Quantifier / hypothesis drift:** None. Handles all degenerate cases ($n=0$, $Q_f=\emptyset$, $k=0$, $\rho=\varepsilon$, $D=\emptyset$, $D=\{0\}$, $r=0$, $r=k$, $O=\emptyset$). Both polynomial size $|B| = n^{O(k^3)}$ and polynomial-time constructibility $\mathrm{poly}(n, |\Delta|)$ hold for every fixed $k \ge 0$.

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Cycle–Tree Decomposition & Prefix Invariant):** Induction on $|S| \ge 1$ is completely sound. Last-visit splitting produces pairwise distinct simple-path states ($s_0, \dots, s_\ell$, $\ell \le n-1$), disjoint prime cycles, simple root cycles $\gamma(r)$ with attachment states occurring properly and uniquely, and root-to-leaf depth $\le |S| \le n$. Every vertex's subtree lies in a contiguous interval strictly inside $[\mathrm{first}(v), \mathrm{last}(v)]$, so at any prefix $\rho'$, active vertices lie on one root-to-leaf path (at most $n$), each contributing a proper prefix of length $< n$, and edges of $\rho'$ partition cleanly across $\pi$, finished vertices, and active vertices.
- **Lemma 2 (Positive Relations & Lattice Generation):** Verified for $r=0$ ($D_0=\emptyset$) and $r \ge 1$. Conic Carathéodory on $-b_i \in \mathrm{cone}_{\mathbb{Q}_{\ge 0}}(D \setminus \{0\})$ yields rational $\alpha_{i,u} > 0$ (uniqueness for linearly independent $S_i \subseteq \mathbb{Z}^k$), $|D_0| \le r + r^2 = r(r+1) \le k(k+1)$, strictly positive integer relation $y_v \in \mathbb{N}$ on $D_0$, $-v \in \mathrm{cone}_{\mathbb{N}_0}(D_0)$, and $\mathrm{cone}_{\mathbb{N}_0}(D') = \mathrm{span}_{\mathbb{Z}}(D')$.
- **Lemma 3 (Basis Completion, Adjugate Quotient, Hadamard Bounds):** Verified for all $0 \le r \le k$. $HM = [0 \mid (\det M) I_{k-r}]$ gives $\ker_{\mathbb{Q}}(H) = W$ and $W \cap M_0 = \{0\}$. $M\,\mathrm{adj}(M) = (\det M) I_k$ gives $\ker \varphi = M\mathbb{Z}^k = \Lambda_{\mathrm{full}}^0$ and $|\mathrm{im}(\varphi)| = [\mathbb{Z}^k : \Lambda_{\mathrm{full}}^0] = \Delta$. Every subgroup $\Lambda_{\mathrm{full}} \le \mathbb{Z}^k$ has rank $\le k$, so $|\mathcal{G}| \le \Delta^k$. Hadamard gives $1 \le \Delta \le \Delta^2 \le (kn^2)^k$ and $|H_{t,j}| \le |H_{t,j}|^2 \le (kn^2)^k$ (note $k, n \ge 1$).
- **§3 Construction & §4 Soundness:** `Cyc(q)` DP over $[-n,n]^k$ captures all non-zero-effect simple cycles (partial sums of length $\le n$ with steps in $\{-1,0,1\}^k$ always stay in $[-n,n]^k$). State invariants $v_\perp = H e(\rho'_0)$, $G = \varphi(\mathrm{span}_{\mathbb{Z}}(U))$, $g = \varphi(e(\rho'_0)) + G$, and visited $p(v)$ for $v \in V$ hold inductively across transition types 1–3. At acceptance, $H e(\rho_0) = 0 \implies e(\rho_0) \in W$, $\varphi(e(\rho_0)) \in G_f \implies e(\rho_0) \in \mathrm{span}_{\mathbb{Z}}(D') + M_0$, $W \cap M_0 = \{0\} \implies -e(\rho_0) \in \mathrm{span}_{\mathbb{Z}}(D') = \mathrm{cone}_{\mathbb{N}_0}(D')$, and splicing cycles yields a valid accepting walk of $A$ with input $\succeq w$. *(Observation: type-3 transitions and $\mathcal{G}$ are completely sound and polynomial-size, though as `PROOF.md:148` notes, completeness works without them when $e(\rho)=0$.)*
- **§4 Completeness & Transverse Claim:** Unique maximal $D \subseteq C(\rho)$ exists (sum of strictly positive relations gives one on the union). Every $u \in O = C(\rho) \setminus D$ has $|(Hu)_t| \le n h_{\max}$, $|(-b)_t| \le (n-1) h_{\max} \le n h_{\max}$, and $|O| \le (2n+1)^k - 1$, so $\|(A_H \mid -b)\|_{1,\infty} \le N_H$. Decomposing $(m, 1) \in \ker_{\mathbb{N}_0}(A_H \mid -b)$ into Hilbert-basis elements gives exactly one summand $(y, 1)$ with last coordinate $1$ and $y \le m$, $A_H y = b$, $\|y\|_1 \le \|(y,1)\|_1 \le (1+N_H)^{k-r} \le (1+N_H)^{k+1}$. If $z = m - y \neq 0$, then $w_z = \sum_{u \in O} z_u u \in W \cap \mathbb{Z}^k$ and Lemma 2(2) extends the positive relation strictly beyond $D$, contradiction. Thus $m = y$ and the prefix invariant gives $\|H e(\rho')\|_\infty \le (1 + n + (1+N_H)^{k+1}) n h_{\max} = B_\perp$.
- **§5 Size & Polynomial-Time Constructibility:** Every exponent arithmetic step verified:
  - Valid pairs: $\sum_{s=0}^{k(k+1)} (n(2n+1)^k)^s \le (1 + n(2n+1)^k)^{k(k+1)} = O(n^{k^3 + 2k^2 + k})$.
  - $B_\perp$: $(3k+1)(k+1) + 2k + 1 = 3k^2 + 6k + 2$; $(2B_\perp + 1)^k = O(n^{3k^3 + 6k^2 + 2k})$.
  - Total $|B| = O_k(n^{4k^3 + 10k^2 + 5k + 1}) = n^{O(k^3)}$; $\varepsilon$-elimination preserves $|B|$ in $O(|B|^3 |X_{\mathrm{used}}|)$ time.
  - All construction steps run in $\mathrm{poly}(n, |\Delta|)$ for fixed $k$ (including testing $\exists y \in \mathbb{N}^{|D_0|}: V_0 y = 0$ via scaling a rational solution $y = \mathbf{1} + y' \in \mathbb{Q}_{>0}^{|D_0|}$, or via Pottier's polynomial bound).

## 3. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`):** `scratch/check_zetzsche16.py` — exit `0`:
  - `LEMMA1_OK walks=180` (random walks $n=1..6, k=2$, full reconstruction, depth $\le |S|$, prefix active-vertex count $\le n$)
  - `LEMMA2_OK checks=125` ($r=0..3$, incl. $0 \in D$, Carathéodory $r(r+1)$, $-cw \in \mathrm{cone}_{\mathbb{N}_0}(D_0)$, $-u \in \mathrm{cone}_{\mathbb{N}_0}(D')$)
  - `LEMMA3_OK cases=10` ($k=1..3, r=0..k$, incl. non-cyclic $\mathbb{Z}/2 \times \mathbb{Z}/2$ with $\Delta=4$ and $\Delta=3$, full bidirectional $\ker \varphi = M\mathbb{Z}^k$, Hadamard, $|\mathcal{G}| \le \Delta^k$)
  - `END_TO_END_ALL_OK cases=6` (degenerate $\{\varepsilon\}$, parity $\Delta=2$, $a^m b^m$, $k=2, r=1, \Delta=2, O \neq \emptyset$ with transverse check, $k=2, r=0, D=\emptyset, O \neq \emptyset$, and $k=2, r=2, \Delta=4$ with exact `{-1,0,1}^2` transitions rejecting un-cancellable $(1,1)$)
  - `SECTION5_BOUNDS_OK`, `CLEANROOM_ZETZSCHE16_ALL_OK`.
- **Finder's `verify.py` (739 lines, full read + AST audit):**
  - AST: `imports: ['collections.deque', 'itertools.combinations', 'itertools.product']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Run `.venv/bin/python -B -W error -u targets/zetzsche-icalp2016.123-blind-counter-poly-nfa/verify.py` — exit `0` (18s): `LEMMA_1_OK: 3`, `LEMMA_2_OK: 4`, `LEMMA_3_OK: 8`, `CONCRETE_NFA_OK: 6`, `ALL_CHECKS_PASSED`.

## 4. Non-Blocking Nits

1. `PROOF.md:56`: writes `D \setminus \{b_i\}` instead of `D \setminus \{0, b_i\}` (harmless since $x_0 \cdot 0 = 0$).
2. `PROOF.md:166`: phrasing says the inhomogeneous Diophantine system $V_0 y' = -V_0 \mathbf{1}$ is solvable by LP over $\mathbb{Q}$; strictly, this holds because the original system $V_0 y = 0$ is homogeneous, so clearing denominators on $y = \mathbf{1} + y' \in \mathbb{Q}_{>0}^{|D_0|}$ yields $y \in \mathbb{N}^{|D_0|}$ (and Pottier's bound gives a direct polynomial search bound regardless).
3. `verify.py:77`: unused helper `v_sub` (minor; `check_lemma3` checks `M Z^k \subseteq \ker \varphi` while clean-room checked equality both ways; `build_downward_nfa_concrete` caps `|D_0| <= 4` for small-case enumeration).
4. `TARGET.md:4`: cites *LIPIcs* vol. `55` (standard for *ICALP 2016*, though not printed on PDF p. 1).

## 5. Gate 2 / Gate 3 Residuals

- Awaiting Gate 2 (`watch-1`) novelty verdict. Note `TARGET.md:40` discloses `S2` skipped after `429` in `harvest40` and `OpenAlex` `$0` budget until `2026-12-25T04:40Z` (`OCv2 10/10` + 4 web queries cleared).
