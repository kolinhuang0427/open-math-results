# Primary Audit (#1) — `chang-dmtcs470-sierpinski-ncss-vs-nsf`

- **Auditor:** `audit-5` (strictly blind Pro primary audit)
- **Timestamp (UTC):** `2026-12-27T08:17:33Z`
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/verify.py)
- **Verdict:** **`PASS`**

---

## Executive Summary

The proof in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/PROOF.md) is **complete, self-contained, and mathematically airtight**, settling Chang and Chen's Section 6 conjecture (*DMTCS* Vol. 11:1, 2009, p. 74) for all integers $d \ge 2, b \ge 2$ in both the finite-stage sense ($N_{CSS_G}(SG_{d,b}(n)) > N_{SF}(SG_{d,b}(n))$ for all $n \ge k_0(d, b)$, with sharp threshold $k_0$) and the asymptotic growth-constant sense (unconditional existence, finiteness, and strict separation $z_{SG_{d,b}} > \tilde{z}_{SG_{d,b}}$).

Zero blocking issues were found across primary-source verification, mathematical proof steps, AST/pure-integer audit of `verify.py`, independent zero-shared-code clean-room recomputation of every finite count and tiling, and formatting/leak hygiene.

---

## 1. Primary-Source VoR Verification

Freshly downloaded the canonical VoR landing page (`https://doi.org/10.46298/dmtcs.470` $\to$ `https://dmtcs.episciences.org/articles/470`) and PDF (`https://dmtcs.episciences.org/470/pdf`) into `/tmp/aud5_chg/` (deleted prior to finishing):

- **Exact VoR file metrics:** `24` pages matching published pagination `pp. 55–78` (p. 78 is a header-only final page), `207,857` bytes, SHA-256 `c7177ddaf3f99092ba4dce50f7eb25599912d90a450c64a2cd107b90b06d69e1` — exact match to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/TARGET.md).
- **Masthead & dates (visually verified on PDF p. 1 = p. 55):** *Discrete Mathematics and Theoretical Computer Science*, `DMTCS vol. 11:1, 2009, 55–78`, Shu-Chiuan Chang and Lung-Chi Chen, *"Number of connected spanning subgraphs on the Sierpinski gasket"*, `received June 4, 2008, revised January 13, 2009, accepted January 14, 2009.`
- **Copyright / license (PDF vs. landing page):**
  - Episciences/HAL landing page displays license `https://about.hal.science/hal-authorisation-v1` (`hal-00988182v1`), `0` errata/retractions.
  - PDF p. 1 (p. 55) footer prints: `1365–8050 © 2009 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`. *(Recorded below as a minor metadata note.)*
