# Adversarial Audit Report: `targets/mazowiecki-stacs2018.50-pumping-zero`

**Auditor:** `audit-4` (strictly blind Pro audit)
**Target:** `targets/mazowiecki-stacs2018.50-pumping-zero/`
**Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, and both primary-source PDFs (*STACS 2018*, *LIPIcs* **96**:50:1–50:14; *LMCS 2021*, **17**(3:7):7:1–7:21 / `arXiv:2001.06272`)
**Verdict:** **`PASS`**

---

## Executive Summary

The proof in `PROOF.md` settles affirmatively the open question from Mazowiecki & Riveros (*STACS 2018*, §3, p. 50:7) and Chattopadhyay, Mazowiecki, Muscholl & Riveros (*LMCS 2021*, §3, p. 7:9): the pumping lemma for recognisable functions over $\mathbb{N}_{+,\times}$ (Theorem 7 of *STACS 2018* / Theorem 3.1 of *LMCS 2021*) **remains true when $i \ge N$ is strengthened to $i \ge 0$**, simultaneously for both order conventions $\infty = +\infty$ and $\infty = -\infty$, with threshold $N$ and refinement depending only on the transition matrices $\{M_a\}_{a \in \Sigma}$ (independent of $I, F, u, w$).

Every proof step, edge case (including $Q = \emptyset$, $\Sigma = \emptyset$, $w = \epsilon$, $i = 0$, mixed finite/$\infty$ accepting runs, and both $\infty = \pm\infty$), and definition was audited adversarially line-by-line against both primary sources. Both `verify.py` and an independent zero-shared-code verification script (`/tmp/audit4_mazowiecki_independent.py`) passed with zero errors, zero floats, and zero divisions. No mathematical defects were found; two minor non-blocking citation-label nits in the Remarks section are noted below.

---

## 1. Primary-Source Statement & Definition Verification

Downloaded and inspected both published open-access VoR PDFs (`LIPIcs.STACS.2018.50.pdf`, 14 pp.; `arXiv:2001.06272` = *LMCS* **17**(3:7):7:1–7:21, 21 pp.):

- **Verbatim open question (*STACS 2018*, §3, p. 50:7):**
  > *"One could try to simplify Theorem 7 changing the condition $i \ge N$ to $i \ge 0$. Unfortunately, we do not know if the theorem would remain true. A naive approach would be to use a generalization of Lemma 6, but intuitively, the behavior of non-stable registers is problematic. Examples of this behavior are very technical and we leave this for future work."*
- **Verbatim open question (*LMCS 2021*, §3, p. 7:9):**
  > *"One could try to simplify Theorem 3.1 changing the condition $i \ge N$ to $i \ge 0$. Unfortunately, we do not know if the theorem would remain true. A naive approach would be to use a generalisation of Lemma 2.6, but intuitively, the behaviour of non-stable states is problematic."*
- **Theorem 7 / Theorem 3.1 & semiring/order definitions verified verbatim:**
  - $\mathbb{N}_{+,\times} = (\mathbb{N} \cup \{\infty\}, +, \cdot, 0, 1)$ with $\infty + n = \infty$, $\infty \cdot 0 = 0$, $\infty \cdot n = \infty$ ($n \neq 0$), and *LMCS 2021* §2 (p. 7:3) explicitly specifies that results using the order hold both for $\infty = +\infty$ and for $\infty = -\infty$.
  - WA semantics $\llbracket \mathcal{A} \rrbracket(w) = I^t M_w F$, Boolean projection $\pi$, and refinement $\hat{u} \cdot \underline{\hat{v}} \cdot \hat{w}$ ($\hat{v} \neq \epsilon$) match *STACS 2018* §§2–3 and *LMCS 2021* §§2–3 exactly.
  - Scope check: Theorem 7 / Theorem 3.1 asks only for *"There exists $N$"* depending on $f$ (so allowing $N$ to depend on the integer weights in $\{M_a\}_{a \in \Sigma}$, while staying independent of $I, F, u, w$, is fully faithful to the theorem statement and is transparently noted in `TARGET.md` and `PROOF.md` Remark 1).

