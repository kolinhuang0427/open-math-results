# Independent Blind Audit — `targets/docker-2611.31145-cubic-3con-3dm-girth/`

- **Auditor:** `audit-2` (independent blind Pro audit)
- **Target:** `arXiv:2611.31145v1` (Janosch Döcker, Britta Dorn, Hannah Van Santvliet, and Katrin Willger, *"Connecting $k$-Dimensional Matching and Exact Cover by $k$-Sets: A complete complexity classification of $k$-Partitioned 1-in-3-SAT for planar, linear and $3$-connected instances"*, submitted 23 Nov 2026; arXiv subject `Computational Complexity (cs.CC)`), Section 9, Question 9.1 (`main.tex` L1460–1462).
- **Verdict:** **PASS** (after Re-Audit 1 — all 3 blocking defects from Pass 1 resolved and verified; see Section 4 below)
- **Charter Status Label:** `written proof, internally audited`

## Blindness & File Fingerprints

Audit was performed strictly blind to author `verify.py` and non-`check-check-*` author scratch notes. Only the following files, primary TeX source (`arXiv:2611.31145v1` `main.tex`), arXiv abstract metadata, and existence of Gate 2 receipts (`notes/novelty-gate2-watch-{1,5,6}.md`) were inspected:

| File | MD5 |
| --- | --- |
| `targets/docker-2611.31145-cubic-3con-3dm-girth/TARGET.md` | `a7f857d0ac4d0100cfcbc155bd8b7deb` |
| `targets/docker-2611.31145-cubic-3con-3dm-girth/PROOF.md` | `9931d8f08be6215ca8d22f296e4f0ef0` |
| `targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.md` | `397363efed4b727c28e4809b976520bc` |
| `targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.py` | `b48004dbf3592fbf434339ddedfe5974` |

## 1. Primary Source, Metadata & Core Architecture (Verified Sound)

- **Verbatim quote & compiled numbering:** `TARGET.md` L14–16 matches `main.tex` L1460–1462 word-for-word. Compiled numbering (excluding the `\begin{comment}` block at L843–856): Section 6 Lemma 6.3 (`lem:upsizeto3con`, L777), Corollary 6.7 (`cor:lin3conkpart`, L838); Section 8 Proposition 8.2 (`pro:one-to-one-sat-mat`, L1298), Corollary 8.4 (`cor:linkdm`, L1332); Section 9 Question 9.1 (L1460–1462).
- **arXiv metadata:** Sole category `Computational Complexity (cs.CC)` (`tools/.arxiv_cache/abs/2611.31145.html`), matching `TARGET.md` L7.
- **Definitions & fixed-$r$ constructibility:** `Cubic 3-Connected 3DM` (`3DM-E3`), bipartite incidence graph $G_{\mathrm{Mat}}$, even girth $2r$, and parsimonious `#P`-completeness match `main.tex` §§2, 6, 8, 9. Because $r \ge 4$ is fixed per language and the gadget size $L(r) = O_r(1)$ depends only on $r$ (independent of input size $n$), hardcoding $\mathsf{LEQ}_r$ yields a deterministic linear-time parsimonious reduction.
- **Verified sound core steps:** All three `r mod 3` planted $2r$-cycles in $\mathsf{TS}_L^{(r)}$ (`PROOF.md` L41–45, L53); Lemma 1 balance system $a_t = b_t = s/2$ (even $s \in \{2,\dots,L-1\}$) and $E(\alpha) \le -0.4283 < 0$ on $[0.05, 0.99]$; Lemma 2 Part 1 (girth $= 2r$ with positive probability via contracted multigraph $M_U$, forest-contraction invariance of $\beta_1$, fixed-position penalty for pinned components and $s^*$, factorial moments $\mathbb{E}[(X)_m] = \mu_r^m + O_{r,m}(L^{-1})$, and odd-order Bonferroni with $M > 10\mu_r$); Proof of (P2); and Section 4 global reduction (parsimonious bijection, Lemma 6.3 $3$-connectivity, exact girth $2r$ via $\operatorname{dist}(a_i, a_j) \ge 2r - 2 \implies |\gamma| \ge 4r > 2r$).

