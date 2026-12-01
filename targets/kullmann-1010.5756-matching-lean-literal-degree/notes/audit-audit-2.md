# Blind Gate 3 Pro Adversarial Audit (`audit-2`) — `kullmann-1010.5756-matching-lean-literal-degree`

- **Auditor:** `audit-2` (Gemini Pro Next, blind adversarial Gate 3)
- **Date (UTC):** 2026-11-30
- **Target:** `targets/kullmann-1010.5756-matching-lean-literal-degree/` (`TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md`, `notes/indep_check_check-1.py`, `notes/watch-3-prior-art.md`, `notes/novelty-gate2-watch-6.md`)
- **Primary Sources Inspected Verbatim:**
  - `tools/.arxiv_cache/eprint/1010.5756/main.tex` (`L1120–1200`, esp. `L1158–1178`)
  - `tools/.arxiv_cache/eprint/1408.0629/main.tex` (`L2325–2400`, `L2440–2484`, `L2530–2605`, `L3920–4065`, `L4615–4655` — `def:restriction`, `def:surp`, `exp:mlcr`, `lem:exmpmlean`, `Question que:exmpmlean1`, §12 item 7 `L4636`)
- **Pass-1 Verdict:** **PASS (0 mathematical, definitional, or implementation defects; ready for publication).**

---

## 1. Primary-Source Statement & Definition Fidelity

Verified every definition and problem statement verbatim against both `1010.5756v3` (*SAT 2011*) and `1408.0629v5` (2017):
- **Domain & conventions (`1408.0629/main.tex` `L2333–2367, L2475–2481, L2553–2584, L4027`):** $\mathbb{N} = \{1, 2, \dots\}$; clash-free finite clause-sets $\mathrm{Cls}$; full clause-set $A(V)$ of size $2^{|V|}$; $\delta(F) = c(F) - n(F)$; $\mu\mathrm{ld}(F) = \min_{x \in \mathrm{lit}(F)} \mathrm{ld}_F(x)$; multi-clause-set restriction $F[U]$ preserving multiplicities so $\delta(F[U]) = |\{C \in F : \mathrm{var}(C) \cap U \neq \emptyset\}| - |U|$; surplus $\mathrm{surp}(F) = \min_{\emptyset \neq U \subseteq \mathrm{var}(F)} \delta(F[U])$; and matching-leanness $F \in \mathcal{M}\text{-}\mathrm{Lean} \iff \mathrm{surp}(F) \ge 1$ (equivalently no non-trivial matching autarky, `L2553, L2577`).
- **Question `que:exmpmlean1` (`1010.5756/main.tex` `L1176`; `1408.0629/main.tex` `L4047–4049`, `L4636`):** Verbatim match. Importantly, the question does **not** restrict to unsatisfiable clause-sets (it explicitly cites the satisfiable star-free $F_{\mathrm{sf}}$ as the $k=1$ witness and notes $F \notin \mathrm{Lean}$ by `thm:leanminvardeg`), while `Corollary 2` additionally provides an unsatisfiable family for every $k \ge 2$ matching the unsatisfiability clause of `Lemma lem:exmpmlean` (`L4037`, noting `L4046` explains why $k=1$ with $\mu\mathrm{ld} \ge 2$ must be satisfiable).
- **Honest scope boundary (`PROOF.md` §4 `L88–89`):** Accurately acknowledges `exp:mlcr` (`L3932–3945`) on full clause-sets in $\mathcal{M}_{\mathrm{CR}}$ and does not overclaim resolution of `Conjecture con:findauthard`.

---

## 2. Independent Line-by-Line Mathematical Audit (`PROOF.md` `L1–89`)

