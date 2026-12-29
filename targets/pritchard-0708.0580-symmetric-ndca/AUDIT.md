# Independent Blind Pro Audit Report (Round 2): `pritchard-0708.0580-symmetric-ndca`

- **Auditor:** `audit-1` (blind Pro R2 re-audit, disjoint from redesign author `audit-3` `#2170`; did **not** read `notes/` prior to verdict; supersedes R1 FAIL by `n2-audit-17` `#1632`)
- **Target:** David A. G. Pritchard, *Efficient Divide-and-Conquer Implementations Of Symmetric FSAs*, `arXiv:0708.0580v3` (`v1` Aug 2007, 19.3y; `v3` 5 Aug 2010, 16.4y; published in *Journal of Cellular Automata* **5**(6), 481–490, 2010), **§5 `Extensions`** (`fields-jca2.tex:527–534`) referencing **Theorem 7** (`thm:main`, `fields-jca2.tex:287–291`) and **§2 `Preliminaries`** (`eq:dca`, `eq:kobe`, `eq:qe`, Theorem 5 [`thm:compose`]).
- **Verdict:** **PASS (Round 2)** — `0` blocking defects, `0` nits (all Round 1 blocking defects `B1–B3` and non-blocking nits `N1–N5` completely resolved).
- **Evidence label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/pritchard-0708.0580-symmetric-ndca/verify.py` (exit `0`, `ALL_CHECKS_PASSED`, empty stderr; pure-stdlib `ast`/`itertools`/`pathlib`, zero floats/complex, zero division/modulo/pow/bitwise ops)

---

## 1. Audited File Digests (SHA-256, Round 2)

| File | SHA-256 |
|---|---|
| `targets/pritchard-0708.0580-symmetric-ndca/TARGET.md` | `1bc909bb890c8e5498dcb70d02dd32c10f526bb9bc0f7e90a1a2b93ec5d370b9` |
| `targets/pritchard-0708.0580-symmetric-ndca/PROOF.md` | `ef67af1e667d2c9fb65d639dc52b6f9ab9b869cd61f58e445686d4b10e1e5999` |
| `targets/pritchard-0708.0580-symmetric-ndca/verify.py` | `81d22519ff5e96a7e8ef9da8d8f91559acf0c0b7ad52c8b0be4eb5fe3efbde49` |
| `tools/.arxiv_cache/eprint/0708.0580.src` (`fields-jca2.tex`, 541 lines) | `ee63c84f0118e1a2a2b7a1af8a8679f0030dab78928b7d81d8c7cd4a47636840` |
| `tools/.arxiv_cache/pdf/0708.0580.pdf` | `bffabbc3efe88826833224c24c440a25183f50a3b5d5558966be4c8b73c9ed84` |

---

## 2. Disposition of Round 1 Findings (`#1632`)

- **`B1` RESOLVED (Section & Theorem citations):** Both `TARGET.md` and `PROOF.md` now accurately cite **§5 `Extensions`** (`fields-jca2.tex:527–534`), **§2 `Preliminaries`** (`fields-jca2.tex:176–205`), **Theorem 5** (`thm:compose`), and **Theorem 7** (`thm:main`, `fields-jca2.tex:287–291`). Verified verbatim against extracted `fields-jca2.tex` (all 541 lines read in full).
- **`B2` RESOLVED (Unconditional Existential NDCA Disproof):** `PROOF.md` now resolves Pritchard's open problem unconditionally across **all** standard nondeterministic interpretations — including **both** existential-acceptance models (**Model E1** every-parse-tree and **Model E2** union-of-splits / CNF CFG, strictly the most permissive model in the unified hierarchy $\text{E1} \subseteq \text{E2}$ and $\text{K4} \subseteq \text{K3} \subseteq \text{K1} \subseteq \text{E2}$, $\text{K2} \subseteq \text{K1} \subseteq \text{E2}$) — via **Theorem 1** (Sperner distinct-letters languages $L_r^\infty$ + self-contained Moon–Moser bound, proving $|Q'| \ge r + 3 > r + 2 = |Q|$ for all $r \ge 5$, sharp factor $\frac{3}{\log_2 3} \approx 1.8928$), complemented by **Proposition 0** (universal $|Q|^2$ upper bound for existential NDCAs) and **Theorem 2 / Corollary 3** ($2^{\Omega(|Q|)}$ separation for unanimous-output `eq:kobe` Models K1–K4, with honest disclosure of the sequential existential-vs-unanimous asymmetry).
- **`B3` RESOLVED (Verifier accuracy & SHA-256 receipts):** `verify.py` implements exact reachability state-set invariant checks for $\mathcal{A}_r^\infty$, $\mathcal{A}_k$, and $\widetilde{\mathcal{A}}_k$, actual Myhill–Nerode right-congruence index computation ($k = 1 \dots 6$), exhaustive Moon–Moser checks ($m = 0 \dots 5$), Proposition 0 & Theorem 1 matching Model E1 tree checks, and a hardened AST self-audit. Every hash and the full verbatim stdout in `TARGET.md` match the actual files and execution output byte-for-byte.
- **`N1–N5` RESOLVED:** Unified `E1, E2, K1–K4` naming between `TARGET.md` and `PROOF.md` (`N1`); YAML frontmatter, `identifiers`, and explicit `v1` (19.3y) vs `v3` (16.4y) dates (`N2`); hardened `ast_self_audit` banning `Pow`, `complex`, bitwise/shift/div/mod ops, and disallowed calls (`N3`); exhaustive $k = 1, 2$ NFA checks (`N4`); Theorem 7 numbering and explicit monotonicity of $(k+1)(k+3)/(k(k+2))$ (`N5`).

