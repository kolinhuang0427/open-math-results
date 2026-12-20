# Blind Adversarial Pro Audit — `foucaud-perarnau-1103.3756-nonforced-bound`

- **Auditor:** `audit-2` (Gemini Pro Next, blind adversarial audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-3.md`, and unpacked primary source `tools/.arxiv_cache/eprint/1103.3756.src`)
- **Verdict:** **`PASS`** (zero mathematical, logical, statement-fidelity, or verification gaps; 2 minor non-blocking wording notes in §4)
- **Target:** Florent Foucaud and Guillem Perarnau, *"Bounds for identifying codes in terms of degree parameters"*, `arXiv:1103.3756v1` (19 Mar 2011) / `v5` (21 Sep 2012, **15.7 yrs v1 / 14.2 yrs v5**; *Electron. J. Combin.* **19**(1):`#P32`, 2012, `doi:10.37236/2036`), §3.2 unnumbered Question (`codesregular.tex` L844–847).

---

## 1. Primary-Source & `CHARTER.md` L15 Verification

Verified verbatim against unpacked `tools/.arxiv_cache/eprint/1103.3756.src` (`codesregular.tex` L125–189, L820–860):
- **Standing definitions (`codesregular.tex` L125–151, L177–180):** Identifying code (dominating + separating), twin-free, forced vertex ($N[u] \Delta N[v] = \{w\}$ for three distinct $u, v, w$), no isolated vertices, and `Conjecture~\ref{conj}` assuming nontrivial connected twin-free graphs.
- **Exact Question (`codesregular.tex` L844–847):** *"Does there exist a value of $d$ such that for an infinite number of values of $n$ there exists a graph on $n$ vertices of maximum degree $d$ having exactly $\tfrac{n}{d+1}$ non-forced vertices?"* (explicitly tied at L838–850 to Conjecture `\ref{conj}`).
- **Full exact-statement settlement:** Settles **both** readings completely and unconditionally:
  1. **Connected** finite twin-free graphs (intended reading tied to Conjecture `\ref{conj}`): **NO**, unconditionally — for every $d \ge 1$, $|S| = \frac{n}{d+1}$ forces $|S| = 1$, $n = d + 1$, and universal $s \in S$ (and for $d = 0$, $K_1$ has $|S| = 0 \neq 1$).
  2. **Arbitrary (possibly disconnected)** finite twin-free graphs without isolated vertices: $|S| = \frac{n}{d+1}$ iff every connected component $H$ has $|V(H)| = d + 1$, $\Delta(H) = d$, and $|S(H)| = 1$ (equivalently a unique universal non-forced vertex $s_H$; e.g. $t P_3$ and $t(A_k + x)$).
  Conjecture `\ref{conj}` itself is explicitly excluded.

---

## 2. Line-by-Line Mathematical Audit

1. **Observation (`PROOF.md` L35–39):** No isolated vertices $\implies |N[u]| \ge 2$ for all $u \implies V \setminus \{v\}$ always dominates $V$, so $v$ is forced iff $V \setminus \{v\}$ fails separation iff $\exists x \neq y$ with $N[x] \Delta N[y] = \{v\}$ (matching `codesregular.tex` L142–145 verbatim since `(F1)` forces $x, y, v$ pairwise distinct). **Sound.**
2. **Lemma 1 (`(F1)`, `(F4)`, `(F5)`, L41–51):** Verified every deduction directly: `(F1)` pairwise distinctness, $ab, bv \in E$, $av \notin E$, $|N[b]| = |N[a]| + 1$; symmetry equivalence `(*)` for $w \in V \setminus \{v\}$ immediately yields `(F4)` ($p = v$) and `(F5)` ($q = v$) with zero edge-case gaps. **Sound.**
3. **Lemma 2 (Self-contained proof of Bertrand 2001, L57–84):** Verified base case $k = 1$ and inductive step $k \to k + 1$: `(F5)` produces $x_{k+1} \in N[x_1]$ distinct from $\{x_1, \dots, x_k, y_1, \dots, y_{k+1}\}$ (via `(F1)`, strictly smaller $|N[x_{k+1}]|$, and $y_{k+1} \in N[y_j] \setminus N[x_{k+1}]$); `(F4)` produces $y_{k+2} \in N[x_1]$ distinct from $\{x_1, \dots, x_{k+1}, y_1, \dots, y_{k+1}\}$ (via `(F1)`, strictly larger $|N[y_{k+2}]|$, and $y_1 \in N[y_{k+2}] \setminus N[x_j]$); setting $k = |V|$ gives $2|V| + 1 > |V|$, contradiction. **Sound.**
4. **Part 1 Steps 1–4 (`PROOF.md` L90–157):**
   - Step 1: $|S|(d+1) = n$ forces $|N[s]| = d+1$ for all $s \in S$, disjoint partition $V = \bigsqcup_{s \in S} B_s$, unique $\pi : V \to S$ with $N[x] \cap S = \{\pi(x)\}$, `(F2)` ($v \notin S, (a,b) \vdash v \implies \pi(a)=\pi(b)$), and `(F3)` ($(a,b) \vdash v \implies a \notin S$). **Sound.**
   - Step 2: Maximal-$|N[b]|$ element $(a, b, v) \in \mathcal{X}$ satisfies $b \notin S$, yielding $(p, v) \vdash b$ via `(F5)`, $p \notin S$ via `(F3)`, and $(b, c) \vdash p$ via `(F4)` with $(b, c, p) \in \mathcal{X}$ and $|N[c]| = |N[b]| + 1$, contradiction. **Sound.**
   - Step 3 & Corollary: $C \cap S = \emptyset$; maximal-$|N[b]|$ element $(a, b, v) \in \mathcal{Y}$ yields $(b, c) \vdash p$ with $p \notin S$, $\pi(b) = \pi(c)$ by Step 2, hence $c \in C$ (as any $w \in N(b)$ with $\pi(w) \neq \pi(b)$ lies in $N[b] \subseteq N[c]$ and $w \neq c$), contradicting maximality; Corollary ($a \notin C$) follows immediately. **Sound.**
   - Step 4: $|S| \ge 2$ + connectedness yields boundary vertex $u \in C \setminus S$ with $(a, b) \vdash u$; Case 1 ($b \notin S$) gives $(p, u, b) \in \mathcal{Y}$ via `(F5)`, Case 2 ($b \in S$) gives $a \notin S$ via `(F3)` and $(u, q) \vdash a$ via `(F4)` contradicting the Corollary. Thus $|S| = 1, n = d+1$, universal $s \in S$. **Sound.**
5. **Part 2 (General / Disconnected Case, L160–170):** Locality of forcing via `(F1)` ($ab, bv \in E$); equality in $|S(G)| \ge \sum \frac{|V(H_i)|}{d_i + 1} \ge \frac{n}{d+1}$ forces $d_i = d$ and $|S(H_i)| = \frac{|V(H_i)|}{d+1}$ per component, reducing to Part 1 (and conversely, $|V(H_i)| = d+1$ with universal $s_{H_i}$ automatically yields $\Delta(H_i) = d$). **Sound.**

---

## 3. Computational Verification & Independent Blind Audit

1. **Author `verify.py` (`365` lines):**
   - Executed `.venv/bin/python -B -W error -u targets/foucaud-perarnau-1103.3756-nonforced-bound/verify.py`: exit `0`, `AST self-audit: PASS`, `ALL SUITES PASSED`.
2. **Independent clean-room blind script (`scratch/audit_foucaud1103.py`, does NOT import `verify.py`, zero floats/`Div`/`Pow`, exit `0`):**
   - **[A1]** Exhaustive `n = 2..6` twin-free graphs without isolated vertices: exact match (`0/0, 3/3, 19/0, 462/75, 18268/0 + 90/90`), verifying Observation, `(F1)/(F4)/(F5)`, Lemma 2, Steps 2–3, and Parts 1–2.
   - **[A2]** Witness families `A_1..A_7 + x`, `W_5 = C_4 + x`, and connected near-extremal control (two $P_3$'s joined by an edge, $n=6, d=3$): `PASS`.
   - **[A3]** Exhaustive `n = 6, d = 5` universal-vertex check (`1,024` graphs): `0` extremal graphs for $d = 5$: `PASS`.

---

## 4. Minor Non-Blocking Notes

1. `PROOF.md` L108 `(F3)`: $|N[b]| = d + 2$ contradicts $|N[b]| \le \Delta(G) + 1 = d + 1$ (equivalently $\deg(b) = d + 1 > d$; already noted by `check-2`).
2. `PROOF.md` L166: $|S(H_i)| \ge \frac{|V(H_i)|}{d_i + 1}$ follows from Lemma 2 domination combined with $|N[s]| \le d_i + 1$ (already noted by `check-2`).