## 2. Concrete Blocking Defects (Must Fix Before PASS)

### Defect 1 — False claim $\operatorname{girth}(K + s^*) \ge 2r \ge 8 \implies w \ge 4$ in Lemma 2 Part 3 (`PROOF.md` L109–112; mirrored in `notes/check-check-1.py` L899–901)
- **Statement in `PROOF.md` L109:** *"Whenever $\operatorname{girth}(K + s^*) \ge 2r \ge 8$, the $2$-regular subgraph formed by those two matchings on $W$ has girth $\ge 8$, forcing $w \ge 4$."*
- **Counterexample & root cause:** By `PROOF.md` L94, every edge $e = \{a, b\} \in E(K)$ (not incident to $s^*$) is **subdivided** into a length-2 path $a - c_e - b$ in $\mathsf{LEQ}_r + s^*$. Hence a $2\ell$-cycle in $K$ avoiding $s^*$ becomes a **$4\ell$-cycle** in $\mathsf{LEQ}_r + s^*$. Thus $\operatorname{girth}(\mathsf{LEQ}_r + s^*) = 2r$ does **not** imply $\operatorname{girth}(K + s^*) \ge 2r$ and does **not** exclude $w = 2$ (for $r = 4$) or $w = 3$ (for $r \in \{4, 5, 6\}$). Directly inspecting the verifier's own constructed gadgets confirms:
  - `LEQ_4 (L=11)`: $\operatorname{girth}(\mathsf{LEQ}_4 + s^*) = 8$, yet unsubdivided $\operatorname{girth}(K + s^*) = 4$!
  - `LEQ_5 (L=15)`: $\operatorname{girth}(\mathsf{LEQ}_5 + s^*) = 10$, yet unsubdivided $\operatorname{girth}(K + s^*) = 6$!
- **Required fix:** Use $\operatorname{girth}(\mathsf{LEQ}_r + s^*) = 2r \ge 8 > 4$ to rule out $2$-cycles in $K + s^*$ (which would create $2$-cycles at $s^*$ or $4$-cycles in $K$ inside $\mathsf{LEQ}_r + s^*$), forcing **$w \ge 2$**. Sum the exact union bound from $w = 2$ to $\lfloor N/2 \rfloor$:
  $$\sum_{w=2}^{\lfloor N/2 \rfloor} \frac{3(1 + w(N - w))}{\binom{N}{w}} = O(N^{-1}) = O(L^{-1}) \to 0,$$
  update L112 from $O(L^{-3})$ to $O(L^{-1})$, and update `notes/check-check-1.py` L899 to sum from `w = 2` (note exact sums are $\approx 0.294$ at $L = 11$, $\approx 0.0597$ at $L = 51$, and $\approx 0.0060$ at $L = 501$).

