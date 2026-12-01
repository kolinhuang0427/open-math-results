# Independent Blind Pro Gate 3 Audit (`audit-2`) — `brzozowski-2015-suffix-free-binary-product`

- **Auditor:** `audit-2` (blind Pro adversarial review; `notes/check-check-2.md` intentionally unread)
- **Date (UTC):** `2026-12-01`
- **Target:** [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/brzozowski-2015-suffix-free-binary-product/TARGET.md) | **Proof:** [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/brzozowski-2015-suffix-free-binary-product/PROOF.md)
- **Verifiers:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/brzozowski-2015-suffix-free-binary-product/verify.py), [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/brzozowski-2015-suffix-free-binary-product/notes/indep_check_check-2.py)
- **Prior-Art Receipts:** [`notes/watch-2-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/brzozowski-2015-suffix-free-binary-product/notes/watch-2-prior-art.md), [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/brzozowski-2015-suffix-free-binary-product/notes/novelty-gate2-watch-6.md)
- **Verdict:** **PASS** *(zero blocking mathematical defects; 4 localized non-blocking writeup/citation polish items and standard `RESULTS.md` disclosures noted below)*

---

## 1. Primary Source, Definitions, & Open-Status Verification

1. **Primary source inspected verbatim (`tools/.arxiv_cache/eprint/1504.05159.src`, `main.tex`, `1,995` lines, `\documentclass{llncs}`):**
   - **Model (`L155–160, L404–461, L988–993`):** Quotient/state complexity counts all states of the minimal complete DFA (including the unique empty/dead sink state `m-1` / `n-1`). A language $L \subseteq \Sigma^*$ is suffix-free iff $L \cap \Sigma^+ L = \emptyset$, forcing a non-returning initial state `0` with zero incoming transitions and a dead sink. The general upper bound for suffix-free product $K_m \cdot L_n$ is $(m-1)2^{n-2}+1$ (`HaSa09`, `L988–993`).
   - **Ternary witness (`L655–686`):** `\label{def:D5}` (**Definition 1**, **Section 3**) defines the 3-letter suffix-free DFA $\mathcal{D}_n(a,b,c)$ meeting star, boolean operations, and product $(m-1)2^{n-2}+1$ for $m, n \ge 6$.
   - **Prior binary result (`L899–978`):** `\label{thm:product_binary}` (**Theorem 4**, **Section 3.2**) proves that binary suffix-free DFAs meet $(m-1)2^{n-2}+1$ for $m, n \ge 6$ **when $m-2$ and $n-2$ are relatively prime** (reducing reachability to Cmorik–Jirásková *MEMICS* 2012 Theorem 5).
   - **Verbatim open problem (`L1765`, Section 5 `Conclusions`):**
     > *"The witness of Definition~\ref{def:D5} is conjectured to be over a minimal alphabet, unless the bound for product can be met by binary DFAs for every $n,m > c$, for some $c$; this is an open problem."*
   - **Scope match:** `PROOF.md` constructs explicit streams of minimal complete binary suffix-free DFAs $(\mathcal{K}_m)_{m \ge 6}$ and $(\mathcal{L}_n)_{n \ge 4}$ over $\{a, b\}$ whose concatenation $L(\mathcal{K}_m) \cdot L(\mathcal{L}_n)$ attains $(m-1)2^{n-2}+1$ for **all** $m \ge 6, n \ge 4$ (both coprime and non-coprime $\gcd(m-2, n-2)$), settling the `L1765` binary-product condition affirmatively with $c = 5$. Crucially, `PROOF.md` does **not** overclaim refutation of `def:D5`'s alphabet minimality as a *single combined* star/boolean/product stream.
2. **Journal VoR & Prior-Art Check (`2015–Nov 2026`):**
   - Crossref API (`10.1016/j.jcss.2017.05.011`) directly verified: *Journal of Computer and System Sciences* **89** (Nov 2017), **pp. 270–287**.
   - Reviewed `notes/watch-2-prior-art.md` and `notes/novelty-gate2-watch-6.md` (covering *FCT 2015* / *JCSS 2017* citers across OpenAlex, Semantic Scholar, OpenCitations, Brzozowski–Sinnamon `1610.00728`, Brzozowski `1702.05024`, Brzozowski–Davies `1701.03944`, Davies `1710.05061` & 2019 PhD thesis, Sinnamon `1805.03375`, Jirásková–Okhotin 2018, Hospodár–Jirásková–Mlynárčik 2019, `novelty_grep.py`, `isitsolved_watch.py`). Status confirmed genuinely **OPEN** through Nov 2026.

---

## 2. Adversarial Step-by-Step Mathematical Audit of `PROOF.md`

Every definition, boundary case ($m = 6 / M = 4$, $n = 4 / N = 2$, even $M, N$ with $M - 2 \equiv 0 \pmod N$ and $M - 2 \not\equiv 0 \pmod N$, arbitrary $\gcd(M, N) > 1$), and proof step was re-derived from scratch:

- **Definitions 1 & 2 (`L10–26`):** Well-defined complete DFAs over $\{a, b\}$ for all $m \ge 6$ ($M = m-2 \ge 4$) and $n \ge 4$ ($N = n-2 \ge 2$). Zero incoming edges to $0'$ and $0$; dead sinks $(m-1)'$ and $n-1$; exact match to both verifiers.
- **Lemma 1 (`L32–40`, $\mathcal{K}_m$ minimal & suffix-free for $m \ge 6$):** **Airtight.**
  - Reachability (`L33`): $0'a=(m-1)'$, $0'ba^{i-1}=i'$ ($1 \le i \le M$).
  - Distinguishability (`L34–37`): $(m-1)'$ vs $0'$ ($ba$), $(m-1)'$ vs $i'$ ($a^{(2-i)\bmod M}$), $0'$ vs $i'$ ($a^r$ with $r \ge 1$; $r=1$ for $i=2$ since $2'a=3'\in F'$), distinct $i', j' \in \{1',\dots,M'\}$ ($a^r$ or $a^{r+1}$ since $j'a^r = 3' \implies j'a^{r+1} = 4' \notin \{2', 3'\}$ using $M \ge 4$).
  - Suffix-freeness (`L38–40`): Any $v, uv \in L(\mathcal{K}_m)$ ($u \neq \varepsilon$) forces $q' = \delta'(0', u) \in \{1', \dots, M'\}$ and $v = bw$; surviving $b$ forces $q' \in \{1', 2'\}$, so $w$ maps both $1'$ and $3'$ into $F'=\{2', 3'\}$. Because $a$ preserves cyclic difference $2 \pmod M$ on $\{1', \dots, M'\}$ and $2 \not\equiv 0, \pm 1 \pmod M$ for $M \ge 4$, $\{1'a^t, 3'a^t\}$ is never contained in $\{1', 2'\}$ (killing any $b$-containing $w$) nor in $\{2', 3'\}$ (killing $w = a^t$).
- **Lemma 2 (`L42–45`, $\mathcal{L}_n$ minimal & suffix-free for $n \ge 4$):** **Sound** *(see Nit N2 below)*.
  - Reachability (`L43`) and suffix-freeness (`L45`) are airtight: $q \in \{1,\dots,N\}$, $v = bw$, $p = \delta(q, b) \in \{2,\dots,N\}$ distinct from $1$, and both $a$ (bijection on $\{1,\dots,N\}$) and $b$ (kills $1$, fixes $\{2,\dots,N\}$) act as partial injections on $\{1,\dots,N\}$, so no $w$ merges $1$ and $p$ onto the single final state $2$.
  - Distinguishability (`L44`): $0$ rejects $a^*$, each $i \in \{1,\dots,N\}$ uniquely accepts $a^{(2-i)\bmod N}$, and $0ba = 2 \in F$ (from `L43`) distinguishes $0$ from dead sink $n-1$.
- **Subset Construction (`L51–53`):** **Airtight.** Every reachable subset contains a unique $p' \in Q'_m$, contains $0$ iff $p' \in \{2', 3'\}$, and equals $\{0'\}$ when $p' = 0'$ (non-returning $0'$); identifying modulo dead sink $n-1$ yields at most $(m-1)2^{n-2}+1$ classes.
- **Lemma 3 (`L55–67`, Pairwise Distinguishability):** **Sound across all $m \ge 6, n \ge 4$** *(see Nit N1 below for an $n = 4$ wording slip in `L65`)*.
  - Case 1 (`L57–61`, $\{0'\}$ vs $\{p'\}\cup X$, $p' \neq 0'$): Verified `L58` ($\{0'\}$ rejects $a\Sigma^*$, accepts $baba$: $\{0'\}\xrightarrow{b}\{1'\}\xrightarrow{a}\{2',0\}\xrightarrow{b}\{3',0,1\}\xrightarrow{a}\{4',2,n-1\}$), `L59` ($X \neq \emptyset$: $a^{(2-q)\bmod N}$, using $\varepsilon$ if $q=2$), `L60` ($X=\emptyset, p'\in\{1',\dots,M'\}$: $ba$ if $p'=2'$, $a^{(2-p)\bmod M}ba$ if $p'\neq 2'$, including $p'=3'$ where $0$ enters $n-1$ harmlessly), `L61` ($X=\emptyset, p'=(m-1)'$: $baba$).
  - Case 2 (`L62–63`, $X \neq Y$): $a^{(2-r)\bmod N}$ for $r \in X \oplus Y$; any $\varepsilon$-inserted $0$ either stays at $0 \neq 2$ (if inserted at end) or maps to $n-1 \neq 2$ on the next $a$.
  - Case 3 (`L64–67`, $X = Y, p' \neq q'$): Because $b$ kills $1 \mapsto n-1$ and fixes $\{2, \dots, N\}$, and $1$ is the unique $a$-preimage of $2$ in $Q_n$ (for all $n \ge 4$), reading $ba$ yields an accepting state iff $0$ was present right before $b$, i.e., iff the $\mathcal{K}_m$-state before $ba$ lies in $\{2', 3'\}$. Both subcases (`L66` $a^{(1-p)\bmod M}b^2a$, `L67` $a^t b^2 a$ or $a^{t+1} b^2 a$) land one component in $3' \in F'$ and the other in $(m-1)' \notin F'$ right before the trailing $ba$.
- **Lemma 4 (`L69–92`, Reachability of all $(m-1)2^{n-2}+1$ Representatives):** **Airtight across all $m \ge 6, n \ge 4$** *(including all non-coprime $d = \gcd(M, N) > 1$ and even $M, N$; see Nit N3 for minor $R$ clarity)*.
  - Base `baa` reaches $\{3', 0\} \cup \emptyset$ modulo $n-1$ (`L70`).
  - Actions of $R = a^M$, $T_1 = a^{M-1}b$, $T_2 = a^{M-2}b$ on $\{3', 0\} \cup S$ (`L73–78`) hold identically for all $M \ge 4, N \ge 2$ (intermediate $2' \in F'$ during $R$ inserts $0$ which the final $a$ kills to $n-1$; neither $T_1$ nor $T_2$ visits $2'$ or $3'$ before step $M-1$).
  - Induction on $k = |S|$ (`L82–86`):
    - Step A (`L83`): $0 \in S \implies S = T_1((S \setminus \{0\}) - (M-1)) \in \mathcal{R}_k$.
    - Step B (`L84`): $\mathcal{B} = \{|S|=k : S \notin \mathcal{R}_k\}$ avoids $0$, is closed under $-M$ (via $R$) and $-(M-2)$ (via $T_2$), hence by finiteness under $+M, +(M-2)$, and $+d \pmod N$ where $d = \gcd(M, M-2) \in \{1, 2\}$.
    - Step C (`L85`): If $d = 1$ or $N$ odd, $\gcd(d, N) = 1$, so any $S \in \mathcal{B}$ shifts to $S - s \in \mathcal{B}$ containing $0$, contradiction.
    - Step D (`L86`, $M$ and $N$ both even): Every $S \in \mathcal{B}$ contains only odd residues; $E := S - (M-1)$ contains only even residues ($M-1$ odd) and satisfies $E - e \ni 0$ for any $e \in E$ (even), so $E \in \mathcal{R}_k$ by $+2$-closure of $\mathcal{B}$. Then $T_1(E) = S \cup \{0\}$ is reachable. Letting $r = N / \gcd(M-2, N) \ge 1$ be least with $r(M-2) \equiv 0 \pmod N$ (including the degenerate case $M-2 \equiv 0 \pmod N$ where $r = 1$, e.g. $(6,4), (8,6)$), induction on $0 \le j < r$ preserves $T_2^j(S \cup \{0\}) = (S + j(M-2)) \cup \{j(M-2)\}$ (since $j(M-2) \not\equiv 0 \pmod N$ and $S + j(M-2)$ is all-odd), and step $r$ deletes $r(M-2) \equiv 0$ while restoring $S + r(M-2) = S$, contradicting $S \in \mathcal{B}$.
  - Completion (`L89–92`): $a^{(p-3)\bmod M}$ reaches every $\{p'\}\cup Y$ ($1 \le p \le M$, using $M \ge 4$ so $4' \notin F'$); applying $b$ to $\{4'\}\cup Y$ ($1 \notin Y$) or $\{3', 0\}\cup(Y\setminus\{1\})$ ($1 \in Y$) reaches every $\{(m-1)'\}\cup Y$.

---

## 3. Direct Execution & AST Audit of Verifiers + Independent Constructive Check

All scripts were executed directly without modifying any repository files:

1. **Primary verifier (`verify.py`, `321` lines):**
   - Command: `.venv/bin/python -u targets/brzozowski-2015-suffix-free-binary-product/verify.py` -> **`exit 0`** (`Suite 0` AST clean; `Suite 1` 18 DFAs `K_6..K_14`, `L_4..L_12` minimal & suffix-free + `K_5` non-suffix-free; `Suite 2` 29 pairs exact product SC `(m-1)2^(n-2)+1` incl. non-coprime `(6,6)=81`, `(6,10)=1281`, `(10,10)=2305`, `(12,8)=705`; `Suite 3` Lemma 4 `R, T1, T2` & $\mathbb{Z}_N$ closure `M=4..12, N=2..10`; `Suite 4` `(5,5)` witness `33`; `ALL VERIFICATION SUITES PASS`).
   - Independent AST audit: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`. Logic audited line-by-line (exact BFS reachability, Moore minimization, product-BFS suffix-freeness over all `(0, s)` for $s \ge 1$).
2. **Independent verifier (`notes/indep_check_check-2.py`, `253` lines):**
   - Command: `.venv/bin/python -u targets/brzozowski-2015-suffix-free-binary-product/notes/indep_check_check-2.py` -> **`exit 0`** (`[1/3]` `K_6..K_12` & `L_4..L_10` minimal/suffix-free, `[2/3]` 36 pairs `[6..11] x [4..9]` exact determinized+minimized product bound + `{0'}` rejects `bab`/accepts `baba`, `[3/3]` Lemma 4 `R, T1, T2` actions; `ALL INDEPENDENT CHECKS PASSED`).
   - Independent AST audit: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`.
3. **Auditor's own constructive Lemma 3 & Lemma 4 check (ephemeral Python):**
   - Literally implemented the constructive word-synthesis algorithms of Lemma 4 (including the even-$M$/even-$N$ $E \to T_1 \to T_2^r$ branch) and Lemma 3 across 12 pairs `{(6,4), (6,5), (6,6), (6,8), (7,4), (7,5), (7,7), (8,4), (8,6), (8,8), (9,6), (10,6)}`: **100%** of synthesized reachability words reached their exact target representative and **100%** of pairwise Lemma 3 distinguishing words separated their target pairs.

---

## 4. Non-Blocking Polish Nits & Publication Disclosures

No blocking mathematical defects were found. The following 4 minor polish items (optional before/during cataloging) and disclosures are recorded:

- **N1 (`PROOF.md L65`, $n = 4$ wording slip in Lemma 3):** The parenthetical *"while $2$ itself moves to $3 \neq 2$ under the final $a$"* is literally accurate for $n \ge 5$, whereas at $n = 4$ ($N = 2$) we have $\delta(2, a) = 1 \neq 2$ (and $3 = n - 1$ is the dead sink). The proof already relies only on $1$ being the unique $a$-preimage of $2$ in $Q_n$ (so $\delta(2, a) \neq 2$ for all $n \ge 4$); replacing `$3 \neq 2$` with `$\delta(2, a) \neq 2$ ($3$ if $n \ge 5$, $1$ if $n = 4$)` makes `L65` exact at $n = 4$.
- **N2 (`PROOF.md L44`, Lemma 2 exposition):** Pairwise distinguishability omits the explicit 4-word phrase *"whereas $0$ accepts $ba$ ($0ba = 2 \in F$)"* separating $0$ from dead sink $n - 1$ (already visible from `L43`, matching Lemma 1 `L35`).
- **N3 (`PROOF.md L73`, Lemma 4 $R = a^M$ clarity):** Note briefly that $a^M$ also passes through $2' \in F'$ at step $M - 1$, whose $\varepsilon$-inserted $0$ is immediately killed to $n - 1$ by the $M$-th $a$.
- **N4 (`PROOF.md L3` & `TARGET.md L3, L11, L15, L19`, bibliographic & section-number alignment):**
  - `PROOF.md L3` still prints stale `*JCSS* **89**:214–232, 2017`; update to Crossref-verified **`pp. 270–287`** (`DOI:10.1016/j.jcss.2017.05.011`, matching `TARGET.md L3`).
  - `arXiv:1504.05159v4` (`main.tex`, `\documentclass{llncs}`) numbers `\label{def:D5}` (`L655–670`) as **Section 3 / Definition 1**, `\label{thm:product_binary}` (`L948–951`) as **Section 3.2 / Theorem 4**, and `Conclusions` (`L1751, L1765`) as **Section 5** (not `Section 5 / Definition 5`, `Section 6 / Theorem 7`, `Section 8`).
- **Standard `RESULTS.md` Disclosures:** (i) Internal audit / non-peer-reviewed proof; (ii) *JCSS* 2017 ScienceDirect VoR returned `HTTP 403` (not bypassed; `arXiv:1504.05159v4` dated `2016-12-12` audited verbatim + Crossref verified); (iii) Scope disclosure: settles the binary suffix-free product open problem in `L1765` affirmatively for all $m \ge 6, n \ge 4$ ($c = 5$), while minimal alphabet size for a *single combined* star/boolean/product witness (`def:D5`) remains separate.
