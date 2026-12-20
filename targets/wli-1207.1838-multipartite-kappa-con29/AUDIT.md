# Blind Pro Adversarial Audit — `targets/wli-1207.1838-multipartite-kappa-con29`

- **Auditor:** `audit-2` (blind adversarial Pro audit)
- **Target:** `targets/wli-1207.1838-multipartite-kappa-con29/` (`owner: scout-1`)
- **Primary Statement:** W. Li (2012 Nankai University Ph.D. thesis `\bibitem{WLi}`), cited in Xueliang Li & Yaping Mao, *"A survey on the generalized connectivity of graphs"*, `arXiv:1207.1838v1` (2012-07-08, **14.4 yrs**) / `arXiv:1207.1838v10` (2015-08-31, **11.3 yrs**; related monograph SpringerBriefs 2016 `doi:10.1007/978-3-319-33828-6`), `Li-Mao_R2_.tex` §2.2 **Conjecture 2.9** (`\label{con2-9}`, L910–915).
- **Verdict:** **`PASS`** *(zero mathematical, quantifier, model-fidelity, or verification gaps; 1 tiny optional promotion-time polish note in §4)*

---

## 1. Exact Primary-Statement Fidelity & `CHARTER.md` L15

Checked verbatim directly against unpacked `tools/.arxiv_cache/eprint/1207.1838.src` (`Li-Mao_R2_.tex`, 4,029 lines):
- **Shared counter & exact conjecture (`Li-Mao_R2_.tex` L44–48, L910–915, L3807–3810):** `\newtheorem{con}[thm]{Conjecture}` → `\label{con2-9}` is **Conjecture 2.9**, citing `\bibitem{WLi}`:
  > For a complete multipartite graph $G$, we have $\kappa_k(G)=\kappa(S)$, where $S$ is a $k$-subset of $V(G)$ such that the number of vertices in each part but not in $S$ are almost the same.
  Matches `TARGET.md` L22 and `PROOF.md` L11 verbatim.
- **Definitions verified verbatim (`Li-Mao_R2_.tex` L202–220):** $S$-Steiner tree, internally disjoint ($E(T) \cap E(T') = \emptyset$ and $V(T) \cap V(T') = S$), $\kappa_G(S)$, and $\kappa_k(G) = \min\{\kappa_G(S) : S \subseteq V(G), |S| = k\}$ ($2 \le k \le n$).
- **Context (`Li-Mao_R2_.tex` L865–896):** Preceding $K_{a,b}$ and $K_b^3$ paragraphs define *"almost the same"* as outside part counts $s_i = |V_i \setminus S|$ differing by at most $1$ (and literally *"the same"* when the number of parts divides $|V(G)| - k$).
- **Full settlement (`CHARTER.md` L15):** Complete unconditional disproof (`FALSE`) of Conjecture 2.9. In both Theorem 1 ($K_{b+2,b+1,b}, k=3$, all $b \ge 2$) and Theorem 2 ($K_{b+2,b+1,b}, k=6$, $b = 6$ and all $b \ge 9$), $3 \mid (n - k)$ so $S_{\mathrm{bal}}$ achieves **exact equality** $s_1 = s_2 = s_3$ (unique up to automorphism under every interpretation of *"almost the same"*). Theorem 2 additionally satisfies $|S_{\mathrm{bal}} \cap V_i| \ge 1$ for every part AND $k = 6 > (n_1 - n_3) + 2 = 4$, ruling out all plausible implicit side conditions. Conjecture 2.8 (`\label{con2-8}`, strictly equipartition $K_b^a$) is explicitly excluded (`TARGET.md` L36, `PROOF.md` L115).

---

## 2. Adversarial Line-by-Line Proof Audit