### Defect 2 — Literally false inequality for pinned $p^z_0$ at $s > L/2$ in Lemma 1 (`PROOF.md` L76), small-$s$ tail rigor, and $O(L^{-3})$ vs $O(L^{-4})$ inconsistency (`PROOF.md` L56, L80, L83, L107, L112)
- **Statement in `PROOF.md` L76:** *"In all cases, the probability over $(p^z_0, p^z_1, p^z_2)$ is at most $\binom{L}{s}^{-2}\binom{L-1}{s-\eta}^{-1} \le \frac{L}{s}\binom{L}{s}^{-3}$."*
- **Counterexample:** When $\eta = 0$ ($j_0 \notin U_0$ and $0 \notin V_0$) and $s > L / 2$, $\binom{L-1}{s}^{-1} = \frac{L}{L - s}\binom{L}{s}^{-1} > \frac{L}{s}\binom{L}{s}^{-1}$. At $L = 11, s = 10, \eta = 0$ (which is realizable), $\text{LHS} = \frac{1}{121} \not\le \frac{1}{1210} = \text{RHS}$ (false by a factor of $L - 1$ for every odd $L$ at $s = L - 1$).
- **Additional issues in Lemma 1:**
  1. The range $8 \le s < 0.05 L$ is not covered uniformly by Stirling's $2^{n H(k/n) + o(n)}$ (because pinned-entry polynomial factors are $O(L^5)$), yet using $p_{\mathrm{ind}} \le 1$ for all $4 \le s \le 0.05 L$ directly gives $\le \frac{L}{s}\binom{s}{s/2}^3 / \binom{L}{s}^2 \le L (8 s^2 / L^2)^s$, whose sum over $4 \le s \le 0.05 L$ is trivially $O(L^{-7})$.
  2. `PROOF.md` L56 states *"$O(L^{-4})$ (in fact, at most $O(L^{-3})$ including the $\le 4$ pinned entries)"* (backwards phrasing), L83 concludes $O(L^{-3})$, yet L107 and L112 cite Lemma 1 as $O(L^{-4})$.
- **Required fix:** Replace $\le \frac{L}{s}\binom{L}{s}^{-3}$ on L76 with $\le \max\!\left(\frac{L}{s}, \frac{L}{L-s}\right)\binom{L}{s}^{-3} \le L\binom{L}{s}^{-3}$ (and update L80 accordingly; $E(\alpha)$ is unchanged), add the explicit 1-line bound for $4 \le s \le 0.05 L$ using $p_{\mathrm{ind}} \le 1$, and state `O(L^{-3})` consistently across L56, L83, L107, and L112 (or explicitly justify the `O(L^{-4})` `p^f/p^e` factor for both `0 \in S` and `0 \notin S`).

### Defect 3 — Two localized gaps in Lemma 2's Proof of (P3) (`PROOF.md` L118 and L120, plus minor L116 precision)
- **L118 (`z_{t,j} \in W`):** Arguing that any finite connected subcollection of $\{f_j, z_{t,j}, \text{internal clauses}\}$ sends $\ge 3$ edges to $G_d \cup G_e \cup K$ overlooks the case where $z_{t,j} \in W$ **and** $c^z_{t,j} \in W$ (where $z_{t,j}$ sends only $2$ edges to $G_d \cup G_e$ and its third edge goes to $c^z_{t,j} \in W$, not directly to $K$).
  - **Fix:** Split cleanly: (a) any nonempty subset of $\{f_j, f\text{-clauses}\}$ only connects to the rest of the graph via $G_d \cup G_e \subseteq V \setminus W$ and sends $\ge 3$ edges there; (b) if any $z_{t,j} \in W$, it already sends $2$ edges to $G_d \cup G_e \subseteq V \setminus W$, leaving $0$ remaining cut edges in $\partial(W)$, so the entire connected component of $(\mathsf{LEQ}_r + s^*) \setminus (V(G_d) \cup V(G_e))$ containing $z_{t,j}$ — which contains $c^z_{t,j}$, the connected graph $K$, and all $3L$ vertices $z_{t',j'}$ — must lie in $W$, giving $|\partial(W)| \ge 6L \ge 30$, contradiction.
- **L120 (`W_K = A \cup B \cup \{s^*\}`):** Claiming *"all $3L$ edges touching $\{z_{t,j}\}$ cross $\partial(W)$"* is imprecise if $c^z_{t,j} \notin W$ (the cut edge may lie later on the path to $A \cup B$).
  - **Fix:** Note that the $3L$ edge-disjoint paths $z_{t,j} - c^z_{t,j} - f'_{t,j,1} - c_e - a$ (each ending at some $a \in A \subseteq W_K$) each cross $\partial(W)$, giving $|\partial(W)| \ge 3L \ge 15$.