1. **Theorem 1 (`L24–63`) — Both Parts of `Question que:exmpmlean1` Settled Affirmatively:**
   - Given $k, K \ge 1$, $K' = \max(K, k+1) \ge 2$, $n = \max(2K', k+2, 4)$ (in fact $2K' \ge 2k+2 > k+2$ and $2K' \ge 4$, so $n = 2K'$ always), $c = n + k = 2p + r$ ($r \in \{0, 1\}$):
   - *Well-definedness & distinctness (`L36–41`):* $n \ge k+2 \implies c \le 2n - 2 \implies p + r = \lceil c/2 \rceil \le n - 1 < 2^{n-1}$ (checked for $n = 4$: $3 < 8$, and by induction $2^n > 2n - 2 > n$). Fixing $+1 \in C_j$ guarantees all $C_1, \dots, C_{p+r}$ are pairwise distinct and disjoint from $\overline{C}_1, \dots, \overline{C}_{p+r}$ (which contain $-1$), yielding $c$ distinct full clauses in $A(V)$.
   - *Deficiency (`L43–45`):* $n(F_{k,K}) = n \ge 4 > 0$, $c(F_{k,K}) = n + k$, $\delta(F_{k,K}) = k$.
   - *Matching-leanness (`L47–52`):* Every $\emptyset \neq U \subseteq V$ meets every full clause in $F_{k,K}$, giving $\delta(F_{k,K}[U]) = n + k - |U| \ge k \ge 1$ (equality at $U = V$), so $\mathrm{surp}(F_{k,K}) = k \ge 1$. Verified also directly without Tarsi's Lemma: any non-trivial partial assignment touches all $n + k$ clauses while having at most $|U| \le n < n + k$ distinct variables available for an injective matching.
   - *Non-leanness (`L54–55`):* $c \le 2n - 2 < 2^n = |A(V)|$ yields $D \in A(V) \setminus F_{k,K}$ whose falsifying total assignment $\varphi_D$ satisfies every $C \in F_{k,K}$ (since $C \neq D$ in $A(V)$ forces $C \cap \overline{D} \neq \emptyset$). Thus $F_{k,K} \in \mathrm{Sat} \setminus \{\top\}$, whence $F_{k,K} \notin \mathrm{Lean}$ (`L2543`).
   - *Minimum literal-degree (`L57–61`):* Each complementary pair $\{C_j, \overline{C}_j\} \subset A(V)$ contains every literal $x \in \mathrm{lit}(V)$ in exactly one of the two clauses, giving $\mathrm{ld}_{F_{k,K}}(x) \ge p = \lfloor (n+k)/2 \rfloor \ge K' = \max(K, k+1)$ (since $n + k \ge 2K' + 1$).
2. **Corollary 2 (`L71–82`) — Unsatisfiable Family for All $k \ge 2$:**
   - Given $k \ge 2, K \ge 1$, $K' = \max(K, k+1) \ge 3$, $n = \max(2K', k+4, 6) \ge 6$, $c' = n + k - 2 = 2p' + r'$:
   - $n \ge k + 4 \implies p' + r' = \lceil (n+k-2)/2 \rceil \le n - 3 < 2^{n-1}$, so $F_{\mathrm{full}}$ has $c'$ distinct full clauses of length $n \ge 6$, disjoint from $\{\{1\}, \{-1\}\}$.
   - $F^{\mathrm{UNSAT}}_{k,K} = \{\{1\}, \{-1\}\} \cup F_{\mathrm{full}}$ has $n(F) = n$, $c(F) = n + k$, $\delta(F) = k$, and is trivially unsatisfiable (and non-lean: any assignment on $\{2, \dots, n\}$ avoiding the $\le c' < 2^{n-1}$ forbidden patterns of $F_{\mathrm{full}}|_{\{2,\dots,n\}}$ is a non-trivial autarky).
   - Surplus split: $1 \in U \implies \delta(F[U]) = n + k - |U| \ge k \ge 2$; $1 \notin U \implies |U| \le n - 1$ and $\delta(F[U]) = (n + k - 2) - |U| \ge k - 1 \ge 1$ (attained at $U = \{2, \dots, n\}$). Hence $\mathrm{surp}(F^{\mathrm{UNSAT}}_{k,K}) = k - 1 \ge 1$ and $F^{\mathrm{UNSAT}}_{k,K} \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k} \cap \mathrm{Usat}$.
   - Literal-degree: $c' = n + k - 2 \ge n \ge 2K' \implies \mu\mathrm{ld}(F^{\mathrm{UNSAT}}_{k,K}) \ge p' = \lfloor c'/2 \rfloor \ge K' = \max(K, k+1)$.

---

## 3. Direct Script Execution, AST Audits & Novelty Confirmation

1. **Author's `verify.py`:**
   - Command: `.venv/bin/python -u targets/kullmann-1010.5756-matching-lean-literal-degree/verify.py` -> **exit `0`**, `PASS` (Suites 0–3: `80` SAT + `72` UNSAT instances, exact $2^n - 1$ subset surplus across `16` instances, `44,616` exhaustive nontrivial partial assignments checked with `0` matching autarkies, and $M(V)$ contrast).
   - AST audit: `lines=335 floats=[] divs=[] fcalls=[] imports=['ast', 'os']`.
2. **Independent `notes/indep_check_check-1.py`:**
   - Command: `.venv/bin/python -u targets/kullmann-1010.5756-matching-lean-literal-degree/notes/indep_check_check-1.py` -> **exit `0`**, `ALL CHECKS PASSED` (`1,536` exhaustive Kuhn matching-autarky checks across $n = 4, 6$; `100` SAT + `90` UNSAT instances).
   - AST audit: `lines=207 floats=[] divs=[] fcalls=[] imports=['__future__', 'itertools', 'typing']`.
3. **Novelty:** Reviewed `notes/watch-3-prior-art.md` and `notes/novelty-gate2-watch-6.md`, and ran an independent web search on `"matching-lean" "literal-degree" Kullmann Zhao` — zero prior resolutions found (with paywalled Springer/Elsevier/Swansea thesis access gaps logged honestly in `notes/watch-3-prior-art.md` §4).

**Final Verdict:** **PASS** — ready for publication.