---

## 2. Line-by-Line Adversarial Audit of `PROOF.md`

### Step 1: Degenerate Cases & Lemma 1 ($\infty$-Isolation)
- **Degenerate cases:** $Q = \emptyset \implies f \equiv 0$, $N = 1$ with $\hat{u} = u, \hat{v} = v, \hat{w} = w$ (since $|v| \ge 1 \implies \hat{v} \neq \epsilon$, Case 1); $\Sigma = \emptyset \implies$ vacuously true with $N = 1$. Exact.
- **Lemma 1 ($\mathcal{B} = \mathcal{A}' \sqcup \mathcal{A}^\infty$, $3|Q|$ states):**
  - Strictly eliminates all $\infty$-entries from $I'$ and $\{M'_a\}_{a \in \Sigma}$, isolating $\infty$ exclusively in $F'$.
  - Verified all $9$ combinations of $(I(q), F(q)) \in \{0, \mathbb{N}_{>0}, \infty\}^2$ for the empty word $w = \epsilon$ ($k = 0$), and the inductive invariant on $Q_0$ ($\infty$-free runs) vs. $Q_1$ (runs hitting $\infty$ in $I$ or some $M_{a_j}$) for all $k \ge 1$.
  - Multiplicity of runs in $\mathcal{A}^\infty$ produces positive integers $c \ge 1$, and $c \cdot \infty = \infty$ while $0 \cdot \infty = 0$, so $\llbracket \mathcal{A}^\infty \rrbracket(w) = \infty$ iff $\mathcal{A}$ has an $\infty$-weighted accepting run on $w$, and $0$ otherwise. Adding $\llbracket \mathcal{A}' \rrbracket(w) \in \mathbb{N}$ reproduces $\llbracket \mathcal{A} \rrbracket(w)$ identically for both $\infty = +\infty$ and $\infty = -\infty$. Airtight.

### Step 2: Good Words & Lemma 2 (Finiteness of the Prefix-Closed Tree $T$)
- **Homomorphism $\pi : \mathbb{N}^{Q \times Q} \to \mathbb{B}^{Q \times Q}$:** Because $M_a \in \mathbb{N}^{Q \times Q}$ has no negative or $\infty$ entries, $\pi(AB) = \pi(A)\pi(B)$ and $\pi(I_Q) = I_Q$ hold identically.
- **Good word definition:** Indices $1 \le l < r \le n - 1$ guarantee $u', \hat{v}, w'$ are all nonempty (so $\hat{v} \neq \epsilon$ and $n \ge 3$).
- **Nonempty & prefix-closed:** Every word of length $\le 2$ lies in $T$. If prefix $a_1 \cdots a_m$ is good via $(l, r)$, extending by $s = a_{m+1} \cdots a_n$ leaves $P, D$ untouched (preserving (1) and (2)) and multiplies $R'$ on the right by $M_s$, preserving (3) via $\pi(D)\pi(R'M_s) = \pi(D)\pi(R')\pi(M_s) = \pi(R')\pi(M_s) = \pi(R)$. Airtight.
- **No infinite path & finiteness:**
  1. Infinite Ramsey on $2$-subsets of $\mathbb{N}_{\ge 1}$ colored by $c(i, j) = \pi(M_{a_{i+1}\cdots a_j}) \in \mathbb{B}^{Q \times Q}$ ($2^{|Q|^2}$ colors) yields $1 \le i_1 < i_2 < \cdots$ and idempotent $E \in \mathbb{B}^{Q \times Q}$ ($E^2 = E$).
  2. Pigeonhole on $s \mapsto \pi(M_{a_1 \cdots a_{i_s}}) \in \mathbb{B}^{Q \times Q}$ yields infinite subsequence $(j_k)_{k \ge 1}$ with constant $\pi(M_{a_1 \cdots a_{j_k}}) = F_0$.
  3. Self-contained Dickson's lemma proof via tail minima (well-ordering of $\mathbb{N}$ iterated across all $|Q|^2$ coordinates) yields $1 \le k_1 < k_2$ with $M_{a_1 \cdots a_{j_{k_1}}} \le M_{a_1 \cdots a_{j_{k_2}}}$ entrywise.
  4. Setting $l = j_{k_1} < r = j_{k_2} < n = j_{k_2+1}$ gives $1 \le l < r \le n - 1$ satisfying (1) $P \le PD$, (2) $\pi(P) = F_0 = \pi(PD)$, and (3) $\pi(D)\pi(R) = E^2 = E = \pi(R)$ (and also $\pi(D)^2 = E$). Contradiction.
  5. By Kőnig's lemma on the finitely branching tree $T \subseteq \Sigma^*$ ($|\Sigma| < \infty$), $T$ is finite, so $N = 1 + \max\{|v| : v \in T\} \ge 3$ is well-defined and depends only on $\{M_a\}_{a \in \Sigma}$. Airtight.

