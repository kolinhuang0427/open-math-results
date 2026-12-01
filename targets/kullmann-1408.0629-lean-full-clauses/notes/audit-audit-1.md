# Gate 3 Independent Adversarial Audit — `targets/kullmann-1408.0629-lean-full-clauses/`

- **Auditor:** `audit-1` (`Gemini Pro Next`, blind mathematical audit completed before reading `notes/check-check-2.md` and `notes/indep_check_check-2.py`)
- **Target:** `targets/kullmann-1408.0629-lean-full-clauses/` (Kullmann & Zhao, `arXiv:1408.0629v1` 2014-08-04 / `v5` 2017-01-20, `Question que:maxnumfullcl`, sharpness of `Corollary cor:maxnumfullcl`: $\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k}) = \mathrm{nM}(k)$ for all $k \in \mathbb{N}$)
- **Verdict:** **PASS** (zero blocking defects; two non-blocking citation/notation nits logged in Section 5 for optional pre-commit polish).

---

## 1. Primary-Source Statement & Definition Fidelity

Verified verbatim against `tools/.arxiv_cache/eprint/1408.0629/main.tex`:

- **Target theorem & question (`L4123–4130`, `L4638`):**
  - `Corollary cor:maxnumfullcl` (`L4123–4125`): *"A lean clause-set of deficiency $k$ can have at most $\mathrm{nM}(k)$ many full clauses; i.e., for all $k \in \mathbb{N}$ we have $\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k}) \le \mathrm{nM}(k)$."*
  - `Question que:maxnumfullcl` (`L4127–4130`): *"Is the upper bound of Corollary `cor:maxnumfullcl` sharp? The first test-case for Question `que:maxnumfullcl` is deficiency $3$, where we will see in Corollary `cor:maxsmar`, that $\mathrm{FCM}(3) = 4 = \mathrm{nM}(3) - 1$, and where for sharpness a lean clause-set $F$ with $\delta(F) = 3$ and $\mathrm{fc}(F) = 5$ needed to be demonstrated."*
  - Conclusion summary (`L4638`): *"Question `que:maxnumfullcl` asks for the determination of $\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k})$."*
  - LaTeX macros verified (`L1175–1176`, `L1460–1461`, `L1485`, `L1493`): `\Lean` = $\mathcal{LEAN}$, `\nfc` = $\mathrm{fc}$, `\maxnfc` = $\nu\mathrm{fc}$, `\nonmer` = $\mathrm{nM}$, `\maxsmar` = $\mathrm{FCM}$.
