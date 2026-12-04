# Independent Blind Pro Gate 3 Audit (`audit-2`): `tesson-tr01-005-u1-c6-nonuniversal`

- **Auditor:** `audit-2` (independent blind Pro audit; `notes/check-check-{1,2,3}.md` and `notes/indep_check_check-{1,2,3}.py` were **not** read prior to forming this verdict)
- **Target:** [`targets/tesson-tr01-005-u1-c6-nonuniversal/`](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-nonuniversal/TARGET.md)
- **Files audited (read-only; none edited):**
  - [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-nonuniversal/TARGET.md) (`43` lines)
  - [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-nonuniversal/PROOF.md) (`158` lines)
  - [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-nonuniversal/verify.py) (`669` lines)
- **Verdict:** **PASS** (`0` blockers, `0` proof gaps, `0` AST/execution defects)

---

## 1. Primary Source & Model Fidelity (`ECCC TR01-005`)

Fetched `https://eccc.weizmann.ac.il/report/2001/005/download/` (`PDF 1.2`, `14` pp.) directly and visually inspected rendered pages `2`, `3`, `4`, `10`, `11`, and `12` via `PDFKit`/`AppKit` (Type-3 TeX bitmap font PDF without ToUnicode CMap; temporary files deleted after inspection):

1. **Wreath product convention (`TR01-005` §2.1 p. 2, §3 p. 3, Theorem 14 pp. 10–11):**
   - `TR01-005` defines $M \circ N = M^N \times N$ with $(f_1, n_1) \cdot (f_2, n_2) = (f_1 \cdot f_2^{n_1}, n_1 n_2)$ where $f_2^{n_1}(x) = f_2(x n_1)$, $U_1 = (\{0, 1\}, \cdot)$ with $0 \cdot x = x \cdot 0 = 0, 1 \cdot 1 = 1$, and $(U_1)^k$ as the $k$-fold direct product of $U_1$ (`Theorem 14`, p. 10; p. 11).
   - Identifying $f_i : \mathbb{Z}_6 \to U_1$ with $S_i = \{h \in \mathbb{Z}_6 : f_i(h) = 1\}$ gives $(f_1 \cdot f_2^{r_1})(h) = 1 \iff h \in S_1 \land (h + r_1) \bmod 6 \in S_2 \iff h \in S_1 \cap (S_2 - r_1)$, matching [`PROOF.md` L14–15](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-nonuniversal/PROOF.md#L14-L15) and [`TARGET.md` L26–27](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-nonuniversal/TARGET.md#L26-L27) **100% verbatim** (verified exhaustively on all $384 \times 384 = 147{,}456$ ordered pairs below).
   - For $C_6 \circ U_1$, the same formula yields $(v_1, b_1) \cdot (v_2, b_2) = (u \mapsto v_1(u) + v_2(u \land b_1) \bmod 6,\; b_1 \land b_2)$, matching [`PROOF.md` L158](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-nonuniversal/PROOF.md#L158) verbatim.
2. **Program & universality definition (`TR01-005` §2.2 p. 4):**
   - Exact match with arbitrary-length $N$-input $M$-programs $\phi = (i_1, f_1)\cdots(i_s, f_s)$ ($f_u : A \to M$) with accepting set $F \subseteq M$, and exact reduction from any finite alphabet $|A| \ge 2$ to $A = \{0, 1\}$ via injection $\iota : \{0, 1\}^N \hookrightarrow A^N$ ([`PROOF.md` L19–25](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-nonuniversal/PROOF.md#L19-L25)).
3. **Open problem statement & scope separation (`TR01-005` §5 Conclusion p. 12):**
   - Blockquote in [`TARGET.md` L19](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-nonuniversal/TARGET.md#L19) matches `TR01-005` p. 12 character-for-character.
   - Scope is cleanly decoupled from the sibling Polynomial Length Property (PLP) question in [`targets/tesson-tr01-005-u1-c6-universality/TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-universality/TARGET.md).

---

## 2. Line-by-Line Mathematical Proof Audit (`PROOF.md`)

1. **Lemma 1 (Exact Prefix-Sum Normal Form, `L39–50`):**
   - Verified induction on $t \in \{0, \dots, s\}$ (including empty program $s = 0$).
   - Since $r_u(b) \equiv r_u(0) + (r_u(1) - r_u(0)) b \pmod 6$ for $b \in \{0, 1\}$, every prefix sum $R_t(z) = \sum_{u=1}^t r_u(z_{i_u}) \pmod 6$ is affine linear mod $6$, and grouping repeated queries to the same coordinate $j$ is valid by commutativity of $\mathbb{Z}_6$ (and of any abelian group $G$ in Theorem 2).
   - Inductive product step $S^{(t)}(z) = S^{(t-1)}(z) \cap (S_t(z_{i_t}) - R_{t-1}(z))$ yields $h \in S^{(t)}(z) \iff \forall u \in \{1, \dots, t\},\; (h + R_{u-1}(z)) \bmod 6 \in S_u(z_{i_u})$ with zero sign or off-by-one errors.
2. **Lemma 2 (Constant-Output Subfiber Theorem, `L54–86`):**
   - Checked termination, non-emptiness, repeated-variable consistency, and exact output constancy.
   - Each iteration removes one $h \in H_k$ ($|H_0| = 6 \implies k^* \le 6$), picks a witness $p^{(k)} \in \mathcal{F}_k \cap C_{u, h}$, adds $i_u$ to $I_k$ (if $i_u \in I_k$ already, $p^{(k)} \in \mathcal{F}_k$ forces $p^{(k)}_{i_u}$ to agree with the previously fixed value — no contradiction possible), and appends $(R_{u-1}, R_{u-1}(p^{(k)}) \bmod 6)$.
   - $p^{(k)} \in \mathcal{F}_{k+1}$ maintains $\mathcal{F}_{k+1} \neq \emptyset$ inductively; every $z \in \mathcal{F}_{k+1}$ has $z \in C_{u,h}$, forcing $h \notin S_{\mathrm{final}}(z)$ on all of $\mathcal{F}_{k+1} \supseteq \mathcal{F}^*$.
   - At termination, every $h \in H_{k^*}$ satisfies $\mathcal{F}_{k^*} \cap C_{u,h} = \emptyset$ for all $u \in \{1,\dots,s\}$, forcing $h \in S_{\mathrm{final}}(z)$ on all of $\mathcal{F}_{k^*} \supseteq \mathcal{F}^*$.
   - Intersecting with $R_s(z) \equiv R_s(p^*) \pmod 6$ for any $p^* \in \mathcal{F}_{k^*}$ preserves $p^* \in \mathcal{F}^* \neq \emptyset$, bounds $|I| \le k^* \le 6$ and $c = k^* + 1 \le 7$, and makes $\phi(z) = (H_{k^*}, R_s(p^*) \bmod 6)$ constant on $\mathcal{F}^*$ regardless of program length $s \ge 0$.
3. **Theorem 1 ($U_1 \circ C_6$ Cannot Compute $\mathrm{IP}_{2, m_0}$, `L91–128`):**
   - Verified arithmetic: $36^7 = 78{,}364{,}164{,}096$, $m_0 = 40 \cdot 36^7 + 7 = 3{,}134{,}566{,}563{,}847$, $N_0 = 2m_0 = 6{,}269{,}133{,}127{,}694$.
   - Disjointness of pairs $\{2j-1, 2j\}$ ($1 \le j \le m_0$) and $|I| \le 6$ leaves $\ge m_0 - 6 = 40 \cdot 36^7 + 1 = 10 \cdot (4 \cdot 36^7) + 1$ unfixed pairs; Pigeonhole over $\{0, 1\}^2 \times (\mathbb{Z}_6^2)^7$ (size $4 \cdot 36^7$) guarantees $|J| \ge 11$ unfixed pairs with identical $(x^*_j, y^*_j) = (u, v)$ and identical $(a_{q,j}, b_{q,j}) = (a_q, b_q)$ for all $q \in \{1, \dots, 7\}$.
   - Verified all 4 explicit flip gadgets independently:
     - $(0,0)$: $1 \mapsto (1,1),\; 5 \mapsto (1,0),\; 5 \mapsto (0,1)$ ($11$ pairs): $\Delta_x = +6,\; \Delta_y = +6,\; \Delta\mathrm{IP} = +1 \equiv 1 \pmod 2$.
     - $(1,1)$: $1 \mapsto (0,0),\; 5 \mapsto (0,1),\; 5 \mapsto (1,0)$ ($11$ pairs): $\Delta_x = -6,\; \Delta_y = -6,\; \Delta\mathrm{IP} = -11 \equiv 1 \pmod 2$.
     - $(1,0)$: $1 \mapsto (1,1),\; 5 \mapsto (0,1),\; 1 \mapsto (0,0)$ ($7 \le 11$ pairs): $\Delta_x = -6,\; \Delta_y = +6,\; \Delta\mathrm{IP} = +1 \equiv 1 \pmod 2$.
     - $(0,1)$: $1 \mapsto (1,1),\; 5 \mapsto (1,0),\; 1 \mapsto (0,0)$ ($7 \le 11$ pairs): $\Delta_x = +6,\; \Delta_y = -6,\; \Delta\mathrm{IP} = +1 \equiv 1 \pmod 2$.
   - All modified coordinates lie outside $I$ and within $\{1, \dots, 2m_0\}$, so $p' \in \mathcal{F}^*$ ($\implies \phi(p') = \phi(p^*)$) while $\mathrm{IP}_{2, m_0}(p') \neq \mathrm{IP}_{2, m_0}(p^*)$, contradiction.
4. **Theorem 2 (All $(U_1)^k \circ G$ for Finite Abelian $G$, `L133–156`):**
   - Verified $(U_1)^k \circ G \cong \mathcal{P}([k] \times G) \times G$ (order $2^{kg} \cdot g$), $\mathbb{Z}$-module affine linearity of $R_t$ in any finite abelian $G$ (cyclic or non-cyclic), Lemma 2 termination in $k^* \le kg$ steps ($|I| \le kg$, $c \le kg + 1$).
   - Verified $g = 1$ boundary ($m_0(k, 1) = k + 1$, $\ge 1$ unfixed pair, trivial $G$-congruences) and $g \ge 2$ boundary ($g + 1 \le 2g - 1$; Pigeonhole on $4(2g-2)(g^2)^{kg+1} + 1$ unfixed pairs into $\le 4(g^2)^{kg+1}$ bins gives $|J| \ge 2g - 1$; all 4 gadgets give $\Delta_x, \Delta_y \in \{\pm g\}$ and odd $\Delta\mathrm{IP} \in \{+1, -(2g-1)\}$ for both even and odd $g$; Lagrange's Theorem gives $g \cdot \gamma = 0_G$ for every $\gamma \in G$).
5. **Remark ($C_6 \circ U_1$, `L157–158`):**
   - Verified directly: taking $t^*$ to be the minimum index over all $z \in \{0,1\}^N$ with $s_{t^*}(z_{i_{t^*}}) = 0$ (or $s+1$) forces $B^{(j-1)}(z) = 1$ for all $j \le t^*$ on all inputs, and fixing at most $1$ bit $z_{i_{t^*}} = p^*_{i_{t^*}}$ forces $B^{(j-1)}(z) = 0$ for all $j > t^*$ and $B_{\mathrm{final}}(z) = \mathbb{1}[t^* = s+1]$. On this codimension-$\le 1$ subcube, both $V_{\mathrm{final}}(z)(0)$ and $V_{\mathrm{final}}(z)(1)$ are pure affine linear mod $6$, so $c = 2$ congruences and $|I| \le 1$ fixed bit refute $\mathrm{IP}_{2, 51842}$ ($40 \cdot 36^2 + 2 = 51{,}842$). Also verified consistency with `TR01-005` Lemma 15 ($C_6 \circ U_1$ has $7$ idempotents closed under multiplication, hence lies in $\mathbf{DO} \subseteq \mathbf{DA} * \mathbf{G}$).

*(Minor non-blocking observation on prior-art note only: `notes/watch-4-prior-art.md` L43 contains a passing typo describing $C_6 \circ U_1$ as "universal"; `TARGET.md` L39 and `PROOF.md` L157–158 accurately prove $C_6 \circ U_1$ is non-universal.)*

---

## 3. Direct Execution, AST Purity & Independent Adversarial Stress Tests

1. **Direct `verify.py` execution:**
   ```sh
   OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/tesson-tr01-005-u1-c6-nonuniversal/verify.py
   ```
   - **Exit code:** `0` (`2.70s` real, `1.97s` user, `0.13s` sys, `26,673,152` B max RSS, `17,220,864` B peak footprint, `0` `__pycache__`).
   - **Observed output:**
     - `SUITE_0_AST_HYGIENE_PASS (floats=0, Div=0, FloorDiv=0, random=0)`
     - `SUITE_1_MONOIDS_AND_N6_SINGLETONS_PASS (U1oC6=384, C6oU1=72, AND6=1)`
     - `SUITE_2_LEMMAS_EXHAUSTIVE_PASS (U1oC6_cases=40, max_fixed=6<=6, max_cong=7<=7, C6oU1_cases=25, c6_max_fixed=1<=1)`
     - `SUITE_3_GADGETS_AND_PIGEONHOLE_PASS (m0=3134566563847, N0=6269133127694, groups_checked=13, all_4_pair_states=True)`
     - `SUITE_4_CONCRETE_OBSTRUCTION_AND_ALPHABET_PASS (all_4_states x 36_coeffs = 144 cases)`
     - `TESSON_TR01_005_U1_C6_NONUNIVERSAL_PASS`
2. **Independent AST purity check on `verify.py`:**
   - `AST_AUDIT: floats=[] divs=[] fdivs=[] fcalls=[] rands=[]` -> `AST_AUDIT_PASS`.
3. **Independent adversarial stress test (`2.00s` real, `20,201,472` B max RSS, `exit 0`):**
   - Verified `TR01-005` §2.1 right-action $(f_1 \cdot f_2^{n_1}, n_1 n_2)$ equals `PROOF.md`'s $(S_1 \cap (S_2 - r_1), r_1 + r_2 \bmod 6)$ on all `147,456` pairs of $U_1 \circ C_6$, and verified the `7` generators in `verify.py` Suite 1 generate all `384` elements (confirming generator associativity implies full associativity on all $384^3$ triples).
   - Verified `Lemma 1` & `Lemma 2` under both forward and reverse witness-selection policies across engineered programs hitting every active-set size $|H_{k^*}| \in \{0,1,2,3,4,5,6\}$ plus edge cases ($s=0$, empty masks, repeated queries to the same variable).
   - Verified **Theorem 2** end-to-end (monoid evaluation + `Lemma 1` + `Lemma 2` + all 4 flip gadgets on real programs across all $(a, b) \in G^2$) for non-cyclic $(U_1)^2 \circ (C_2 \times C_2)$ (`order 1024`), odd-order $(U_1)^2 \circ C_3$ (`order 192`), trivial-group $(U_1)^3 \circ C_1$ (`g=1`), and boundary $U_1 \circ C_2$ (`g=2`).
   - Verified $C_6 \circ U_1$ Remark on adversarial edge cases ($s=0$, $t^*=1$, $t^*=s$, $t^*=s+1$, repeated queries to $i_{t^*}$).

---

## 4. Final Verdict

**PASS.** `targets/tesson-tr01-005-u1-c6-nonuniversal/` rigorously, completely, and unconditionally settles the 25-year-old `ECCC TR01-005` (§5, p. 12) open problem on non-universality of $U_1 \circ C_6$ (and $(U_1)^k \circ G$ for every $k \ge 1$ and finite abelian group $G$, plus $C_6 \circ U_1$) with exact primary-source fidelity and zero gaps or verifier defects.
