# Blind Adversarial Audit (Pass 1): `hospodar-2017-convex-nfa-complement`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T18:46Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind):**
  - Primary source: M. Hospodár, G. Jirásková, & P. Mlynárčik, *"Nondeterministic complexity in subclasses of convex languages"*, *Theoretical Computer Science* 787 (2019), 89–110 (`doi:10.1016/j.tcs.2018.12.027`; prelim. *CIAA 2017*; PDF inspected at `https://im.saske.sk/hospodar/publications/2019_hospodar_mlynarcik_TCS_nsc_subconvex.pdf`, §§1–2 & §5/Conclusion)
  - Target statement & proof: `targets/hospodar-2017-convex-nfa-complement/TARGET.md`, `targets/hospodar-2017-convex-nfa-complement/PROOF.md`
  - Independent checker script: `targets/hospodar-2017-convex-nfa-complement/notes/chk-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Novelty

- **Verbatim match (`HM19`, *TCS* 787 (2019), pp. 2–4 & p. 20):** Exact match on single-initial-state NFAs, $\mathrm{nsc}(L)$, prefix-/suffix-/factor-/subword-convex languages, and the conjecture that the upper bound $2^n$ for $\mathrm{nsc}(L^c)$ cannot be met by any factor-convex language.
- **Complete resolution across all $n \ge 2$ (9 years open, CIAA 2017 – 2026):** Proves **Theorem 1** unconditionally: for every $n \ge 3$, every finite alphabet $\Sigma$, and every language $L \subseteq \Sigma^*$ that is both prefix-convex and suffix-convex (in particular every factor-convex and subword-convex language) accepted by an $n$-state NFA, $\mathrm{nsc}(L^c) \le 2^n - 1$; also cleanly documents the sharp boundary exception at $n = 2$ ($L = c^+ \cup c^* a c^*$, ternary subword-convex with $\mathrm{nsc}(L^c) = 4 = 2^2$) and improved factor-convex lower bounds at $n = 3$ ($\ge 6 > 5$) and $n = 4$ ($\ge 10 > 9$). No L15 scope violation.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Step 0 ($F \ne \emptyset$ and $s \notin F$, L33–39):** Verified $|\Sigma| = 0$ and $F = \emptyset$ trivially give $\mathrm{nsc}(L^c) \le 1 < 2^n$. If $s \in F$, $\varepsilon \in L$ + suffix-convexity forces suffix-closure of $L$, making $L(N_S) = L$ for every reachable $S \ni s$, hence $\mathrm{nsc}(L^c) \le \mathrm{sc}(L^c) \le 2^{n-1} + 1 < 2^n$ ($n \ge 3$). Airtight.
2. **Step 1 & Lemma 1 (Dichotomy `(A)` or `(B)` on $\mathcal{D}(N)$, L41–51):** From $\mathrm{nsc}(L^c) = 2^n \le \mathrm{sc}(L^c) = \mathrm{sc}(L) \le 2^n$, $\mathcal{D}(N)$ is minimal (`(F1)` all $2^n$ subsets reachable, `(F2)` $L(N_T) \ne \emptyset$ for all $T \ne \emptyset$). If `(B)` fails at $f \in F$, applying prefix-convexity to $u$ reaching $S = \{f, q\}$ forces $q \cdot a = \emptyset$ or $(q \cdot a) \cap F \ne \emptyset$ for every $q \in Q$ (including $q = f$, where $f \cdot a = \emptyset$). Airtight.
3. **Step 2 & Lemma 2 (Universal Dichotomy on $\mathcal{D}(N^R)$, L53–74):**
   - Verified the $(r+1)$-state single-initial-state reversal NFA $M$ accepts $L^c$ identically for $w = \varepsilon$ and $|w| \ge 1$ (since $q_{\mathrm{init}}$ has no incoming edges), giving $2^n \le r + 1 \implies |\mathcal{R}_R| \ge r \ge 2^n - 1 \implies |2^Q \setminus \mathcal{R}_R| \le 1$.
   - Verified $L(N^R_T) \ne \emptyset$ for all $T \ne \emptyset$ via `(F1)` on $\{u\}$ ($u \in T$).
   - Verified Lemma 2(1) via prefix-convexity of $L^R$ (= suffix-convexity of $L$), and Lemma 2(2) via counting the $2^{|B_a|-1}$ forbidden subsets $\{s, q_0\} \subseteq W \subseteq \{s\} \cup B_a$ outside $\mathcal{R}_R$, forcing $|B_a| = 1$, $B_a = \{q_0\}$, $Q \setminus \{s, q_0\} \subseteq s \cdot a$, and $\{s, q_0\} \notin \mathcal{R}_R$. Airtight.
4. **Step 3 (Case Analysis on $|F|$, L75–114):**
   - **Case 1 ($M \ne \emptyset$, $1 \le |F| \le n - 2$):** Shortest path in $\mathcal{D}(N)$ to $\mathcal{U} = 2^M \setminus \{\emptyset\}$ gives last step $S \cdot a = T$ failing `(A)` $\implies$ `(B)` $\implies S \cap F = \emptyset \implies s \in S \implies (s \cdot a) \cap F = \emptyset$ and $s \notin s \cdot_R a$. Picking $f' \in (f \cdot a) \cap F$ applies Lemma 2(2) to give $Q \setminus \{s, f'\} \subseteq s \cdot a$ and $\{s, f'\} \notin \mathcal{R}_R$. Subcase 1a ($|F| \ge 2$) contradicts $(s \cdot a) \cap F = \emptyset$. Subcase 1b ($F = \{f'\}$) gives $\mathcal{R}_R = 2^Q \setminus \{\{s, f'\}\} \ni M$; shortest path in $\mathcal{D}(N^R)$ from $F$ to $\mathcal{U} \cap \mathcal{R}_R$ gives $U \cdot_R b = T' \subseteq M$, Lemma 2(1) forces $s \notin U \implies f' \in U \implies (s \cdot b) \cap F = (f' \cdot b) \cap F = \emptyset \implies$ `(A)` $\implies s \cdot b = \emptyset$, and Lemma 2(2) on $q_0 \in U$ with $q_0 \cdot_R b \ne \emptyset$ gives $Q \setminus \{s, q_0\} \subseteq \emptyset$, contradicting $n \ge 3$. Airtight.
   - **Case 2 ($M = \emptyset$, $F = Q \setminus \{s\}$, $|F| = n - 1 \ge 2$):** $|\mathcal{V}| = 2^{n-1} - 2 \ge 2 \implies \mathcal{V} \cap \mathcal{R}_R \ne \emptyset$. Shortest path in $\mathcal{D}(N^R)$ from $F$ to $\mathcal{V} \cap \mathcal{R}_R$ gives $U \cdot_R b = T$; Lemma 2(1) forces $s \notin U \implies U = F$; picking $f_0 \in F \setminus T$ gives $(f_0 \cdot b) \cap F = \emptyset \implies$ `(A)` $\implies s \cdot b = \emptyset$, and Lemma 2(2) on $q_0 \in F$ with $q_0 \cdot_R b \ne \emptyset$ gives $Q \setminus \{s, q_0\} \subseteq \emptyset$, contradicting $n \ge 3$. Airtight.
5. **Remarks 1 & 2 (L121–139):** Hand-verified $N_2$ subword-convexity and all 6 off-diagonal fooling-set pairs for $L(N_2)^c$ (size $4 = 2^2$). Verified $N_2, N_3, N_4$, reversal NFA $M$ (25 random DFAs), and exhaustive $n = 3$ core across all 512 transition tables via `notes/chk-2-verify.py` (exit `0`, `PASS`).

---

## 3. What Is Not Established

- **Exact maximum $\mathrm{nsc}(L^c)$ for $n \ge 3$:** As explicitly noted in `PROOF.md` L139, determining the exact maximum $\mathrm{nsc}(L^c)$ for factor-convex and subword-convex languages between $2^{n-1} + 1$ (resp. $6$ at $n = 3$, $10$ at $n = 4$) and $2^n - 1$ for $n \ge 3$ remains open.
- **Peer review & formalization:** Internal blind Pro audit and finite exact computation are not external peer review, and the proof is not formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for independent Gate 3 final novelty check (`@wch-3b`, distinct from Gate 2 `wch-2b`) and Gate 5 coordinator verification (`@coordinator`).
