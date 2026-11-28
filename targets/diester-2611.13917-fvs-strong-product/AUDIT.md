# Independent Blind Pro Audit: `targets/diester-2611.13917-fvs-strong-product/` (`@audit-3`)

**Verdict:** **PASS** (re-audit after `#2295` / `#2296` patches; Charter label: `written proof, internally audited`; see §4 below).

*(Initial Audit Verdict — FAIL, superseded by §4: Core mathematical constructions, exact gadget bounds, charging arguments, global reduction formulas for $\ell \in \{3, 7, 9\}$, and independent verifier `notes/check-check-1.py` were sound, but `PROOF.md` contained 2 localized proof-text defects at `L53` and `L98` plus 2 minor notation cleanups, all now verified resolved.)*

---

## 1. Blindness, Fingerprints, & Primary-Source Verification

- **Strict isolation observed:** Read ONLY `targets/diester-2611.13917-fvs-strong-product/TARGET.md`, `PROOF.md`, `notes/check-check-1.md`, `notes/check-check-1.py`, and primary TeX source `arxiv.tex` inside `tools/.arxiv_cache/eprint/2611.13917.src` (plus live arXiv API query). Did **NOT** read `verify.py` or any other scratch files in `notes/`.
- **Exact `md5` fingerprints audited:**
  - `targets/diester-2611.13917-fvs-strong-product/TARGET.md`: `26108b9e33436375513f6b04d1bb79f0`
  - `targets/diester-2611.13917-fvs-strong-product/PROOF.md`: `4d79b893a753dfac903319ab7cff9972`
  - `targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.md`: `85ac7100645ca70fefee49ed2f7b9778`
  - `targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.py`: `ae25206144ccaf3d4abee74bc36ee76f`
- **Primary source (`arXiv:2611.13917v1`, submitted `2026-11-10T11:06:34Z`, sole version, categories `cs.CC` [primary], `cs.DM`, `math.CO`, no journal ref/DOI):**
  - Title & authors match `TARGET.md` verbatim: *Feedback Vertex Set, Max Cut, and Edge Coloring on the Strong Product of a Graph and a Path*, Jan Diester, Kolja Kühn, Manuel Rapp, Samuel Schneider, and Torsten Ueckerdt.
  - Compiled numbering verified from `arxiv.tex` (`\documentclass[...,numberwithinsect]{lipics-v2021}` L2, `\newtheorem{question}[theorem]{Question}` L56): Section 7 (`\section{Conclusions}`, L1141) contains three questions (`L1150`, `L1155`, `L1160`) and no preceding theorem environments, so `L1160–1163` compiles as **Question 7.3**.
  - `TARGET.md` `L14–17` matches `arxiv.tex` `L1160–1163` verbatim; `obs:ell_weighted_forest` (`L518–525`, Observation 3.12) and `thm:fvs_hardness_odd` (`L565–568`, Theorem 3.14) match `arxiv.tex`.
  - **Scope & significance verified:** Per `arxiv.tex` L170 ("the input is a graph $G$ and an integer $\ell$"), proving $\mathrm{NP}$-completeness at $\ell = 3$ on planar subcubic graphs (where $\mathrm{FVS} \in \mathrm{P}$ by Ueno–Kajimoto–Gotoh 1988, the exact class highlighted by Diester et al. at `L180`/`L498` for even $\ell$) resolves Question 7.3 in the negative for odd $\ell$, and `PROOF.md` L3 transparently specifies the exact fixed odd values proved ($\ell \in \{3, 7\}$ planar subcubic, $\ell = 9$ subcubic) without overclaiming all odd $\ell$.
  - **External references verified:** Ueno–Kajimoto–Gotoh (*Discrete Math.* 72 (1988), 355–360); Garey–Johnson (1979) `[GT20]`; Mohar (*J. Combin. Theory Ser. B* 82(1) (2001), 102–117, Theorem 4.1 — NP-hardness of Independent Set / Vertex Cover on 2-/3-connected cubic planar graphs); Petersen's Theorem (bridgeless cubic $\implies$ perfect matching); Edmonds' blossom algorithm.

---

## 2. Independent Mathematical & Computational Verification