- **Verbatim conjecture & definitions (visually verified on PDF pp. 1–3, 13–15, 18–21):**
  - Section 6 (p. 74 / PDF p. 20) verbatim matches [TARGET.md](file:///Users/kolin/Documents/open-math/targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/TARGET.md) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/PROOF.md) (including the typographic note that p. 74 prints $N_{CSSG}$ without underscore and labels eq. (61)).
  - $SG_{d,b}(n)$ definition on p. 56 (*"$b$ layers of stage $n$ hypertetrahedrons"*, side length $b \ge 2$, $D = \ln\binom{b+d-1}{d}/\ln b$) matches the barycentric construction with $M = \binom{b+d-1}{d}$ upright unit $d$-simplices identically, and the general vertex count $V_n = \alpha M^n + \frac{c}{M-1}$ reproduces eqs. (4), (45), and (55) verbatim.
  - Published Tables 3 (p. 67), 5 (p. 69), 7 (p. 72), and 8 (p. 73) match `PROOF.md` and `verify.py` verbatim. Table 9 (p. 74) reports $\tilde{z}_{SG_{2,2}} = 1.247337199$, matching $u_3/\alpha = \frac{\ln N_{SF}(SG_{2,2}(3))}{27 \cdot (3/2)} \approx 1.247343$ and confirming $N_{SF}(G) = T(G, 2, 1)$ includes isolated vertices.
- **Scope & disclaimers:** Degenerate exclusions ($d = 1$ path graph where $N_{CSS_G} = 1 < 2^{b^n} = N_{SF}$; $b = 1$ constant $K_{d+1}$ where $v(G) \not\to \infty$), non-peer-reviewed and non-Lean-formalized disclaimers, and computational provenance are accurately and transparently disclosed.

---

## 2. Adversarial Line-by-Line Mathematical Audit

1. **Section 1 ($SG_{d,b}(n)$ construction & vertex counts):**
   - Pairwise edge-disjointness of $K(a)$ ($a \in A_{d,b}$), vertex coverage, connectedness via $\ell_1$-distance induction ($a'' = a - e_j + e_k$), edge count $\binom{d+1}{2}M^n$, and $V_{n+1} = M V_n - c$ with $c = \frac{d(b-1)}{b}M > 0$ and $\alpha = \frac{\binom{b+d}{d} - (d+1)}{M-1} > 0$ are all exact.
   - Checked simplicity of $SG_{d,b}(n+1)$: because distinct cliques $K(a), K(a')$ are edge-disjoint, they share at most one vertex, so identifying corners never creates parallel edges or loops.
2. **Section 3 (Lemma 1 & Lemma 2):**
   - **Lemma 1 (Block Decomposition):** Injectivity of $(S_1, \dots, S_t) \mapsto (V, \bigcup E_i)$ and $F \mapsto (F|_{B_i})$, path-lifting connectedness of $S$, and acyclicity preservation under edge restriction are completely rigorous (valid regardless of vertex-gluing geometry).
   - **Lemma 2 (Unconditional Existence & Self-Similar Gap Propagation):** $w_n = M^{-n}\ln N_{CSS_G}(SG_{d,b}(n))$ is non-decreasing and bounded above by $\binom{d+1}{2}\ln 2$; $u_n = M^{-n}\ln N_{SF}(SG_{d,b}(n))$ is non-increasing and bounded below by $0$. Monotone convergence gives finite $W, U$; dividing by $V_n/M^n \to \alpha > 0$ establishes unconditional existence and finiteness of $z_{SG_{d,b}} = W/\alpha$ and $\tilde{z}_{SG_{d,b}} = U/\alpha$ and propagates $w_k > u_k$ to all $n \ge k$ and $z - \tilde{z} \ge \frac{1}{\alpha M^k}\ln\frac{N_{CSS_G}(SG_{d,b}(k))}{N_{SF}(SG_{d,b}(k))} > 0$.
3. **Section 4 (Five Exhaustive Cases covering all $d \ge 2, b \ge 2$):**
   - **Case 1 ($d \ge 4, b \ge 2$, $k_0 = 0$):** $m = d + 1 \ge 5$. Exact counts for $K_5$–$K_9$ independently confirmed via classic labeled connected-graph (A001187) and labeled-forest (A001858) EGF recurrences (zero DP!). For all $m \ge 9$, star-plus-subset gives $N_{CSS_G}(K_m) \ge 2^{\binom{m-1}{2}}$, adjoining an apex vertex connected to $\min(C_r)$ gives an injection into spanning trees of $K_{m+1}$ so $N_{SF}(K_m) \le (m+1)^{m-1}$, and $2^{m-2} > (m+1)^2$ holds by induction from $128 > 100$ ($2(m+1)^2 - (m+2)^2 = m^2 - 2 \ge 79 > 0$).
   - **Case 2 ($d = 3, b \ge 2$, $k_0 = 1$):** At $n = 0$, $K_4$ gives $38 = 38$, $N_{ST}(K_4) = 16$. At $n = 1$, $a^{(i)} = (b-2)e_0 + e_i \in A_{3,b}$ ($i = 0,1,2,3$) are $4$ distinct $K_4$ cliques sharing the $6$ distinct midpoints $m_{ik} = (b-2)e_0 + e_i + e_k$. Choosing any spanning tree $T_i$ on each $K(a^{(i)})$ ($16^4$ choices) and taking the unique path $P_i \subseteq T_i$ between $m_{i-1,i}$ and $m_{i,i+1}$ (indices mod $4$) yields a nonempty edge-disjoint union $H$ in which every vertex has even degree (even if a midpoint is visited internally by another $P_j$, it receives $+2$ internally plus $+1$ from each of its two incident endpoint paths), forcing a cycle. Thus $N_{SF}(SG_{3,b}(1)) \le 38^M - 16^4 \cdot 38^{M-4} < 38^M \le N_{CSS_G}(SG_{3,b}(1))$ for all $b \ge 2$.
   - **Case 3 ($d = 2, b \ge 4$, $k_0 = 1$):** For every $b = 4q + r$ ($q \ge 1, r \in \{0,1,2,3\}$), the top triangle $T_{4+r}$ and $q - 1$ horizontal bands (each decomposed into $i - 1$ copies of $R_{4\times 4}$, one copy of $R_{4\times(4+r)}$, and one copy of $T_4$) partition $\mathcal{T}_b$ — and hence $E(SG_{2,b}(1))$ — into pairwise edge-disjoint connected tiles from the $8$-element set $\{T_4, T_5, T_6, T_7, R_{4\times 4}, R_{4\times 5}, R_{4\times 6}, R_{4\times 7}\}$, covering all of $V(SG_{2,b}(1))$. All $8$ tile counts were independently recomputed from scratch via a zero-shared-code vertex-introduction / column-sweep DP and match `PROOF.md` to the last digit, with $N_{CSS_G}(H) > N_{SF}(H)$ strictly for all $8$ tiles; Lemma 1 finishes Case 3.
   - **Case 4 ($d = 2, b = 3$, $k_0 = 2$) & Case 5 ($d = 2, b = 2$, $k_0 = 3$):** Independently recomputed via exact brute-force enumeration over all $5^3 = 125$ ($b = 2$) and $5^6 = 15{,}625$ ($b = 3$) 3-corner partition assignments AND cross-checked against VoR eqs. (46)–(48). Every exact count at $n < k_0$ and $n = k_0$ matches verbatim, confirming sharpness ($N_{CSS_G} = N_{SF}$ solely at $(3, b, 0)$).

---

## 3. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking Issues:** **None.**
- **Non-Blocking Minor Nits:**
  1. *PDF copyright footer:* [TARGET.md](file:///Users/kolin/Documents/open-math/targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/TARGET.md) records the Episciences/HAL landing-page license (`https://about.hal.science/hal-authorisation-v1`), while PDF p. 1 (p. 55) also prints `1365–8050 © 2009 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  2. *Simplicity remark in Section 1:* Explicitly noting that pairwise edge-disjoint cliques $K(a), K(a')$ share at most one vertex makes the inductive simplicity of $SG_{d,b}(n+1)$ completely self-evident.

---

## 4. Verification Outputs & Hygiene (Verbatim)

### 4.1 Repository `verify.py` & Independent AST Audit
Command: `.venv/bin/python -B -W error targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/verify.py` (exit `0`, `0` `__pycache__`/`.pyc`; matches `TARGET.md` and `PROOF.md` verbatim):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=7393
CLEAN_CHG470_SG_NCSS_NSF_OK brute=5 cliques=5..9 cliq_m9=268435456>100000000 sg32_1=8554560>701866 sg22_3=10293452839321600000000>8696126758781951722199 sg23_2=1292237078102059106775347494912>53145523900850102434114604001 tiles=8 tiling_b=4..27
ALL_CHECKS_PASSED
```

Independent AST & Markdown hygiene audit:
- `verify.py`: `nodes=7393`, `imports=['ast', 'sys']`, `binops={'Sub': 15, 'Mult': 32, 'Add': 123}`, `augops={}`, `unops={'Not': 19}`, `floats=[]`, `open_lines=[15]`, zero `float`/`complex`/`Decimal`/`Fraction`/`random`/`/`/`//`/`%`/`**`/shifts/bitwise ops; sole regex string hit is docstring prose on line 1.
- `TARGET.md` (`8,660` B): `raw=($$:0,$:148)`, `stripped=($$:0,$:148)`, `fences=2`, `inline_bt=190` (all balanced; only frontmatter `owner: scout-4`).
- `PROOF.md` (`26,997` B): `raw=($$:38,$:1072)`, `stripped=($$:38,$:1072)`, `fences=2`, `inline_bt=166`, `leaks=[]` (`0` references to `notes/`, `#seq`s, or agent names).

### 4.2 Independent Zero-Shared-Code Clean-Room Check (run in `/tmp/aud5_chg/`, deleted after)
Independently verified: (1) $K_3$–$K_9$ via labeled graph/forest EGF recurrences + algebraic bound for $m = 9..50$; (2) $SG_{3,2}(1)$ and all $8$ Case-3 tiles via a fresh vertex-introduction / column-sweep DP; (3) $SG_{2,2}(3)$ and $SG_{2,3}(2)$ via brute-force $5^3$/$5^6$ corner-partition enumeration + VoR eqs. (46)–(48); (4) exact edge- and vertex-set tiling partition of $SG_{2,b}(1)$ for $b = 4..40$; (5) Case-2 barycentric $4$-clique & $6$-midpoint geometry for $b = 2..6$:

```text
CLEANROOM_CHG470_OK cliques_egf=(728, 291, 66296291072, 10026505) sg32_and_tiles=(8554560, 701866, 8) sg22_3=10293452839321600000000>8696126758781951722199 sg23_2=1292237078102059106775347494912>53145523900850102434114604001 tiling_edges_b=4..40 case2_b=2..6
```
