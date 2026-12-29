# Independent Check Report (`check-3`, `[gate1-pre]`) — `afm-1403.5961-cograph-hpart-bound`

- **Verdict:** **PASS** (pure-Flash `[gate1-pre]` per `#1261`; **no Pro audit invoked**). Zero mathematical defects; 3 minor non-blocking nits noted below.

## 1. Primary-Source Verbatim Match (`arXiv:1403.5961v6`)

Checked against `tools/.arxiv_cache/eprint/1403.5961.src` (gzipped `.tex`, 2220 lines) and `tools/.arxiv_cache/abs/1403.5961.html`:

- **Section 5 (*Further Work*, `L2038`, problem at `L2044–2047`):** Character-for-character verbatim match with `TARGET.md` `L19–23` (incl. `vertices of G`, `\cite{damaschke}`, `\ref{cographsection}`).
- **Metadata & CrossRef:**
  - `arXiv:1403.5961v6`: `v1` `2014-03-24 14:14:35 UTC`, `v6` `2015-01-04 18:40:07 UTC`, `Comments: "20 pages"`.
  - CrossRef `10.1016/j.dam.2015.03.015`: *Discrete Applied Mathematics* **190–191**, 1–12 (`2015-08`), `is-referenced-by-count: 4`. Exact match.
- **Scope (`CHARTER.md` L15):** Full problem completely solved for every finite sequence $(H_1, \dots, H_k)$ of finite cographs (incl. $k=0$ and $H_i=K_0$), yielding an explicit 3-exponential computable size bound $|V(M)| \le R^{N-1}$ and exact algorithm to compute $F(\vec{H})$. Nonempty-part variant also covered in Remark 2.

## 2. Proof Audit & Clean-Room Verification

Line-by-line audit of `PROOF.md` — **airtight**:
- **Cases 1–2 (`L32`):** $k=0 \Rightarrow F=\{K_1\}$; some $H_i=K_0 \Rightarrow F=\{K_0\}$ (or $\{K_1\}$ if restricting to nonempty cographs). Exact.
- **Step 1 (`L38–61`):** $\mathrm{Prof}(\vec{H}) = \prod_i 2^{\mathrm{Sub}(H_i)}$ ($P = \prod_i 2^{s_i} \ge 2$), $N = 2^P$, $1 \le |\Sigma_{\vec{H}}(G)| \le P$ (via $(V(G),\emptyset,\dots,\emptyset)$ for $k \ge 1$). Decision rule (`[H_i] \notin I_i` for all $i$) and exact compositionality under $\sqcup$ (component splits $J \subseteq [c]$) and $\bowtie$ (complementation bijection to $\overline{\vec{H}}$) are exact; multi-ary induction holds.
- **Step 2 (`L63–74`):** Root-to-leaf path with $\ge N+1$ nodes has $v$ strictly below $u$ with $\Sigma_{\vec{H}}(M_u) = \Sigma_{\vec{H}}(M_v)$. Replacing subtree at $u$ by subtree at $v$ (contracting edge to `parent(u)` if same label preserves alternation and branching $\ge 2$; works when $u$ is root too) yields proper induced cograph $M' \cong M[V(M_v) \cup (V(M)\setminus V(M_u))]$ with $\Sigma_{\vec{H}}(M') = \Sigma_{\vec{H}}(M)$, contradicting minimality. Hence height $\le N - 1$.
- **Step 3 (`L76–106`):**
  - **Case 3a ($\sqcup$):** $\ge h|\sigma| + 1$ children with signature $\sigma$ ($|\sigma|\ge 1$). Delete one ($M_a$), leaving nonempty $M_u^-$. For any $\pi_u$ on $M_u^-$, PHP on the $\ge h|\sigma|$ remaining copies yields $h$ distinct indices $j_1,\dots,j_h$ with identical profile $\vec{p}^* \in \sigma$. Extending by $\pi_a$ realizing $\vec{p}^*$ on $M_a$ gives $\widehat{\pi}_u$ with identical profile: any induced $K \cong S \hookrightarrow_{\mathrm{ind}} H_i$ has $1 \le c \le h$ connected components; if $Q \neq \emptyset$ components land in $M_a$, at most $h-1$ other children are occupied, so some free $j^* \in \{j_1,\dots,j_h\}$ supplies an induced copy $S_Q' \cong S_Q$ disjoint from and non-adjacent to all remaining components (and empty $U_i$ forces $W_i=\emptyset$ since $[K_1]\in\mathrm{Sub}(H_i)$). Thus $\Sigma_{\vec{H}}(M_u^-) \subseteq \Sigma_{\vec{H}}(M_u)$, and lifting a valid partition of $M - V(M_a)$ contradicts minimality.
  - **Case 3b ($\bowtie$):** Exact reduction to Case 3a via $\overline{M} \in F(\overline{\vec{H}})$ (complementation preserves $h, s_i, |\Sigma|$, signature equalities).
  - Total branching: $r \le \sum_\sigma h|\sigma| \le N h P = R$.