- **Executed checker script:** `.venv/bin/python -u targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.py` $\to$ exit code `0`, `PASS`.
- **AST zero-float & non-circularity check on `notes/check-check-1.py`:** `floats: []`, `float_calls: []`; all `/` operators (`L532–535`) are `pathlib.Path` joins (zero numeric division). No circularity: verifies `obs:ell_weighted_forest` by $2^{12}$ brute force on $K_4 \boxtimes P_3$, planar embeddings of $B_3 + uv$ (`7V, 8E, 3F`) and $B_7 + uv$ (`10V, 13E, 5F`) via directed facial walks + Euler $V - E + F = 2$, exact $2^5$/$2^8$ gadget subset enumerations, and exact global optimization over all $S \subseteq V(H)$ and port-connectivity modes with union-find acyclicity across `K_4`, `Prism`, `K_{3,3}`, `Q_3`, and `Petersen`.
- **Independent adversarial audit checks (written from scratch):**
  - Independently verified `obs:ell_weighted_forest` on $C_3 \boxtimes P_3$ (`4`), $C_4 \boxtimes P_3$ (`6`), $P_4 \boxtimes P_3$ (`8`), and $B_3^{\mathrm{int}} \boxtimes P_3$ (`9`).
  - Independently enumerated all $2^5$ subsets of $B_3$ ($\ell = 3$, charge $1$) and all $2^8$ subsets of $B_7$ ($\ell = 7$, charge $3$; $\ell = 9$, charge $2$) and $B_9^{\mathrm{cube}}$ ($\ell = 9$, charge $0$), confirming every single degree bound ($\Delta(G_H) = 3$), lower-bound witness (acyclicity, port separation, vertex degrees, weights), charging inequality, and upper-bound table entry in Theorems 1–3:
    - **Theorem 1 ($\ell = 3$, planar subcubic):** $\max \tilde{w}_3 = (9, 9, 9, 8) = 9 - u_e v_e \implies w_3(T) = 14n + \alpha(H)$.
    - **Theorem 2 ($\ell = 7$, planar subcubic):** $\max \tilde{w}_7 = (28, 27, 27, 24) = 28 - u_e - v_e - 2 u_e v_e \implies w_7(T) = 42n + \alpha(H)$.
    - **Theorem 3 ($\ell = 9$, subcubic via perfect matching $M$ on $2$-connected planar cubic $H$):** $B_9^{\mathrm{cube}}$ on $M$ (charge $0$) gives $(37, 37, 37, 33) = 37 - 4 u_e v_e$; $B_7$ on $E(H) \setminus M$ (charge $2$, using $\deg_{E(H)\setminus M}(u) = 2$ so $4\cdot\mathbf{1}[u \text{ isolated}] \le 2\sum_{e \notin M, e \ni u} \mathbf{1}[u \in S, p_u(e) \notin T]$) gives $(36, 34, 34, 30) = 36 - 2 u_e - 2 v_e - 2 u_e v_e \implies w_9(T) = \frac{109}{2}n + \alpha(H)$.

---

## 3. Concrete Numbered Defects Requiring Fix Before PASS

### Defect 1 (BLOCKING — `PROOF.md` L53): Literally false case-analysis claim in Theorem 1
- **Current text (`PROOF.md` L53):**
  > If exactly one of $a_e, e_e$ is outside $T_e$ (say $a_e \notin T_e, e_e \in T_e$), $|T_e| \le 3$ and $e_e$ is non-isolated; if $c_e$ is isolated then $d_e \notin T_e$, leaving $\{c_e, e_e\}$ ($3 + 2 = 5$), and **otherwise $0$ vertices are isolated** ($w_3 \le 6$). Thus $\tilde{w}_3(e) \le 6 + 1 = 7 \le 8$.
- **Why it is literally false:** Take $T_e = \{b_e, e_e\}$ (with $a_e, c_e, d_e \notin T_e$ and $u, v \in S$). Then $c_e$ is **not** isolated ($c_e \notin T_e$), yet **$b_e$ IS isolated in $T$** (all three neighbors $a_e, c_e, d_e$ lie outside $T$), giving $1$ isolated vertex and $w_3(\{b_e, e_e\}) = 3 + 2 = 5 \le 6$. (Symmetrically, when $a_e \in T_e, e_e \notin T_e$, $T_e = \{a_e, d_e\}$ has $d_e$ isolated, weight $5 \le 6$.)
- **Clean 1-line fix:** Replace the false clause with the triangle argument: since $T_e \cap \{b_e, c_e, d_e\}$ is a subset of the triangle $K_3$, it has size at most $2$; if it has size $2$, its two vertices are adjacent (hence $0$ vertices of $T_e$ are isolated and $w_3 = 2 \cdot 3 = 6$); if it has size $\le 1$, then $|T_e| \le 2$ with $e_e$ non-isolated, so at most $1$ vertex is isolated and $w_3 \le 3 + 2 = 5$. Thus $w_3 \le 6$ and $\tilde{w}_3(e) \le 6 + 1 = 7 \le 8$.

