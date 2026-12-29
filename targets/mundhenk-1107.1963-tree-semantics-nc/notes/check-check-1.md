# Gate 1 Independent Verification — `mundhenk-1107.1963-tree-semantics-nc`

**Verdict:** **PASS**

Checked `TARGET.md`, `PROOF.md`, and `verify.py` (no `CONTESTED.md`), local dedup (`targets/`, `INDEX.md`, `RESULTS.md` — disjoint from all 3 sibling `mundhenk-1107.1963-*` targets), and verbatim primary source extracted from `tools/.arxiv_cache/eprint/1107.1963.src` (`LMCS-2011-661_final-version.tex` `doi: 8 (2:03) 2012`, published `Apr. 26, 2012`; `LMCS.cls` declaring `CC-BY-ND 2.0`, `http://creativecommons.org/licenses/by-nd/2.0/`; `2-Preliminaries.tex`; `5-Conclusion.tex`).

## 1. Source Restatement Check
- Verbatim open problem (`5-Conclusion.tex`, L190–193) matches `TARGET.md` and `PROOF.md` word for word: *"Another semantics for intuitionistic logics is the class of finite trees that are reflexive and transitive. This is a subclass of the intuitionistic Kripke models we used and also sound and complete for $\mathrm{IPC}$. It is open whether the model checking problem for $\mathrm{IPC}$ over this tree-semantics is $\mathsf{P}$-hard or below $\mathsf{P}$, and it also remains open for the other $\mathsf{P}$-complete model checking problems of this work."*
- All 8 logics (`IPC`, `BPL`, `FPL`, `KC`, `S4`, `S4.2`, `K4`, `PrL`), frame classes, and Lemma 2.2 (`lem:Goedel-Tarski`, $\mathrm{gt}'$, `2-Preliminaries.tex` after `thm:FisherLadner` = Thm. 2.1) match `2-Preliminaries.tex` verbatim.
- Conditional framing is exact: proves `L`-uniform $\mathsf{NC}^4 \cap \mathsf{AC}^3$, hence not $\mathsf{P}$-hard under $\mathsf{NC} \neq \mathsf{P}$ (specifically $\mathsf{NC}^4 \cap \mathsf{AC}^3 \neq \mathsf{P}$), without claiming tightness or unconditional separation.
- For `KC`/`S4.2`, explicitly handles both literal directed trees (chains) and crowned trees ($T \cup \{\top_U\}$ with universal reflexive sink $\top_U$); does not claim arbitrary non-tree maximal clusters.
- Note: VoR PDF page `23` was not separately downloaded (verified against cached `arXiv:1107.1963v3` TeX source).

## 2. Proof Audit (`PROOF.md`)
- **§1 Reduction & preprocessing:** `gt'` preserves frames/valuations in `L` with constant blowup. Transitivity, antisymmetry, unique root, linear down-sets, upward-closed $\xi$, crowned-tree check, and $R^= \to \mathrm{parent}$ are all `AC^0 ⊆ L`; $\mathrm{parent} \to R^=$ is in `L`. Handling $s = \top_U$ and $n_T = 1$ in `NC^1` (Buss) works cleanly (noting $\rho(s)=0$ uncrowned gives $\Box\alpha \equiv \top, \Diamond\alpha \equiv \bot$, and crowned gives $\Box\alpha \equiv \alpha \land V(\top_U)[\alpha]$ or $V(\top_U)[\alpha]$).
- **§2 Lemma 1 (Heavy-light decomposition):** $|H_u| > 2|H_c|$ for light children yields $0 \le \mathrm{ld}_H(u) \le \lfloor \log_2 |H| \rfloor$. Computing $|H_u|$, $h_H(u)$, $\mathrm{top}_H(u)$, $\mathrm{pos}_H(u)$, $|P|$, and $\mathrm{ld}_H(u)$ in deterministic logspace `L` is airtight (as is parsing parenthesized $\varphi$ into $F$).
- **§3 Lemma 2 (Heavy-path box/diamond operator):** Partition of $R$-successors of $v_i$ into (1) $v_i$ iff $\rho(v_i)=1$, (2) strict heavy descendants $v_r$ ($r>i$), (3) light subtrees $T_u$ for $j \ge i$ (correctly requiring $V(u)[\Box\alpha] \land (\rho(u)=1 \lor V(u)[\alpha])$ so $u \not\models \alpha$ is caught even when $\rho(u)=0$ and $u \models \Box\alpha$), and (4) $\top_U$ if crowned, is completely exact. All boundary cases of $B_L(u) = \max(j^*(u) + \rho_P(j^*(u)), L + 1) \in \{1,\dots,k+1\}$ (including $j^*=0$, $j^*=k$ with $\rho \in \{0,1\}$, $L=0$, $L=k$) and the $\Diamond\alpha \equiv \neg\Box\neg\alpha$ duality check out identically.
- **§3 Lemma 3 (Semigroup $\mathcal{S}_k$):** Cases (1)–(4) preserve semantics $\llbracket a \otimes b \rrbracket(v) = \llbracket a \rrbracket(\llbracket b \rrbracket(v))$ identically. Row-vector matrix order $M_{g_1 \circ \gamma \circ g_2} = M_{g_2} \cdot M_\gamma \cdot M_{g_1}$ matches $M_{g_1 \circ g_2}[x, y] = \bigvee_z ([g_2(x)=z] \land [g_1(z)=y])$. Descriptor tag (`BB` vs 4-tuple) at every Hillis–Steele node $(t, j)$ is statically determined from the parse tree $F$ in `L` (no data-dependent branching).
- **§4 Algorithm, dynamic $L$, depth, size, and `L`-uniformity:**
  - Dynamic one-hot `prefix_or` formula $(r_{\mathrm{bits}}[y] \land \mathrm{prefix\_or}(l_{\mathrm{bits}})[y-1]) \lor (l_{\mathrm{bits}}[y-1] \land \mathrm{prefix\_or}(r_{\mathrm{bits}})[y])$ is exact for all $(r', L, y) \in \{0..k+1\} \times \{0..k\} \times \{1..k+1\}$ and keeps size strictly $O(k^3)$ in both `NC` (balanced OR trees) and `AC` (direct ORs).
  - Hillis–Steele suffix prefix ($s=1, 2, \ge 3$) covers $[j, s-1]$ exactly in $\lceil \log_2(s-1)\rceil$ layers; final evaluation $\llbracket E_j \rrbracket(V(\psi_s))$ takes $O(k^2)$ size and $O(\log k)$ `NC` / $O(1)$ `AC` depth.
  - Depth bounds: $O(\log n \cdot \log m \cdot \log m \cdot \log n) = O(\log^2 n \cdot \log^2 m) \subseteq \mathsf{NC}^4$ (bounded fan-in) and $O(\log n \cdot \log^2 m) \subseteq \mathsf{AC}^3$ (unbounded fan-in), with $\log(n+m) = \Theta(\log N)$ for both adjacency-matrix and parent-pointer encodings.
  - Size bound: $\sum_P |P|^3 \le n^3$ and $\sum_Q |Q| = m' \le m$ give $O(n^3 m \log m)$ total gates (summing over sequential rounds, no $D_T D_F$ blowup).
  - `L`-uniformity: $O(\log(n+m))$-bit gate IDs with direct connection checks in `L` via Lemma 1(3).
- **§5 Pure-threshold specialization (`IPC`/`BPL`/`FPL`/`KC`):** Formula for $t(\alpha \Rightarrow \beta)$ (handling both $t(\alpha) < t(\beta)$ and $t(\alpha) \ge t(\beta)$, plus $\rho_P(t(\beta)-1) \in \{0,1\}$ and $t(\beta) = k+1$) and $\mathrm{TT}_k$ composition are exact. (Confirming for crowned trees that $\ell_{\mathrm{top}}(\alpha \Rightarrow \beta) = \neg V(\top_U)[\alpha] \lor V(\top_U)[\beta]$.)

## 3. Clean-Room & `verify.py` Verification
- **Clean-room verifier** ([check_mundhenk11.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_mundhenk11.py)), written independently before reading `verify.py`, run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `PREFIX_OR_DYN_L_OK k=1..10` (exhaustive over all $(r', L)$)
  - `SEMIGROUP_EXACT_OK k=1..3` (exact `M_{g_2} * M_γ * M_{g_1}` with dynamic `prefix_or` across all $v \in \{0,1\}^k$)
  - `REGRESSIONS_OK` ($\rho(u)=0$ light child for both $\Box$ and $\Diamond$, plus crowned $\top_U$ failing $p$)
  - `END_TO_END_OK modal=150 il=72` (refl/irrefl/mixed, uncrowned/crowned, $n=1..14$ and skewed $n=30$; IL checked simultaneously against naive IL, `gt'` modal HLD, and §5 pure-threshold HLD)
  - `CLEANROOM_MUNDHENK11_ALL_OK`
- **Finder's `verify.py` audit:**
  - Read in full (916 lines). AST audit: `imports: ['__future__:annotations', 'ast', 'dataclasses:dataclass', 'pathlib', 'random', 'typing:Optional']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Executed `.venv/bin/python -B -W error -u targets/mundhenk-1107.1963-tree-semantics-nc/verify.py`: exit `0`, `ALL_CHECKS_PASSED` (`LEMMA2_AND_DYNAMIC_MAX_OK`, `LEMMA3_SEMIGROUP_OK cases=1344`, `IRREFL_LIGHT_CHILD_REGRESSION_OK`, `END_TO_END_OK modal_trials=160 il_trials=144 nonroot_states=20 max_nc_depth=432 max_ac_depth=174`, `AST_CLEAN_OK`).

## 4. Minor Nits (Non-Blocking)
- `verify.py:338`: docstring mentions a 4-tuple `(..., total_ops_approx)` while line 513 returns a 3-tuple `(bool, nc_depth, ac_depth)`.
- `verify.py:13`: docstring says `"all non-isomorphic rooted trees n <= 5"` while `check_end_to_end` tests random/comb/chain/deep trees for `n_t in (1, 2, 3, 5, 10, 20, 30)` (plus `comb` and `caterpillar` branches at lines 696–698 are identical).
- `PROOF.md` §1 L31: briefly worth noting that for `n_T = 1` with `ρ(s) = 0` uncrowned, `□α ≡ ⊤` and `◇α ≡ ⊥` (still `NC^1`, and also handled automatically by the main loop with `k = 1`).
- `PROOF.md` §5: explicitly specify `ℓ_top(α ⇒ β) := ¬V(⊤_U)[α] ∨ V(⊤_U)[β]` for crowned `KC` trees (matches `verify.py:567`).

## 5. Gate 2 Residuals
- Check post-2012 complexity literature on combined model checking complexity of `IPC`, `BPL`, `FPL`, `KC`, `S4`, `S4.2`, `K4`, `PrL` over finite transitive trees (including `NC`, `AC`, `LOGCFL`, `L`, `CTL`/modal tree model checking, and any papers citing `1107.1963` / `LMCS 8(2:3)2012` once `S2`/`OA` recover).
