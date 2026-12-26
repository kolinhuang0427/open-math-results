# Independent Blind Pro Audit — `frougny-dmtcs415-conj20-parry-delta-c`

- **Auditor:** `audit-5` (blind Pro audit, `auto`)
- **Timestamp (UTC):** `2026-12-26T00:09:25Z`
- **Pass:** 1
- **Verdict:** **`PASS`**

---

## Summary

The counterexample to **Conjecture 20** of Frougny, Masáková, and Pelantová (*DMTCS* vol. 9:2, 2007, pp. 125–144, p. 140 and p. 127) — using the irreducible cubic Pisot unit $\beta \in (3, 4)$ satisfying $P(\beta) = \beta^3 - 4\beta^2 + 3\beta - 1 = 0$ with non-simple Parry expansion $d_\beta(1) = 3\,0\,1^\omega$, canonical substitution $\varphi(0) = 0001$, $\varphi(1) = 2$, $\varphi(2) = 02$ on alphabet $A = \{0, 1, 2\}$ ($\#A = 3$), and exact complexity counts $C(2) = 6$, $C(3) = 10$, $\Delta C(2) = 4 > 3 = \#A$ — is completely rigorous, matches the primary source verbatim in statement and definitions, passes pure exact-integer verification with zero division/modulo/float ops, and is corroborated by an independent zero-shared-code clean-room verifier through level $\beta^5$ (406 $\beta$-integers).

---

## 1. Primary-Source & Metadata Verification (`PASS`)

Verified directly against the compiled *DMTCS* Version of Record PDF (`https://dmtcs.episciences.org/415/pdf`, 20 pp., SHA-256 `c910a87c34d10689ce2d781c5dbd82b83e96c3847e7cdd48dd3611f2bbb87436`), the Episciences landing page (`https://dmtcs.episciences.org/415`, HTTP `200`), and Crossref (`doi:10.46298/dmtcs.415`, HTTP `200`):

- **Bibliographic metadata:** Christiane Frougny, Zuzana Masáková, and Edita Pelantová, *"Infinite special branches in words associated with beta-expansions"*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*) vol. 9:2, 2007, pp. 125–144 (`received 13 Jan 2005, revised 20 Jun 2005, accepted 30 Jun 2005`; Crossref issued `2007-01-01`). Exact match.
- **Canonical `vor_url`, identifiers, license, and superseding status:** Canonical `vor_url` is `https://dmtcs.episciences.org/415`; DOI `10.46298/dmtcs.415`; HAL `hal-00159681`; license `https://about.hal.science/hal-authorisation-v1` (Diamond OA Episciences overlay journal, confirmed in Crossref `license` metadata and Episciences HTML). Crossref title search confirms zero paywalled journal extension (only the earlier 2004 *RAIRO* simple-Parry paper `[11]` and its corrigendum appear).
- **Exact statement, quantifiers, and definitions (checked against high-resolution PDF page images pp. 129–130, 140–141):**
  - Verbatim quote of **Conjecture 20** (Section 8, item 2, p. 140; also Section 1, p. 127): *"For all $n$ in $\mathbb{N}$, $\#\mathcal{A} - 1 \le \Delta\mathcal{C}(n) \le \#\mathcal{A}$"*, where p. 128 explicitly defines $\mathbb{N}$ as the set of positive integers (so $n = 2 \in \mathbb{N}$ is in domain), $\mathcal{C}(n)$ is the factor complexity, $\Delta\mathcal{C}(n) = \mathcal{C}(n+1) - \mathcal{C}(n)$, and $\#\mathcal{A}$ is the alphabet cardinality of $u_\beta$.
  - **Zero digits $t_i = 0$ explicitly permitted:** Non-simple Parry expansions (eq. (3), p. 129) only require that at least one digit in the minimal period is non-zero and $t_m \ne t_{m+p}$. The $t_i \ge 1$ assumption introduced in Section 3 (p. 130) is explicitly scoped only to the proofs of Sections 3–6 ("to avoid technicalities"). Both Section 1 (p. 127) and Section 8 item 1 (p. 140) explicitly re-introduce vanishing digits (e.g. $d_\beta(1) = 2(01)^\omega$), and Conjecture 20 (p. 140) is stated for **all** Parry numbers without requiring $t_i \ge 1$ (by contrast, the third supporting bullet on p. 141 explicitly adds *"and $t_i > 0$ for all $i$"* when invoking Theorem 13).
  - **Canonical substitution & non-degenerate alphabet:** Eq. (5) (p. 130) with minimal $m = 2$, $p = 1$, $t_1 = 3, t_2 = 0, t_3 = 1$ gives $\varphi(0) = 0^3 1 = 0001$, $\varphi(1) = 0^0 2 = 2$, $\varphi(2) = 0^1 2 = 02$ on $A = \{0, 1, 2\}$ (every image is non-empty, so $\varphi$ is a valid primitive substitution per p. 127). Moreover, the three distances $D_0 = 1$, $D_1 = \beta - 3$, $D_2 = (\beta - 1)^{-1}$ satisfy $0 < D_1 < D_2 < 1/2 < 1 = D_0$, so all three distances are pairwise distinct and all three letters occur in $u_\beta$ — hence $\#A = 3$ under every possible reading (substitution alphabet, distinct gap distances, or $m + p$).
  - **Eq. (24) match:** Polynomial (24) on p. 140 for $m = 2, p = 1, (t_1, t_2, t_3) = (3, 0, 1)$ is $(x - 1)(x^2 - 3x) - 1 = x^3 - 4x^2 + 3x - 1 = P(x)$.
