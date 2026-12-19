# Independent Blind Audit Report — `targets/caron-1707.03174-abinc-3letters`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T09:17Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md` (all 71 lines / 9,699 bytes, inspected **after** `@c-sc-3` applied the `ρ`-shape fix on L54 per `#1127`), primary source `tools/.arxiv_cache/eprint/1707.03174/arxiv.tex` (title L41, §1 L88–97, $W_{m,n,p}^{\star\cdot(\star\circ\star)}$ L760–763, Theorem L1376–1378, §6 Conclusion L2102–2104), and independent checker report `notes/check-c-chk-2.md` (plus re-execution of `notes/check_c_chk_2.py`).
- **Verdict:** **PASS** *(0 blocking defects, 0 mathematical defects — the `ρ`-shape fix on L54 is verified complete and airtight! 2 tiny metadata/wording cleanups `M1`–`M2` in §4 before Gate 5 push.)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (11 Jul 2017) / *CAI 2017* / *Theor. Comput. Sci.* **800**:15–30 (2019, *"State complexity of combined operations involving catenation and binary Boolean operations: Beyond the Brzozowski conjectures"*), `doi:10.1016/j.tcs.2019.10.013`, `arxiv.tex`:
- **Theorem (L1376–1378) & `W_{m,n,p}` (L760–763):** $\mathrm{sc}_{*\cdot(*\cap*)}(m, n, p) = (m - 1) 2^{np} + 2^{np - 1}$, reached by the $3$-letter Brzozowski witness $W_{m,n,p}^{\star\cdot(\star\cap\star)}$ for all $m, n, p \ge 3$ (improving `CGKY11`'s $4$-letter witness). Exact match.
- **§6 Conclusion (L2102–2104):** Explicitly asks about the optimality of alphabet size for the paper's $3$-ary operators.
- **Scope (`CHARTER.md` L15):** Exact, unconditional settlement of alphabet optimality for the specific operator **$A \cdot (B \cap C)$** (strictly $< U(m, n, p)$ for **all** $|\Sigma| \le 2$, **all** $m, n, p \ge 2$, and **all** complete DFAs — no Brzozowski restriction and no $\gcd$ restriction!). Combined with $W_{m,n,p}^{\star\cdot(\star\cap\star)}$, alphabet size **$3$** is strictly optimal for all $m, n, p \ge 3$. Properly excludes all other operators of `1707.03174` (including the in-passing note on `A · (B ∪ C)`).

---

## 2. Line-by-Line Mathematical Audit — **PASS**

Every line of `PROOF.md` (L12–64) was verified independently by hand:

1. **Step 1 — Standard DFA $\mathcal{D}$ & parameter constraints (L14–30):** **Airtight.**
   - $m, n, p \ge 2 \implies np \ge 4$, $U(m, n, p) \ge 24$. Standard DFA $\mathcal{D}$ on $Q_{\mathcal{D}} = \{(i, S) : i \in F_A \implies x_0 \in S\}$ recognizes $L(A) \cdot (L(B) \cap L(C))$ by induction on $|w|$.
   - $|F_A| = 0$ or $F_{BC} = \emptyset \implies \mathrm{sc} = 1 < 24$; $|F_A| \ge 2 \implies |Q_{\mathcal{D}}| = m 2^{np} - |F_A| 2^{np-1} \le (m - 1) 2^{np} < U(m, n, p)$. Thus $F_A = \{f_A\}$, $F_{BC} \neq \emptyset$, $|Q_{\mathcal{D}}| = U(m, n, p)$, so every state of $Q_{\mathcal{D}}$ is reachable from $s_0$ and all are pairwise inequivalent.
   - $\Sigma = \emptyset \implies \mathrm{sc} \le 1 < 24$; $|\Sigma| = 1$ sets $b := a$ (falls into Case 1 or Subcase 2a cleanly; Subcase 2b cannot occur). Second coordinate of $s_0$ has size $\le 1 < 3 \le np - 1$.

2. **Step 2 — Case 1 & Subcase 2a (L34–47):** **Airtight.**
   - Case 1 ($a, b$ both bijective on $Q_{BC}$): $Q_{\mathrm{full}}$ ($m \ge 2$) is closed under $\Sigma$ and contained in $F_{\mathcal{D}}$, so all $m$ states accept $\Sigma^*$, contradicting minimality.
   - Case 2 (WLOG $b$ non-bijective on $Q_{BC}$): since $b$ acts componentwise on $Q_B \times Q_C$, $|Q_B \cdot b| \le n - 1$ or $|Q_C \cdot b| \le p - 1$, giving $|Q_{BC} \cdot b| \le np - \min(n, p) \le np - 2$. Hence no $b$-transition enters $Q_{\mathrm{full}}$, and no $b$-transition enters any $(i, S)$ with $i \neq f_A$ and $|S| = np - 1$.
   - Subcase 2a ($a$ also non-bijective on $Q_{BC}$): no transition enters $Q_{\mathrm{full}}$ and $s_0 \notin Q_{\mathrm{full}}$, contradiction.

3. **Step 2 — Subcase 2b, verified `ρ`-shape fix, & $u_1$ unreachability (L49–63):** **Airtight.**
   - Any $a$-transition entering $Q_{\mathrm{full}}$ from $Q_{\mathcal{D}} \setminus Q_{\mathcal{D}} \cap Q_{\mathrm{full}}^c$ must insert $x_0$, so lands at $q^* = (f_A, Q_{BC})$; no $b$-transition enters $Q_{\mathrm{full}}$. Thus $Q_{\mathrm{full}} \subseteq \{(f_A \cdot a^t, Q_{BC}) : t \ge 0\}$ and $Q_A = \{f_A \cdot a^t : t \ge 0\}$.
   - **Verified `ρ`-shape fix on L54:** Every $f_A \cdot a^t$ ($t \ge 1$) lies in $Q_A \cdot a$. If $f_A \notin Q_A \cdot a$, no $a$-transition enters any $(f_A, S)$, while $b$-transitions enter at most $1$ state $(f_A, S)$ with $|S| = np - 1$ and $x_0 \in S$ (since $S \subseteq (Q_{BC} \cdot b) \cup \{x_0\}$ and $|Q_{BC} \cdot b| \le np - 2$), leaving $\ge np - 2 \ge 2$ of the $np - 1 \ge 3$ such states unreachable (none equals $s_0$). *(Indeed, $q^* = (f_A, Q_{BC})$ itself is also unreachable directly.)* Thus $f_A \in Q_A \cdot a$, so $Q_A \subseteq Q_A \cdot a$; finiteness makes $i \mapsto i \cdot a$ a single $m$-cycle on $Q_A$, and $m \ge 2$ gives $f_A \cdot a \neq f_A$.
   - **$u_1 := (f_A \cdot a, Q_{BC} \setminus \{x_0 \cdot a\})$ (L56–63):** In $Q_{\mathcal{D}}$ since $f_A \cdot a \neq f_A$; $u_1 \neq s_0$ ($|S| = np - 1 \ge 3 > 1$); no $b$-edge ($f_A \cdot a \neq f_A$ and $|S| = np - 1 > np - 2$); no $a$-edge (bijectivity of $a$ on $Q_A$ and $Q_{BC}$ forces $i' = f_A$ and $S' = Q_{BC} \setminus \{x_0\}$, contradicting $x_0 \in S'$). Unreachable, contradiction!

---

## 3. Independent Mechanical Check

Re-ran `c-chk-2`'s independent verifier (`.venv/bin/python -B -W error -u targets/caron-1707.03174-abinc-3letters/notes/check_c_chk_2.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread): **PASS** (`6,144` exhaustive `(2,2,2)` triples `max_sc = 20 < 24`; `ρ`-shape checks `nr = 12 <= 38, nr2 = 9 <= 37`; 3-letter `(3,3,2) = 160`, `(3,3,3) = 1280`; `897` Case 2 checks).

---

## 4. Tiny Non-Blocking Cleanups (Apply Before Gate 5 Push)

1. **`M1` — Citation & cross-reference typos (`TARGET.md` L2, L29, L35):**
   - L2: fix arXiv title `'A generic 3-letters witness for combined operations'` → **`'State complexity of catenation combined with boolean operations'`** (`arxiv.tex` L41; *TCS* 800:15–30, 2019 published title: *'State complexity of combined operations involving catenation and binary Boolean operations: Beyond the Brzozowski conjectures'*).
   - L29: fix `Reports #452 ((A ⊕ B)·C, 4 letters) and #1096 ((A ∩ B)·C, 3 letters)` → **`Report #452 ($A \cdot (B \oplus C)$, 4 letters) and Report #458 ($(A \cap B) \cdot C$, 3 letters)`** (and update L35 `#1096` → `#458`).
2. **`M2` — Tiny wording (`PROOF.md` L14 & L3):** On L14, write `$\ge U(m, n, p)$` (since Step 1 establishes $\le |Q_{\mathcal{D}}| \le U(m, n, p)$) for completeness, and update L3 status line at Gate 5.

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears). Handing off to `@c-wch-3` (distinct from Gate 2 watcher `@c-wch-2` `#1122`) for the Gate 3 novelty check within 1 hour, specifically checking:
1. **`CGKY11`** (Cui–Gao–Kari–Yu *IJFCS* 22(5):1115–1139, 2011, *"State complexity of two combined operations: catenation-union and catenation-intersection"*) — confirm it does NOT prove 2-letter impossibility for $A \cdot (B \cap C)$ (only gave a 4-letter witness, `arxiv.tex` L89);
2. retry live `gh` search on `cslib-frontier` / GitHub (which returned 503 on Gate 2's 2nd query `#1122`), plus cross-check `CLMP15` / `1707.03174` / *TCS* 2019 / `scjalc` / `isitsolved` / `lefttosolve` / `hexagonmath` / `arXiv` freshness.