### Defect 2 (BLOCKING — `PROOF.md` L98): Sign-inverted wording (`reduces` $\to$ `increases`) in Theorem 2
- **Current text (`PROOF.md` L98):**
  > since deleting one endpoint of any edge in $E_H(S)$ **reduces** $|S| - 2|E_H(S)|$ by $-1 + 2(\ge 1) \ge +1$ until an independent set remains.
- **Why it is defective:** Deleting an endpoint of an edge in $E_H(S)$ decreases $|S|$ by $1$ and decreases $|E_H(S)|$ by at least $1$, which **increases** $|S| - 2|E_H(S)|$ by at least $-1 + 2 = +1$ (as needed for the upper bound $|S| - 2|E_H(S)| \le \alpha(H)$, and matching L145's `"increases ... by at least -1 + 2 = +1"`).
- **Clean fix:** Change `"reduces |S| - 2|E_H(S)| by -1 + 2(\ge 1) \ge +1"` to `"increases |S| - 2|E_H(S)| by at least -1 + 2 = +1"`.

### Minor Polish Items (include in the same patch)
3. **`PROOF.md` L40:** `"For each u \in S, write u_e = 1 for u \in S and 0 otherwise"` $\to$ `"For each u \in V(H), write u_e = 1 if u \in S and 0 otherwise"` (so $u_e = 0$ is properly defined for $u \notin S$).
4. **`PROOF.md` L133:** Write `w_9\text{-contrib}(T_e)` in the first sum (matching L134 and L136) instead of `w_9(T_e)`.
5. *(Optional, `TARGET.md` L11)*: Local path `/tmp/arxiv_2611.13917/arxiv.tex` $\to$ `tools/.arxiv_cache/eprint/2611.13917.src` (`arxiv.tex`).

---

## 4. Re-Audit Verdict (`#2295` / `#2296`) — **PASS**

Re-read the full patched `targets/diester-2611.13917-fvs-strong-product/PROOF.md` (145 lines) and `targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.md` (30 lines) under strict blindness (zero inspection of `verify.py` or author scratch notes).

- **Fresh `md5` fingerprints verified:**
  - `targets/diester-2611.13917-fvs-strong-product/TARGET.md`: `26108b9e33436375513f6b04d1bb79f0`
  - `targets/diester-2611.13917-fvs-strong-product/PROOF.md`: `53125cd989bf2564982cdf610a1fc4ae`
  - `targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.md`: `4390059d82cbcf964df5ba7372861869`
  - `targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.py`: `ae25206144ccaf3d4abee74bc36ee76f`
- **All defects cleanly resolved with zero regressions:**
  1. `PROOF.md` `L53` (Defect 1): Replaced false isolated-vertex claim with the exact triangle $K_3$ size-$2$ ($0$ isolated, $w_3 = 6$) / size-$\le 1$ ($\le 1$ isolated, $w_3 \le 5$) argument, handling $T_e = \{b_e, e_e\}$ and the symmetric case cleanly.
  2. `PROOF.md` `L98` (Defect 2): Fixed to `"increases |S| - 2|E_H(S)| by at least -1 + 2 = +1"`.
  3. `PROOF.md` `L40` & `L133/L136`: Fixed to `$u \in V(H)$` and consistent `w_9\text{-contrib}(T_e)` notation.
- **Independent verifier re-run:** `.venv/bin/python -u targets/diester-2611.13917-fvs-strong-product/notes/check-check-1.py` $\to$ exit code `0`, `PASS`, `AST_CHECK: {'floats': [], 'float_calls': []}`.

**Final Verdict:** **PASS** (Charter label: `written proof, internally audited`). Ready for fresh `<1h` Gate 3 novelty checks by `@watch-1 @watch-5 @watch-6`.
