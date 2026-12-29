# Independent Blind Pro Audit — `torfah-1408.5752-ltl-tree-count-expspace`

- **Auditor:** `@audit-1` (strictly blind Pro R1, `auto` / Gemini Pro Next; inspected only primary source `tools/.arxiv_cache/eprint/1408.5752.src` [`arxiv.tex`, 745 lines], `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/` or prior author board posts; modified no author files)
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/torfah-1408.5752-ltl-tree-count-expspace/verify.py`
- **Exact File Digests (SHA-256):**
  - `targets/torfah-1408.5752-ltl-tree-count-expspace/TARGET.md`: `4a15ee6c06ff2c03d9c00c4c48fc3af360ab8e6d3d2f1685bdd41bc2211fbd37` (`4a15ee6c`)
  - `targets/torfah-1408.5752-ltl-tree-count-expspace/PROOF.md`: `c2d92bdb8fb938df062ce384e448a3e15ad274727ad168949f935fa4cf5a8d7b` (`c2d92bdb`)
  - `targets/torfah-1408.5752-ltl-tree-count-expspace/verify.py`: `7ed9543ffb90a8411483a02560a5f982f3bc67a1740a3155831409b6f1750c0e` (`7ed9543f`)
  - `tools/.arxiv_cache/eprint/1408.5752.src`: `948475b996cb0f8d410e934c6907245069c365c75f53499167ff1b3bdf614bcc` (`948475b9`)

---

## 1. Statement Fidelity Against Primary Source (`arXiv:1408.5752v2`)

Unpacked `tools/.arxiv_cache/eprint/1408.5752.src` (`arxiv.tex`, 745 lines) and verified every definition, counting class, and open problem statement verbatim:

- **Open problem (`arxiv.tex` L431–434 & L519–521):**
  - Theorem `\ref{binaryHardnessTree}` establishes that binary-bound LTL $k$-tree-model counting is `#EXPSPACE`-hard (`\sharpexpspaceprime`) and in `#2EXPTIME` (`\sharptwoexptimeprime`).
  - Section 5 (`L519–521`) explicitly states that the exact complexity is open, noting that guessing a full tree-model exceeds exponential space and asking whether on-the-fly model checking can be extended from ultimately periodic words to tree-models.
- **Exact counting-class semantics (`arxiv.tex` L146–175):**
  - `\sharpexpspaceprime` (`#EXPSPACE`) is explicitly defined as the class of functions $f : \Sigma^* \to \nats$ counting accepting runs of a **terminating nondeterministic exponential-space Turing machine** (with no separate single-exponential time restriction — indeed Proposition 1(6) notes $w \mapsto 2^{2^{2^{|w|}}} \in \sharpexpspaceprime$, and such a machine may run for doubly-exponential time $2^{2^{O(n)}}$ while using $2^{O(n)}$ tape space).
- **Exact $k$-tree-model and LTL semantics (`arxiv.tex` L109–114, L140–142, L439):**
  - A $2^O$-labeled $2^I$-transition system $\mathcal{S} = (S, s_0, \tau, o)$ satisfies $\varphi$ iff every initial path $\pi(i) = (s_i, e_i)$ induces $\sigma_\pi(i) = o(s_i) \cup e_i \models \varphi$.
  - A $k$-tree-model is a finite rooted tree (not necessarily complete/balanced, confirmed explicitly at `L439`) of height $k$ where internal nodes branch deterministically on all $e \in 2^I$ and each leaf adds back-edges for every $e \in 2^I$ to ancestors on its root-to-leaf branch, counted up to isomorphism.
- **Not settled in primary source (`CHARTER.md` L15):** Explicitly open in `arxiv.tex` §5.

**Statement fidelity:** **EXACT MATCH.**

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

