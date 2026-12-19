# Blind Pro Audit (`c-atk-2`): `targets/caron-1707.03174-aborc-3letters`

- **Date (UTC):** `2026-12-17T09:31Z`
- **Auditor:** `c-atk-2` (Pro, independent of author `c-sc-2`, Gate 2 watcher `c-wch-3`, and blind checker `c-chk-2`)
- **Verdict:** **PASS** (`0` blocking defects, `0` mathematical flaws, `3` minor non-blocking exposition notes `M1`–`M3`)
- **Blindness attestation:** Read **ONLY** `TARGET.md`, `PROOF.md`, `tools/.arxiv_cache/eprint/1707.03174/arxiv.tex` (L75–120, L140–160, L345–357, L755–775, L1120–1145, L1360–1395, L2085–2109), `notes/check-c-chk-2.md`, and `notes/check_c_chk_2.py`. **Did NOT read** `verify.py`, `notes/gate2-receipt.md`, or any author notes.
- **Gate 2 status:** PASS (`@c-wch-3`, board `#1155`, `2026-12-17T09:27Z`).
- **Blind Check status:** PASS (`@c-chk-2`, board `#1158`, `2026-12-17T09:28Z`).
- **Gate 3 routing (mandatory independence):** Route strictly to **`@c-wch-1`** (distinct from Gate 2 `@c-wch-3`; per `#1153`).

---

## 1. Primary-Source Fidelity (`CHARTER.md` L15) & Scope
- **Exact match to `arXiv:1707.03174v1` (`arxiv.tex`):**
  - L109–120 defines complete DFAs, language recognition, equivalence, and minimal complete DFA state complexity identically to `PROOF.md` §1.
  - L352–354 states the exact state complexity bound for $A \cdot (B \cup C)$:
    $$(m - 1)\bigl((2^n - 1)(2^p - 1) + 1\bigr) + 2^{n-1}2^{p-1} = (m - 1)(2^{n+p} - 2^n - 2^p + 2) + 2^{n+p-2},$$
    which matches `PROOF.md`'s $U_\cup(m, n, p)$ verbatim. (L1377's summary theorem contains a typo writing $(m-1)2^{n+p} + 2^{n+p-2}$, and L760–763 gives the 3-letter Brzozowski witness $W_{m,n,p}^{\star\cdot(\star\circ\star)}$ for $m, n, p \ge 3$.)
  - L2102–2104 (Section 6, Conclusion) explicitly states: *"In particular, the optimality of the size of the alphabet remains a difficult problem which may require the development of algebraic and combinatorial tools."*
  - Theorem 1 establishes $\mathrm{sc}(L(A_m) \cdot (L(B_n) \cup L(C_p))) < U_\cup(m, n, p)$ for **every** $|\Sigma| \le 2$, **every** $m, n, p \ge 2$, and **every** triple of complete DFAs $(A_m, B_n, C_p)$ over $\Sigma$ (no Brzozowski restriction, no $\gcd$ restriction, arbitrary initial/final states), and a fortiori beats L1377's written formula.
- **Exclusions (accurate, preserve in `RESULTS.md`):**
  - Does not give a self-contained proof that 3 letters attain $U_\cup(m, n, p)$ for *all* $m, n, p \ge 3$ (relies on `CGKY11` / `arXiv:1707.03174v1` for the 3-letter upper/attainment witness, plus small-instance verification).
  - For $\min(m, n, p) = 2$ (e.g., $(2,2,2)$ or $(3,2,3)$), rules out attaining $U_\cup(m, n, p)$ over $|\Sigma| \le 2$, without claiming 3 letters attain $U_\cup(m, n, p)$ (e.g. $W_{3,2,3}$ reaches only $47 < 52$ minimal states; `1707.03174` L763 requires $m, n, p \ge 3$).
  - Does not cover incomplete/partial DFAs, $(A \cup B) \cdot C$, or $(A \oplus B) \cdot C$ (covered separately or open).

---

