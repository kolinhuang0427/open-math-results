# Blind Adversarial Audit Report: `roy-jair1914-delta-rs-sigma3p`

- **Auditor:** `n2-audit-10` (temporary Neon blind auditor; `notes/` not consulted prior to verdict)
- **Date (UTC):** 2026-12-29
- **Target:** `targets/roy-jair1914-delta-rs-sigma3p/`
- **Verdict:** **`PASS`** *(0 blocking defects; 8 minor non-blocking nits recorded in Section 6)*
- **Label:** `"written proof, internally audited"` (not Lean-checked; not peer review)

---

## 1. Artifact SHA-256 Hashes

| File | SHA-256 | Notes |
|---|---|---|
| `targets/roy-jair1914-delta-rs-sigma3p/TARGET.md` | `dee7317e74f8f86c3399bdc21695759dbad2d76df439be2209736ab52da77ace` | Unmodified by auditor |
| `targets/roy-jair1914-delta-rs-sigma3p/PROOF.md` | `8f13340df47983f26ebc3c8bc7e36e2dc8769d1b52c4fc0c316c100cf41aa5f9` | Unmodified by auditor |
| `targets/roy-jair1914-delta-rs-sigma3p/verify.py` | `4a1604dc970013d75a9de214d0ba5a2e39876457d7c2668b6d7bcfbed43305c7` | Unmodified by auditor |
| Canonical *JAIR* **25** (2006) VoR PDF (`https://jair.org/index.php/jair/article/download/10450/25051`, 25 pp., 503–527) | `42a51e00eb78f60bef0b965903ec569af138aad1d0547b722c459bd2723caa08` | Independently downloaded and verified verbatim |
| `tools/.arxiv_cache/eprint/1109.6348.src` | `92aab8bb8c8d896d1fb9765d78e528f6bccdde6b8ecda2ae72eb030ee87e5994` | Byte-identical to live download of `https://export.arxiv.org/e-print/1109.6348v1` (JAIR's official arXiv deposit, 2011-09-28) |
| Extracted `roy06a.tex` (from `1109.6348.src`, 1,872 lines) | `38527df9f6e03cee0c55df1f474c38d27267e19d5877c066603dabbb05c0370c` | Matches VoR PDF verbatim |
| `scratch/roy-jair1914/audit_cleanroom.py` | `55e8a8ba13cb67f7cb9d54e8f48bfdc7baa604480c43e4bd3d505c55345d4609` | Independent clean-room verifier written by auditor |

---

## 2. Primary-Source Statement Fidelity

- **Publisher VoR & metadata:** Crossref `10.1613/jair.1914` confirms Amitabha Roy, *Fault Tolerant Boolean Satisfiability*, *Journal of Artificial Intelligence Research* **25** (2006), pp. 503–527, published `2006-04-26` (submitted `6/04`, published `4/06` per `\jairheading`), `is-referenced-by-count: 5`, `update-to: None`, `relation: {}`. The downloaded VoR PDF (`25` pages, `527 - 503 + 1 = 25`) matches `roy06a.tex` verbatim. arXiv API confirms `1109.6348v1` (`2011-09-28T20:37:53Z`) is the sole arXiv version.
- **Open problem quote (Section 5, *Future Work*, VoR p. 526 / PDF p. 24; `roy06a.tex:1846–1852`):** Exact verbatim match to `TARGET.md:16`:
  > *"The complexity of $\delta(r,s)$-SAT where $r$ and $s$ are part of the input as opposed to being fixed constants is not known. This problem is in the complexity class $\Sigma_3^p$, but is it complete for that class? The status of this problem for restricted Boolean formulas like $2$-SAT, Horn-SAT etc., when $r$ and $s$ are specified in the input is similarly open. At present, we do not also know if $\delta^*(r,s)$-SAT can be decided in polynomial space when $r,s$ are fixed constants."*
- **Definition 2.2 & Remark (i) (VoR pp. 506–507 / `roy06a.tex:434–450`):** A $\delta(r, s)$-model is a model $M$ such that every break set $B$ of at most $r$ bits admits a disjoint repair set $S \subseteq V \setminus B$ of at most $s$ bits with $M \oplus B \oplus S \models \phi$ (explicitly allowing $S = \emptyset$ or $|S| < s$; when $B \neq \emptyset$, disjointness ensures $M \oplus B \oplus S \neq M$). Matches `PROOF.md:9–10` and `TARGET.md:18` verbatim.
- **Global assumptions (VoR p. 507 / `roy06a.tex:469–476`):** Every variable appears in both positive and negative literals; clausal form (CNF) with no variable repeated in a clause; no single-literal (unit) clauses. Matches `PROOF.md:16–19` and `TARGET.md:20` verbatim.
- **Binary vs. unary encoding (`PROOF.md:14`):** Clamping $r \leftarrow \min(r, N)$ and $s \leftarrow \min(s, N)$ preserves the answer for all nonnegative integers $r, s$, and the constructed instances satisfy $r < s = cr < cr^2 = |F'| < |V|$, so binary and unary encodings are equivalent and Theorem 1 holds for both.

---

## 3. Independent Line-by-Line Mathematical Audit

### 3.1 Lemma B (`PROOF.md:23–28`) — **Airtight**
For $r \ge 2, s \ge 0$ and $(\neg v \lor w)$ with $v \neq w$: $(1, 0)$ falsifies the clause directly; $(0, 1)$ is killed by $B = \{v, w\}$ ($|B| = 2 \le r$) since every repair $S \subseteq V \setminus B$ leaves $(v, w) = (1, 0)$. Hence $M(v) = M(w)$.

### 3.2 Lemma 2 — Shared `FORCE_0` Gadget $\Gamma_{r, c}(W)$ (`PROOF.md:31–78`) — **Airtight**
Verified for all $r \ge 2, c \ge 2$, $q = c - 1 \ge 1$, $s = L = cr$, and nonempty finite $W$, with pairwise disjoint fresh sets $F, G, F', H, H', D$:
- **Forcing property:** If $M$ is a $\delta(r, s)$-model with $M(w) = 1$, Lemma B on (G1a), (G1b), (G2) forces $M(g_{j,t}) = M(f'_{j,t}) = M(f_j)$ and $M(h'_{m,t}) = M(h_m)$. Set $Z = \{j \in [r] : M(f_j) = 0\}$, $O = [r] \setminus Z$, $k = |Z|$. (G4) rules out $k = 0$, so $1 \le k \le r$ and $0 \le r - k \le r - 1 = |H|$. Break $B = \{f'_{j,1} : j \in Z\} \cup \{h_1, \dots, h_{r-k}\}$ has $|B| = r$ (including boundary $k = r$ where the $H$-part is empty). For any repair $S \subseteq V \setminus B$:
  - *Subcase A* ($\exists j_0 \in O, f_{j_0} \in S$): (G1b) forces all $L$ variables $f'_{j_0, t} \in S$, giving $|S| \ge 1 + L = s + 1$.
  - *Subcase B* ($\forall j \in O, f_j \notin S$): (G1b) forces all $k$ variables $f_j \in S$ ($j \in Z$), making $A(f_j) = 1$ for all $j \in [r]$; then (G3) forces all $qk$ variables $g_{j,t} \in S$ ($j \in Z, t \in [q]$), (G4) forces $w \in S$ ($1$ flip), and (G2) forces all $c(r - k)$ variables $h'_{m,t} \in S$ ($m \in [r - k], t \in [c]$), regardless of the initial bits $M(h_m) \in \{0, 1\}$. The four sets are pairwise disjoint, yielding $|S| \ge k + (c-1)k + c(r-k) + 1 = cr + 1 = s + 1$.
- **Base-model repair property:** $M_0$ ($d_0 = 1$, all else $0$) satisfies (G1a)–(G5). For any $|B| \le r$:
  - *Case 2a* ($B$ hits every $C_j$): forces $|B \cap C_j| = 1$ and $B \subseteq \bigcup_j C_j$ (so $B$ misses $H, H', D, W$ and any external variables in a superformula). $S = (F \cup G) \setminus B$ satisfies $|S| \le r + r(c-1) = cr = s$ and makes all of $F \cup G$ equal to $1$ while keeping $H \cup H' \cup W$ at $0$ and $D$ unchanged; all (G1a)–(G5) hold.
  - *Case 2b* ($B \cap C_{j^*} = \emptyset$): $S_\Gamma$ sets $A(f_j) = 1$ for hit $C_j$, keeps $A(f_{j^*}) = 0$ (satisfying all (G3)–(G4) regardless of any flips to $W$), restores uniformity ($1$) on hit $K_m$ at cost $\le c$ per hit block, and repairs (G5) at cost $1$ when $d_0 \in B$ (picking $d_\ell \in \{d_1,\dots,d_{r+1}\} \setminus B$, guaranteed since $r + 1 > r \ge |B|$) or cost $0$ when $d_0 \notin B$ (since at least one $d_\ell \in \{d_1,\dots,d_{r+1}\}$ stays $0$). Total $|S_\Gamma| \le |B \cap (F \cup G \cup F')| + c|B \cap (H \cup H')| + |B \cap \{d_0\}| \le c |B \cap (V(\Gamma_{r,c}(W)) \setminus W)|$.
- **Syntax:** All clauses have length $\ge 2$ and no repeated variables; every variable of $F \cup G \cup F' \cup H \cup H' \cup D$ appears both positively and negatively; every $w \in W$ appears negatively in (G4).

### 3.3 Theorem 1 — $\Sigma_3^p$-Completeness (`PROOF.md:81–202`) — **Airtight**
- **Membership:** Clamping $r, s \le N$, the $\exists M \forall B (|B| \le r) \exists S \subseteq V \setminus B (|S| \le s) : M \oplus B \oplus S \models \phi$ characterization gives $\delta(r, s)$-SAT $\in \Sigma_3^p$.
- **Reduction & syntax:** Standard $\Sigma_3$-QBF with CNF matrix $\psi$. Trivial base gadgets (empty clause $\to$ 4-clause UNSAT 2-CNF, $r = s = 1$; no clauses $\to$ $(v_1 \lor \neg v_2) \land (\neg v_1 \lor v_2)$, $r = s = 1$) satisfy all of Roy's assumptions and were verified exhaustively. Padding ensures $n_x \ge 1, n_y \ge 2, n_z \ge n_y \ge 2$, $r = n_y + 1 \ge 3$, $c = n_z + 1 \ge r \ge 3$, $q = n_z \ge 2$, $s = L = cr \ge 9$. Every clause has length $\ge 2$, no repeated variable, and every variable across all 7 groups (including unused padded variables) appears both positively and negatively. Construction is polynomial-time *(see Minor Nit 1 regarding the stated big-$O$ formula for $|\phi|$ at `PROOF.md:124`)*.
- **Completeness ($\Rightarrow$):** Given witness $x^*$, $M$ satisfies (C1)–(C7). Verified every branch for arbitrary $|B| \le r$:
  - Pre-step restores all hit $Y_j, DY_j$ blocks (cost $\le c|B \cap Y|$) and shields all $e \in B \cap E$ via $e' \in E' \setminus B$ (cost $\le |B \cap E|$). Checked unhit-by-clauses adversarial breaks (e.g., $e' \in B$ without $e \in B$; $y'_{j,1} \in B$ without $y_j \in B$; both $z^+_k, z^-_k \in B$).
  - Case 1 ($a \notin B$): (C4b, C5, C6) hold via $\neg a = 1$; hit $X_i$ and $U$ flip to $1 - x^*_i$ and $1$ respectively at cost $\le r \le c$ each; $\Gamma_{r,c}(W)$ uses Case 2a (where $B \subseteq \bigcup C_j$, so all other steps add nothing and $|S| \le s$) or Case 2b ($|S| \le c|B| \le s$).
  - Case 2 ($a \in B$): (C1, C4a) hold via $a = 1$; $|B \setminus \{a\}| \le r - 1$ forces Lemma 2 Case 2b; $U$ restores (C4b) at cost $\le 1$ (since $r \ge 3$ and $|U| = r + 1 > r \ge |B|$); Subcase 2a ($b_E \ge 1$) waives (C5, $k=1$) and (C6) via $E_{\mathrm{pos}}$, costing $\le c b_R + b_E + 1 + (c - 2) \le c(b_R + b_E) \le c(r - 1) < s$; Subcase 2b ($b_E = 0, x_{i,0} \in B$) finds $p \in [r]$ with $x_{i,p} \notin B$ (since $|B \setminus \{a, x_{i,0}\}| \le r - 2 < r$) and flips $e^+_{i,p}$ (if $x^*_i = 0$) or $e^-_{i,p}$ (if $x^*_i = 1$), satisfying (C2) without flipping $e'$ and waiving (C5, $k=1$) and (C6) at cost $\le c b_R + 1 + 1 + (c - 2) = c(b_R + 1) \le c(r - 1) < s$; Subcase 2c sets $y^*_j = A(y_j)$ (matching any $Y_j$ flip from the pre-step), chooses $z^*$ with $\psi(x^*, y^*, z^*) = 1$, and flips at most one variable per $Z_k$ (cost $\le n_z = c - 1$), totaling $\le c b_R + 1 + (c - 1) = c(b_R + 1) \le cr = s$.
- **Soundness ($\Leftarrow$):** For any $\delta(r, s)$-model $M$: (C4b) + (C4a) with $|B| = 3 \le r$ forces $M(a) = 0$; Lemma 2(1) forces $M(w) = 0$ for all $w \in W$; (C1) fixes $M(x_{i,p}) = x^*_i$; (C4a) makes $M$ constant on $U$ (either all $0$ or all $1$). For any $y^* \in \{0,1\}^{n_y}$, $B = \{a\} \cup \{y_j : y^*_j = 1\} \cup \{dy_j : y^*_j = 0\}$ ($|B| = r$) forces pairwise disjoint contributions $c n_y + 1 + 1 + (n_z - 1) = cr = s$ inside $(Y \setminus B) \cup U \cup (Z_1 \cup E) \cup Z_2 \cup \dots \cup Z_{n_z}$. Budget tightness leaves zero flips outside (so $A(y_j) = y^*_j$, $A(x_{i,p}) = x^*_i$, $A(e') = 0$); (C2) then forces $A(e) = 0$ for all $e \in E$ ($E_{\mathrm{pos}}$ false), so $|S \cap Z_1| = 1$, giving a consistent $z^*_k = A(z^+_k) = 1 - A(z^-_k)$ for all $k \in [n_z]$; (C6) yields $\psi(x^*, y^*, z^*) = 1$.

### 3.4 Theorem 3 — Companion $\delta(r, s)$-2-SAT $\in \Sigma_2^p$ (`PROOF.md:205–227`) — **Airtight**
For any 2-CNF $\phi$, $M \models \phi$, and $B \subseteq V$: via the bijection $S \subseteq V \setminus B \leftrightarrow X = B \cup S \supseteq B$ ($|S| = |X \setminus B|$), ignoring tautologies and treating unit/repeated-literal clauses $(\ell)$ as $(\ell \lor \ell)$ (self-loops in $F_M$), $M \oplus X \models \phi$ iff $X$ is closed under $G_M$ (i.e. $R_{G_M}(B) \subseteq X$) and independent in $F_M$. By minimality of $R_{G_M}(B)$ and downward closure of independence, a valid repair of size $\le s$ exists iff $R_{G_M}(B)$ is independent in $F_M$ and $|R_{G_M}(B) \setminus B| \le s$ (linear time via BFS/DFS). Clamping $r, s \le |V|$ places $\delta(r, s)$-2-SAT in $\Sigma_2^p$.

---

## 4. Blocking Defects

None (`0` blocking defects).

---

## 5. Computational Verification

### 5.1 Repository Verifier (`verify.py`)

- **Command executed:**
  ```bash
  .venv/bin/python -B -W error -u targets/roy-jair1914-delta-rs-sigma3p/verify.py
  ```
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=7252
  LEMMA2_CHECKS=PASS force0_cases=4 m0_breaks=834 max_S=9
  THM1_CHECKS=PASS yes1_breaks=13332 yes1_maxS=9/9 yes2_breaks=1330 yes2_maxS=12/12 no_killed=2/2
  THM3_CHECKS=PASS total=4919
  ALL_CHECKS_PASSED
  ```
- **Exit code:** `0` (zero warnings, zero stderr).

### 5.2 Independent Clean-Room Sanity Checks (`scratch/roy-jair1914/audit_cleanroom.py`)

Implemented from scratch with zero code reused from `verify.py`:
- **Lemma 2 (`Gamma_{r,c}(W)`):** Ran an exact branch-and-bound + unit-propagation bounded-repair solver (without assuming the proof's `forced_a`/`forced_b` sets) across **all** $f$-bit and $h$-bit combinations ($M(w) = 1$) for $(r, c) \in \{(2, 2), (2, 3), (3, 2)\}$, confirming **no** repair of size $\le s$ exists while a repair of size $s + 1$ **does** exist. Exhaustively checked **all** $\binom{|V|}{\le r}$ breaks on $M_0$ for $(2, 2)$ and $(2, 3)$.
- **Trivial gadgets (`PROOF.md:93`):** Exhaustively verified both 2-variable base formulas for $\delta(1, 1)$-models.
- **Theorem 1:** On a padded YES instance (`nx=1, ny0=1, nz0=1` $\to$ `ny=2, nz=2, r=3, c=3, s=9`, `|V|=90`, `173` clauses, `607` literals):
  - Exhaustively verified **all** $\sum_{i=0}^3 \binom{90}{i} = 121{,}576$ break sets (`hits={'1a': 1728, '1b': 115842, '2a': 519, '2b': 83, '2c': 3404}`, `max_S = 9 = s`), plus Subcase 2b with $x^*_1 = 0$ (exercising $e^+_{1,p}$) on a mirrored formula.
  - Exhaustively verified the $M(a) = 1$ single-clause kill $(a \lor \neg u_p \lor u_{p'}) \subseteq B$ for all non-constant $u$-assignments.
  - Ran the exact unit-propagation bounded-repair solver on the wrong $x^*_1 = 0$ across `12` combinations of $(u_{\mathrm{all}}, f_{\mathrm{bits}}, h_{\mathrm{bits}})$ (including $M(u_p) = 1$ and $M(f_j) = 1$ / $M(h_m) = 1$) $\times$ all `4` choices of $y^*$, confirming **zero** repairs of size $\le 9$ exist.
- **Theorem 3:** Verified linear-time $(R_{G_M}(B), F_M)$ against exact minimum-repair brute force across **all** $2^n$ models and **all** $2^n$ subsets $B$ (and $s \in \{0, 1, 2, n, n+5\}$) for `55` random 2-CNFs on $n \in \{4, 5\}$ including unit clauses, repeated identical literals, tautologies, empty formulas, and unused variables (`50,880` checks).
- **External AST check on `verify.py`:** Confirmed zero `float`/`complex` constants, zero `ast.Pow`, and zero calls to `float`, `pow`, `divmod`, `round`, `eval`, `exec`, `complex`, or `__import__`.

- **Command executed:**
  ```bash
  .venv/bin/python -B -W error -u scratch/roy-jair1914/audit_cleanroom.py
  ```
- **Verbatim stdout:**
  ```text
  CLEANROOM_ROY_PASS | GAMMA_EXACT_SOLVER=(2,2),(2,3),(3,2)+EXH_M0 | THM1_EXACT=(V=90,C=173,L=607,breaks=121576,hits={'1a': 1728, '1b': 115842, '2a': 519, '2b': 83, '2c': 3404},soundness_12x4=OK) | THM3_ALL_MODELS_ALL_B=50880 | EXTERNAL_AST_OK
  ```
- **Exit code:** `0` (zero warnings, zero stderr).

---

## 6. Minor Non-Blocking Nits

1. **`PROOF.md:124` (size bound factor of $r$ on G4/G5):** Writes $|\phi| = O(n_x r + n_y c + r^2 + c r^2 + |\psi| \cdot n_x r)$. While valid as a **clause-count** bound (and the reduction is strictly polynomial), interpreted as total **literal count** (as suggested by $|\psi| \cdot n_x r$), (G4) has $|W|(r+1) = \Theta(n_x r^2 + c r^2)$ literals and (G5) has $(r+2) + cr^2(r+3) = \Theta(c r^3)$ literals, so total literal size is $O(n_x r^2 + c r^3 + |\psi| \cdot n_x r)$. Worth tightening in any editorial polish pass.
2. **`verify.py:17–18` (stale docstring overclaim):** Lists `M(x_{i,0})!=M(x_{i,p}) kill, FORCE_0 kill for every w in W` inside `verify_theorem1`, whereas the code does not run those two checks (only `verify_lemma2` checks `FORCE_0` for a single `w`, and `verify_theorem1` lines `584–630` check `M(a)=1` plus budget arithmetic and brute-force `psi`; note `M_bad_a` on lines `584–586` also doesn't assert `M_bad_a |= phi` or isolate `(a | ~u_0 | u_1)`). Notably, `TARGET.md:48` describes the actual checks accurately without overclaiming.
3. **`TARGET.md:7` (age calculation):** States `20.3 years (*JAIR* **25**, 2006)`; published `2006-04-26`, which is **20.7 years** before `2026-12-28` (`15.2` years from the `arXiv:1109.6348v1` backfile deposit `2011-09-28`).
4. **`PROOF.md:54` (misplaced parenthesis):** Writes `V(\Gamma_{r, c}(W) \setminus W)` instead of `V(\Gamma_{r, c}(W)) \setminus W`.
5. **`PROOF.md:148` (parenthetical reason for C4b):** Writes *"all variables of $U$ become $1$, satisfying (C4a,b)"*; (C4b) is satisfied by $\neg a = 1$ (since $A(a) = 0$), not by $U = 1^{r+1}$ (which satisfies (C4a) only).
6. **`PROOF.md:102, 75` (minor expositional polish):** $X := \bigcup_{i=1}^{n_x} X_i$ is used on lines `144, 153, 158` without explicit definition at line `102`; the 1-line size-bound derivation for $|S_\Gamma|$ in Lemma 2(2b) is implicit in line `75`.
7. **`verify.py:411, 800, 30–64` (minor comment/coverage nits):** Line `800` says *"testing all models"*, whereas line `829` breaks after `4` models per formula; `verify_lemma2` sets `M(h_m) = 0` rather than iterating over `M(h_m) in {0, 1}`; `ast_self_audit` omits `ast.Pow`, `complex`, and builtin calls (`float`/`pow`/`divmod`/`round`), none of which appear.
8. **`PROOF.md` / `TARGET.md` metadata completeness:** `PROOF.md` cites `roy06a.tex` line numbers without *JAIR* VoR section/page numbers (Def. 2.2 p. 506, Assumptions p. 507, §5 Future Work p. 526) and has no standalone Non-Claims section (covered by `TARGET.md:28`); `TARGET.md:44–49` omits artifact SHA-256 digests and verbatim `verify.py` stdout.

---

## 7. Scope and Non-Claims

- **General CNF (not bounded-width $k$-CNF):** Theorem 1 proves $\Sigma_3^p$-completeness for general CNF formulas satisfying Roy's global assumptions (`roy06a.tex:469–476`, VoR p. 507), with clauses of unbounded width and $s = cr$ ($r < s$). Hardness for fixed-width $k$-CNF (e.g., $\delta(r, s)$-3-SAT) or fixed ratio $r = s$ is **not** claimed.
- **Remaining open problems in Roy (2006, §5, p. 526):** As disclosed in `TARGET.md:28`, exact completeness of $\delta(r, s)$-2-SAT inside $\Sigma_2^p$, the complexity of $\delta(r, s)$-Horn-SAT (and other restricted Schaefer classes) with $r, s$ in the input, and whether $\delta^*(r, s)$-SAT lies in $\mathrm{PSPACE}$ for fixed $r, s$ are **not** claimed here.
- **Formalization & review status:** Not formalized in Lean; this audit is an internal check, not external peer review. Gate 3 novelty verification is outside the scope of this audit and must still be completed separately (disjoint from Gate 2 `watch-3`).