- **Step 4 (`L108–122`):** Height $\le N-1$, branching $\le R \implies |V(M)| \le R^{N-1} =: B(\vec{H})$. Heredity ensures minimality iff every $G-v$ is $\vec{H}$-partitionable, and algorithm outputs exact $F(\vec{H})$.

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_afm.py` (pure stdlib, zero floats, no `/`, `//`, `**`) — exit `0`: `CLEAN_CHECK_AFM: PASS`.
  Verified Step 1 union/join composition + complementation on $(K_3,P_3)$, Step 3 $\Sigma(M_u^-)\subseteq\Sigma(M_u)$ on $(K_2)$ ($3\times K_1$), $(K_2,K_2)$ ($5\times K_1$, $7\times K_2$ union, $7\times\overline{K_2}$ join), disconnected $(\overline{K_2})$ ($3\times K_1$, plus negative check $1\not\subseteq 2$ copies), $\{K_3\}$ for $(K_2,K_2)$, $\{2K_2,C_4\}$ for $(\overline{K_2},K_2)$, and $|\mathrm{Sub}|$ counts $(1,2,3,4)$ for $(K_1,K_2,K_3,P_3)$.
- **Author `targets/afm-1403.5961-cograph-hpart-bound/verify.py` (621 lines):**
  - External `ast.parse` audit: `IMPORTS: ['ast', 'itertools', 'sys']`, `AST_BAD: [(32, 'name float')]` (sole occurrence is `isinstance(node.value, float)` inside `check_ast_clean`; zero real floats, complex, `/`, `//`, `**`, `%`, `eval`/`exec`).
  - Run `.venv/bin/python -B -W error -u targets/afm-1403.5961-cograph-hpart-bound/verify.py` → exit `0`:
    - `AST_BAD: []`
    - `TEST 1 (exact sqcup/bowtie composition & complement bijection): PASS`
    - `TEST 2 (Step 2 depth & Step 3 branching reductions): PASS (|Sigma(K1)|=2, copies=6->7; |Sigma(K2)|=3, copies=9->10)`
    - `TEST 3 (minimal forbidden sets & exact bound parameters): PASS (K2,K2)->[3]; (E2,K2)->[4, 4]; (K3,K2)->[4]; (K3,P3) n<=6->[]; params(K2,K2)=(2, [2, 2], 16, 65536, 2097152); params(K3,P3)=(h=3, s=[3, 4], P=128)`
    - `PASS`

## 3. Minor Non-Blocking Nits
1. `PROOF.md` L9 writes "As in Section 3 of `arXiv:1403.5961v6`, parts $V_i$ are allowed to be empty" — empty parts are implicit throughout (not stated explicitly in Section 3; no occurrence of "empty" with partition/subgraph).
2. `PROOF.md` L128 (Remark 2): for all nonempty $H_i$, $[K_1]\in\mathrm{Sub}(H_i)$ already holds so $s_i$ does not increase; also allowing empty parts in subtrees while requiring $[K_1]\in I_i$ only at the root keeps $\Sigma$ nonempty at every node without an empty-signature branch.
3. `verify.py` L156–179 has an unused nested helper `bt` inside `has_induced` (`return bt_with(0, 0)`), and L584–585 checks `len == 2` and sizes `[4, 4]` for `(E2, K2)` without asserting canonical equality to `{2K2, C4}` (confirmed separately in clean-room).
