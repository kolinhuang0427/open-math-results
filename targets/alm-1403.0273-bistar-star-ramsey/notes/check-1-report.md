# `check-1` Report: `alm-1403.0273-bistar-star-ramsey`

**Verdict: `PASS`**

- **Target:** Jeremy F. Alm, Nicholas Hommowun, and Aaron Schneider, *"Mixed, Multi-color, and Bipartite Ramsey Numbers Involving Trees of Small Diameter"*, `arXiv:1403.0273v2` (`math.CO`, `2014-04-06`), Section 2 (*Mixed 2-Color Ramsey Numbers*, inline conjecture following Corollary `\ref{cor}`, `AHS-template.tex`, L237–242).
- **Files checked:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1403.0273.src` (`AHS-template.tex`). None of the author's files were modified.

## 1. Primary Statement & `CHARTER.md` L15 Check

- **Verbatim match:** Extracted `AHS-template.tex` from `tools/.arxiv_cache/eprint/1403.0273.src`:
  - Notation (L165–174): $R(G_1, G_2)$ is the least $N$ such that every red/blue $K_N$ has a red $G_1$ or blue $G_2$; $S_n$ is the $(n+1)$-vertex star $K_{1,n}$; $B_{k,m}$ is the $(k+m)$-vertex bistar (spine $vw$ with $\deg(v)=k, \deg(w)=m$, and $k+m-2$ leaves).
  - Corollary `\ref{cor}` (L237–239): `$R(B_{n,n},S_n)>2n$ for $n\geq 4$.`
  - Conjecture (L240–242, inline prose with no `\newtheorem` counter): `We conjecture that the lower bound in Corollary \ref{cor} is tight; that is, that $R(B_{n,n},S_n)=2n+1$ for $n\geq 4$. We show that this result obtains for $n=4$ (but not for $n=3$).` Matches `TARGET.md` L20 verbatim.
- **`CHARTER.md` L15:** Complete unconditional **disproof** of the universally quantified conjecture, establishing $R(B_{n,n}, S_n) \ge 2n + 2$ for **every** integer $n \ge 7$ (leaving only $n = 5, 6$ undetermined, explicitly disclosed).
- **Proof inspection:** Verified every inequality, index range, disjointness claim, and modular congruence in `PROOF.md` by hand:
  - Sufficient criterion (L24–33): $|S| \le n - 1$ forbids blue $S_n$; bijection $w \leftrightarrow (u-w, v-w) \in D_S(x)$ guarantees $w \ne u, v$ since $0 \notin S$; $|D_S(x)| \ge 2$ forces $|(N_{\mathrm{red}}(u) \cup N_{\mathrm{red}}(v)) \setminus \{u, v\}| \le (2n-1) - 2 = 2n - 3 < 2n - 2$, forbidding red $B_{n,n}$; symmetry $D_S(x) \leftrightarrow D_S(-x)$ reduces to $x \in \{1, \dots, n\} \setminus S$.
  - Case 1 (odd $n = 2m+1 \ge 7, m \ge 3, N = 4m+3$): $S_+ = \{1,3,\dots,2m-1\}$ disjoint from $S_- = \{2m+4,\dots,4m+2\}$, $|S| = 2m = n-1$; Subcase 1a ($x=2k, 1\le k\le m$) gives $k + 2(m-k) = 2m-k \ge m \ge 3 \ge 2$; Subcase 1b ($x=2m+1 \equiv -(2m+2)$) gives $m-1 \ge 2$ pairs for $j \in \{1,\dots,m-1\}$.
  - Case 2 ($n=8, N=17$): $S = \{\pm 3, \pm 7, \pm 8\}$, $|S| = 6 \le 7$; all 5 differences $\{1,2,4,5,6\}$ yield counts `3, 2, 2, 2, 3 >= 2`.
  - Case 3 (even $n = 2m \ge 10, m \ge 5, N = 4m+1$): $S_+ = \{1,3,\dots,2m-3\}$ disjoint from $S_- = \{2m+4,\dots,4m\}$, $|S| = 2m-2 = n-2 \le n-1$; Subcase 3a ($x=2k, 1\le k\le m-1$) gives $2m-2-k \ge m-1 \ge 4 \ge 2$; Subcase 3b ($x=2m$) gives $m-2 \ge 3 \ge 2$ ($j \in \{1,\dots,m-2\}$); Subcase 3c ($x=2m-1 \equiv -(2m+2)$) gives $m-3 \ge 2$ ($j \in \{2,\dots,m-2\}$).
  - Bonus `KG(6, 2)` check at $n = 7$: $15$ vertices, blue degree $\binom{4}{2} = 6 < 7$, common blue neighbors of intersecting pairs $\binom{3}{2} = 3 \ge 2$.
  - No defects or typos found.

## 2. Independent Exact-Arithmetic Verification

Before reading the author's `verify.py`, I wrote an independent pure-stdlib zero-float verifier checking directly on colored graphs $K_{2n+1}$ (no blue $S_n$, no red $B_{n,n}$):
`/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_alm.py`

Executed with `.venv/bin/python -B -W error -u`: **exit `0`**. Exact output:

```text
[PASS] Direct K_{2n+1} graph check: NO blue S_n and NO red B_{n,n} for all n=7..35 (Case 1, Case 2, Case 3)
[PASS] Direct Kneser graph KG(6,2) check at n=7: blue_deg=6<7, min_common_blue=3>=2
[PASS] Self AST audit clean: floats=0, divs=0, pows=0
ALL INDEPENDENT CHECK-1 ALM SUITES PASSED
```

## 3. Author `verify.py` Execution & AST Audit

Executed `.venv/bin/python -B -W error -u targets/alm-1403.0273-bistar-star-ramsey/verify.py`: **exit `0`**. Exact output:

```text
KG(6,2)_n7: PASS (N=15, blue_deg=6<7, max_red_leaves=10<12)
CYCLIC_ALL_n_7_to_40: PASS (odd n>=7, n=8, even n>=10; direct K_{2n+1} + witness proofs)
AST_AUDIT: PASS (0 float, 0 complex, 0 Div, 0 Pow, 0 pow/float/complex calls)
```

External AST audit of `verify.py`:
`lines=153 floats=[] divs=[] pows=[] imports=[(16, ['ast'])] bad_names=[]`
