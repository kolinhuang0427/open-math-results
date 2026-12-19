# Blind Audit Report: `bcr-1110.0341-firefighter-same-level`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1110.0341v2` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1110.0341v2` (`dam.tex`, Cristina Bazgan, Morgan Chopin, and Bernard Ries, *"The firefighter problem with more than one firefighter on trees"*, *Discrete Applied Mathematics* **161**(7–8):899–908, 2013, `DOI:10.1016/j.dam.2012.11.011`):

1. **Exact Model (`dam.tex` L208–296, L337–347):**
   - Finite simple connected tree $T = (V, E)$ rooted at initially burned $s$, budget $b \ge 1$ firefighters per step $t \ge 1$, fire spreads from burned to adjacent unprotected vulnerable vertices.
   - `b-Save` (`L281–286`): save all vertices of $S \subseteq V$.
   - `Max b-Save` (`L291–295`): maximize saved vertices in $S \subseteq V$ (covering both $S = \mathrm{leaves}(T)$ and $S = V(T)$).
   - `Remark rem:sleave` (`dam.tex` L344–347) and `Theorem th:npc` (`dam.tex` L446–527): `b-Save` on trees of maximum degree $b + 2$ with $S = \mathrm{leaves}(T)$ is $\mathsf{NP}$-complete for every fixed $b \ge 2$.
2. **Exact Open Problem (`dam.tex` §Conclusion L1016):**
   - *"Several interesting questions remain open. The complexity of `b-Save` and `Max b-Save` in the following cases are not known: when the number of firefighters at each time step depends on the number of vertices; **when every leaf is at the same level.** The complexity of `Max b-Save` for trees of maximum degree $b + 2$ is not establish."*