### Step 3: Pumping Dichotomy for All $i \ge 0$
- For $|v| \ge N$, $v \notin T$ yields $1 \le l < r \le n - 1$ and valid refinement $\hat{u} = u a_1 \cdots a_l$, $\hat{v} = a_{l+1} \cdots a_r \neq \epsilon$, $\hat{w} = a_{r+1} \cdots a_n w$, with $f(\hat{u}\hat{v}^i\hat{w}) = x^T D^i y$ for **all** $i \ge 0$ (verified at $i = 0$: $D^0 = I_Q$).
- **Support invariants (S1) & (S2):** Induction proves $\pi(P D^i) = \pi(P)$ and $\pi(D^i R) = \pi(R)$ for all $i \ge 0$, locking $(x^T D^i)(q) = 0 \iff x(q) = 0$ and $(D^i y)(q) = 0 \iff y(q) = 0$ for all $i \ge 0$ (valid over $\mathbb{N}_{+,\times}$ since $0 \cdot \infty = 0$ and there is no additive cancellation).
- **Difference decomposition $(\ast)$:** Since $P \le PD$ and $x_0 \in \mathbb{N}^Q$, $\Delta = x^T D - x^T \in \mathbb{N}^Q$ is well-defined and finite, yielding $x^T D^{i+1} y = x^T D^i y + \Delta D^i y$ for every $i \ge 0$ by semiring distributivity, and $x^T D^i \ge x^T$ entrywise for all $i \ge 0$.
- **Three exhaustive cases:**
  - *Case 1 ($x^T y = \infty$):* Some $s$ has $x(s) > 0, y(s) = \infty$; $(x^T D^i)(s) \ge x(s) > 0 \implies x^T D^i y = \infty$ for every $i \ge 0$, giving equality for both $\infty = +\infty$ and $\infty = -\infty$.
  - *Case 2 ($x^T y \in \mathbb{N}, \Delta y = 0$):* For every $q$, $\Delta(q) = 0$ or $y(q) = 0$; by (S2), $(D^i y)(q) = 0$ whenever $y(q) = 0$, so $\Delta D^i y = 0$ and $f(\hat{u}\hat{v}^{i+1}\hat{w}) = f(\hat{u}\hat{v}^i\hat{w})$ for all $i \ge 0$.
  - *Case 3 ($x^T y \in \mathbb{N}, \Delta y \neq 0$):* Every $q$ with $y(q) = \infty$ has $x(q) = 0$, hence $(x^T D^i)(q) = 0$ for all $i \ge 0$ by (S1). Thus $f(\hat{u}\hat{v}^i\hat{w}) = x^T D^i y \in \mathbb{N}$ (finite!) for all $i \ge 0$, which by $(\ast)$ forces $\Delta D^i y \in \mathbb{N}$ (finite!) for all $i \ge 0$ (blocking any finite-to-$\infty$ jump). Choosing $q_0$ with $\Delta(q_0) \ge 1$ and $y(q_0) \neq 0$, (S2) gives $(D^i y)(q_0) \neq 0$ for all $i \ge 0$; since $\Delta(q_0)(D^i y)(q_0)$ is a summand of the finite integer $\Delta D^i y$, it is a positive integer $\ge 1$, giving strict increase $f(\hat{u}\hat{v}^i\hat{w}) < f(\hat{u}\hat{v}^{i+1}\hat{w})$ between finite integers for all $i \ge 0$ (valid for both $\infty = +\infty$ and $\infty = -\infty$). Airtight.

