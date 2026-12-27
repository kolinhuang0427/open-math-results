# Adversarial Blind Primary Audit — `targets/giakoumakis-dmtcs232-jung-p4-tidy/`

- **Auditor:** `audit-1` (`auto`, strictly blind primary audit; zero `notes/` files and zero forbidden board posts read)
- **Timestamp (UTC):** `2026-12-27T07:56:01Z`
- **Target:** `targets/giakoumakis-dmtcs232-jung-p4-tidy/` — V. Giakoumakis, F. Roussel, & H. Thuillier, *"On $P_4$-tidy graphs"*, *DMTCS* Vol. **1** (1997), pp. 17–41 (`doi:10.46298/dmtcs.232`), Problem p. 39
- **Audited Files:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/giakoumakis-dmtcs232-jung-p4-tidy/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/giakoumakis-dmtcs232-jung-p4-tidy/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/giakoumakis-dmtcs232-jung-p4-tidy/verify.py), and freshly downloaded canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/232/pdf`)
- **Verdict:** **`PASS`** (**`0` blocking issues**, `2` non-blocking minor nits)

---

## 1. VoR Provenance, Visual PDF Verification & §3.4 Errata Audit

Downloaded `https://dmtcs.episciences.org/232/pdf` and landing page `https://dmtcs.episciences.org/232`, visually inspected PDF p. 1 (paper p. 17) and PDF pp. 23–24 (paper pp. 39–40) as rendered page images, and inspected PDF pp. 3–10 and 17–22 verbatim:

- **Exact VoR metrics:** `150,118` bytes, `25` pages (`pp. 17–41`), SHA-256 `eaf54809a89ccf0b3cb5f7433cf2e72012410162ea957c1f663525244a972bce` — **100% exact match** to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/giakoumakis-dmtcs232-jung-p4-tidy/TARGET.md#L1-L24).
- **Masthead, copyright & license:** PDF p. 1 image confirms `Discrete Mathematics and Theoretical Computer Science 1, (1997), 17–41`, *"On $P_4$-tidy graphs"*, V. Giakoumakis, F. Roussel, H. Thuillier, and footer `1365–8050 © 1997 Chapman & Hall`; landing page confirms `10.46298/dmtcs.232`, `hal-00955688`, `hal-authorisation-v1`, `0` errata. Both copyright and metadata license are accurately distinguished in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/giakoumakis-dmtcs232-jung-p4-tidy/TARGET.md#L22).
- **Verbatim open problem (PDF p. 23 image / paper p. 39):**
  > *"Problem. Characterize the family of Jung $P_4$-tidy graphs (determine more precisely $B$ such that $G$ is a Jung graph if and only if $B(G) = \mathrm{TRUE}$)."*
  **100% exact match.**
- **All five §3.4 errata directly verified in VoR PDF:**
  1. **p. 34 (PDF p. 18):** Case 1 (parallel) and Case 2 (series) formulas are indeed swapped (and Case 2 omits $\max(1, \cdot)$ on $s$).
  2. **p. 34 (PDF p. 18):** Case 3.1 literally prints $s(\overline{P_5}) = 2, s(C_5) = 2$ (correct value is $0$ for both).
  3. **pp. 26 & 34–38 (PDF pp. 10 & 18–22):** Lemma 3.2 allows replacing $k_1 \in K$ by $K_2$ or $S_2$, while §3.4 omits the $k_0 \to S_2$ distinction (`3.2.1.5`, `3.2.2.5`) and prints `s(H_2) = 1` instead of `s(H_2) <= 1` in `3.2.1.4` (p. 36).
  4. **p. 37 (PDF p. 21):** Case 3.2.2.2 literally prints `s(H) = \rho(H_2) = \rho(H)` (missing $+1$ on $\rho(H_2)$).
  5. **pp. 38–39 (PDF pp. 22–23):** Claim 3.2(c.1) assumes $y \in K \implies \{a, b\} \subseteq S$ without specifying strict alternation of $D$, and Claim 3.2(c.2) for $y \in \{s_3, \dots, s_l\}$ uses the non-edge $s_2 y$.

---

## 2. Adversarial Line-by-Line Proof Audit

- **Definitions & Theorem 1 (§1):** Exact match to Definition 2.1 (`dmtcs.232`, p. 21), including $n = 1$ ($K_1$: $s = -1, \mathrm{hc} = \mathrm{true}$, consistent with cographs being Jung) and $n = 2$ ($K_2$: $\rho_2 = 1 \iff \mathrm{hc}$; $S_2$: $s = 2, \rho = 2$). For all $n \ge 2$, $\mathrm{hc}(G) \iff \rho_2(G) = 1$ is exact.
- **Lemmas A, B, C (§2):**
  - **Lemma A** (interval property $[\rho_F(H), n]$, $\rho \le \rho_1 \le \rho + 1$, $\rho_1 \le \rho_2 \le \rho_1 + 1$, and Lemma A(3) separating $x, y$ whenever $\rho_2(H, x, y) = \rho_1(H, x) + 1$): **100% sound.**
  - **Lemma B** (component/cutset lower bound + twin-$K_2$ endpoint-count bound $2k \ge |L \cup F| + |T|$): **100% sound.**
  - **Lemma C** (two-sided multi-color linear ordering via minimum-slack induction + cyclic ordering): verified every slack transition ($i = a$, $i = x$, $i \notin \{a, x\}$) and base cases $M = 1, 2$ — **100% sound.**