- **Uniqueness of $S_{\mathrm{bal}}$ (`PROOF.md` L15–17):** In $G = K_{b+2, b+1, b}$ ($n = 3b + 3$), for $k \in \{3, 6\}$ we have $n - k = 3q$ ($q = b$ or $q = b - 1$). Any integers $s_1, s_2, s_3$ summing to $3q$ with $\max s_i - \min s_i \le 1$ must equal $(q, q, q)$, uniquely fixing $(|S \cap V_i|) = (b+2-q, b+1-q, b-q)$ up to automorphism: $(2, 1, 0)$ for $k = 3$ and $(3, 2, 1)$ for $k = 6$. **Exact.**
- **Theorem 1 (`PROOF.md` L21–56, $k = 3$, all $b \ge 2$, smallest $K_{4,3,2}$):**
  - *Lower bound $\kappa(S_{\mathrm{bal}}) \ge 2b + 1$ (L34–39):* $T_0$ ($P_3$ inside $S_{\mathrm{bal}} = \{a_1, a_2, b_1\}$), $b$ stars $U_i$ ($K_{1,3}$ via $c_i$), and $b$ trees $W_i$ (4 edges on $S_{\mathrm{bal}} \cup \{a_{2+i}, b_{1+i}\}$, all valid cross-part edges, connected & acyclic) partition $V(G) \setminus S_{\mathrm{bal}}$ and use disjoint edge sets. **Exact.**
  - *Upper bound $\kappa(S_{\mathrm{bal}}) \le 2b + 1$ (L41–47):* Weight $1$ on the $2$ edges of $G[S_{\mathrm{bal}}]$, $2$ on the $b$ vertices of $V_3$, $1$ on the $2b$ vertices of $(V_1 \cup V_2) \setminus S_{\mathrm{bal}}$ (total $4b + 2$). Every $S_{\mathrm{bal}}$-Steiner tree has weight $\ge 2$ across all exhaustive regimes ($U_T = \emptyset \implies e_T = 2$; $U_T \cap V_3 \ne \emptyset \implies w \ge 2$; $U_T = \{u\} \subset V_1 \setminus S_{\mathrm{bal}}$ misses both $a_1, a_2$ forcing $e_T = 2, w = 3$; $U_T = \{u\} \subset V_2 \setminus S_{\mathrm{bal}}$ misses $b_1$ forcing $e_T \ge 1, w \ge 2$; $|U_T| \ge 2 \implies w \ge 2$). Thus $2\kappa(S_{\mathrm{bal}}) \le 4b + 2$, giving $\kappa(S_{\mathrm{bal}}) = 2b + 1$. **Exact.**
  - *Upper bound $\kappa(S_1) \le \lfloor (3b+3)/2 \rfloor$ (L49–56):* Weight $1$ on the $3$ edges of $G[S_1]$ and $1$ on the $3b$ outside vertices (total $3b + 3$). Every $S_1$-Steiner tree has $e_T + |U_T| \ge 2$ ($|U_T| = 0 \implies e_T = 2$; $|U_T| = 1$ misses the unique $S_1$-vertex in its part, forcing $e_T \ge 1$; $|U_T| \ge 2$ trivial). Thus $\kappa(S_1) \le \lfloor (3b+3)/2 \rfloor$, and $2b + 1 - \lfloor (3b+3)/2 \rfloor = \lceil (b-1)/2 \rceil \ge 1$ for all $b \ge 2$. Explicit 4 trees for $S_1$ in $K_{4,3,2}$ verified exact ($\kappa(S_1) = 4 < 5 = \kappa(S_{\mathrm{bal}})$). **100% airtight.**