3. **Exact Settlement & Scope Honesty:**
   - Theorem 1 proves $\mathsf{NP}$-completeness on rooted trees in which every leaf lies at the exact same distance $H$ from $s$, for:
     1. `b-Save` ($S' = \mathrm{leaves}(T')$) for every fixed $b \ge 2$ (complementing King–MacGillivray 2010 for $b = 1$), and
     2. `Max b-Save` (decision version) for every fixed $b \ge 1$, both when $S' = \mathrm{leaves}(T')$ and when $S' = V(T')$.
   - `TARGET.md` L28–35 and `PROOF.md` §5 honestly disclose all excluded open questions from `dam.tex` L1016–1018 (combined $\Delta(T') = b + 2$ + uniform leaf depth for $b \ge 2$, `Max b-Save` for $\Delta = b + 2$, variable $b(|V|)$, and approximability beyond $2$ for $S = V$).

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §2 Construction (`L26–42`) | Uniform-depth pending-path padding $T'$ with $H = h + 1$, $K = b H + n + 1$, attaching $K$ disjoint paths of length $L_\ell = H - d(\ell) \in [1, h]$ to each $\ell \in S = \mathrm{leaves}(T)$ | **PASS.** Trivial cases $s \in S$ or $\deg_T(s) \le 1$ handled cleanly; assumes $n \ge 3, h \ge 1, \deg_T(s) \ge 2, s \notin S$. *(Two tiny non-blocking citation nits at `L31–32`: `Remark rem:sleave` is at `dam.tex` L344–347 rather than L306, and for $b = 1$ `1-Save` with $S = \mathrm{leaves}(T)$ is directly proved in King–MacGillivray 2010 as cited in `dam.tex` L127–129 & L456, whereas Finbow et al. 2007 proved `Max 1-Save` — though `dam.tex` L335 also cites Finbow et al. 2007 for `1-Save`.)* |
| §3 Lemma 1 (`L47–52`) | $T'$ is a simple connected tree, $\deg_{T'}(s) \ge 2$, exact leaf set $= S'_{\mathrm{leaf}}$ all at distance $H$ from $s$, $|V'| = O(b n^3)$ | **PASS.** Every $\ell \in S$ gets degree $1 + K \ge 6$, internal path vertices have degree $2$, terminal path vertices have degree $1$ and distance $d(\ell) + (H - d(\ell)) = H$; polynomial size $n + K \sum L_\ell \le n + n(b(h+1)+n+1)h = O(b n^3)$. |
| §4 Lemma 2 (`L58–60`) | Subtree restriction $\Phi = \Phi' \cap (V(T) \times \mathbb{Z}_{>0})$ is valid on $(T, s)$ and preserves exact saved/burned status of every $v \in V(T)$ | **PASS.** Since $T$ is a rooted subtree of $T'$ containing $s$, for every $v \in V(T)$ the unique $s$–$v$ path lies wholly in $V(T)$; hence at every step $t$, burned, saved, and vulnerable statuses coincide identically on $V(T)$ under $\Phi$ in $T$ and $\Phi'$ in $T'$. Same path identity validates lifting $\Phi$ from $T$ to $T'$. |
| §4 Lemma 3 (`L62–68`) | If $\ell \in S$ burns under $\Phi'$, at least $n + 1$ distinct leaves in $S'_{\mathrm{leaf}}$ burn under $\Phi'$ | **PASS.** Exact time indexing verified: $\ell$ is burned entering step $d(\ell) + 1$; across steps $1 \dots H$, at most $b H$ vertices are protected, leaving at least $K - b H = n + 1$ disjoint path-interiors $W_{\ell, j}$ completely untouched during steps $1 \dots H$; by induction on $r = 0 \dots L_\ell$ ($t_r = d(\ell) + r \le H$), $u_{\ell, j, L_\ell}$ burns entering step $H + 1$. |
| §4 Theorem 1 (`L70–84`) | Completeness & soundness for Part 1 (`b-Save`, $S'_{\mathrm{leaf}}$), Part 2a (`Max b-Save`, $S'_{\mathrm{leaf}}$), Part 2b (`Max b-Save`, $V(T')$, $k_{\mathrm{all}} = N_{\mathrm{new}}$) | **PASS.** All three reductions are exact: on YES instances, $\Phi$ saves all of $S$ and hence all $N_{\mathrm{new}}$ vertices in $V' \setminus V(T)$ (including $S'_{\mathrm{leaf}}$); on NO instances, some $\ell \in S$ burns, causing $\ge n + 1$ distinct leaves in $S'_{\mathrm{leaf}}$ plus $s \in V(T)$ to burn ($\ge n + 2$ burned total), so $\Phi'$ saves at most $|V'| - (n + 2) = N_{\mathrm{new}} - 2 < k_{\mathrm{all}}$ vertices. |

---

## 3. Independent Exact Zero-Float & SAT Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_bcr1110.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int` + `pysat.solvers.Cadical195` literal step-by-step fire-spread & Totalizer-budget SAT encoding — zero reliance on `ortools` CP-SAT or tree-dominance shortcuts):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT & SAT CHECKS PASSED.`).
- **8 unbalanced YES/NO trees tested for $b = 1, 2$** (up to $|V'| = 161, H = 4, |S'_{\mathrm{leaf}}| = 85$):
  - Verified Lemma 1 invariants on every $T'$.
  - Certified via raw step-by-step `Cadical195` SAT on BOTH $T$ and the full unreduced padded tree $T'$: exact agreement `b-Save(T, s, S) == b-Save(T', s, S'_leaf) == Max b-Save(T', s, V', N_new)` across all 8/8 instances, plus sharpness confirmation (`max_burned <= n + 1` is UNSAT on every NO-instance, verifying $\ge n + 2$ vertices burn).

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/bcr-1110.0341-firefighter-same-level/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats and zero `ast.Div`; checks 10 YES/NO unbalanced trees across $b = 1, 2, 3$ up to $|V'| = 276$, with full raw CP-SAT on $n' \le 120$, exact grouped UB CP-SAT on $n' > 120$, and literal step-by-step burn simulation).

---

## 5. Verdict

**Verdict: PASS.** Completely elementary, self-contained, and mathematically airtight (zero math flaws; 2 tiny non-blocking citation nits at `PROOF.md` L31–32: `dam.tex` L306 $\to$ L344–347 for `rem:sleave`, and King–MacGillivray 2010 directly gives $b = 1$ `1-Save` with $S = \mathrm{leaves}(T)$), unconditionally resolving the 15.2-year-old uniform-leaf-level open question of Bazgan, Chopin, and Ries (`arXiv:1110.0341v2` / *DAM* 2013, `dam.tex` L1016) for both `b-Save` ($b \ge 2$) and `Max b-Save` ($b \ge 1$, both $S' = \mathrm{leaves}(T')$ and $S' = V(T')$).
