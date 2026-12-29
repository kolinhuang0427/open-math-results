# Gate 1 Independent Verification — `truszczynski-cs0002001-co-ssm-wp`

**Verdict: PASS** (exact $\mathrm{W[P]}$-completeness of both $\mathrm{STM}'_\le(\mathcal{A})$ and $\mathrm{STM}'_=(\mathcal{A})$ — including normal rules with body length $\le 2$ and pure-positive or single-negation bodies — verified with zero defects)

## 1. Files, Duplicates, and Primary Source Check

- `TARGET.md` (53 lines), `PROOF.md` (139 lines), and `verify.py` (294 lines) are present; `CONTESTED.md` is absent; no local duplicates matching `0002001`, `0107027`, or `truszczynski` in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Primary sources `tools/.arxiv_cache/eprint/cs_0002001.src` and `tools/.arxiv_cache/eprint/cs_0107027.src` were extracted into scratch without modifying the cache.
- Verbatim open question confirmed in `tplp-revised-2.tex:1353–1359`:
  > *"There is a natural variation on the problem of computing large stable models: given a logic program $P$ and an integer $k$ (parameter), decide whether $P$ has a stable model of size at least $|\mathrm{At}(P)| - k$. This version of the problem $\mathit{LSM}$ was recently proved by Zbigniew Lonc and the author to be W[3]-hard (and, hence, fixed-parameter intractable) [lt01]. **The upper bound for the complexity of this problem remains unknown.**"*
- Follow-up Table 3 and open status confirmed in `cs/0107027` (`single.tex:430, 449–452`): both $\mathrm{STM}'_=(\mathcal{A})$ and $\mathrm{STM}'_\le(\mathcal{A})$ are listed only as `W[3]-h` with no upper bound established.
- $\mathrm{At}(P)$ definition (`tplp-revised-2.tex:104`, all atoms occurring in heads or bodies of $P$) and Gelfond–Lifschitz reduct / stable model semantics match `PROOF.md` verbatim.

## 2. Proof Audit (`PROOF.md`)

- **Part A ($\mathrm{W[P]}$-membership via FPT reduction to $\mathrm{WCS}$):** 100% sound.
  - Case $k \ge N := |\mathrm{At}(P)|$ (including empty program $N = 0$): exhaustive enumeration runs in $2^N \cdot \mathrm{poly}(|P|) \le 2^k \cdot \mathrm{poly}(|P|)$ FPT time.
  - Case $0 \le k < N$: unrolled circuit $C_P$ computes $T_0, \dots, T_N$ of $P^{M(d)}$ where $D(d) = \{a : d_a = 1\}, M(d) = \mathrm{At}(P)\setminus D(d)$. Since $B^-(r)\cap M(d)=\emptyset \iff B^-(r)\subseteq D(d)$ and the ascending chain stabilizes in at most $N$ steps, $C_P(d)=1 \iff \mathrm{lm}(P^{M(d)})=M(d)$ (including empty conjunctions $=1$ for facts and empty disjunctions $=0$ for atoms in no rule head). Adding $k < N$ ignored dummy inputs handles $|d|\le k$ for $\mathrm{STM}'_\le(\mathcal{A})$.
  - Circuit size $O(N(|P|+N)) = O(N|P|)$ (since $N \le |P|$ for atoms occurring in $P$).
- **Part B ($\mathrm{W[P]}$-hardness via poly-time reduction from $\mathrm{WMCS}$):** 100% sound.
  - Boundary cases ($k>n$, $k=0$, $k=n$, $C(0^n)=1$) are handled correctly using $P_{\mathrm{yes}}=\{a\leftarrow\}$ and $P_{\mathrm{no}}=\{a\leftarrow\neg a\}$ with $k'=0 \le k$; both satisfy the body-size $\le 2$ pure-pos / 1-neg restriction.
  - Equivalence (1) $\exists |x|=k,\, C(x)=1 \iff \exists (i_1,\dots,i_k)\in[n]^k,\, C(x_{\{i_1,\dots,i_k\}})=1$ holds by monotonicity when $1\le k < n$.
  - Every atom in $\{p_{r,i}\} \cup W$ appears in a rule head ($n\ge 2$ for Group 1; $\mathtt{out}\in W$ for Group 4), so $\mathrm{At}(P(C,k)) = \{p_{r,i}\}\cup W$ exactly. Every rule has body length $\le 2$ and either pure-positive body (Groups 3–4) or a single negative literal (Groups 1–2).
  - **(3) $\Rightarrow$ (1):** Disjoint selector cliques $B_r$ force $|B_r\cap D|\ge 1$ for every $r\in[k]$; since $|D|\le k$, we get $|D|=k$, $B_r\cap D=\{p_{r,i_r}\}$, and $W\subseteq M$ (so $\mathtt{out}\in M$). If $C(x_S)=0$, the set $I = \{p_{r,j}: j\neq i_r\}\cup\{w\in W : \mathrm{val}_C(w, x_S)=1\}$ is a model of $P^M$ (with Group 4 vacuously satisfied because $\mathtt{out}\notin I$), forcing $\mathrm{lm}(P^M)\subseteq I$ and contradicting $\mathtt{out}\in M$.
  - **(1) $\Rightarrow$ (2):** For $D=\{p_{1,i_1},\dots,p_{k,i_k}\}$ and $M=\mathrm{At}\setminus D$ ($|D|=k$), $P^M$ yields $B_r\setminus\{p_{r,i_r}\}$, activates all $x_i$ ($i\in S$), derives $\mathtt{out}$ by topological induction on $C$, and floods all of $W$ via Group 4, so $\mathrm{lm}(P^M)=M$.
- **Gate 2 residual (`@watch-3`):** Check `10.1017/s1471068421000399` (TPLP 2021 citer), `TPLP'01`/`ICLP'01`/`TOCL'03` citers, and Fichte–Szeider / Dvořák / Meier / Downey–Fellows Compendium for any prior $\mathrm{W[P]}$-completeness proof of `STM'_<=` or `STM'_=`.

## 3. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_truszczynski00.py`, zero-float pure integer/set/bitmask arithmetic, written before reading `verify.py`):
  - `PASS WMCS->P(C,k) reduction: 8 edge + 186 random (163 YES), exact bijection & rule shape verified`
  - `PASS W[P] membership circuit C_P: 20 programs (all 2^N assignments) exact match for = and <=`
  - `ALL CLEAN-ROOM CHECKS PASSED`
- **AST audit of `targets/truszczynski-cs0002001-co-ssm-wp/verify.py`:** `lines=294 imports=['itertools', 'random'] floats=[] fnames=[] divs=[]`.
- **Runtime check** (`.venv/bin/python -B -W error -u targets/truszczynski-cs0002001-co-ssm-wp/verify.py`, exit `0`):
  - `PASS concrete suite (11 cases, exact bijection & boundary checks)`
  - `PASS 200 random circuits: yes=169, no=31, nontrivial_reductions=184`
  - `PASS W[P] membership circuit C_P (5 programs, 148 total D subsets)`
  - `ALL CHECKS PASSED`

## 4. Minor Non-Blocking Nits

None (cleanest Gate 1 proof + verifier pair; `TARGET.md:28` writes `O(N|P|)` and `PROOF.md:55` writes `O(N(|P|+N))`, which agree since $N\le |P|$ for atoms occurring in $P$).