- **Front matter, scope, and hygiene:** `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status='candidate'`, `owner='scout-4'`, `updated='2026-12-25T23:42:04Z'`, `identifiers=['doi:10.46298/dmtcs.415', 'hal:hal-00159681', 'dmtcs:415']`, `contested=False`). `COUNTEREXAMPLE.md` includes an accurate `## Scope and Non-Claims` section explicitly disclaiming the $t_i \ge 1$ subcase and the lower bound. Zero `## Literature Check`, zero `notes/` links, zero internal telemetry or raw-TeX leaks, balanced `$` / `$$`, no `CONTESTED.md`, `0` `__pycache__` / `.pyc`.

---

## 2. Adversarial Mathematical Audit (`PASS`)

- **Step 1 (Unique real root $\beta \in (3, 4)$ and cubic Pisot unit):** The polynomial identity $12 P(x) - 4x P'(x) = -(4x - 3)^2 - 3 \le -3 < 0$ guarantees $P < 0$ at both real critical points of $P'(x) = 3x^2 - 8x + 3$ ($\Delta_{P'} = 28 > 0$), so $P$ has a unique real root $\beta$ and a non-real conjugate pair $z, \bar{z}$ (corroborated independently by $\operatorname{disc}(P) = -31 < 0$). $P(3) = -1 < 0 < 11 = P(4)$ locates $\beta \in (3, 4)$; Vieta gives $|z|^2 = \beta^{-1} < 1/3 < 1$; $P(\pm 1) \ne 0$ gives $\mathbb{Q}$-irreducibility. Airtight.
- **Step 2 (Rényi expansion $d_\beta(1) = 3\,0\,1^\omega$):** Direct algebraic evaluation in $\mathbb{Z}[\beta]$ gives $t_1 = 3$, $r_1 = \beta - 3$, $\beta r_1 = (\beta - 1)^{-1} \in (0, 1/2) \implies t_2 = 0$, $r_2 = (\beta - 1)^{-1}$, and $\beta r_2 = 1 + r_2 \in (1, 3/2) \implies t_3 = 1$, $r_3 = r_2$, so $t_i = 1$ for all $i \ge 3$ with minimal $m = 2$, $p = 1$, $t_2 = 0 \ne 1 = t_3$. Airtight. *(Minor non-blocking pedantic note: line 47 writes $T_\beta$ "on $[0, 1)$" before evaluating at $r_0 = 1$; harmless since $r_i = \beta r_{i-1} - t_i$ is written explicitly right beside it.)*
- **Step 3 (Distances, self-contained $\mathbb{Z}_\beta \cap [0, \beta^n)$ gap induction, primitivity):** $D_k = \sum_{i=1}^\infty t_{k+i} \beta^{-i} = r_k$, exact inflation identities $\beta D_0 = 3D_0 + D_1$, $\beta D_1 = D_2$, $\beta D_2 = D_0 + D_2$, disjointness of the three suffix types $\ell(w) \in \{0, 1, 2\}$, admissibility transitions under appending $d \in \{0, 1, 2, 3\}$, inductive match between consecutive gaps in $\mathbb{Z}_\beta \cap [0, \beta^n)$ and $\varphi^n(0)$, and primitivity of $\varphi^3$ are all verified step-by-step with zero gaps.
- **Step 4 & Step 5 (Exact $F_2(u_\beta)$, $F_3(u_\beta)$, and $\Delta C(2) = 4 > 3$):** Because $|\varphi(a)| \ge 1$ for every $a \in A$ and $|\varphi^k(0)| \ge 129 \ge 3$ for all $k \ge 4$, any length-$L$ factor ($L \in \{2, 3\}$) of $\varphi(\varphi^k(0))$ lies inside $\varphi(u)$ for a length-$L$ factor $u$ of $\varphi^k(0)$. All 10 explicit 0-indexed witnesses in $\varphi^4(0)$, all 6 $\varphi(ab)$ images, all 10 $\varphi(abc)$ images, and all 6 left-extension sets $\operatorname{ext}(w)$ ($w \in S_2$) were manually re-checked character-by-character: $C(2) = 6$, $C(3) = 10$, and $\Delta C(2) = 10 - 6 = 4 > 3 = \#A$. Airtight.

---

## 3. Code & Independent Verification (`PASS`)

- **Author verifier:** `.venv/bin/python -B -W error -u targets/frougny-dmtcs415-conj20-parry-delta-c/verify.py` exited `0`:
  `AST_AUDIT=PASS`, `Z_BETA_PREFIX_LEN=129 EXACT_MATCH_PHI4=TRUE`, `ALPHABET_SIZE=3 C(2)=6 C(3)=10 DELTA_C(2)=4 VIOLATION=4>3`, leaving `0` `__pycache__` / `.pyc` artifacts.
- **External AST audit:** Verified `imports=['ast', 'sys']`, zero `float`/`complex`/`Decimal`/`Fraction`/`ast.Div`/`ast.FloorDiv`/`ast.Mod`/`ast.Pow`/`ast.LShift`/`ast.RShift`/`pow`/`round`/`divmod`/`eval`/`exec`/`compile`/`__import__` (`exact_int_ops=[]` — pure integer `+`, `-`, `*` only).
- **Independent zero-shared-code clean-room verifier (`/tmp/audit_frougny.py`):** Exited `0`:
  - `INDEP_POLY_RENYI_OK`: verified cubic discriminant $\operatorname{disc}(P) = -31 < 0$, computed certified 120-bit exact integer enclosure of $\beta \approx 3.1478990357$, and independently iterated the greedy Rényi map via companion-matrix interval arithmetic for 30 steps, confirming $d_\beta(1) = 3\,0\,1^{28}\cdots$ with strictly separated floors.
  - `INDEP_ZBETA_LEVEL5_OK`: enumerated all $4^5 = 1024$ 5-digit words over $\{0, 1, 2, 3\}$, filtered directly by the raw greedy inequality $0 \le x - \sum_{i=N}^4 x_i \beta^i < \beta^N$ ($N = 1..5$) from p. 128 using certified intervals (cross-checked against Parry's lexicographic criterion: exact agreement on all `406` elements of $\mathbb{Z}_\beta \cap [0, \beta^5)$), sorted by certified real value, computed all 406 exact consecutive gaps in $\mathbb{Q}(\beta)$, verified $0 < D_1 < D_2 < D_0$, and verified an exact 406-character match with $\varphi^5(0)$.
  - `INDEP_COMPLEXITY_OK`: independently computed exact factor complexities via fixed-point BFS closure under $\varphi$: $C(1..7) = \{1: 3, 2: 6, 3: 10, 4: 13, 5: 16, 6: 19, 7: 22\}$ and $\Delta C(1..6) = \{1: 3, 2: 4, 3: 3, 4: 3, 5: 3, 6: 3\}$, confirming $\Delta C(2) = 4 > 3 = \#A$.