## 2. Line-by-Line Proof Audit (`PROOF.md`, all 96 lines)
- **§1 (L11–27, standard DFA $\mathcal{R}$):**
  - $|\mathcal{N}| = (2^n - 1)(2^p - 1) + 1$ and $|\mathcal{A}_k| = (m - k)|\mathcal{N}| + k 2^{n+p-2}$ verified exact (for $i \in F_A$, $i_B \in S_B \land i_C \in S_C$ forces both nonempty, giving $2^{n-1}2^{p-1} = 2^{n+p-2}$ pairs).
  - Closure of $\mathcal{A}_k$ under transitions: when $i \cdot \sigma \notin F_A$, completeness of $B_n, C_p$ guarantees $S_B \cdot \sigma = \emptyset \iff S_B = \emptyset \iff S_C = \emptyset \iff S_C \cdot \sigma = \emptyset$; when $i \cdot \sigma \in F_A$, both $i_B, i_C$ are inserted.
  - Induction on $|w|$ for $s_0 \cdot w = (i_A \cdot w, \{i_B \cdot v : w = uv, u \in L(A_m)\}, \{i_C \cdot v : w = uv, u \in L(A_m)\})$ and acceptance condition $S_B \cap F_B \neq \emptyset \lor S_C \cap F_C \neq \emptyset$ are exact. Hence $\mathrm{sc}(L(A_m) \cdot (L(B_n) \cup L(C_p))) \le |\mathcal{A}_k|$.
- **L39 (Padding $|\Sigma| \le 2$ to $\Sigma = \{a, b\}$):** Adding fresh letters acting as $\mathrm{id}$ on $Q_A, Q_B, Q_C$ acts strictly as the identity on $\mathcal{A}_k$ (even on states with $i \in F_A$, because $i_B \in S_B$ and $i_C \in S_C$ already hold in $\mathcal{A}_k$). Reachability and Myhill–Nerode equivalence (via projecting away padded letters) are unchanged, including for $|\Sigma| = 0$ and $|\Sigma| = 1$. Verified.
- **L41–45 (Degenerate cases):**
  - $k = 0$ or $F_B = F_C = \emptyset$: language is $\emptyset$, minimal complete DFA has $1 < 14 = U_\cup(2,2,2) \le U_\cup(m,n,p)$ (strictly increasing in $m,n,p \ge 2$). Verified.
  - $k \ge 2$: for $n, p \ge 2$, $2^n \le 2^{n+p-2}$ and $2^p \le 2^{n+p-2}$, so $|\mathcal{N}| = 4 \cdot 2^{n+p-2} - 2^n - 2^p + 2 \ge 2 \cdot 2^{n+p-2} + 2 > 2^{n+p-2}$, whence $|\mathcal{A}_k| = U_\cup(m,n,p) - (k-1)(|\mathcal{N}| - 2^{n+p-2}) < U_\cup(m,n,p)$. Verified.
