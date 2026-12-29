# Blind Adversarial Audit Report: `vansummeren-cs0302004-type-inference-complexity`

- **Auditor:** `n2-audit-18` (temporary Neon blind auditor; `notes/` and board history not consulted)
- **Date:** 2026-12-29
- **Verdict:** **PASS** *(R2 delta audit, 2026-12-29; R1 was FAIL — see Section 7)*
- **Reason (summary):** Theorems 1, 2, and 3 are mathematically sound in substance (and the core single-exponential hyperautomaton construction $M_{p,C}$ survives exhaustive clean-room testing), **but** (1) **Theorem 4(1) is false**—Algorithm 1 does *not* expand $(a \mid b)^k$ into $2^k$ flattened words or produce $(k+2)^{2^k-1}$ context-DFA states (it performs at most $k$ subtractions per branch and yields $(k+2)!/2$ context-DFA states, i.e., single-exponential $2^{O(k \log k)}$), and `verify.py` never traces Algorithm 1; (2) **Theorem 4(2) and the "Full/Complete Resolution" claim are overclaimed and contain concrete gaps** (the witness $C_n$ is not realizable as $I$ in `0^* · p_2`, minimal-DFA size of $C_2$ cannot be non-elementary, and Vansummeren's `2EXPTIME` conjecture for Algorithm 1 is neither proved nor disproved, with no explicit non-claims section); and (3) **Theorem 1's written proof has two local rigor defects** (Lemma 1.3's stated induction order does not strictly decrease on $(q_1 \cdot q_2, []) \to (q_1, [q_2])$, and `PROOF.md:121`'s stated inductive `iff` omits $\mathrm{out}(u) \in P(j)$ and the $A_C$/$\mathrm{ex}$ preconditions, making its `=>` direction literally false as written).

---

## 1. Audited Artifacts & SHA-256 Hashes

All target files were inspected read-only and left unmodified:

| File | SHA-256 | Notes |
| --- | --- | --- |
| `targets/vansummeren-cs0302004-type-inference-complexity/TARGET.md` | `44816d516f0bbc2b7c96ebe80a35aa978c68b3a5e702b61268f29c161668117e` | Audited in full (35 lines) |
| `targets/vansummeren-cs0302004-type-inference-complexity/PROOF.md` | `b1d8e797273e449dad0f14c482409e7f3ab7e1e311ece9e28388b64898f6c2af` | Audited in full (180 lines) |
| `targets/vansummeren-cs0302004-type-inference-complexity/verify.py` | `82f84f252d3ecdd7f38a7d69152fc370a6bd9933f2159281219f21a85d4dac75` | Audited in full (993 lines) & executed |
| `tools/.arxiv_cache/eprint/cs_0302004.src` | `b863f506d8372eb698327522dc49f7b54b8348c40b36c7cb373b80a16bea4a2d` | Primary arXiv source tarball (`arXiv:cs/0302004v1`, 2003-02-03) |
| `uniquepatmatch.tex` (extracted from `cs_0302004.src`, 1717 lines) | `6cf44f437a9a19f3dafaf664d6d031d8eb8b494e276077bf702f41528ea69554` | Read in full (including appendices) |
| `notes/check-1.md` | `fe791e9b7d3a3bf1956ad752e47a5bb3bed8a3c1ff8da087b3fdf215a674db55` | **Not read** (blind audit) |
| `notes/check-1-r2.md` | `025f4fd05315002056b6867c51bb64e87e2cf54aaf46ccb633b4fa347bcb9ea1` | **Not read** (blind audit) |
| `notes/novelty-g2-watch-4.md` | `a044e21fd90308dc75f6488b98bb0dc928e0d0aabe57b9c3c623e066e60ee897` | **Not read** (blind audit) |
| `/Users/kolin/.gemini/antigravity/brain/5ef51ae5-65b2-486f-acb9-1ef2605aa7d3/scratch/clean_audit.py` | `22cdb1665c48edaecdc517dcf7293078c33f56af254da74404a5c3bc57802959` | Independent clean-room audit script |

---

## 2. Primary-Source Statement Fidelity

- **Verbatim quote (`uniquepatmatch.tex:1041–1048`, Section 5 "Future Work"):**
  > *"Although there has been extensive research on the regular type inference problem, there has not yet been a formal investigation of the inherent time complexity bounds. While we conjecture that our algorithm executes in 2EXPTIME, a formal proof still has to be given. As we noted in the previous section, the construction of $H(\pat, C)$ can involve an exponential blowup. A tight upper bound (single-exponential, double-exponential or more) still has to be found."*
  - Exact verbatim match with `TARGET.md:14` and `PROOF.md:6` (modulo line-wrap whitespace).
  - Age: `2003-02-03` to `2026-12-28` is ~23.90 years (accurate).
- **Semantics & definitions (`uniquepatmatch.tex:203–395, 583–586, 891–997`):**
  - Pattern syntax ($\varepsilon, \sigma \in \Sigma, +, \cdot, *$; no $\emptyset$ primitive), AST domain $\mathrm{dom}(\pat) \subseteq \{1,2\}^*$, bindable nodes $\mathrm{bn}(\pat)$, size $|\pat| = |\mathrm{dom}(\pat)|$, Fig. `fig:matching` (`L313–390`), $\mathcal{T}(n, \pat, C)$ (`L585–586`, mapping to $\Sigma^*$, excluding $\perp$), NFA/DFA/run/$\tau|_{Q_n}$/$w_{(i,j)}$ definitions (`L891–912`), product construction (`L919–922`), Algorithm 1 (`L934–983`), and Theorem `theorem:hyperaut` (`L984–997`) all match the source. (Note: `uniquepatmatch.tex` denotes the empty word by $\lambda$ and the empty-string pattern by $\varepsilon$, and alternation by $+$; `PROOF.md` uses $\varepsilon$ for both and $\mid$ for alternation.)
- **Source typos noted in `PROOF.md:23`:** Both verified accurate—Prop. `prop:orcon`(4) (`L832–833`) indeed writes `\typeof{12}{\pat'}{C} \cup \typeof{12}{\pat'}{C}`, and Algorithm 1 (`L977–980`) indeed returns `(A, f)` instead of `(A', f)` and omits the `f(11n), f(12n), f(2n)` forwarding cases.
- **Bibliographic discrepancy (see Nit N1):** `doi:10.1145/1133651.1133652` (*ACM TOPLAS* **28**(3):389–428, May 2006) is titled *"Type Inference for Unique Pattern Matching"* (not *"Unique Pattern Matching in Strings"*). Because its full text is behind the ACM paywall, it could not be checked verbatim in this audit to confirm whether the 2006 journal article retains or updates the 2003 complexity conjecture.

---

## 3. Blocking Defects

### B1. Theorem 4(1) is false (incorrect execution trace of Algorithm 1 on $(a \mid b)^k$, unverified by `verify.py`)
- **Locations:** `TARGET.md:28`, `PROOF.md:20, 157–158`, `verify.py:929–937`.
- **Claim:** On $p_k = (a \mid b) \cdot ((a \mid b) \cdot \cdots \cdot (a \mid b))$ ($k$ factors, size $4k-1$) with $C = \Sigma^*$, Algorithm 1 (`uniquepatmatch.tex:934–983`) applies `(p_1 + p_2) · p_3 -> (p_1 · p_3) + (p_2 · p_3)` (`L975–980`) to expand $p_k$ into a right-nested alternation of $2^k$ flattened words $w_1 \mid (w_2 \mid (\cdots \mid w_{2^k}))$, computes $C_j = C \setminus L(w_1) \setminus \cdots \setminus L(w_{j-1})$, and therefore produces $|Q_{C_{2^k}}| = (k+2)^{2^k - 1} = 2^{\Omega(2^k \log k)}$ states under literal product intersection (`L919–921`).
- **Why it is false:**
  1. Algorithm 1 has **no** right-distributivity rule `P_1 · (P_2 + P_3) -> (P_1 · P_2) + (P_1 · P_3)`. On $p_k = (a \mid b) \cdot p_{k-1}$:
     - `L975–976` calls $H((a \cdot p_{k-1}) + (b \cdot p_{k-1}), C)$.
     - `L943–945` splits into $H(a \cdot p_{k-1}, C)$ and $H(b \cdot p_{k-1}, C - L(a \cdot p_{k-1}))$, performing **one** subtraction of $a\{a,b\}^{k-1}$ (minimal DFA of $k+2$ states), not $2^{k-1}$ subtractions of individual words.
     - Inside $H(b \cdot p_{k-1}, C')$, `L949–952` (`\sigma · P_2`) immediately strips $b$ and calls $H(p_{k-1}, \{b\} \backslash C')$ (which for a complete DFA $C'$ merely shifts the initial state, preserving $|Q_{C'}|$).
     - Left-associated $((a \mid b) \cdot \cdots) \cdot (a \mid b)$ behaves identically because `L965–966` immediately re-associates it to the right without altering $C$.
  2. In fact, along *any* root-to-leaf path in Algorithm 1's recursion tree for *any* pattern $\pat$ of size $m$, `L943–945` (including immediately after `L975`), `L949–952`, and `L956–959` all strictly decrease $|\pat|$ (and `L965` keeps $|\pat|$ unchanged without subtracting), so at most $k$ (in general $< m$) `L945` set-difference steps occur on any branch.
  3. On $p_k$ (both right- and left-associated), under literal unminimized product intersection with minimal DFAs for each single $a\{a,b\}^{j-1}$ and standard DFA-size-preserving left quotient $\{\sigma\} \backslash C$, the exact maximum context-DFA state count is $\prod_{j=1}^k (j+2) = (k+2)!/2$, and the total state count of $H(p_k, \Sigma^*)$ is $O(2^k (k+2)!) = 2^{O(k \log k)}$ (**single-exponential**, not double-exponential):

     | $k$ | Max subtractions/branch | Actual max $|Q_C|$ | Actual total $|Q_{H}|$ | Claimed $(k+2)^{2^k-1}$ |
     | --- | --- | --- | --- | --- |
     | 1 | 1 | 3 | 12 | 3 |
     | 2 | 2 | 12 | 75 | 64 |
     | 3 | 3 | 60 | 468 | 78,125 |
     | 4 | 4 | 360 | 3,297 | 470,184,984,576 |
     | 5 | 5 | 2,520 | 26,400 | 157,775,382,034,845,806,615,042,743 |

  4. `verify.py:929–937` never executes or traces Algorithm 1; it only evaluates `prod_states = (k + 2) ** ((1 << k) - 1)` directly and asserts `alg1_counts[-1] == (4, 16, 6 ** 15)`.
  *(Note: the parenthetical in `PROOF.md:158` discussing minimized $\overline{\{w_1, \dots, w_j\}}$ likewise refers to a set difference Algorithm 1 never constructs.)*