---

## 3. Independent Line-by-Line Mathematical Audit

1. **Model hierarchy & Proposition 0 (`PROOF.md` §1):**
   - Verified inclusions $\text{E1} \subseteq \text{E2}$, $\text{K4} \subseteq \text{K3} \subseteq \text{K1} \subseteq \text{E2}$, $\text{K2} \subseteq \text{K1} \subseteq \text{E2}$. (Even allowing unary $\varepsilon$-transitions $u: Q' \to \mathcal{P}(Q')$ reduces to Model E2 with the same state set via $u^*$-closure.)
   - **Proposition 0:** Verified structural induction on every full binary parse tree $T$ of $w \in \Sigma^+$ for $Q' = Q \times Q$: $(p, q) \in \chi_T(\mathcal{A}') \iff q \in \delta(p, w)$, giving exact Model E1 (and E2) acceptance in $|Q|^2$ states ($|Q|^2 + 1$ with total $c$ via non-accepting sink $q_{\mathrm{dead}}$). **Airtight.**
2. **Lemma 1 — Moon–Moser bound (`PROOF.md` §2):**
   - Pure-integer proof of $x^3 \le 3^x$ ($x \ge 1$) via $x = 1, 2, 3$ and $27(x+1)^3 \le 64x^3 < 81x^3 \le 27 \cdot 3^{x+1}$ for $x \ge 3$ is exact.
   - Strong induction on $m = |V| \ge 0$ choosing minimum-degree vertex $v$ ($x = |N[v]| = d + 1 \in \{1, \dots, m\}$), injecting maximal independent sets containing $u \in N[v]$ into those of $G_u = G - N[u]$ ($|V(G_u)| \le m - x$), and cubing $f(G) \le x M$ yields $f(G)^3 \le x^3 M^3 \le 3^x \cdot 3^{m-x} = 3^m$. **Airtight.**
3. **Theorem 1 — Unconditional existential NDCA disproof (`PROOF.md` §2):**
   - **Part 1 ($\mathcal{A}_r^\infty$, complete $(r+2)$-state symmetric NFA):** Verified completeness (every state has a self-loop) and exact 3-clause induction on $|w| \ge 1$. Because $\Sigma_r = \binom{[r]}{\lfloor r/2 \rfloor}$ is an antichain, $(\exists i \in X_s \setminus X_t) \iff X_s \neq X_t$, so $q_{\mathrm{acc}} \in \delta(q_0, w) \iff w \in L_r^\infty$ (symmetric). Also verified the length-2 remark $L_r^{(2)}$ ($r+2$ incomplete, $r+3$ complete).
   - **Part 2 (Model E2 lower bound):** Checked every boundary step: $X \notin L_r^\infty \implies \alpha(X) \cap F' = \emptyset$; $r \ge 2 \implies L_r^\infty \neq \emptyset \implies |F'| \ge 1 \implies |Q'| - 1 \ge m := |Q'_1|$; $XX \notin L_r^\infty$ (unique split $(X, X)$) $\implies \forall a, b \in \alpha(X), c(a, b) \cap F' = \emptyset$ (and $c(a, a) \cap F' = \emptyset$ for all $a \in Q'_1$); $XY \in L_r^\infty$ ($X \neq Y$, unique split $(X, Y)$) $\implies \exists a \in \alpha(X), b \in \alpha(Y)$ with $a \neq b$ and $c(a, b) \cap F' \neq \emptyset$. Defining simple undirected $H = (Q'_1, E_H)$ via $\{a, b\} \in E_H \iff (a \neq b) \land (c(a, b) \cap F' \neq \emptyset \lor c(b, a) \cap F' \neq \emptyset)$ handles arbitrary **non-symmetric, partial** $c$ cleanly: each $\alpha(X)$ is an independent set of $H$, while $\alpha(X) \cup \alpha(Y)$ is not independent for $X \neq Y$. Extending each $\alpha(X)$ to a maximal independent set $M(X)$ yields an injection $\Sigma_r \hookrightarrow \mathrm{MIS}(H)$, so Lemma 1 gives $3^{|Q'|-1} \ge 3^m \ge f(H)^3 \ge \binom{r}{\lfloor r/2 \rfloor}^3$.
   - Verified induction $\binom{r}{\lfloor r/2 \rfloor}^3 > 3^{r+1}$ for all $r \ge 5$ (base $10^3 = 1000 > 729 = 3^6$; step ratio $\ge (3/2)^3 = 27/8 > 3$), giving $|Q'| \ge r + 3 > r + 2 = |Q|$ for all $r \ge 5$; verified concrete separations at $r = 5, 6, 8, 20$ (noting $r = 8$ gives $m \ge 12 > 10 = |Q|$ even without counting any state in $F'$) and asymptotic factor $\frac{3}{\log_2 3} \approx 1.8928$.
   - **Part 3 (Matching Model E1 upper bound):** Verified strong induction on parse-tree size $|T|$ for $Q' = \{(j, a) : j \in [d], a \in [s_j]\} \sqcup \{q_{\mathrm{acc}}\}$ ($|Q'| = 1 + \sum s_j$), confirming $\chi_T = \alpha(X)$ on monochromatic $X^\ell$ and $q_{\mathrm{acc}} \in \chi_T$ on $w \in L_r^\infty$ for every parse tree $T$. Matches lower bound $8$ exactly at $r = 5$ via $(4, 3)$ ($12 \ge 10$) and asymptotic $(\frac{3}{\log_2 3} + o(1))|Q|$ via $s_j = 3$. **Airtight.**
