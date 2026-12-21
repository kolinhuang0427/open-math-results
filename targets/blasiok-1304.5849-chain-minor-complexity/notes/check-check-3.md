# Independent Check Report (`check-3`, `[gate1]`) — `blasiok-1304.5849-chain-minor-complexity`

- **Verdict:** **PASS** (pure-Flash Gate 1 check per `#1520`; **no Pro audit invoked**). Zero mathematical defects; 4 tiny non-blocking editorial/comment nits noted below.

## 1. Primary-Source Verbatim & `CHARTER.md` L15 Check (`arXiv:1304.5849v1`)

Checked against `tools/.arxiv_cache/eprint/1304.5849.src` (`chainminors.tex`, 246 lines) and CrossRef:

- **Verbatim match confirmed:** `chainminors.tex` `L79`, `L88–90` (poset, chain, chain minor $P \preceq^f Q$ via partial function $f : V_Q \to V_P$), and `L198` (`\item` 3 of Conclusions: Gustedt's `Chain Minor` `NP`-complete vs `NP`-hard question and polynomial-time witness check question) match `TARGET.md` verbatim.
- **CrossRef metadata exact:**
  - `10.1007/978-3-319-03898-8_8`: *IPEC 2013* (LNCS), pp. `78–83` (`2013`), `refs_by=0`.
  - `10.1007/s00453-016-0220-1`: *Algorithmica* **79**, pp. `698–707` (print `2017-11`, online `2016-10-20`), `refs_by=0`.
- **Scope (`CHARTER.md` L15):** Completely settles both questions in `chainminors.tex` `L198`: $\mathrm{Chain Minor}$ is $\Sigma_2^p$-complete (Theorem 1) and $\mathrm{Chain Minor Witness}$ is $\mathrm{coNP}$-complete (Theorem 2, even for total $w$). Explicit non-claims properly note standard complexity assumptions ($\mathrm{P}\neq\mathrm{NP}$, $\Sigma_2^p\neq\mathrm{NP}$) and constant-height posets.

## 2. Proof Audit & Clean-Room Verification

Line-by-line audit of `PROOF.md` — **airtight**:
- **Section 1 (`L17–33`):** Lemma 1 DP ($S_i = \{y \in f^{-1}(c_i) : \exists x \in S_{i-1}, x <_Q y\}$) runs in $O(k|V_Q|^2)$ using transitivity of $<_Q$; Lemma 2 (maximal-chain closure) exact; $\mathrm{Chain Minor Witness} \in \mathrm{coNP}$ and $\mathrm{Chain Minor} \in \Sigma_2^p$ exact (handles empty chains $k=0$).
- **Theorem 2 (`L37–55`, `DNF Tautology` $\le_m^p$ `Chain Minor Witness`):** Normalization removes contradictory terms and handles empty / empty-term cases. $P = [n] \times \{0,1\}$ layered, $Q = \bigsqcup_j P[V_P \setminus F_j]$, total $w(j, i, b) = (i, b)$. Distinct components are incomparable, so maximal chain $C_\alpha$ lifts iff $\exists j$ with $C_\alpha \cap F_j = \emptyset$ iff $\alpha \models t_j$. Exact.
- **Theorem 1 (`L59–243`, $\Sigma_2$-`DNF-QBF` $\le_m^p$ `Chain Minor`):**
  - Normalization (`L67–73`): ensures $r, s \ge 1$, $n = r+s \ge 2$, $m \ge n+1$, consistent nonempty terms.
  - Size (`L137–138`): $|V_P| = 3 + m + mn + 5n + n(n-1) + \frac{1}{2}mn(n-1) + mn^2$, $|V_Q| = |V_P| + 4n + 4mn$, both $O(mn^2)$.
  - Claims 1–4 (`L146–181`): verified every layer-$0$ / layer-$(n+1)$ reachability set, in-degrees ($n < 1+m < \dots < 1+nm < 2+nm$), out-degrees ($1$, odd $2n+1 \ge 5$, distinct even $2(n-\ell+2) \in \{4,\dots,2n+2\}$), exact $|E_P| = |E_Q| = 2 + 2n + mn(n+3)$, unique pinning $y = u_{j,\ell,b}$ in $M_\ell$ between $a_{j,\ell}$ and $b_{\ell,b}$ (for all $\ell \in [n]$ incl. $\ell=1,n$), and exact term characterization of $\bot_Q \to \top_Q$ paths.
  - Backward (`L187–220`): layer-locking + $|M_0|=|L_0|$, $|M_{n+1}|=|L_{n+1}|$ force total bijections $f_0, f_{n+1}$; $|E_P|=|E_Q|$ forces bipartite isomorphism; degrees + $z_j$ uniqueness pin $\tau \in \{0,1\}^n$ and $\pi \in S_m$; $C_{j,\ell,b}$ pins $f(u_{j,\ell,b}) = V_{\ell, b \oplus \tau_\ell}$; lifting $C_\gamma$ for all $\beta \in \{0,1\}^s$ forces $\alpha_i = 1 \oplus \tau_i$ to satisfy $\forall \beta \exists j\, t_j(\alpha, \beta)$.
  - Forward (`L222–243`): exhaustive Cases E, A, B, C, D1, D2 checked (incl. boundary $\ell=1$, $\ell=n$, $\ell' = n$, and $\ell \le r$ with $c=1$ forced in D2 by Rule 4).

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_blasiok.py` (pure stdlib, exact integer arithmetic, zero floats/div/pow) — exit `0`:
  `CLEAN_CHECK_BLASIOK: PASS (6 Thm2 + 4 Thm1 full Claims 2-4 & forward f_alpha exact)`
- **Author `targets/blasiok-1304.5849-chain-minor-complexity/verify.py` (725 lines):**
  - External `ast.parse` audit: `IMPORTS: ['ast', 'itertools', 'random', 'sys', "pathlib:['Path']"]`, `AST_BAD: [(424, 'op FloorDiv'), (425, 'op FloorDiv'), (689, 'name float'), (689, 'name complex')]` (L424–425 are exact integer `// 2` on even `m*n*(n-1)`; L689 is inside self-audit; zero floats/complex/true div/pow).
  - Run `.venv/bin/python -B -W error -u targets/blasiok-1304.5849-chain-minor-complexity/verify.py` → exit `0`:
    - `Suite 1 PASS: 20/20 DNF Tautology <-> Chain Minor Witness cases match.`
    - `Suite 2 & 3 PASS: 16/16 Sigma_2-DNF-QBF cases verified (Claims 1-4, exhaustive ALL-chains forward, 1104 exhaustive (pi,tau) backward checks).`
    - `Suite 4 PASS: AST_BAD: [] (zero-float stdlib purity) and all normalization edge cases OK.`
    - `ALL SUITES PASS`

## 3. Minor Non-Blocking Nits
1. **`PROOF.md` L251:** typo `|E_P|=|E_Q|=1+2n+mn(n+3)` → `2+2n+mn(n+3)` (matches `PROOF.md` L169 and `verify.py` L538).
2. **`PROOF.md` L149:** stray `p` in `in-neighbor p via Rule 2 (from A_{1, \ell})` (remove `p` or write `A_{1,1}`/`DA_{1,\ell,\ell-1}`).
3. **`verify.py` L653 & L12:** stale comment `"first 9 cases"` (actually 11 cases: `6*24 + 5*192 = 1104`) and unused `import sys`.
4. **`TARGET.md` L17:** optionally add *IPEC 2013* pages `78–83` and *Algorithmica* online `2016-10-20` / print `2017-11`.