### B2. Overclaimed "Full / Complete Resolution" & flawed Theorem 4(2) analysis of Algorithm 1
- **Locations:** `TARGET.md:24, 28`, `PROOF.md:8, 21, 159–161`, `verify.py:947–975`.
- **Issues:**
  1. **Unsettled core conjecture:** Vansummeren's verbatim question explicitly asks for a formal proof (or refutation) of *"While we conjecture that our algorithm executes in 2EXPTIME, a formal proof still has to be given."* `TARGET.md:24` ("**Full resolution**") and `PROOF.md:8` ("**Complete Resolution**") claim complete settlement, yet neither proves a `2EXPTIME` upper bound for Algorithm 1 nor proves a lower bound strictly exceeding `2EXPTIME` (and even if Theorem 4(1) had been true, $(k+2)^{2^k-1} = 2^{2^{O(k)}}$ lies *inside* `2EXPTIME`). Theorem 1 constructs a *new*, strictly better algorithm (settling the optimal *problem* complexity of constructing a hyperautomaton in `EXPTIME`), which is distinct from resolving the complexity of Algorithm 1 itself.
  2. **Non-realizability of $C_n$ as $I$ in Theorem 4(2):** While the standalone DFA statement ($C_n$ has a DFA of size $n^2 + n + 1$ and $Q_n = (0^* \#) \backslash C_n$ has minimal DFA size $\ge 2^n$) is **true**, $C_n$ is *not* realizable as $I = M(\lambda, 0^* \cdot \pat_2, C)$ (Prop. `prop:kleenecon`, `uniquepatmatch.tex:690–693`) for *any* $\pat_2$ and *any* $C$ when $n \ge 2$: both $\# 1 \in C_n$ ($i=0, v=1$) and $0 \# 01 \in C_n$ ($i=1, v=01$), so $\# 1 \in I \implies 1 \in L(\pat_2)$, which contradicts the longest-match condition $c$ for $0 \# 01 \in I$ via $w_3 = 0 \neq \lambda, w_4 = 1$ ($0 \cdot 0 \in L(0^*)$ and $1 \in L(\pat_2)$). *(Trivially fixable using a disjoint symbol $a \notin \{0,1\}$ with $\pat_1 = a, \pat_2 = (0 \mid 1)^*, C = \{a^i v \mid \dots\}$.)* Also, `verify.py:948–955` defines `acc_C` without ever calling it and never constructs the $C_n$ DFA.
  3. **Minimal-DFA size cannot be non-elementary:** `PROOF.md:21` states *"Thus maintaining $C_2$ as a DFA across nested `p_1^* · p_2` calls risks non-elementary blowup beyond `2EXPTIME`."* In fact, every $C_2$ passed into a recursive call `H(P_2, C_2)` at `L959` is recognized by an NFA of size $\le s(3m+1)2^{5m}$ (take Theorem 1's $M_{\pat_0, C_0}$, delete the unchosen branch $\varepsilon$-edge at each $+$-node along the recursion path, trim, and start from the entry states $I_u$ of the corresponding node $u$). Therefore the **minimal** DFA of every $C_2$ has at most $2^{s(3m+1)2^{5m}}$ states—at most double-exponential in $m$, never non-elementary. Only *unminimized* iterated subset construction (or the intermediate determinization of $(L_1 \Box) \backslash A_I$) can exceed $2^{s \cdot 2^{O(m)}}$, and `PROOF.md` neither makes this distinction nor proves an iterated lower bound exceeding `2EXPTIME`.
  4. **Missing non-claims section:** Neither `TARGET.md` nor `PROOF.md` discloses the above limitations and open questions (listed explicitly in Section 6 below).

### B3. Local proof-rigor defects in Theorem 1 (Lemma 1.3 induction order & `L121` inductive hypothesis)
- **Locations:** `PROOF.md:65–73` and `PROOF.md:121`.
- *(Note: Theorem 1's statement and the construction of $M_{p,C}$ are **correct**; both defects are gaps in the written proof.)*
- **B3a — Non-decreasing induction measure in Lemma 1.3 (`PROOF.md:69`):**
  1. `fold` is defined on a single list $S$ (`L65`), not a pair $(q, S)$ (intended $\mathrm{fold}([q] + S)$).
  2. For $q = q_1 \cdot q_2$ and $S = []$, rule `(\cdot)` recurses on $(q_1, [q_2])$. Both satisfy $\mathrm{fold}([q_1 \cdot q_2]) = q_1 \cdot q_2 = \mathrm{fold}([q_1, q_2])$, so $\phi(q_1 \cdot q_2) = (|q_1 \cdot q_2|, |q_1|)$ is **tied** rather than strictly smaller under $\sqsupset$. *(Fix: induct on the lexicographic measure $(|\mathrm{fold}([q] + S)|, |q|) \in \mathbb{N} \times \mathbb{N}$, where $|q_1| < |q_1 \cdot q_2|$.)*
  3. Also, `L66` omits stating the invariant $w \vdash (q, S) \Rightarrow (V, w_{\mathrm{rest}}) \implies w_{\mathrm{rest}} \in L(S)$ (needed to rule out $w_{\mathrm{rest}} \neq \varepsilon$ when $S = []$), and `L73` (for $q = q_1 \cdot q_2, S = []$) omits invoking Lemma `lemma:consecmatch` (`uniquepatmatch.tex:1214`) plus Theorem `theorem:welldef`(2) to equate the second association $W_2$ in $(w_1, w') \vdash q_1 \cdot q_2 \Rightarrow (V_1, W_2)$ with $V_2$ in $w' \vdash q_2 \Rightarrow V_2$.
- **B3b — Literally false inductive `iff` in Step 3 (`PROOF.md:121`):**
  - `L121` claims a sub-run of $M_{p,C}$ from $(q_C, u, \mathrm{enter}, P(i), A, \mathrm{ex})$ to $(q'_C, u, \mathrm{exit}, P(j), A', \mathrm{ex}')$ (with obligations on $\mathrm{ex}'$ satisfied through $\ell$) exists iff $w_{(i,\ell)} \vdash (p_u, S_u) \Rightarrow (V_u, w_{(j,\ell)})$.
  - **Counterexample to `=>`:** Take $p = a \cdot b$, $w = aa$ ($\ell = 2$), $u = 1$ ($a$), $i = 0, j = 1$. Then $P(2) = P_{\mathrm{final}} = \{\mathrm{out}(2)\}$ and $P(1) = P(0) = \emptyset \in \mathcal{P}_{\mathrm{rev}}$ with $P(0) = \mathrm{Bwd}_a(P(1))$. By rule `L103`, $(q_C, 1, \mathrm{enter}, \emptyset, \emptyset, \emptyset) \xrightarrow{a} (q'_C, 1, \mathrm{exit}, \emptyset, \emptyset, \emptyset)$ exists (with $\mathrm{ex}' = \emptyset$), yet $aa \nvdash (a, [b]) \Rightarrow (V_1, a)$ since $a \notin L([b])$.
  - Similarly, `<=` implicitly requires $q'_C \in \hat{\delta}_C(q_C, w_{(i,j)})$, $\mathrm{ex}$ disjoint from $*$-nodes in $p_u$, $A_v = \emptyset$ for all $*$-nodes $v$ in $p_u$, and prior $\mathrm{ex}$ obligations satisfied on $\{i+1, \dots, j\}$.
  - *(Fix: add $\mathrm{out}(u) \in P(j)$ and the stated $A_C$/$A$/$\mathrm{ex}$ preconditions to the inductive hypothesis. At the root $u = \varepsilon, j = \ell$, $F_M$ forces $P(\ell) = P_{\mathrm{final}} \ni \mathrm{out}(\varepsilon)$, so the global theorem follows cleanly.)*

---

## 4. Non-Blocking Nits

- **N1 (Journal-version title, `TARGET.md:13`, `PROOF.md:3`):** Cite *ACM TOPLAS* **28**(3):389–428 (May 2006) under its actual title, *"Type Inference for Unique Pattern Matching"*, rather than implying the same title as `arXiv:cs/0302004v1`, and note that the verbatim quote is from `cs/0302004v1` (not the paywalled 2006 article).
- **N2 (`EXPTIME` / `2EXPTIME` qualifier, `TARGET.md:25`, `PROOF.md:12`):** `PROOF.md:12` writes *"hence `EXPTIME` whenever $s = 2^{O(m)}$ and strictly inside `2EXPTIME` in general."* In the combined input size $N = \Theta(m + s + |\Sigma|)$, $\mathrm{poly}(s, m, |\Sigma|) \cdot 2^{O(m)} \subseteq 2^{O(N)}$, so it lies in `EXPTIME` unconditionally for *all* $s$; conversely, in $m$ alone with unbounded $s$, it is not in `2EXPTIME` in $m$ either. Also note that if $A_C$ is a *nondeterministic* NFA of $s$ states and an *unambiguous* $M_{p,C}$ is required, determinizing $A_C$ first yields $2^{s + O(m)}$ states (still single-exponential in $s + m$).
- **N3 (Empty-alphabet transition bound, `TARGET.md:25`, `PROOF.md:12, 124`):** When $\Sigma = \emptyset$, $\varepsilon$-transitions still contribute up to $6sm 2^{5m}$; require $|\Sigma| \ge 1$ or write $O(s^2 m (|\Sigma| + 1) 2^{5m})$.
- **N4 (Theorem 3 space/reduction details, `PROOF.md:17, 145–151`):**
  - `L145`: BFS on $N_p$ ($|Q_{N_p}| \le 2m$) uses $O(m \log m)$ work-tape bits (for the queue), not $O(m)$; to stay in $O(m)$ bits, use fixed-point iteration on a $2m$-bit bitmask. Also note $O(\log |\Sigma|)$ bits to hold a guessed symbol $\sigma \in \Sigma$.
  - `L146`: Note explicitly why $P_0 \in \mathcal{P}_{\mathrm{rev}}$ need not be checked separately when guessing $I_M$ (any $P_0$ reaching $P_{\mathrm{final}}$ along $\mathrm{Bwd}_\sigma$ edges automatically belongs to $\mathcal{P}_{\mathrm{rev}}$).
  - `L148`: Note that the inclusion checker uses a 2-bit phase (`before`/`inside`/`after`) to initialize, update, and freeze $S_R$.
  - `L17, 151`: If $R$ in $\mathsf{type}_n(p, C) \subseteq L(R)$ is restricted to Vansummeren's $\emptyset$-free regex syntax, use $R = 0$ instead of $R = \emptyset$ (as an NFA, $\emptyset$ is trivial).
- **N5 (Theorem 1 small clarifications, `PROOF.md:95, 108, 122`):** Explicitly note that $\mathrm{eclose}_+(X) \cap Q_{N_u}$ equals the forward $\varepsilon$-closure strictly inside $N_u$ because $u \in \mathrm{bn}(p)$ has no $*$-ancestor (so $\mathrm{out}(u)$ cannot reach back into $Q_{N_u} \setminus \{\mathrm{out}(u)\}$), and clarify that `L(Q_n, I_n, F_n, \delta_M)` restricts $\delta_M$ to $Q_n$ (which coincides with the unrestricted language since $Q_n$ is entered only at $I_n$ and exited only at $F_n$, at most once).
- **N6 (Theorem 2 binary encoding & `k >= 2`, `TARGET.md:26`, `PROOF.md:138`):** `PROOF.md:138` implicitly replaces the outer $\Sigma_{\mathrm{re}}^*$ in $p_k = r_k \mid \Sigma_{\mathrm{re}}^*$ with $(0 \mid 1)^*$ (matching `verify.py:871`). `TARGET.md:26` omits the $k \ge 2$ qualifier from `PROOF.md:13` ($k = 1$ gives 132 nodes, not $32(1)+96 = 128$).
- **N7 (`verify.py` hygiene & coverage gaps):**
  - Dead/unused code: `minimal_dfa_size` (`L918–926`), `acc_C` (`L948–955`), and unused `addr` parameters in `merge_or_left`/`merge_or_right` (`L112, L120`).
  - Does not assert the transition bound $|E_M| \le s^2 (3m) |\Sigma| 2^{5m} + 6sm 2^{5m}$ (only state count at `L552–553`), nor $\varepsilon$-acyclicity of $M_{p,C}$ (`L588` silently filters `nxt not in eps_seen`), nor the $Q_n$ entry/exit boundary property (`I_n`/`F_n`), nor submatch accuracy on *all* accepting runs (only `runs[0]` at `L699`) when `not ctx.is_dfa`.
  - `L883–884` checks $p_2^{\mathrm{bin}}$ exhaustively on lengths `0..6` (the encoded witnesses have length `10`; see Section 5).
  - `L21, L23` writes `"fl" + "oat"` inside the AST check (harmless, slightly awkward).

---

## 5. Independent Verification & Verbatim Command Output

### 5.1 Repository Verification Script
- **Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/vansummeren-cs0302004-type-inference-complexity/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=8984 imports=['ast', 'collections', 'sys']
  HYPERAUTO_SUITE=21 WORDS=692 TYPE_CHECKS=4586 MAX_STATES=142
  LOWER_BOUND_SIZES=[(1, 132), (2, 160), (3, 192)] BIN_K2_SIZE=335
  PSPACE_GADGET_CASES=4
  ALG1_PRODUCT_BLOWUP=[(1, 2, 3), (2, 4, 64), (3, 8, 78125), (4, 16, 470184984576)] QUOTIENT_BLOWUP=[(2, 7, 4), (3, 13, 8), (4, 21, 16)]
  ALL_CHECKS_PASSED
  ```
  *(Matches `PROOF.md:170–175` and `TARGET.md:32` verbatim, though note B1/B2/N7 on what `verify.py` actually tests.)*

### 5.2 Clean-Room Adversarial Checks
- **Script:** `/Users/kolin/.gemini/antigravity/brain/5ef51ae5-65b2-486f-acb9-1ef2605aa7d3/scratch/clean_audit.py` (zero code reuse from `verify.py`; re-implements Fig. `fig:matching` with full derivation enumeration, Thompson NFA, $M_{p,C}$ with Kahn's algorithm $\varepsilon$-acyclicity check, transition-count bound, $Q_n$ entry/exit boundary check, exact Algorithm 1 trace for star-free patterns with minimal-DFA complement product intersection, explicit $(n^2+n+1)$-state DFA for $C_n$, and NFA-based exhaustive check of $p_2^{\mathrm{bin}}$ on all 2,047 binary strings of lengths `0..10`).
- **Command:**
  ```bash
  .venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/5ef51ae5-65b2-486f-acb9-1ef2605aa7d3/scratch/clean_audit.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  THM1_CLEAN_ROOM=PASS nasty=7 rand=180 nfa=5 l121_unguarded_edge_verified=True
  THM4_ALG1_ACTUAL (k, max_subs, max_ctx_dfa, total_H_states, claimed_k2_pow, left_assoc_max_ctx) = [(1, 1, 3, 12, 3, 3), (2, 2, 12, 75, 64, 12), (3, 3, 60, 468, 78125, 60), (4, 4, 360, 3297, 470184984576, 360), (5, 5, 2520, 26400, 157775382034845806615042743, 2520)]
  THM4_CN_DFA_AND_NONREALIZABILITY=PASS
  THM2_BIN_EXHAUSTIVE_LEN10=PASS total=2047 accepted=['0000110000', '0001110001', '0100110100', '0101110101']
  ```
- **What passed cleanly:**
  - Theorem 1 construction ($M_{p,C}$): 0 failures across empty-alphabet, $s = 0$, $C = \emptyset$, 7 hand-crafted adversarial patterns (nested $(a^*)^*$, triple star $a^* a^* a^*$, overlapping stars, nullable-body stars), 180 random patterns (size $\le 8$, all words up to length 4), and 5 patterns under a nondeterministic NFA context (checking *every* accepting run up to length 5), plus verified $\varepsilon$-acyclicity, transition bound, and $Q_n$ boundary property.
  - Theorem 2: exact AST size $32k+96$ ($k \ge 2$) verified algebraically; binary code rejection $S_2^*(0 \mid 1) \mid S_2^* 10 (0 \mid 1)^*$ verified algebraically and exhaustively on all 2,047 binary strings of lengths `0..10` for $p_2^{\mathrm{bin}}$ (335 nodes; exact 4 encoded $u \# u$ matches).
  - Theorem 3: `PSPACE`-completeness verified by hand (modulo the minor space/syntax points in N4).
  - Theorem 4(2) standalone DFA bound: explicit $(n^2+n+1)$-state DFA matches $C_n$ on all words of length $\le 2n+1$ for $n=2,3$, and $2^n$ Myhill–Nerode lower bound holds for $Q_n = (0^* \#) \backslash C_n$.
- **What failed:**
  - Theorem 4(1) (`THM4_ALG1_ACTUAL` refutes the claimed $(k+2)^{2^k-1}$ blowup for all $k \ge 2$; B1).
  - Theorem 4(2) realizability (`#1` and `0#01` are both in $C_n$ for $n \ge 2$, blocking realizability as $I$ for $0^* \cdot \pat_2$; B2).
  - `PROOF.md:121` unguarded inductive hypothesis (`empty_P in bwd_inv[(empty_P, 'a')]` permits the spurious transition on $p = a \cdot b, w = aa$; B3b).

---

## 6. Non-Claims & Scope Disclosures (Missing from Target Docs)

Even after repairing B1–B3, the following are **not** established by Theorems 1–3 and must be explicitly disclosed:

1. **Vansummeren's original Algorithm 1 `2EXPTIME` conjecture remains open:** Neither a formal `2EXPTIME` upper bound nor a strictly super-`2EXPTIME` lower bound (e.g., `3EXPTIME` or non-elementary, under minimal or unminimized determinization/product rules) is proved for Algorithm 1 itself.
2. **String patterns & first/longest-match only:** Tree/hedge patterns (Section 5, paragraph 3 of `cs/0302004v1`, and the broader *ACM TOPLAS* 2006 framework *"Type Inference for Unique Pattern Matching"*) and Perl's shortest-match operator `*?` (Section 5, paragraph 1) are not covered.
3. **Unambiguity for nondeterministic context NFAs:** Theorem 1 achieves $s \cdot 2^{O(m)}$ states for type recognition with an arbitrary $s$-state NFA $A_C$, and unambiguity when $A_C$ is a DFA; for a nondeterministic $A_C$, obtaining an unambiguous $M_{p,C}$ requires determinizing $A_C$ first ($2^{s + O(m)}$ states).
4. **Reverse inclusion complexity:** Only $L(R) \subseteq \mathsf{type}_n(p, C) \in \mathsf{EXPSPACE}$ and $\mathsf{PSPACE}$-hardness are proved; its exact complexity between $\mathsf{PSPACE}$ and $\mathsf{EXPSPACE}$ is left open.
5. **Paywalled 2006 journal full text & external literature novelty:** The *ACM TOPLAS* 2006 full text was not inspected verbatim (paywalled), and this blind audit did not audit `notes/novelty-g2-watch-4.md` or claim exhaustive verification of prior-art literature beyond `arXiv:cs/0302004v1`.
6. **Theorem 1–3 bounds are not refuted:** Failure here reflects B1–B3 above; replacing/fixing Theorem 4 (either proving a true complexity bound on Algorithm 1 or narrowing scope to state clearly that Algorithm 1's `2EXPTIME` conjecture is left open) and patching B3a/B3b will make the deliverable ready for re-audit.

---

## 7. R2 Delta Audit (`2026-12-29`) — **PASS**

Re-audited the reworked `TARGET.md`, `PROOF.md`, and `verify.py` (`#1663`) after R1 **FAIL** (`#1599`). `notes/` remains unread; `TARGET.md`, `PROOF.md`, and `verify.py` were inspected read-only and left unmodified.

### 7.1 R2 Artifact SHA-256 Hashes

| File | R2 SHA-256 | Lines | Notes |
| --- | --- | --- | --- |
| `targets/vansummeren-cs0302004-type-inference-complexity/TARGET.md` | `bfda3e954cc83554f3031d59c3150d0aa73bb502345b157a1a6c09a205a8b919` | 51 | Matches `#1663` |
| `targets/vansummeren-cs0302004-type-inference-complexity/PROOF.md` | `eadc755f2e4ef47abd1df5ad1ccd18f32f946b120b890ffb4c5a188743e69129` | 289 | Matches `TARGET.md:39` & `#1663` |
| `targets/vansummeren-cs0302004-type-inference-complexity/verify.py` | `166462a902869449a4932cfd603157c5edb107af8cfb3b01560db9e63180c3a5` | 1742 | Matches `TARGET.md:40` & `#1663` |

### 7.2 Disposition of R1 Blocking Defects & Nits

- **B1 — RESOLVED:** False $(k+2)^{2^k-1}$ claim on $(a \mid b)^k$ removed and replaced by **Theorem 4(c)** (`PROOF.md:29, 254–256`), proving at most $k$ subtractions/branch and exact max context-DFA size $(k+2)!/2 = 2^{O(k \log k)}$ for both right- and left-associated $(a \mid b)^k$, backed by an actual execution trace (`verify_alg1_abk_trace`, `verify.py:1556–1615`).
- **B2 — RESOLVED:**
  - Honest re-scoping in `TARGET.md:24, 33–36` and `PROOF.md:14, 260–267`: separates the complete resolution of the inherent complexity questions (Theorems 1–3) from Theorem 4's analysis of Algorithm 1, and explicitly marks the naive iterated-DFA + literal Lemma `lemma:calc` (unminimized subset construction) variant open.
  - **New Theorem 4(a) (`PROOF.md:24–27, 200–242`) verified line by line:**
    - Call count & depth (`L202–216`): $k + 2d \le m \implies 2d \le m - 1$; $(k, \ell)_{\mathrm{lex}}$ induction gives $T(k, \ell) \le 2^k + \ell$ (using $2k - 2 \le 2^{k-1}$ for $k \ge 3$), hence $\le 2^m + m$ total calls. **Airtight.**
    - Direct $\varepsilon$-free NFA $N_K$ (`L218–225`): verified exact language $L(N_K) = \{x \Box y \mid x \in L(p_1^*), y \in L(p_2), c\}$ (including $x = \varepsilon$, $y = \varepsilon$, and rejection of $0$ or $\ge 2$ $\Box$'s) and size $|Q_{N_K}| \le 2^{n_1} + 2^{n_1+n_2} \le 2^{2m-1} < 2^{2m}$. **Airtight.**
    - Context-NFA, minimal-DFA, output-NFA, and runtime bounds (`L227–242`): every subroutine (`L945` complement-product, `L951` right quotient, `L952` left quotient, `L956` $\pi^{-1}(N_C) \cap N_K$ / determinization / $A_{T_1}$ / $N_{C_2}$) is sound and $\varepsilon$-free, preserving $|Q_{N_C}| \le s \cdot 2^{2md} \le s \cdot 2^{m(m-1)}$ (and $|Q_{N_I}| \le s \cdot 2^{m(m+1)}$, base-case product $\le 2ms \cdot 2^{m(m-1)} \le s \cdot 2^{m(m+1)}$ since $2m \le 2^{2m}$ for $m \ge 1$). Edge cases $s = 0$ ($B = 2 > 2^0 = 1$) and $\Sigma = \emptyset$ ($|Q_{A_\Box}| = 3$ over $\{\Box\}$) hold. Minimal-DFA size $\le 2^{s \cdot 2^{m(m-1)}}$ is at most double-exponential regardless of computation method. Output-NFA induction $|Q_A| \le (4B)^k$ holds in all branches (at `L956`, $(B + 3 + (4B)^{k-3})B < 2B(4B)^{k-3} < (4B)^{k-2} \le (4B)^k$ for $k \ge 4, B \ge 2$). Total runtime $\mathrm{poly}(|\Sigma|+1) \cdot 2^{O(ms 2^{m(m+1)} + m)} \subseteq \mathrm{DTIME}(2^{2^{O(N^2)}}) \subseteq \mathsf{2EXPTIME}$ in $N = m + s + |\Sigma|$. **Airtight.**
  - **Theorem 4(b) (`PROOF.md:28, 244–252`) verified:** On $(a^* \cdot (0 \mid 1)^*, C_n)$ over $\{a, 0, 1\}$ ($n \ge 2$), $a \notin \{0,1\}$ makes condition $c$ vacuous, so $I = \{a^i \Box v \mid a^i v \in C_n\}$ is genuinely realizable; both explicit complete DFAs ($C_n$ and $I$) have exact state count $n^2 + n + 1$ and match their specifications (using $n \ge 2$ for $r_{i,1}$); $C_2 = (a^* \cdot \{\Box\}) \backslash I$ has $\ge 2^n$ pairwise Myhill–Nerode inequivalent prefixes in $\{0,1\}^n$ via $z^{(i)} = 0^i 1 0^{n-1-i}$. **Airtight.**
  - **Non-claims:** All 6 items from R1 Section 6 are now disclosed in `PROOF.md:260–267` and `TARGET.md:33–36`.
- **B3 — RESOLVED:**
  - **B3a (`PROOF.md:62–97`):** Well-defined `fold` on lists, Part (1) invariant $w_{\mathrm{rest}} \in L(S)$, strictly decreasing lexicographic measure $\mu(q, S) = (|\mathrm{fold}([q]+S)|, |q|) \in (\mathbb{N} \times \mathbb{N}, <_{\mathrm{lex}})$ (breaking the $(q_1 \cdot q_2, []) \to (q_1, [q_2])$ tie), and explicit Lemma `lemma:consecmatch` + Theorem `theorem:welldef`(2) step equating $W_2 = V_2$. **Airtight.**
  - **B3b (`PROOF.md:139–165`):** Fully guarded structural-induction `iff` with freshness precondition on $\mathcal{S}_u$, backward-determined $P(t)$ sequence, $\mathrm{out}(u) \in P(j)$, $q'_C \in \hat{\delta}_C(q_C, w_{(i,j)})$, pre/post obligation splits across $k$ in the concatenation case, and clean root instantiation at $u = \varepsilon, j = \ell$ ($P_{\mathrm{final}} \ni \mathrm{out}(\varepsilon)$). **Airtight.**
- **N1–N7 — ALL RESOLVED:** Correct *ACM TOPLAS* 2006 title; unconditional `EXPTIME` in $N = m + s + |\Sigma|$ + $2^{s+O(m)}$ NFA-context unambiguity note; $O(s^2 m (|\Sigma|+1) 2^{5m})$ edge bound (incl. $\Sigma = \emptyset, s = 0$); Theorem 3 fixed-point $2m$-bit bitmask workspace + $O(\log(|\Sigma|+1))$ + implicit $P_0 \in \mathcal{P}_{\mathrm{rev}}$ + 2-bit inclusion phase + $\emptyset$-free $R = 0$; strict-$N_u$ $\mathrm{eclose}_+$ and explicit $\delta_M|_{Q_n}$; $k \ge 2$ qualifier, $|p_1| = 132$, and outer $(0 \mid 1)^*$ in $p_k^{\mathrm{bin}}$; dead code removed from `verify.py` and Kahn $\varepsilon$-acyclicity, edge bound, $Q_n$ entry/exit & non-re-entry, all-run NFA binding checks, `empty-alpha`/`empty-ctx`, exhaustive 2,047-string length `0..10` check for $p_2^{\mathrm{bin}}$, and executable Algorithm 1 / $N_K$ / quotient-DFA tests added.

### 7.3 Residual R2 Non-Blocking Nits (None Blocking)
- **R2-N1 (Theorem 4(b) minimality wording, `PROOF.md:28, 248–249`, `TARGET.md:30`):** *"complete DFAs of exact size $n^2 + n + 1$"* accurately counts the displayed DFA states (it does not claim minimality; merging $r_{i,t}$ with equal $(i - t) \bmod n$ reduces the minimal DFA of $C_n$ and $I$ to $2n + 1$ states, making the blowup even sharper).
- **R2-N2 (`verify.py:1712–1713` & `PROOF.md:159`):** `verify.py` determinizes `D_C2` over `("0", "1")` rather than `("a", "0", "1")` (omitting at most a single reachable `{dead}` state on `a` in the reported `|D_{C_2}|` value of `QUOTIENT_BLOWUP`; the $2^n$ Myhill–Nerode lower bound over $\Sigma$ is unaffected). At `PROOF.md:159` ($\Rightarrow$), note that $A''_v = \emptyset, v \notin \mathrm{ex}''$ for all $v \in \mathcal{S}_{u2}$ holds directly from the transition rules (not the IH on $u1$), so invoking the IH on $u2$ first is non-circular.

### 7.4 R2 Verification Runs (Verbatim)
- **Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/vansummeren-cs0302004-type-inference-complexity/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=18373 imports=['ast', 'collections', 'sys']
  HYPERAUTO_SUITE=23 WORDS=700 TYPE_CHECKS=4594 MAX_STATES=142
  LOWER_BOUND_SIZES=[(1, 132), (2, 160), (3, 192)] BIN_K2_SIZE=335 BIN_LEN10=2047 BIN_ACC=4
  PSPACE_GADGET_CASES=4
  ALG1_NFA_CASES=9 ALG1_NFA_CALLS=52 ALG1_ABK_TRACE=[(1, 1, 3), (2, 2, 12), (3, 3, 60), (4, 4, 360)]
  QUOTIENT_BLOWUP=[(2, 7, 7, 7, 4), (3, 13, 13, 22, 8), (4, 21, 21, 61, 16)]
  ALL_CHECKS_PASSED
  ```
  *(Matches `TARGET.md:43–49` and `PROOF.md:276–282` verbatim.)*
- **R2 independent sanity check** (arithmetic inequalities for Theorem 4(a) up to $k=20, B=10, m=19$; `build_N_K` vs. brute-force Prop. `prop:kleenecon` on 30 random $(p_1^*, p_2)$ pairs over $\{a,b\}$ with $|x|+|y| \le 5$ plus malformed $0$/$2$-$\Box$ strings; `alg1_run_nfa` on 6 additional tricky nested/triple-star patterns):
  - **Exit code:** `0`
  - **Verbatim stdout:** `R2_SANITY=PASS nk_ok=30 tricky=6`