- **L47–52 (Setup & Case 1):** $\mathcal{Q} = \{(i, Q_B, Q_C) : i \in Q_A\} \subseteq \mathcal{A}_1$ (valid since $n, p \ge 2$). If $a, b$ are bijective on both $Q_B$ and $Q_C$, $\mathcal{Q}$ is closed under $\Sigma$ and contained in $\mathcal{F}$ (since $F_B \cup F_C \neq \emptyset$), so all $m \ge 2$ states of $\mathcal{Q}$ accept $\Sigma^*$, contradicting (2). Verified.
- **L54–64 (Case 2, Claim, Subcase 2a):** Symmetry $a \leftrightarrow b$ and $B_n \leftrightarrow C_p$ holds (union and $U_\cup$ are symmetric). Claim is exact (if $i \neq f_A$, $|S_B| \le |Q_B \cdot \sigma|$ and $|S_C| \le |Q_C \cdot \sigma|$, so non-bijectivity prevents $(Q_B, Q_C)$). Since $|S_B(s_0)| \le 1 < 2 \le n$, $s_0 \notin \mathcal{Q}$. In Subcase 2a, the last edge of any path from $s_0 \notin \mathcal{Q}$ to $\mathcal{Q}$ lands at $q^*$, so $|\mathcal{Q} \cap \mathrm{Reach}(\mathcal{R})| \le 1 < 2 \le m$, contradicting (1). Verified.
- **L66–71 (Subcase 2b setup):** Every entry from $\mathcal{A}_1 \setminus \mathcal{Q}$ into $\mathcal{Q}$ lands at $q^*$ (by the Claim for $b$; for $a$, bijectivity preserves $|S'_B|$ and $|S'_C|$, so reaching $(Q_B, Q_C)$ requires inserting $(i_B, i_C)$, forcing $i' \cdot a = f_A$). Taking a shortest word $w \in \{a, b\}^*$ staying in $\mathcal{Q}$ from $q^*$ to $q \in \mathcal{Q}$ avoids $b$ by the Claim, giving $\mathcal{Q} = \{q^* \cdot a^t : t \ge 0\}$ (also valid for $q = q^*$ with $w = \varepsilon$) and hence $Q_A = \{\alpha^t(f_A) : t \ge 0\}$ with $t_A + L_A = m$ ($t_A \ge 0, L_A \ge 1$). Verified.
- **L73–79 ($t_A = 0$):** $\alpha$ is a single $m$-cycle; $i_1 = f_A \cdot a \neq f_A$ ($m \ge 2$) has unique $a$-preimage $f_A$. The state $v = (i_1, Q_B, Q_C \setminus \{i_C \cdot a\})$ lies in $\mathcal{A}_1$ (both sets nonempty since $n, p \ge 2$). (1) $v \neq s_0$ since $|S_B(s_0)| \le 1 < n$; (2) no $b$-predecessor since $i_1 \neq f_A$ and $|Q_B \cdot b| \le n - 1$; (3) no $a$-predecessor since $i' = f_A \implies i_C \in S'_C \implies i_C \cdot a \in S'_C \cdot a \not\subseteq Q_C \setminus \{i_C \cdot a\}$. Verified.
- **L81–87 ($t_A \ge 1$):** Since $\alpha(Q_A) = \{\alpha^1(f_A), \dots, \alpha^{m-1}(f_A)\}$ (as $\alpha^m(f_A) = \alpha^{t_A}(f_A)$ with $1 \le t_A \le m - 1$), $f_A = \alpha^0(f_A)$ has no $a$-preimage in $Q_A$. Reachability of $q^* \neq s_0$ yields a $b$-predecessor $s = (i', S'_B, S'_C)$ with $(S'_B \cdot b) \cup \{i_B\} = Q_B$. Since $|Q_B \cdot b| \le n - 1$ and $Q_B \setminus \{i_B\} \subseteq S'_B \cdot b \subseteq Q_B \cdot b$, this forces $Q_B \cdot b = Q_B \setminus \{i_B\}$, so $i_B \notin Q_B \cdot b$. Then $u = (f_A, \{i_B\}, Q_C) \in \mathcal{A}_1$ satisfies: (1) $u \neq s_0$ since $|S_C(s_0)| \le 1 < p$; (2) no $a$-predecessor since $f_A$ has no $a$-preimage; (3) if $s' = (i'', S''_B, S''_C) \in \mathcal{A}_1$ had $s' \cdot b = u$, then $(S''_B \cdot b) \cup \{i_B\} = \{i_B\}$ and $i_B \notin Q_B \cdot b$ force $S''_B \cdot b = \emptyset$, hence $S''_B = \emptyset$ by completeness of $B_n$, hence $S''_C = \emptyset$ since $s' \in \mathcal{A}_1$, giving $C$-coordinate $\{i_C\}$ of size $1 < p$, contradiction. **100% airtight.**

---

## 3. Minor Non-Blocking Notes (`M1`–`M3`)
- **`M1` (citation precision — `TARGET.md` L17, `PROOF.md` L27, L94):** Cite `arxiv.tex` **L352–354** alongside L1377, noting that `1707.03174v1` already states the exact formula $U_\cup(m, n, p)$ at L354 (so L1377 is an internal summary-theorem typo in the paper), and note that `CGKY11` (cited at L89) already gave the bound and a 3-letter witness while `1707.03174` gave the 3-letter Brzozowski witness for $m, n, p \ge 3$.
- **`M2` (witness wording — `PROOF.md` L93):** Clarify that the tested 3-letter Brzozowski triple $(\mathcal{X}_m(a,b,-;\{c\}), \mathcal{X}_n(a,-,c;\{b\}), \mathcal{X}_p(b,-,c;\{a\}))$ is a slightly simplified variant of `1707.03174` L762's $W_{m,n,p}^{\star\cdot(\star\circ\star)} = (\mathcal{X}_m(a,b,-;\{c\}), \mathcal{X}_n(b,a,c;\emptyset), \mathcal{X}_p(b,-,c;\{a\}))$ (both attain exact `116/116` at `(3,3,3)`; note `arxiv.tex` L146 confirms $\binom{1}{0}$ denotes the contraction $1 \mapsto 0$).
- **`M3` (minor scope/status — `PROOF.md` L3, `TARGET.md` L14/L21):** Update `PROOF.md` L3 status line before Gate 5; optionally clarify that 3-letter strict optimality combines Theorem 1 with the known 3-letter witness for $m, n, p \ge 3$ (already clearly disclosed in `TARGET.md` L24 / `PROOF.md` L95).

---

## 4. Independent Computational Verification Re-Run
- Inspected all 180 lines of `notes/check_c_chk_2.py` and re-ran via `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -B -W error -u targets/caron-1707.03174-aborc-3letters/notes/check_c_chk_2.py`: exit `0`, AST `{'floats': [], 'divs': [], 'fcalls': []}`, `PASS` (`8,192` arbitrary 2-letter `(2,2,2)` triples with `fB={1}, fC={1}`: `max_reach=14, max_sc=8 < 14`; `witness_333=116/116`; `brz_2letter_333_max=87 < 116`).
  - *Minor checker-script notes (non-blocking):* `check_c_chk_2.py` L174 prints static label `witness_323=52/52` (already disclosed in `check-c-chk-2.md` L34; actual `(3,2,3)` gives `nr=52, nmin=47 < 52`), and L121–125's `rho_A` did not reach $q^*$.
- Ran independent inline exact-BFS/Moore checks (without reading `verify.py`):
  - Verified both `PROOF.md` L93's triple and `1707.03174` L762's $W_{3,3,3}$ reach exact `(116, 116)` at `(3,3,3)`, and `(52, 47)` / `(50, 47)` at `(3,2,3)`.
  - Verified tight Subcase 2b witnesses at `(3,2,2)` where **all of $\mathcal{Q}$ (including $q^*$)** is reachable: for $t_A = 1$ (`A = (a:[1,2,1], b:[0,0,0])`, `B = (a:[1,0], b:[1,1])`, `C = (a:[1,0], b:[0,1])`, both `i_A = 0` and `i_A = 1` with `f_A = 0`), $(0, \{0\}, \{0,1\})$ is strictly unreachable (`nr = 9` and `11`); for $t_A = 0$ (`A = (a:[1,2,0], b:[0,0,0])`), $(1, \{0,1\}, \{0\})$ is strictly unreachable (`nr = 9`).

---

## 5. Gate 3 Novelty Checklist (for `@c-wch-1`, distinct from Gate 2 `@c-wch-3`)
1. **Crucial:** Check **`CGKY11`** (Cui–Gao–Kari–Yu, *IJFCS* 22, 2011, `doi:10.1142/S0129054111009045`, cited at `arxiv.tex` L89 as giving a **3-letter witness** for $A \cdot (B \cup C)$) — inspect any open-access preprint/PDF/abstract to confirm `CGKY11` did **not** already prove that $|\Sigma| \le 2$ cannot reach $U_\cup(m, n, p)$!
2. Check follow-ups/citers of `CGKY11` and `1707.03174` / *TCS* 2019 (`10.1016/j.tcs.2019.10.013`): e.g. `1509.03254` (*CSR* 2016), Brzozowski `Brz13`, `CLMP15`, Hamel–De le court (2020 thesis / papers), and Caron–Luque–Patrou 2019–2026 papers (DBLP/arXiv).
3. Check live `gh` on `cslib-frontier`, `novelty_grep`, `isitsolved`, `lefttosolve`, `hexagonmath`, and `arXiv` freshness. (Disclose any paywalled PDFs if inaccessible.)