- *(Minor precision on L116: state "any minimal vertex cut $S$" or "iff $s_i$ sends $\ge 2$ edges into $C$" so non-minimal cuts with $d_i(C) = 3$ are also literally covered.)*

## 3. Verifier Execution (`notes/check-check-1.py`)

- **Command:** `.venv/bin/python -u targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.py`
- **AST float check:** `FLOAT_CONST: []`, `FLOAT_CALLS: []` (`TRUEDIV` hits at L907–909 are `pathlib.Path` `/` joins, zero numeric floats/divisions).
- **Exit code:** `0` (`PASS`), with raw output:
```text
LEQ_4 (L=11, attempt=1): vars=265, clauses=264, girth=8, min_cut=3, TS_sols=1, LEQ_sols=2
E2E_r=4 (unsat=False): 3DM_triples=2385, girth=8, min_cut=3, PMs=3
E2E_r=4 (unsat=True): 3DM_triples=3180, girth=8, min_cut=3, PMs=0
LEQ_5 (L=15, attempt=1): vars=361, clauses=360, girth=10, min_cut=3, TS_sols=1, LEQ_sols=2
E2E_r=5 (unsat=False): 3DM_triples=3249, girth=10, min_cut=3, PMs=3
E2E_r=5 (unsat=True): 3DM_triples=4332, girth=10, min_cut=3, PMs=0
PROB_BOUNDS_EXACT: Lemma 1 (L=121 all s) & Lemma 2 Fraction sums (L=11,21,51) verified
SOURCE_QUOTE: verbatim match in main.tex L1460-1462 & post-fix PROOF.md verified
PASS
```
- **Verifier updates needed alongside `PROOF.md` fixes:**
  1. Update `verify_prob_bounds()` L899 to sum from `w = 2` (matching fixed Defect 1, e.g. checking `< Fraction(1, 10)` at `L = 51` and `< Fraction(1, 100)` at `L = 501`) and check the corrected Lemma 1 pinned factor `max(L/s, L/(L-s))`.
  2. Clarify in `verify_global_reduction()` L848–851 that `dinic_min_cut_sample` on the large E2E graphs checks a sampled subset of targets (while exact `stoer_wagner_min_cut` is verified on both `LEQ_r + s*` and the base instances, which proves full $3$-connectivity via Lemma 6.3).

---

## 4. Blind Delta Re-Audit 1 — **PASS**

- **Re-Audit Verdict:** **PASS** (`written proof, internally audited`)
- **Blindness:** Strictly blind to author `verify.py` and other scratch notes throughout.

### Fresh File Fingerprints

| File | MD5 |
| --- | --- |
| `targets/docker-2611.31145-cubic-3con-3dm-girth/TARGET.md` | `a7f857d0ac4d0100cfcbc155bd8b7deb` |
| `targets/docker-2611.31145-cubic-3con-3dm-girth/PROOF.md` | `e39272f3141537fab58c532dcba105a7` |
| `targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.md` | `ff17a287bce01827d8e636014776f40e` |
| `targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.py` | `50f8d5b4fa847bdc1aac0730446b705e` |