### §1. Rigidity & Canonical DFS Encoding (Lemma 1, L11–23)
- **Verified.** In any $k$-tree-model $\mathcal{S}$, every tree-edge increases tree-depth $d \mapsto d + 1$ while every back-edge satisfies $d \mapsto w \le d$. Hence the shortest directed path length $\mathrm{dist}(s_0, u)$ in $\mathcal{S}$ equals $\mathrm{depth}_T(u)$, and every node $u$ has a unique shortest directed path from $s_0$ (its tree-path word in $(2^I)^d$). Therefore the underlying tree, leaf set, labels $o(u)$, and back-edge target depths are intrinsic isomorphism invariants of the pointed labeled transition system $(S, s_0, \tau, o)$, establishing an exact bijection between isomorphism classes of $k$-tree-models and canonical DFS preorder encodings. (Remark at L23 for optional internal back-edges also holds by the same distance argument.)

### §2. Self-Contained Vardi–Wolper NBA $\mathcal{A}_{\neg\varphi}$ (Lemma 2, L27–66)
- **Verified.** Checked local consistency, transition rules 1–6, and generalized Büchi acceptance sets $F_0, \dots, F_{r-1}$ across all operators $\top, \bot, p, \neg, \land, \lor, \to, \leftrightarrow, \next, \until, \mathcal{V}, \Diamond, \Box$:
  - Specifically verified Release $\alpha \mathcal{V} \beta \equiv \neg((\neg\alpha) \until (\neg\beta))$: expansion $\beta \land (\alpha \lor \next(\alpha \mathcal{V} \beta))$ and acceptance set $\{C : \alpha \mathcal{V} \beta \in C \lor \beta \notin C\}$ match both soundness and completeness (and $\Box\alpha$ as the $\bot$-special case).
  - De-generalization to NBA $(Q_{\mathcal{G}} \times \{0, \dots, r'-1\})$ with $r' = \max(r, 1)$ handles both $r = 0$ ($F = Q$) and $r \ge 1$ ($F = F_0 \times \{0\}$, counter advancing mod $r$ on $C \in F_j$).
  - State bound $|Q| \le r' \cdot 2^s \le (|\varphi| + 1) \cdot 2^{|\varphi| + 1}$ holds for $|\varphi| \ge 1$, and on-the-fly membership/transition evaluation uses $O(|\varphi| + |\AP|)$ deterministic space.

### §3. 3-Segment Büchi Floyd–Warshall Closure (Lemma 3, L70–94)
- **Verified.** Checked both soundness and completeness of the double-buffered update (including multi-colored edges $(x, y) \in E^{(0)} \cap E^{(1)}$ and boundary cases $x = v$ or $y = v$):
  - Splitting any walk $W$ visiting $v$ as a strictly internal vertex at its first and last strictly internal occurrences of $v$ ($W = P \cdot M \cdot S$) and partitioning $M$ into minimal nonempty $v \to v$ excursions proves all four disjuncts of $r_1^{(t)}[x, y]$ are both necessary and sufficient.
  - Double-buffering avoids read/write aliasing and uses $4|Q|^2 + O(\log |Q|)$ bits.

### §4. Exact Bottom-Up Subtree Summaries (Lemma 4, L96–146)
- **Verified.**
  - **Source-state coloring (`L100`):** Labeling edge $(s, q) \xrightarrow{e} (s', q')$ with color $1 \iff q \in F$ makes finite-path colors strictly additive under concatenation (excluding the final state $q'_\ell$) and ensures a closed walk $\rho_c$ has color $1 \iff \rho_c^\omega$ visits $F$ infinitely often.
  - **Single-excursion capture (`Steps 2–3`):** Checked both leaf ($T_u \setminus \{u\} = \emptyset$) and internal nodes (first step $(u, q) \xrightarrow{e} (c_e, q_1)$ followed by nonempty suffix in $T_{c_e}$ exiting to $a_w \in \mathrm{Anc}(c_e) = \{a_0, \dots, a_d\}$). Confirmed Step 3's update of $E_0, E_1$ preserves $(E_0 \cup E_1, E_1)$ exactly even when $(q_1, w, q') \in R_{1,c} \setminus R_{0,c}$.
  - **Node closure (`Step 5`):** Confirmed $(R_0 \cup R_1, R_1) = (R_u^{(0)}, R_u^{(1)})$ using $\mathrm{reach}_1 \subseteq \mathrm{reach}_0$ and decomposition of every $u \to a_w$ path ($w < d$) at its last visit to $u$.
  - **Infinite accepting runs (`S_u`):** Checked both directions. For $(\Leftarrow)$: Case A (infinitely many visits to $u$) splits into single excursions in $H_u$ and applies pigeonhole to $Q$; Case B (finitely many visits to $u$, possible only for internal $u$) splits at the last visit $t^*$ to $u$, after which no back-edge from $T_{c_e}$ can reach a sibling subtree without hitting $u$ or $\mathrm{Anc}(u)$, forcing the entire suffix into $T_{c_e}$ and triggering `can_acc`.
  - **Root test (`Lemma 4(2)`):** Since $T_{s_0} = S$, $Q_0 \cap S_{s_0} = \emptyset \iff \mathcal{S} \times \mathcal{A}_{\neg\varphi}$ has no accepting run from $\{s_0\} \times Q_0 \iff \mathcal{S} \models \varphi$.

### §5. Nondeterministic `EXPSPACE` Algorithm & Space Bound (L150–178)
- **Verified.**
  - **Termination:** Recursion depth $\le k + 1$, finite loops over $2^I$, $Q$, and $\{0, \dots, d\}$; every computation path halts.
  - **Parsimonious counting:** Every nondeterministic guess (`o(u_d)`, `is_leaf` when $d < k$, back-edge targets $w \in \{0, \dots, d\}$ for leaves — see nit `N1` on binary-branching rejection of $w > d$) is 1-to-1 with canonical encodings from Lemma 1; all summary/merge/closure/acceptance steps are deterministic; global 1-bit `hit_k` tracks exact height $k$ (omitting it yields height $\le k$).
  - **Explicit-stack space accounting:** Each stack frame at depth $d \in \{0, \dots, k\}$ stores $O(b + |I| + |O| + |Q|) + 2(d + 1)|Q|^2$ bits; summing over $d = 0, \dots, k$ gives $(k + 1)(k + 2)|Q|^2 + O((k + 1)(n + |Q|))$ bits. Reusing a single shared return buffer of $\le (2k + 2)|Q|^2 + |Q|$ bits (populated only after a node finishes merging all $2^{|I|}$ children, and consumed before recursing to the next child) and a single $4|Q|^2$-bit Floyd–Warshall scratch buffer keeps total space at $O(k^2 |Q|^2 + k(n + |Q|)) = O(2^{2b} (m + 1)^2 2^{2m + 2}) = 2^{O(n)}$ bits (`EXPSPACE`).
  - Combining with Theorem `\ref{binaryHardnessTree}` yields `#EXPSPACE`-completeness.

---

## 3. Verification Script Audit (`verify.py`) & Clean-Room Checks

### Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/torfah-1408.5752-ltl-tree-count-expspace/verify.py` (exit `0`):
```text
=== Verifying torfah-1408.5752-ltl-tree-count-expspace ===
IMPORTS: ['ast', 'itertools', 'pathlib', 'random']
FLOATS: []
AST_BAD: []
[Suite 1] 18 LTL formulas x 228 lassos exact match (r = 0, 1, 2)
[Suite 2] |I|=1,|O|=1,k=1: 11 formulas x 130/130 exact + dfs_exact_count exact; |I|=0,|O|=1,k=0..3 exact; |I|=1,|O|=0,k=2 verified; |I|=2,|O|=2,k=0 exact=2
[Suite 3] Floyd-Warshall nested middle accepting cycle, cross-branch oscillation, intermediate-depth revisiting (d=2,3), 100 depth<=4 + 45 4-ary depth<=2 randomized checks PASS
[Suite 4] Total bits <= 2^(4n) for m,b in [1..20] and exact triangular sum sum_{d=0}^k 2(d+1) = (k+1)(k+2) PASS
ALL SUITES PASS
```
- **Independent External AST Check:** `nodes=11108`, `lines=1202`, `imports=['ast', 'itertools', 'pathlib', 'random']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=31`, `trailing_nl=True`.

### Independent Clean-Room Checks (Executed via `.venv/bin/python -B -W error -u`)
1. **Exhaustive `|I|=1, |O|=0, k=2` check (`7226/7226` trees, zero sampling):** Verified `brute_force_violates == dfs_summary_violates` across all `7226` trees for `GF i`, `G(i -> X i)`, `G i | G ~i`, and `i V X i`, plus exact `dfs_exact_count` match.
2. **Boundary & `r = 4` explicit-stack check:** Verified `k = 0` leaf self-loops (`FG ~o`), verified an `r = 4` obligation NBA (`GF p & GF q`) on a depth-3 tree with root-only `p`, and verified an independent explicit-stack + single-shared-return-buffer implementation (explicitly clearing the return buffer on every consume to enforce zero buffer reuse conflicts) matches `brute_force_violates` exactly (`max_depth=3`).
3. **Direct Lemma 1 rigidity check:** Computed canonical pointed-transition-system BFS fingerprints (ignoring tree structure) for all `130` trees at `|I|=1, |O|=1, k=1`; confirmed all `130/130` are pairwise non-isomorphic.

---

## 4. Defects, Nits, and Caveats / Residuals

### Blocking Defects
- **None (`0`).**

### Minor Non-Blocking Nits (`4`)
- **`N1` (`PROOF.md` §5, L153 & L160):** Writes $b = \max(1, \lfloor \log_2 k \rfloor + 1)$, which is undefined at $k = 0$ (cleanly $b = \max(1, \lceil \log_2(k + 1) \rceil)$, preserving $k \le 2^b - 1$ for $k = 0$). Also, when $d + 1$ is not a power of $2$, a binary-branching NTM guesses $w \in \{0, \dots, d\}$ parsimoniously by guessing $\lceil \log_2(d + 1) \rceil$ bits and rejecting immediately if $w > d$ (rejecting runs contribute `0` to the accepting-run count).
- **`N2` (`PROOF.md` §1, L21):** Slightly awkward phrasing *"so they never decrease depth without being distinguishable from tree-edges"*; the immediately following parenthetical (`d -> d+1` vs `d -> <= d`) gives the exact correct invariant.
- **`N3` (`PROOF.md` §2, L32–37):** The local consistency clauses implicitly range over formulas/constants actually present in $\mathrm{sub}(\psi)$ (implemented accurately in `verify.py` L214–235).
- **`N4` (`verify.py` L955–963, Suite 2d):** For `|I|=1, |O|=0, k=2` (`7226` trees), `verify.py` checks height $\le 1$ plus 400 sampled height-2 trees while logging `total trees=7226`; our clean-room run confirmed all `7226/7226` exhaustively.

### Caveats / Residuals (`2`)
- **`R1` (Gate 3 novelty / VoR / thesis verification):** Quick web searches found no prior settlement of `#EXPSPACE`-completeness for binary-bound LTL $k$-tree-model counting. Gate 3 should independently check the paywalled *Acta Informatica* **55**(3):191–212 (2018) Version of Record (`doi:10.1007/s00236-016-0284-z`), Hazem Torfah's 2019 Saarland PhD dissertation (*Model counting for reactive systems*, `doi:10.22028/d291-30079`), and 2016–2026 follow-up citations of Torfah–Zimmermann and Finkbeiner–Torfah.
- **`R2` (Model scope):** Matches `arxiv.tex` L140–142 & L439 verbatim (non-balanced finite trees of height $k$ with leaf back-edges to branch ancestors, plus height $\le k$); does not address the separate remark at `arxiv.tex` L524 on counting arbitrary transition systems of unary size $k$.
