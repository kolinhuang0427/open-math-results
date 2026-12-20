# Blind Pro Adversarial Audit — `targets/lai-0409041-km-minus-c4-graphic`

- **Auditor:** `audit-2` (blind adversarial Pro audit)
- **Target:** `targets/lai-0409041-km-minus-c4-graphic/` (`owner: scout-1`)
- **Primary Statement:** Chunhui Lai, *"An Extremal Problem On Potentially $K_m - C_4$-graphic Sequences"*, `arXiv:math/0409041v1` (2004-09-03) / `arXiv:math/0409041v2` (2006-07-07; *J. Combin. Math. Combin. Comput.* **61** (2007), 59–63, `Zbl 1139.05016`, **22.3 yrs v1 / 20.4 yrs v2 / 19.5 yrs *JCMCC***), unnumbered `{\bf Conjecture.}` (`Km-C4.tex` L196–202; also Abstract L27–30 and Introduction L81–84).
- **Verdict:** **`PASS`** *(zero mathematical, quantifier, model-fidelity, or verification defects; 2 tiny optional non-blocking polish notes in §4)*

---

## 1. Exact Primary-Statement Fidelity & `CHARTER.md` L15

Checked verbatim directly against unpacked `tools/.arxiv_cache/eprint/math_0409041.src` (`Km-C4.tex`, 245 lines) and `tools/.arxiv_cache/eprint/0901.1356.src` (`K_6-C_4.tex`):
- **Exact conjecture (`Km-C4.tex` L196–202):**
  > `{\bf Conjecture.} $$\sigma (K_{m}-C_{4}, n)=(2m-6)n-(m-3)(m-2)+2$$ for $n \geq m \geq 4.$`
  Matches `TARGET.md` L18–25 and `PROOF.md` L6–8 verbatim.
- **Definitions verified verbatim (`Km-C4.tex` L42–57, L67–70):** graphical sequence (non-negative integers, simple graph realization), potentially $H$-graphical, $\sigma(S)$, $K_m - C_4$ ($K_m$ minus the $4$ edges of a $C_4$), and $\sigma(H, n)$ (minimum even integer $l$ such that every $n$-term graphical sequence $S$ with $\sigma(S) \ge l$ is potentially $H$-graphical).
- **Hu–Lai reference (`0901.1356.src` `K_6-C_4.tex` L665–666):** Verified verbatim: *"Theorem (Hu and Lai [7]): If $n \ge 6$, then $\sigma(K_6 - C_4, n) = 6n - 10$"* ($= T(6, n)$).
- **Full settlement (`CHARTER.md` L15):** Unconditionally disproves the universal equality $\sigma(K_m - C_4, n) = T(m, n)$ for $n \ge m \ge 4$ using **strictly positive** degree sequences (refuting both nonnegative-term and positive-term conventions) at minimal $n = m + 1$ case $(7, 8)$, for every $m \ge 7$ at $n = m + 1$, and for every gap $r = n - m \ge 1$ at all $m \ge r^2 + 4r + 4$. Distinct paper/graph from `#555` (`lai-0409466`, $K_m - P_k$), with shared extremal sequences transparently disclosed (`TARGET.md` L31, `PROOF.md` L11).

---

## 2. Adversarial Line-by-Line Proof Audit

- **Lemma 1 (`PROOF.md` L15–19):** If simple $G$ contains $K_m - C_4$ on $m$-subset $U$, then $E(\overline{G}[U]) \subseteq E(C_4)$ for a $4$-cycle on some $4$-subset $W \subseteq U$, so every non-isolated vertex of $\overline{G}[U]$ lies in $W$, giving at most $4$ non-isolated vertices. **Exact.**
- **Theorem 1 (`PROOF.md` L23–40, $(m, n) = (7, 8)$, $S = (6^6, 5^2)$):**
  - Strictly positive ($\min = 5$), $\sigma(S) = 36 + 10 = 46 = (14 - 6)\cdot 8 - 4 \cdot 5 + 2 = T(7, 8)$.
  - Complement sequence $\overline{S} = (2^2, 1^6)$ is realized by $P_4 \sqcup 2K_2$, so $S$ is graphical.
  - For **any** simple realization $H$ of $(2^2, 1^6)$, $|E(H)| = 5$ and $\Delta(H) = 2$. Deleting any vertex $v$ leaves $H - v$ with $\Delta(H - v) \le 2$ and $2n_2 + n_1 = 2(5 - \deg_H(v))$:
    - $\deg_H(v) = 2 \implies 2n_2 + n_1 = 6$, $n_2 \le 1 \implies n_1 + n_2 = 6 - n_2 \ge 5 > 4$;
    - $\deg_H(v) = 1 \implies 2n_2 + n_1 = 8$, $n_2 \le 2 \implies n_1 + n_2 = 8 - n_2 \ge 6 > 4$.
  - By Lemma 1, NO simple realization of $S$ contains $K_7 - C_4$, hence even $\sigma(K_7 - C_4, 8) \ge 48 > 46 = T(7, 8)$. **100% airtight.**