- **Leaf, Case 1 (Parallel), Case 2 (Series) (§3):**
  - **Case 1:** Exact across all 7 coordinates, including $n_i = 1$ inside $\max_i (r_{2,i} - r_i)$.
  - **Case 2:** Checked every feasibility and safety inequality of the increment loop for $\rho$, $\mathrm{ham}$ ($M = 2$ and $M \ge 3$), $\rho_1$, and $\rho_2$ (Subcase 4a $a \neq b$, Subcase 4b $a = b$ with both $r_{2,a} = r_{1,a} + 1$ via Lemma A(3) and $r_{2,a} = r_{1,a}$, including $r_{2,a} = n_a$), and verified every Lemma C(1) slack condition — **100% airtight.**
- **Case 3 (`N`-Nodes) (§4):**
  - **Case 3.1 ($P_5, \overline{P_5}, C_5$):** Proposition 3.2 guarantees unmarked modules; all three 7-tuples exact.
  - **Case 3.2 (all 10 weak-marked spider subcases):**
    - Verified the wildcard reduction ($H_2 \neq \emptyset$ depends solely on $(n_2, s_2, p)$) and checked every dominance inequality ($g_0(0) + 1 \le g_2(1)$, $g_0(p+1) + 1 \le g_2(p)$, $h_1(p+1) \le g_1(p)$, $h_2(p+1) \le g_2(p)$, $j_2(p+2) \le g_2(p)$) across all 10 rows of the §4.1 table — **100% exact.**
    - Verified scattering number $s(H_{\text{sub } 5}) = s(H_{\text{sub } 4})$ for both urchin ($l \ge 2$) and starfish ($l \ge 3$).
    - Verified all 5 urchin subcases ($l \ge 2$), including the edge-free $W = [k_0, s_0, k'_0]$ constructions for Sub 4 & Sub 5, $g_1(q)$ at $x = s_0$ for $l = 2, 3, \ge 4$, and $g_2(q) \ge 3$ for $l \ge 3$ (sharp at $l = 3$ via Lemma B(2) with $L = \{s_1, s_2\}, F = \{k_1, k_2\}$ forcing $[s_1, k_1], [s_2, k_2]$ if $k = 2$).
    - Verified all 5 starfish subcases ($l \ge 3$), checking every vertex and edge of the strictly alternating cycle $D_l$, $\widehat{D}_l$, **Claim 3.2(c)** (`c.1`, all 4 subcases of `c.2` including $|V(D')| = 6$ at $l = 4$, and `c.3`), the Auxiliary Lemma ($H_1 \setminus \{k\}$ Hamiltonian for $l \ge 4$), $g_1(1) = 1$, and $g_2(1) = 2$ (using zero $k_0 k'_0$ edges throughout) — **100% airtight.**
- **Complexity & Scope (§5):** $O(n)$ postorder evaluation on $T'(G)$ (unit-cost integer arithmetic on $[-n, n]$, tracking top two $r_{1,i} - r_i$ values in Case 1 and two scans in Case 2) and $O(n + m)$ overall from adjacency lists via linear-time modular decomposition — **accurate, zero overclaims.**

---

## 3. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking Issues:** **`0`** (none).
- **Non-Blocking Minor Nits (optional polish only):**
  1. **Nit 1 ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/giakoumakis-dmtcs232-jung-p4-tidy/PROOF.md#L212), Urchin Sub 5 at $l = 2, q = 0$):** For the single fixed $5$-vertex graph `urchin(l=2, sub=5, H_2 = ∅)` at forced pair $(s_0, k_1)$, line 212 writes *"since $\deg(s_1) = 1$, $k_1$'s path is $[k_1]$ or $[k_1, s_1]$"*. Strictly speaking, $k_1$ could instead attach to $k_0$ (wlog), leaving $[s_1]$ isolated and forcing $k_1$'s path $[k_1, k_0, s_0]$ to terminate at the forced endpoint $s_0$ (as $k_0 k'_0 \notin E$), isolating $[k'_0]$ — still $3$ paths. The stated value $\rho_2 = 3$ is exact and exhaustively verified by brute force in both `verify.py` and our clean-room DP.
  2. **Nit 2 ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/giakoumakis-dmtcs232-jung-p4-tidy/PROOF.md#L214), Urchin Sub 4 & 5 at $l = 3$):** For $g_2(q) = \max(q + 1, 3, \lceil (l+1)/2 \rceil)$ at $l = 3, q \in \{0, 1\}$, Lemma B(2) on $L = \{s_1, s_2\}, F = \{k_1, k_2\}$ gives $2k \ge 4 \implies k \ge 2$, and the sharpness step ruling out $k = 2$ (equality forces $[s_1, k_1], [s_2, k_2]$ as the only two paths, leaving $\{k_0, s_0, k'_0\}$ uncovered) could be stated in one phrase.

---

## 4. Verifier (`verify.py`) Execution, External AST & Hygiene Audit

- **External AST (`verify.py`):** `lines=724`, `nodes=6263`, `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add', 'Sub']`, `unops=['Not', 'USub']`, `consts=['NoneType', 'bool', 'int', 'str']`, `open_lines=[15]`, `attr_open=[]`, `bad_calls=[]`, `bad_names=[('float', 32), ('complex', 32)]`, `bad_strs` solely inside L1 docstring, L22 `banned_names` set, and L33 error string. Zero floats, `Decimal`, `Fraction`, `/`, `//`, `%`, `**`, shifts, bitwise ops, or `random`. **100% match** to `TARGET.md` and `PROOF.md`.
- **Delimiter, leak & disclaimer hygiene:**
  - `TARGET.md`: `raw($$=0,$=100,`=158)`, `stripped($$=0,$=100)`, only YAML `owner: scout-4` at L13, `0` body leaks, accurate non-peer-reviewed / non-Lean-4 disclaimers.
  - `PROOF.md`: `raw($$=14,$=2576,`=224)`, `stripped($$=14,$=2576)`, `0` leaks, `0` references to `notes/` or `#seq`s, accurate disclaimers.
  - `verify.py`: `0` leaks, `0` `__pycache__`/`.pyc`.
- **Exact Verbatim `verify.py` Output** (`.venv/bin/python -B -W error targets/giakoumakis-dmtcs232-jung-p4-tidy/verify.py`, exit `0`; exact character-for-character match to `TARGET.md` and `PROOF.md`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not', 'USub'] open_calls=1 nodes=6263
CLEAN_GIAKOUMAKIS97_JUNG_P4TIDY_OK base=17 u2=76 s2=76 u3=24 s3=24 c32=91 nested=4
ALL_CHECKS_PASSED
```

---

## 5. Independent Zero-Shared-Code Clean-Room Verification

Wrote and executed an independent clean-room verifier `/tmp/aud1_gia/clean_audit.py` (subsequently deleted) implementing direct definition-based $P_4$-tidy checking, independent bitmask DP for $(\rho, \rho_1, \rho_2, \mathrm{ham}, \mathrm{hc})$ and exact scattering number $s(G)$, full independent bottom-up modular decomposition + `PROOF.md` recurrence evaluation, and direct edge-by-edge verification of every explicit Claim 3.2(c) & Auxiliary Lemma path on `starfish(sub=5)` for $l = 4, 5, 6, 7$:

- **`CLEAN1`:** Tested all `1,099` labeled graphs $n = 1 \dots 5$ (`1,099` $P_4$-tidy, `1,099` Jung) and `5,317` random $P_4$-tidy graphs on $n = 6, 7$ (`5,305` Jung, `12` non-Jung) — **100% exact 7-tuple & Jung agreement**.
- **`CLEAN2`:** Tested `147` Case 3.2 spider instances across all 10 subcases ($l \in \{2, 3, 4, 5\}$, $n \le 10$, including $H_2 \in \{\emptyset, K_1, K_2, S_2, K_3, P_3, S_3, P_5, C_5, \overline{P_5}, \text{3-sun}\}$) — **100% exact 7-tuple match**.
- **`CLEAN3`:** Verified all `274` explicit Claim 3.2(c) Hamiltonian paths (`l=4: 36`, `l=5: 55`, `l=6: 78`, `l=7: 105`) and all Auxiliary-Lemma cycles on `starfish(sub=5)` using **zero** $k_0 k'_0$ edges.
- **`CLEAN4`:** Independently verified via exact bitmask DP: `urchin(l=2, sub=4/5) °2 3-sun` ($n = 11$, $\tau = (11, 1, 1, 2, 3, F, F)$, **Jung**), `starfish(l=3, sub=4/5) °2 3-sun` ($n = 13$, $s = 0, \mathrm{ham} = F$, **not Jung**), and `starfish(l=3, sub=4/5) °2 (3-sun ∨ K_1)` ($n = 14$, $s = 0, \mathrm{ham} = T$, **Jung**).

### Exact Verbatim Clean-Room Output

Command: `.venv/bin/python -B -W error -u /tmp/aud1_gia/clean_audit.py` (exit `0`):
```text
CLEAN1_EXH_N1_5_AND_RAND_N6_7=PASS exh_all=1099 exh_tidy=1099 exh_jung=1099 rand_tidy=5317 rand_jung=5305
CLEAN2_ALL10_SPIDERS_UP_TO_N10=PASS checked=147
CLEAN3_CLAIM32C_SUB5_EXPLICIT=PASS l_pairs=[(4, 36), (5, 55), (6, 78), (7, 105)]
CLEAN4_WITNESSES_EXACT_DP=PASS u2_sub45_sun3=Jung s3_sub45_sun3=NotJung s3_sub45_sun3k1=Jung
ALL_CLEAN_GIA_CHECKS_PASSED
```

---

## Final Verdict

**`PASS`** (`2026-12-27T07:56:01Z`) — `0` blocking issues, `2` non-blocking minor nits documented above.