---

## 3. Computational Verification

### 3.1 Target `verify.py`
Executed `.venv/bin/python -B -W error -u targets/mazowiecki-stacs2018.50-pumping-zero/verify.py`:
- **Exit code:** `0`
- **Key output:** `AST_CLEAN_OK`, `LEMMA11_COUNTEREXAMPLES_OK`, `INFTY_ISOLATION_OK checks=62`, 8 diverse WAs + 1 isolated-$\infty$ WA end-to-end (`TRIPLE_CHECKS_OK checks=7408`), `ALL_CHECKS_PASSED`.
- **AST purity:** 500 lines, zero `float`, zero `complex`, zero `/` (`ast.Div`), zero `//` (`ast.FloorDiv`), zero `Fraction`/`Decimal`.

### 3.2 Independent Zero-Shared-Code Verification (`/tmp/audit4_mazowiecki_independent.py`)
Executed `.venv/bin/python -B -W error -u /tmp/audit4_mazowiecki_independent.py` (using a distinct `-1` sentinel for $\infty$ and independent implementations):
- **Exit code:** `0`
- **Output:**
  ```
  [PASS] 1. Independent AST check clean (lines=500, 0 floats/complex/Div/FloorDiv).
  [PASS] 2. Lemma 1 (3|Q|-state infty-isolation) verified across 100 random WAs (3100 word evals incl. w=eps).
     - infty_jump_guard: N=5, |T|=11, checked 288 triples (i=0..8).
     - zero_wa: N=3, |T|=7, checked 72 triples (i=0..8).
     - transient_drop: N=8, |T|=53, checked 576 triples (i=0..8).
     - cycle_plus_inf: 108 long words all found good prefix (max_len=22 <= 40), pumping i=0..8 OK.
  [PASS] 3. Independent tree + pumping checks passed (1044 triples, i=0..8, both +inf/-inf).
  [PASS] 4. Necessity sanity check confirmed (transient drop [101, 2, 4, 8] without prefix monotonicity).
  INDEPENDENT_MAZOWIECKI_AUDIT_PASSED
  ```

---

## 4. Non-Blocking Presentation Nits (Informational Only)

1. `PROOF.md` Remark 3 refers to `"Example 1 (ex:unambiguous)"` for $f_2(w) = \min(|w|_a, |w|_b)$; in the published PDFs this is **Example 8** (referencing Example 2) in *STACS 2018* (p. 50:5) and **Example 3.2** (referencing Example 2.2) in *LMCS 2021* (p. 7:7).
2. `PROOF.md` Remarks 1–2 retain a few raw arXiv LaTeX labels (`Remark~\ref{remark:pluslemma}` = *LMCS* Remark 3.7; `lemma:nat-idempotent` = *STACS* Lemma 11 / *LMCS* Lemma 3.5; `lemma:ramsey` = *STACS* Lemma 6 / *LMCS* Lemma 2.6). None affects mathematical rigor.

---

## Verdict

**`PASS`** — Complete, self-contained, and rigorously verified proof strengthening Theorem 7 (*STACS 2018*) / Theorem 3.1 (*LMCS 2021*) from $i \ge N$ to $i \ge 0$ for all recognisable functions over $\mathbb{N}_{+,\times}$ (both $\infty = +\infty$ and $\infty = -\infty$).