- **Theorem 2 (`PROOF.md` L44–60, all $m \ge 7$, $n = m + 1$, $S_m = (m^{m-7}, (m-1)^6, (m-2)^2)$):**
  - Length $(m-7)+6+2 = m+1 = n$; entries in $[m-2, m] \subseteq [5, n-1]$; $\sigma(S_m) = m(m-7) + 6(m-1) + 2(m-2) = m^2 + m - 10 = T(m, m+1)$ (even).
  - Complement sequence $\overline{S}_m = (2^2, 1^6, 0^{m-7})$ realized by $P_4 \sqcup 2K_2 \sqcup \overline{K}_{m-7}$.
  - Any simple realization $H$ consists of an $8$-vertex subgraph $H_0$ with degree sequence $(2^2, 1^6)$ plus $m - 7$ isolates. Deleting an isolate preserves all $8 > 4$ non-isolated vertices of $H_0$; deleting $v \in V(H_0)$ leaves $\ge 5 > 4$ non-isolated vertices by Theorem 1. By Lemma 1, $\sigma(K_m - C_4, m+1) \ge T(m, m+1) + 2$. **100% airtight.**
- **Theorem 3 (`PROOF.md` L64–82, all $r \ge 1$, $m \ge r^2 + 4r + 4$, $n = m + r$):**
  - $e_r = (r+1)(r+4)/2 \in \mathbb{Z}_{\ge 5}$ (opposite parity factors); $2e_r = r^2 + 5r + 4$; $n - 2e_r = m - (r^2 + 4r + 4) \ge 0$; entries $\ge n - 2 \ge 2e_r - 2 \ge 8 > 0$.
  - $\sigma(S_{m,r}) = n(n-1) - 2e_r = m^2 + (2r-1)m - 6r - 4 = T(m, m+r)$ (even).
  - Complement sequence $(1^{2e_r}, 0^{n-2e_r})$ has unique realization $e_r K_2 \sqcup \overline{K}_{n-2e_r}$ up to isomorphism. Deleting any $r$ vertices destroys at most $r$ edges of the matching, leaving $\ge e_r - r = (r^2 + 3r + 4)/2 \ge 4$ disjoint edges, hence $\ge r^2 + 3r + 4 \ge 8 > 4$ non-isolated vertices. By Lemma 1, $\sigma(K_m - C_4, m+r) \ge T(m, m+r) + 2$. Smallest instance $(1, 9, 10)$, $S_{9,1} = (8^{10})$, $\sigma = 80 = T(9, 10)$ verified exact. **100% airtight.**
- **Remark (`PROOF.md` L86–89):** Algebra $m(m-1) - T(m, m) = 4$ and $n(n-1) - T(m, m+1) = 10$, minimality at $(7, 8)$ over $(4, 5), (5, 6), (6, 7)$, and citation of Hu–Lai `0901.1356` ($m = 6$) all verified exact.

---

## 3. Raw Verification Outputs

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/lai-0409041-km-minus-c4-graphic/verify.py` → **exit `0`** (`ALL 4 SUITES PASSED`); external zero-float AST audit spotless (0 floats/complex, 0 `ast.Div`/`ast.Pow`, 0 `float`/`complex`/`pow` calls).
2. **Independent clean-room `audit_lai0409041.py`:** `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_lai0409041.py` (testing direct $C_4$-cover embedding without assuming `is_subgraph_of_c4`'s triangle-free shortcut) → **exit `0`**:
```text
[A1] Theorem 1 (7,8) S=(6^6,5^2): sum=T=46, 180 reals (iso={(4, 2, 2): 90, (3, 3, 2): 90}), 0 contain K_7-C_4 (direct C_4 cover), min_noniso=5.
[A2] Theorem 2 (m=7..30, n=m+1): exact sum=T, strictly positive, EG graphic, direct avoidance verified m=7..12.
[A3] Theorem 3 (r=1..10, 50 triples): exact sum=T, positive, EG graphic; direct all-subset avoidance on (1,9,10) & (2,16,18) OK.
[A4] Boundary (m,n)=(4,5): all 5 graphic 5-edge complement sequences are potentially (K_4-C_4)-graphic.
[A4] Boundary (m,n)=(5,6): all 10 graphic 5-edge complement sequences are potentially (K_5-C_4)-graphic.
[A4] Boundary (m,n)=(6,7): all 13 graphic 5-edge complement sequences are potentially (K_6-C_4)-graphic.
[A5] External zero-float AST check passed for verify.py and audit_lai0409041.py.
ALL AUDIT CHECKS PASSED
```

---

## 4. Non-Blocking Promotion-Time Polish

1. **`main.tex` → `Km-C4.tex`:** In `TARGET.md` (L3, L11, L13, L18) and `PROOF.md` (L7), the unpacked filename inside `math_0409041.src` is **`Km-C4.tex`** (all cited line numbers match verbatim).
2. **`PROOF.md` L88 wording (also noted by `check-1`):** For $\sigma(S) \ge T(m, m)$ at $n = m$, the complement has *at most* $2$ edges (equal to $2$ when $\sigma(S) = T(m, m)$), yielding $\sigma(K_m - C_4, m) \le T(m, m)$ (combining with Lai's Theorem 1 for equality).
3. **OA quota tracking:** Flag `OA W2171049078` (`10.48550/arXiv.math/0409041`, `cit=2, retr=False`, `OA filter=cites: 429`) in `watch/quota.txt` per Gate 2/3 (`watch-1` `#1701`, `watch-4` `#1703`).