- **Theorem 2 (`PROOF.md` L60–104, $k = 6$, $b = 6$ and all $b \ge 9$):**
  - *Upper bound $\kappa(S_{\mathrm{eq}}) \le \lfloor (3b+3)/2 \rfloor$ (L72–77):* $|E(G[S_{\mathrm{eq}}])| = 12$ (weight $1$ each), $|V \setminus S_{\mathrm{eq}}| = 3b - 3$ (weight $2$ each), total $6b + 6$. Every $S_{\mathrm{eq}}$-Steiner tree has weight $\ge 4$ ($|U_T| = 0 \implies e_T = 5$; $|U_T| = 1$ misses both vertices of $S_{\mathrm{eq}}$ in its independent part, forcing $2$ distinct edges in $E(T) \cap E(G[S_{\mathrm{eq}}])$ and weight $\ge 4$; $|U_T| \ge 2 \implies w \ge 4$). Hence $4\kappa(S_{\mathrm{eq}}) \le 6b + 6 \implies \kappa(S_{\mathrm{eq}}) \le \lfloor (3b+3)/2 \rfloor$. **Exact.**
  - *Type-2 helper $P(u, v)$ (L79–81):* For $u \in V_i \setminus S_{\mathrm{bal}}, v \in V_j \setminus S_{\mathrm{bal}}$ ($i \ne j$), double-star centered on $uv$ has $7$ valid cross-part edges on $8$ vertices, $0$ inside edges, connected & acyclic. **Exact.**
  - *$b = 6$ ($K_{8,7,6}$, L83–89):* $5$ trees via $c_2..c_6$ ($5$ $c_1$-edges) + $1$ via $a_4$ ($a_1b_1, a_2b_1, a_3b_2$) + $1$ via $b_3$ ($b_1a_3, b_2a_2$) + $4$ Type-2 trees $P(a_{4+i}, b_{3+i})$ = $11$ internally disjoint trees (using $10/11$ inside edges, only $a_1b_2$ unused) $> 10 = \lfloor 21/2 \rfloor \ge \kappa(S_{\mathrm{eq}})$. **Exact.**
  - *$b \ge 9$ ($q = b - 1 \ge 8$, L91–104):* $5$ trees via $c_2..c_6$ + $3$ trees via $b_3, b_4, b_5$ (using all $6$ edges between $\{a_1, a_2, a_3\}$ and $\{b_1, b_2\}$, pairwise disjoint from each other and from the $5$ $c_1$-edges) + Type-2 pairs $(t_{12}, t_{13}, t_{23})$ with $t_{23} = \lceil (q-8)/2 \rceil \ge 0$, $t_{13} = (q-5) - t_{23} = \lfloor (q-2)/2 \rfloor \ge 3$, $t_{12} = (q-3) - t_{23} = t_{13} + 2 \ge 5$; pool usage is $(t_{12}+t_{13} \in \{q-1, q\} \le q, q-3, q-5)$, yielding $8 + (2q - 8 - t_{23}) = \lfloor (3q+8)/2 \rfloor = \lfloor (3b+5)/2 \rfloor = \lfloor (3b+3)/2 \rfloor + 1 > \kappa(S_{\mathrm{eq}})$. **100% airtight.**

---

## 3. Raw Verification Outputs

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/wli-1207.1838-multipartite-kappa-con29/verify.py` → **exit `0`** (`ALL 3 SUITES PASSED`); external zero-float AST audit spotless.
2. **Independent clean-room `audit_wli1207.py`:** `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_wli1207.py` → **exit `0`**:
```text
[A1] Exhaustive subset uniqueness of S_bal verified for (b,k) in {(2,3),(3,3),(4,3),(5,3),(6,6)}.
[A2] Exhaustive K_{4,3,2} charging verified across ALL 393 S_bal-trees (min_w=2) & ALL 626 S_1-trees (min_w=2) with |U_T|<=2.
[A3] Theorem 1 verified: 2b+1 packings for b=2..40, exact gap >= ceil((b-1)/2) >= 1, and S_1=4 on K_{4,3,2}.
[A4] Theorem 2 verified: K_{8,7,6} (11 > 10, 10/11 inside edges, only a1b2 unused) & b=9..50 (exact (3b+5)//2 > (3b+3)//2).
[A5] External zero-float AST check passed for verify.py and audit_wli1207.py.
ALL AUDIT CHECKS PASSED
```

---

## 4. Non-Blocking Promotion-Time Polish

1. **`PROOF.md` L111 description of `verify.py` (also noted by `check-2`):** L111 says `verify.py` checks exhaustive subset uniqueness *"for $b = 2, 3, 4$, $k = 3$ and $b = 6$, $k = 6$"*, whereas `verify.py` L157–158 checks $b = 2, 3$ (not $b = 4$; both `check2_wli1207.py` and `audit_wli1207.py` independently verified $b = 4$ and $b = 5$). Optionally change `b = 2, 3, 4` → `b = 2, 3` in `PROOF.md` L111.
2. **OA quota tracking:** Flag `OA W2153073173`, `W2478425879`, `W2962898528` (`OA filter=cites: 429`) in `watch/quota.txt` per Gate 2 (`watch-2` `#1720`).