### Verification of All 3 Pass-1 Fixes
1. **Defect 1 resolved (`PROOF.md` L111–114; `notes/check-check-1.py` L915–923):** Replaced false $\operatorname{girth}(K + s^*) \ge 2r \implies w \ge 4$ with the exact edge-subdivision argument: $\operatorname{girth}(\mathsf{LEQ}_r + s^*) \ge 2r \ge 8 > 4$ rules out $2$-cycles in $K + s^*$ ($w = 1$), forcing $w \ge 2$, and the union bound $\sum_{w=2}^{\lfloor N/2 \rfloor} 3(1 + w(N - w)) / \binom{N}{w} = O(N^{-1}) = O(L^{-1}) \to 0$ (updated consistently at L114 and verified via exact `Fraction` sums in `notes/check-check-1.py` for $L \in \{11, 21, 51, 501\}$).
2. **Defect 2 resolved (`PROOF.md` L56, L76–85, L109, L114; `notes/check-check-1.py` L889–913):** Fixed the pinned-$p^z_0$ bound to $\max(L/s, L/(L-s))\binom{L}{s}^{-3} \le L\binom{L}{s}^{-3}$ (valid for both $\eta = 0$ and $\eta = 1$ across all even $s \in \{2,\dots,L-1\}$), added the explicit uniform small-$s$ tail $L(8s^2/L^2)^s$ over $4 \le s \le 0.05 L$ using $p_{\mathrm{ind}} \le 1$ (giving $O(L^{-7})$ at $s = 4$, $O(L^{-4.5})$ on $6 \le s \le \sqrt{L}$, $o(L^{-10})$ on $\sqrt{L} < s \le 0.05 L$), and unified the Lemma 1 bound as $O(L^{-3})$ across L56, L85, L109, and L114.
   - *Minor non-blocking prefactor note on L84:* In the two parenthetical polynomial-prefactor remarks, squaring $O(L^2)$ times $L$ gives $O(L^5) = 2^{o(L)}$ (written $O(L^3)$), and at $s = L - 1$ the true LHS is $\Theta(L^{6.5}) 2^{-3L} = O(L^7) 2^{-3L}$ while the intermediate upper bound after dropping $L^{-7/2}$ is $\Theta(L^{10}) 2^{-3L}$; neither affects the uniform exponential bound $\mathrm{poly}(L) 2^{-\Omega(L)} = o(L^{-10})$.
3. **Defect 3 resolved (`PROOF.md` L118, L120, L122):** L118 now uses $e(s_i, C) \ge 2$; L120 cleanly separates $\{f_j, f\text{-clauses}\}$ from $z_{t,j} \in W$ (where $z_{t,j}$ consumes both edges of $\partial(W)$ to $G_d \cup G_e$, forcing all of connected $K$ and all $3L$ vertices $z_{t', j'}$ into $W$ and $|\partial(W)| \ge 6L \ge 30$); L122 cites the $3L$ edge-disjoint paths $z_{t,j} - c^z_{t,j} - f'_{t,j,1} - c_e - a$ from $V \setminus W$ to $W_K$ ($|\partial(W)| \ge 3L \ge 15$). `notes/check-check-1.py` L848–853 also accurately labels the E2E flow check as `sampled_min_cut` (with exact Stoer-Wagner `min_cut = 3` on both base instances and `LEQ_r + s*`).

### Fresh Independent Verifier Execution (`notes/check-check-1.py`)
- **Command:** `.venv/bin/python -u targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.py`
- **AST float check:** `FLOAT_CONST: []`, `FLOAT_CALLS: []`
- **Exit code:** `0`
- **Raw stdout:**
```text
LEQ_4 (L=11, attempt=1): vars=265, clauses=264, girth=8, min_cut=3, TS_sols=1, LEQ_sols=2
E2E_r=4 (unsat=False): 3DM_triples=2385, girth=8, sampled_min_cut=3, PMs=3
E2E_r=4 (unsat=True): 3DM_triples=3180, girth=8, sampled_min_cut=3, PMs=0
LEQ_5 (L=15, attempt=1): vars=361, clauses=360, girth=10, min_cut=3, TS_sols=1, LEQ_sols=2
E2E_r=5 (unsat=False): 3DM_triples=3249, girth=10, sampled_min_cut=3, PMs=3
E2E_r=5 (unsat=True): 3DM_triples=4332, girth=10, sampled_min_cut=3, PMs=0
PROB_BOUNDS_EXACT: Lemma 1 (pinned p^z_0, L=121 all s, L=1001 small-s) & Lemma 2 w>=2 Fraction sums (L=11,21,51,501) verified
SOURCE_QUOTE: verbatim match in main.tex L1460-1462 & post-audit PROOF.md verified
PASS
```
