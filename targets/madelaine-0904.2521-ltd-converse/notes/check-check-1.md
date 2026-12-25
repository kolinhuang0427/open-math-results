# Gate 1 Independent Verification — `madelaine-0904.2521-ltd-converse`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero mathematical defects; 1 tiny docstring nit in `verify.py:92`)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/madelaine-0904.2521-ltd-converse/TARGET.md) (47 lines)
- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/madelaine-0904.2521-ltd-converse/PROOF.md) (134 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/madelaine-0904.2521-ltd-converse/verify.py) (605 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `PROOF.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `grep -En '0904\.2521|madelaine-0904|ltd-converse' INDEX.md RESULTS.md` -> no hits (`NO_INDEX_RESULTS_HITS`).
- `ls -d targets/*0904.2521* targets/*madelaine*` -> only `targets/madelaine-0904.2521-ltd-converse` (other `madelaine-*` slugs are distinct papers).

## 2. Primary Source Verification

- Fetched `https://arxiv.org/e-print/0904.2521` (`HTTP 200`) to `scratch/src_0904.2521/` and read `RestrictedDualities.tex:498–525, 960–990, 1170–1220`:
  - Remark 3.8 (`RestrictedDualities.tex:1203–1208`) matches the quoted open question verbatim.
  - Proposition 3.7 (`:1187–1190`), Theorem 3.6 (`:1175–1179`), and Lemma 3.2 (`:967–982`, `lemma:gaifmangraph:structure`) all match verbatim.
  - Disclosed source typo at `:504–514` (omitting "of radius at most $r$" in the definition of $\nabla_r$) matches verbatim.

## 3. Mathematical Audit

- **Lemma 1 ($\mathrm{td}(G_S) = \mathrm{td}(S)$):** Follows componentwise from Lemma 3.2 (`RestrictedDualities.tex:967–982`). Exact.
- **Lemma 2 (minor-monotonicity of tree-depth):** Verified vertex deletion, edge deletion, and edge contraction $G / \{x, y\}$ (with $x <_F y$ WLOG, reattaching children of $y$ to $\mathrm{parent}_F(y)$: preserves $u \le_F w$, height $\le p$, and comparability when $\{y, w\} \in E(G)$ whether $y <_F w$ or $w <_F y$). Exact.
- **Lemma 3 ($|E(H)| \le (p-1)|V(H)|$):** Orient each edge to proper ancestor; out-degree $\le p - 1$. Exact.
- **Main Theorem ($\nabla_r(G_S) \le \binom{q(p)}{\min(p, q(p))}(p-1)$ for $p = (2r+1)(a-1)+1$):**
  - $a \le 1$: $E(G_S)=\emptyset$, $\nabla_r = 0$. Exact.
  - Claim 1: $v_i, v_j \in W_e$ (including $s=0$ and/or $t=0$), and consecutive supports share $\ge 1$ vertex, so $|W_e| \le a + (s+t)(a-1) \le (2r+1)(a-1)+1 = p$. Exact.
  - Covering: $|c(W_e)| \le \min(p, q) = k \le q$, so $W_e \subseteq U_I$ for some $I \in \binom{[q]}{k}$. Exact.
  - Claim 2: For each $I \in \binom{[q]}{k}$ and $e=\{i,j\} \in E_I$, all witnessing tuples $\bar{t}_e, \bar{t}_{e,\nu}^{(i)}, \bar{t}_{e,\nu}^{(j)}$ survive in $S_I = S[U_I]$, so $u_i \in P_i^{(I)}$, $u_j \in P_j^{(I)}$, $\{u_i, u_j\} \in E(G_{S_I})$, and $\{i,j\} \mapsto \{P_i^{(I)}, P_j^{(I)}\}$ injects $E_I$ into $E(G_{S_I} | \mathcal{Q}_I)$. Lemmas 1–3 give $|E_I| \le (p-1)|M_I| \le (p-1)m$. Exact.
  - Summing over $\binom{[q]}{k}$ and dividing by $m \ge 1$ gives the stated bound (including $q < p$, where $k=q, \binom{q}{k}=1$). Exact.
- **Sharpness Remarks 1–3:** Infinite-signature counterexample $\mathcal{K}_\infty$ ($q(p)=p+1$, $G_{S_n}=K_n$) and tightness of $p=(2r+1)(a-1)+1$ are both exact.
- **Nit 1 (tiny docstring nit, `verify.py:92`):** Docstring says `up to size 5` while `range(1, 5)` enumerates `n = 1..4` (plus `n = 8, 10, 12` sampled). Harmless.

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_madelaine09.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_madelaine09.py) (zero floats, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `LEMMA2_3 PASS: P7, C6, K23 exact td, density, and all single-edge contractions`
  - `REMARK2_TIGHTNESS PASS: (a,r)=(2,0),(2,1),(3,0),(3,1),(4,1) exact size p and critical`
  - `END_TO_END_AND_REMARK1 PASS`
- **Finder `verify.py` AST audit:** `lines=605`, `imports=['ast', 'collections', 'itertools', 'math', 'pathlib', 'random', 'sys']`, `floats=0`, `divs=0`, `fdivs=1` (`// 2` integer edge count at line 527).
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/madelaine-0904.2521-ltd-converse/verify.py` (exit `0`, `AST_CLEAN`, `ALL_CHECKS_PASSED`).

## 5. Gate 2 Residuals (for `watch-2`)

- Check *Sparsity* (Nešetřil–Ossona de Mendez 2012), Bodirsky (2021), and citers `10.1145/2661643`, `10.1145/3375628`, `2001.08190`, `2305.04234` (plus `DataCite`/`OA` after `429` reset) for any prior relational-structure converse of Prop. 3.7.