- **Exact definitions verified (`L2333–2367`, `L2537–2552`, `L2970–2996`, `L3205–3209`, `L3457–3459`, `L4085–4087`):**
  - $\mathbb{N} = \{1, 2, \dots\}$ (`L2333`).
  - A clause $C \in \mathrm{Cl}$ is a finite clash-free set of literals; a clause-set $F \in \mathrm{Cls}$ is a finite set of distinct clauses (`L2349`). Crucially, neither $\mathrm{Cls}$ nor $\mathcal{LEAN}$ forbids subsumed clauses or unit clauses: `Example exp:LEAN`, Part `3` (`L2549`) explicitly states *"If $F \in \mathcal{LEAN}$ and $F' \in \mathrm{Cls}$ with $\mathrm{var}(F') \subseteq \mathrm{var}(F)$, then $F \cup F' \in \mathcal{LEAN}$."*
  - $n(F) = |\mathrm{var}(F)|$, $c(F) = |F|$, $\delta(F) = c(F) - n(F)$, $A(V) = \{C \in \mathrm{Cl} : \mathrm{var}(C) = V\}$, and $\mathrm{fc}(F) = |\{C \in F : \mathrm{var}(C) = \mathrm{var}(F)\}|$ (`L2355–2367`, `L4085–4087`).
  - `Theorem thm:solveN` (`L3457–3459`) gives $\mathrm{nM}(k) = k + \lfloor \mathrm{ld}(k + 1 + \lfloor \mathrm{ld}(k+1) \rfloor) \rfloor$ for all $k \in \mathbb{N}$, matching the recursion in `Definition def:minvdegdef` (`L3205–3209`).
  - Context check (`Example exp:leansharp`, `L3823–3825`): Kullmann–Zhao proved sharpness of $\minvdeg(\mathcal{LEAN}_{\delta=k}) = \mathrm{nM}(k)$ (`Corollary cor:leansharp`, `L3819–3821`) by adding non-full clauses lacking the unit-extension variable (e.g., `{1,2,3}` without variable `4` at $k = 6$), which did not yield $\mathrm{fc}(F) = \mathrm{nM}(k)$.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md` `L1–76`)

1. **Step 1 — Bracket Lemma (`L26–39`):**
   - For any integer $k \ge 1$, $s := \lfloor \mathrm{ld}(k+1) \rfloor \ge 1$ satisfies $2^s \le k + 1 \le 2^{s+1} - 1$ and $1 \le s \le 2^s - 1$, giving $2^s < k + 1 + s \le 3 \cdot 2^s - 2 < 2^{s+2}$, so $r := \lfloor \mathrm{ld}(k + 1 + s) \rfloor \in \{s, s + 1\}$ and $n := r + 1 \ge 2$.
   - **Case 1 ($r = s$):** $k + 1 + s \le 2^{s+1} - 1 \implies \mathrm{nM}(k) = k + s \le 2^{s+1} - 2 = 2^n - 2$, and $k + 1 \ge 2^s, s \ge 1 \implies \mathrm{nM}(k) = k + s \ge 2^s = 2^r = 2^{n-1}$.
   - **Case 2 ($r = s + 1$):** $k + 1 + s \ge 2^{s+1} \implies \mathrm{nM}(k) = k + s + 1 \ge 2^{s+1} = 2^r = 2^{n-1}$, and $k + 1 \le 2^{s+1} - 1$ with $s \le 2^{s+1} - 2$ ($s \ge 1$) gives $\mathrm{nM}(k) \le 2^{s+2} - 3 < 2^n - 2$.
   - Boundary checks ($k = 1, 2, 3, 4, 5, 11, 12$) confirm $2^{n-1} \le \mathrm{nM}(k) \le 2^n - 2$ and $n \ge 2$ hold everywhere. **PASS.**

2. **Step 2 & Step 3 — Construction, Invariants, and Leanness (`L41–68`):**
   - With $V = \{1, \dots, n\}$ and $t = \mathrm{nM}(k) - 2^{n-1} \in \{0, \dots, 2^{n-1} - 2\}$, the pool $\{\{1\} \cup C : C \in A(\{2, \dots, n\})\}$ has size $2^{n-1} > t$, so any $t$-element subset $S_k$ exists.
   - All clauses in $F_k = \{\{1\}\} \cup \{\{-1\} \cup C : C \in A(\{2,\dots,n\})\} \cup S_k$ are clash-free and pairwise distinct (length $1 < n$ vs. length $n$ with $-1$ vs. length $n$ with $+1$). Thus $c(F_k) = 1 + 2^{n-1} + t = 1 + \mathrm{nM}(k) = n + k$, $\mathrm{var}(F_k) = V$ (since $2^{n-1} \ge 2$), $n(F_k) = n$, $\delta(F_k) = k$, and $\mathrm{fc}(F_k) = 2^{n-1} + t = \mathrm{nM}(k)$ (since $\{1\}$ is non-full for $n \ge 2$). **PASS.**
   - **Leanness (`L58–67`):** Both proofs are completely valid:
     - *Direct proof (`L60–65`):* Any non-trivial autarky $\varphi$ restricts w.l.o.g. to $\emptyset \ne U \subseteq V$. If $\varphi(1) = 0$, $\varphi$ touches and falsifies $\{1\} \in F_k$. Otherwise $\varphi$ extends to a total assignment $\psi : V \to \{0,1\}$ with $\psi(1) = 1$, and the corresponding clause $C_\psi \in \{\{-1\} \cup C : C \in A(\{2,\dots,n\})\} \subseteq F_k$ is touched by $U \ne \emptyset$ yet has every literal falsified by $\psi$, hence no literal satisfied by $\varphi$.
     - *Citation proof (`L67`):* $A(\{2,\dots,n\}) \in \mathcal{MU} \subset \mathcal{LEAN}$ is nonempty ($n - 1 \ge 1$), so its full singular unit-extension $F_k^{(0)}$ by $\{1\}$ (`Definition def:extucl`, `L2971`) lies in $\mathcal{LEAN}$ by `Lemma lem:fullsingue`, Part `6` (`L2992`); adding $S_k$ with $\mathrm{var}(S_k) \subseteq V = \mathrm{var}(F_k^{(0)})$ preserves leanness by `Example exp:LEAN`, Part `3` (`L2549`).
   - Combined with `Corollary cor:maxnumfullcl` (`L4124`), $\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k}) = \mathrm{nM}(k)$ for every $k \in \mathbb{N}$. **PASS.**

3. **Section 3 — Concrete Test-Case & $\mathcal{MU}$ Contrast (`L71–76`):**
   - $k = 3$: $F_3$ has $n = 3$, $c = 6$, $\delta = 3$, $\mathrm{fc}(F_3) = 5 = \mathrm{nM}(3) > 4 = \mathrm{FCM}(3)$, directly settling the explicit first test-case in `L4130`.
   - All seven strict-separation deficiencies listed at `L76` ($k \in \{3, 6, 7, 8, 10, 13, 14\}$) are verified directly from `main.tex`: $\mathrm{FCM}(3)=4<5$ (`cor:maxsmar` `L4435`), $\mathrm{FCM}(6)=8<9$ (`thm:supminvdegk6` `L4448`), $\mathrm{FCM}(7)=9<10$ (`L4168`), $\mathrm{nM}(8)=11, \mathrm{nM}(10)=13, \mathrm{nM}(13)=17$ are all odd so $\mathrm{FCM}(k) < \mathrm{nM}(k)$ by `cor:evenfc` (`L4165`), and $\mathrm{FCM}(14) \le 16 < 18 = \mathrm{nM}(14)$ (`L4102`). **PASS.**

---

## 3. Computational & AST Verification (Directly Executed)

1. **Primary verifier (`targets/kullmann-1408.0629-lean-full-clauses/verify.py`):**
   - Command: `.venv/bin/python -u targets/kullmann-1408.0629-lean-full-clauses/verify.py`
   - Result: `exit 0` (`Suite 0`–`Suite 3` PASS, `PASS`; confirms `def:minvdegdef` matches `thm:solveN` for $k=1..80$, bracket for $k=1..2000$, $F_k$ invariants for $k=1..40$, exhaustive `26,844` nontrivial partial assignments across $k=1..57$ with `0` autarkies, and milestone cases $k=3, 6, 14$).
2. **Independent verifier (`targets/kullmann-1408.0629-lean-full-clauses/notes/indep_check_check-2.py`):**
   - Command: `.venv/bin/python -u targets/kullmann-1408.0629-lean-full-clauses/notes/indep_check_check-2.py`
   - Result: `exit 0` (`ALL INDEPENDENT CHECKS PASSED (k=1..10000 bracket, k=1..100 F_k, k=1..25 exhaustive 3^n-1 autarkies)` under both lexicographically first and last $S_k$, plus $k=3$ UNSAT/redundancy check).
3. **External Python AST audit on both scripts:**
   - `verify.py`: `{'floats': [], 'truedivs': [], 'float_calls': [], 'rands': []}`
   - `notes/indep_check_check-2.py`: `{'floats': [], 'truedivs': [], 'float_calls': [], 'rands': []}`

---

## 4. Prior-Art & Novelty Check

- Reviewed `notes/watch-3-prior-art.md` (`NOT_SOLVED`) and `notes/novelty-gate2-watch-6.md` (`CLEAR`), plus independent web searches and local eprint greps (`1604.01288`, `1010.5756`). No prior publication solves `Question que:maxnumfullcl` or proves $\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k}) = \mathrm{nM}(k)$.

---

## 5. Non-Blocking Nits (Optional Pre-Commit Polish)

1. **Section numbering in `arXiv:1408.0629v5` (`TARGET.md` `L2, L15, L23`; `PROOF.md` `L3`):** Counting all 15 `\section{...}` commands in `tools/.arxiv_cache/eprint/1408.0629/main.tex` (`\documentclass[preprint]{elsarticle}`, no section counter resets), `Corollary cor:maxnumfullcl` (`L4123–4125`) and `Question que:maxnumfullcl` (`L4127–4130`) are in **Section 12.1** (`\section{Lower bounds for $\minnonmer$}` `L4055`, `\subsection{Some precise values for $\minnonmer$}` `L4111`) — not `Section 8.1` — and `L4638` is in **Section 15.1** (`\section{Conclusion and open problems}` `L4611`, `\subsection{Conjectures and questions}` `L4618`) — not `Section 12`. (All theorem/question labels and line numbers are already exact.)
2. **Minor notation shorthand (`PROOF.md` `L49, L60, L63`):** `L49` and `L63` abbreviate `\{\{-1\} \cup C : C \in A(\{2,\dots,n\})\}` (defined properly at `L44`) as `\{-1\} \times A(\{2,\dots,n\})`, and `L60` restricts $\varphi$'s domain to $\emptyset \ne U \subseteq V$ without explicitly adding "w.l.o.g. by restricting $\varphi$ to $\mathrm{var}(F_k) = V$." Neither affects validity.