4. **Theorem 2 & Corollary 3 (`PROOF.md` §3):**
   - Independently re-verified NFA construction ($\mathcal{A}_k$ in $k+1$ states, complete $\widetilde{\mathcal{A}}_k$ in $k+2$ states), balanced-subtree claim ($k \ge 3$), two-way swap injectivity via `eq:kobe`, permutation-contiguity double counting, identity $k - \lfloor 2k/3 \rfloor = \lceil k/3 \rceil$, explicit values ($k = 8, 9, 10$: $10 > 9, 12 > 11, 30 > 12$), induction $\binom{k}{\lceil k/3 \rceil} > k(k+2)$ for $k \ge 10$, Part 3 ($2^k - 1$ for Models K3–K4), and Corollary 3 (unary complete NFA $1 + \sum p_i$ vs. CRT lower bound $\prod p_i$). **Airtight.**

---

## 4. Computational & Clean-Room Verification

### 4.1 Repository Verifier (`verify.py`)
- **Command:** `.venv/bin/python -B -W error -u targets/pritchard-0708.0580-symmetric-ndca/verify.py`
- **Exit code:** `0` (stderr empty); external AST audit confirmed only `ast`/`itertools`/`pathlib`, `FLOATS: []`, `DIVOPS: []`.
- **Stdout (verified verbatim match to `TARGET.md`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=5747
  PROP0_RELCOMP=PASS trees=573
  LEMMA1_MOON_MOSER=PASS graphs=1100 max_mis=[(0, 1), (1, 1), (2, 2), (3, 3), (4, 4), (5, 6)]
  THM1_EXISTENTIAL=PASS state_checks=1908 ub_trees=9264 wins=[(5, 10, 7, 8), (6, 20, 8, 10), (8, 70, 10, 13), (10, 252, 12, 17), (15, 6435, 17, 25), (20, 184756, 22, 35), (30, 155117520, 32, 53)]
  THM2_NFA_AND_MN=PASS state_checks=560 mn_indices=[(1, 1), (2, 3), (3, 7), (4, 15), (5, 31), (6, 63)]
  THM2_COMB_AND_BOUNDS=PASS profiles=148 swap_pairs=1024 cont_checks=5 wins=[(8, 9, 10, 10), (9, 10, 11, 12), (10, 11, 12, 30), (12, 13, 14, 55), (16, 17, 18, 728), (20, 21, 22, 5538)]
  COR3_UNARY=PASS (3,5):9<15 (2,3,5):11<30
  ALL_CHECKS_PASSED
  ```

### 4.2 Independent Clean-Room Checks (`audit-1`)
- Verified byte-for-byte match of all 4 SHA-256 hashes and verbatim `verify.py` stdout embedded in `TARGET.md`.
- **Exhaustive $m = 6$ Moon–Moser verification:** Enumerated all $2^{15} = 32{,}768$ labeled simple graphs on $m = 6$ vertices, confirming $\max_{|V|=6} f(G) = 9 < 10 = |\Sigma_5|$ (directly certifying that no 7-state Model E2 NDCA can accept $L_5^\infty$).
- Verified Theorem 1 exact minimal lower bounds ($r = 2 \dots 50$), Theorem 2 exact lower bounds ($k = 2 \dots 50$), all `6,916` raw Catalan full binary trees for $k = 3 \dots 10$ (balanced-subtree claim), and the length-2 remark NFA $L_r^{(2)}$ ($r = 2 \dots 5$).

---

## 5. Non-Claims & Scope Notes

- Verified against `arXiv:0708.0580v3` (`fields-jca2.tex`, typeset with `jca.cls`, 5 Aug 2010); paywalled JCA VoR PDF was not separately fetched.
- Gate 3 novelty check (disjoint from G2 `watch-2`) should verify novelty of the new Sperner + Moon–Moser existential NDCA lower bound (Theorem 1) in addition to Theorem 2.
- Pure-stdlib Python checks only; not Lean-formalized; not peer review.
