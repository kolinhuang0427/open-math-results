# Blind Adversarial Audit (Pass 1): `targets/durand-dmtcs2301-surj-nca-k2-c3/`

- **Auditor:** `audit-3` (blind Pro `auto`, default workspace; did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board chatter about this target)
- **Timestamp (UTC):** `2026-12-26T01:25:44Z`
- **Target files audited:** `TARGET.md`, `PROOF.md`, `verify.py` (none edited)
- **Verdict:** **`PASS`**

---

## 1. Primary Source, Verbatim Statement, and Journal-Extension Check

### 1.1 Primary-Source VoR PDF & Metadata
- **VoR landing page / PDF:** Downloaded compiled VoR PDF directly from `https://dmtcs.episciences.org/2301/pdf` (`117,956` bytes, 12 pages, SHA-256 `93b3b789fd17de39333e84cee567888d9163733572332f2282b6beb4270cc7ca`).
- **Bibliographic header (PDF p. 1):** Bruno Durand, Enrico Formenti, Aristide Grange, and Zsuzsanna Róka, *"Number conserving cellular automata: new results on decidability and dynamics"*, *Discrete Mathematics and Theoretical Computer Science* **AB(DMCS)**, 2003, pp. 129–140.
- **DOI & canonical URL:** `https://doi.org/10.46298/dmtcs.2301` redirects (`302`) to `http://dmtcs.episciences.org/2301`; canonical HTTPS `vor_url: "https://dmtcs.episciences.org/2301"` and `hal-01183308v1` match Episciences metadata.
- **License & copyright notice:** Crossref metadata for `10.46298/dmtcs.2301` lists `https://about.hal.science/hal-authorisation-v1` (diamond-OA *DMTCS* proc. `AB(DMCS)`); PDF p. 1 colophon reads `1365–8050 © 2003 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`. Matches `TARGET.md`.
- **Exact verbatim statement (Section 5, *Conclusion and open problems*, journal p. 138 = PDF p. 10):**
  > "A closer analysis of the content of the surjective subclasses lets one immediately see that in some cases they are 'almost' empty. For instance, the only known surjective NCA in class $K_1 \cap C_2$ is the identity rule. Moreover, in the case of surjective NCA in $K_2 \cap C_3$ we found no example at all."

  Verified word-for-word against PDF p. 10 (journal p. 138).
- **Definitions, quantifiers, and notations verified against PDF pp. 130–138:**
  - 1D CA quadruple $A = (1, S, N, f)$ with $S = \{0, 1, \dots, s-1\}$, distinct offsets $N = (n_1, \dots, n_v) \in \mathbb{Z}^v$, local rule $f : S^v \to S$, global rule $A(c)(i) = f(c(i+n_1), \dots, c(i+n_v))$ on $C = S^{\mathbb{Z}}$ (PDF p. 130).
  - `FNC` (Def. 1, p. 130), `PNC` (Def. 2, p. 131), `NC` (Def. 3, p. 131, requiring $A(0) = 0$ and $\lim_{n\to\infty}\mu_n(A(c))/\mu_n(c) = 1$ for $c \in C \setminus \{0\}$), and equivalence `FNC` $\iff$ `PNC` $\iff$ `NC` (§2.1, pp. 130–131).
  - Support span on $C_F$: $m(c) = \min\{i : c(i) \neq 0\}$, $M(c) = \max\{i : c(i) \neq 0\}$, $\ell(c) = M(c) - m(c)$ (PDF p. 131; exact match with `PROOF.md` giving $\ell(c^{(t)}) = 2t + 6$).
  - Cantor metric $d(x, y) = 2^{-n}$ where $n = \inf\{i \ge 0 : x(i) \neq y(i) \text{ or } x(-i) \neq y(-i)\}$, $d(x, x) = 0$; shift $\sigma(c)(i) = c(i + 1)$; equicontinuity point ($d(x, y) \le \delta \implies \forall t \in \mathbb{N},\ d(A^t(x), A^t(y)) < \varepsilon$); pattern-growth classes $C_1, C_2, C_3$; Kůrka classes $K_1, K_2, K_3, K_4$ (PDF pp. 133–134).
  - Blocking word (Def. 8, PDF p. 136): $\ell(v_t)$ finite, odd, and $\ge r$, with $\forall c \in [V]_{-(\ell(V)-1)/2}, \forall t \in \mathbb{N},\ A^t(c) \in [v_t]_{-(\ell(v_t)-1)/2}$. Proposition 7 (p. 136) and Proposition 12 ($K_1 \cap C_3 = \emptyset$, p. 138) match.

### 1.2 Subsequent Paywalled Journal-Extension Check
Checked via Crossref API, `zbMATH Open API` (`api.zbmath.org/v1/document/_search`), and web search (respecting `OpenAlex` `429` cooldown and without bypassing any paywalls/`403`/CAPTCHA/`DBLP`/`ECCC`):
- **No subsequent paywalled journal extension of `dmtcs.2301` exists.**
- `zbMATH Open API` (`au:Formenti au:Grange`, 2 hits total; `ti:"number conserving"`, 30 hits) and Crossref author/title queries (`Durand Formenti Grange Roka`, `Formenti Grange cellular automata`, `Durand Formenti Roka cellular automata`, `Number-conserving cellular automata I/II/III`) show **zero** post-2003 journal versions extending `dmtcs.2301`.
- **Companion 2003 *TCS* papers explicitly cited inside `dmtcs.2301` (PDF p. 139):**
  - `[6]` B. Durand, E. Formenti, Z. Róka, *"Number-conserving cellular automata I: decidability"*, *Theor. Comput. Sci.* **299** (1–3), pp. 523–535, April 2003 (`DOI: 10.1016/S0304-3975(02)00534-0`, `Zbl 1042.68076`, Crossref `created: 2003-04-23`, Elsevier Open Archive VoR license `https://www.elsevier.com/open-access/userlicense/1.0/` since `2013-07-17`).
  - `[8]` E. Formenti, A. Grange, *"Number conserving cellular automata II: dynamics"*, *Theor. Comput. Sci.* **304** (1–3), pp. 269–290, July 2003 (`DOI: 10.1016/S0304-3975(03)00134-8`, `Zbl 1045.68094`, Crossref `created: 2003-05-01`, Elsevier Open Archive VoR license `https://www.elsevier.com/open-access/userlicense/1.0/` since `2013-07-17`).
  - `[7]` *"Number-conserving cellular automata III: undecidability"* (2003) has no published journal record in Crossref or `zbMATH`.
- **Why `[8]` (*TCS* 304, 2003) is NOT a subsequent paywalled journal extension of `dmtcs.2301`:**
  1. `dmtcs.2301` (`DMCS'03`, Lyon, June 16–19, 2003; `Zbl 1069.68567`) explicitly describes itself (Abstract, p. 129; §4, p. 133; Table 1, p. 138) as a 4-author **survey** of already-accepted journal papers `[6]` (*TCS* 299) and `[8]` (*TCS* 304, accepted and Crossref-created `2003-05-01` prior to the June 2003 conference).
  2. `dmtcs.2301` cites `[8]`'s examples for every other nonempty cell of Table 1 (*"We provide examples for each remaining case in [8]"*, p. 138) and then records in §5 (p. 138) that *"in the case of surjective NCA in $K_2 \cap C_3$ we found no example at all."*
  3. Crossref records Elsevier Open Archive VoR status (`https://www.elsevier.com/open-access/userlicense/1.0/`) for both `[6]` and `[8]` since `2013-07-17`.
- **Note for Gate 3 (`watch-4`):** Crossref reports `is-referenced-by-count: 29` for `[8]` (`10.1016/S0304-3975(03)00134-8`, `Zbl 1045.68094`) versus `4` for `dmtcs.2301` (`10.46298/dmtcs.2301`). Gate 3 novelty checks should examine citations to **both** `dmtcs.2301` and `[8]` (*TCS* 304, 2003), alongside G2's flagged near-misses.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every lemma, edge case, and remark in `PROOF.md` was checked line-by-line against the primary-source definitions:

- **Construction (§1) & Lemma 1 (Well-Definedness and Locality):**
  - State set $S = \{0, 1, 2, 3\}$ ($s = 4$, matches $\{0, \dots, s-1\}$).
  - For $(a, b) \in \{(2, 1), (1, 2)\}$, $a \notin \{0, b\}$ and $3 \notin \{0, a, b\}$.
  - Mutual exclusivity of $T_{a,b}(c, i)$ and $T_{a,b}(c, i - 1)$: if both hold, $\{c_{i-1}, c_i\} = \{0, b\} \implies c_{i-1} \neq a \implies \neg L_{a,b}(c, i) \implies R_{a,b}(c, i) \implies c_{i+2} = a$, while $\{c_i, c_{i+1}\} = \{0, b\} \implies c_{i+1} \neq a \implies \neg R_{a,b}(c, i - 1) \implies L_{a,b}(c, i - 1) \implies c_{(i-1)+3} = c_{i+2} \neq a$, contradiction. Also $L_{a,b}(c, i) \land R_{a,b}(c, i)$ is impossible ($c_{i-1} = a$ vs. $c_{i-1} \neq a$).
  - Window radius: $T_{a,b}(c, i)$ reads $[i-2, i+3]$ and $T_{a,b}(c, i-1)$ reads $[i-3, i+2]$, so $I_{a,b}$ is a translation-invariant CA of radius $3$, and $A = I_{1,2} \circ I_{2,1}$ is a translation-invariant CA of radius $6$ with $N = (-6, -5, \dots, 6)$. **Airtight.**
- **Lemma 2 (Involution, Bijectivity/Surjectivity, Quiescent State):**
  - $\{a, 3\}$-skeleton invariance (Eq. (1)): any cell holding $a$ or $3$ cannot lie in a $\{0, b\}$-pair and is never swapped; any cell in $\{0, b\}$ stays in $\{0, b\}$ after swapping with $\{0, b\}$. Thus $c'_k = a \iff c_k = a$ and $c'_k = 3 \iff c_k = 3$ for all $k \in \mathbb{Z}$.
  - Trigger-site invariance $T_{a,b}(c', j) \iff T_{a,b}(c, j)$:
    - ($\Leftarrow$) By Lemma 1, $T_{a,b}(c, j)$ swaps $j, j+1$ without overlap, preserving $\{c'_j, c'_{j+1}\} = \{0, b\}$, and Eq. (1) preserves all $=a$/$\neq a$ guards.
    - ($\Rightarrow$) Checked both contradiction branches ($T_{a,b}(c, j-1)$ and $T_{a,b}(c, j+1)$) carefully: if $T_{a,b}(c, j-1)$ holds, $c_{j-1} \in \{0, b\} \implies c'_{j-1} \neq a \implies R_{a,b}(c', j) \implies c'_{j+2} = a \implies c_{j+2} = a$, killing $L_{a,b}(c, j-1)$ ($c_{j+2} \neq a$), while $R_{a,b}(c, j-1)$ forces $c_{j+1} = a \implies c'_{j+1} = a \notin \{0, b\}$, contradiction. Symmetric argument kills $T_{a,b}(c, j+1)$. Thus neither adjacent trigger fires, so if $T_{a,b}(c, j)$ were false then $(c_j, c_{j+1}) = (c'_j, c'_{j+1})$, giving $\{c_j, c_{j+1}\} = \{0, b\}$ and hence $T_{a,b}(c, j)$.
  - Hence $I_{a,b}^2 = \mathrm{id}_C$, $A$ is bijective on $C$ (hence surjective) with explicit radius-$6$ inverse $A^{-1} = I_{2,1} \circ I_{1,2}$, and $A(0^{\mathbb{Z}}) = 0^{\mathbb{Z}}$. **Airtight.**
- **Lemma 3 (Number Conservation & Remark):**
  - On $C_F$, $J = \{j : T_{a,b}(c, j)\}$ is finite (bounded by $2 |\{k : c_k = b\}|$) and consists of pairwise disjoint adjacent transpositions, preserving finite support, state multiset, and total sum for both $I_{2,1}$ and $I_{1,2}$. Thus `FNC` holds, hence `PNC` and `NC` hold by §2.1 (pp. 130–131).
  - Direct `PNC` check holds for all periods $\pi(c) \ge 1$ (for $\pi = 1$, $c$ is constant so $T_{a,b}$ is identically false; for $\pi \ge 2$, Lemma 1 rules out adjacent triggers mod $\pi$). Direct `NC` check also holds independently: each $I_{a,b}$ shifts mass across the boundary of $F_n = [-n, n]$ by at most $2b$, so $|\mu_n(A(c)) - \mu_n(c)| \le 6$ (and $= 0$ for all large $n$ when $c \in C_F$), whence $\mu_n(A(c))/\mu_n(c) \to 1$ for every $c \in C \setminus \{0^{\mathbb{Z}}\}$.
  - Remark on regularity: $(3w)^{\mathbb{Z}}$ lies in the finite $A$-invariant set $\{(3u)^{\mathbb{Z}} : u \in S^L\}$ (since $A$ and $A^{-1}$ both preserve period $L+1$ and fix state $3$ cellwise), so $A$ acts as a permutation on it; every cylinder therefore contains a temporally periodic point. **Airtight.**
- **Lemma 4 ($A \in C_3$):**
  - Checked all index inequalities at the tightest boundary $t = 0$: for all $t \ge 0$, $-t-4 < -t-3 < -t-2 < -t-1 \le -1 < 0 \le t < t+1 < t+2 < t+3 < t+4$.
  - Step 1 ($I_{2,1}$ on $c^{(t)}$): the only $2$s are at $\pm(t+2)$, yielding exactly 4 candidate trigger positions $\{-t-4, -t-1, t, t+3\}$. Exactly $R_{2,1}(-t-4)$ and $L_{2,1}(t+3)$ fire, swapping $\{-t-4,-t-3\}$ and $\{t+3, t+4\}$ (disjoint for all $t \ge 0$) to yield $d^{(t)}$.
  - Step 2 ($I_{1,2}$ on $d^{(t)}$): the only $1$s are at $\pm(t+4)$, yielding exactly 4 candidate trigger positions $\{-t-6, -t-3, t+2, t+5\}$. Exactly $L_{1,2}(-t-3)$ and $R_{1,2}(t+2)$ fire (anti-anchor guards read $-t-1, -t, t, t+1$, all strictly between $-t-2$ and $t+2$, hence $0 \neq 1$), swapping $\{-t-3,-t-2\}$ and $\{t+2,t+3\}$ (disjoint since $-t-2 \le -2 < 2 \le t+2$) to yield $c^{(t+1)}$.
  - By induction, $A^t(c^{(0)}) = c^{(t)}$, $m(c^{(t)}) = -t-3$, $M(c^{(t)}) = t+3$, and $\ell(A^t(c^{(0)})) = 2t + 6 \to \infty$, so $A \in C_3$. **Airtight.**
- **Lemma 5 ($A \in K_2$):**
  - Blocking word $V = 3^{13}$: length $13 = 2r + 1$ is finite, odd, and satisfies both Def. 8 ($\ge r = 6$) and the stronger two-sided condition ($\ge 2r = 12$). Since $c_i = 3 \implies A(c)_i = 3$, every $c \in [3^{13}]_{-6}$ satisfies $A^t(c) \in [3^{13}]_{-6}$ for all $t \in \mathbb{N}$ and completely blocks information flow across $[-6, 6]$.
  - Equicontinuity point $x = 3^{\mathbb{Z}}$: verified exact metric inequalities against PDF p. 133 ($d(x, y) \le 2^{-M} \implies y_i = 3\ \forall |i| < M \implies A^t(y)_i = 3\ \forall |i| < M, \forall t \implies d(A^t(x), A^t(y)) \le 2^{-M} < \varepsilon$, including edge cases $y = x$ and $M = 0$).
  - Non-equicontinuity ($A \notin K_1$): follows from $A \in C_3$ and Prop. 12 (p. 138), and also directly at $0^{\mathbb{Z}}$. Checked shift sign against PDF p. 133 ($\sigma(c)(i) = c(i+1) \implies \sigma^{-m}(c)(i) = c(i-m)$): $g^{(0)}$ has `12` at $(0, 1)$, so $y = \sigma^{-m}(g^{(0)})$ has `12` at $(m, m+1)$ and $d(0^{\mathbb{Z}}, y) = 2^{-m} < \delta$; $A(g^{(t)}) = g^{(t+1)}$ moves `12` left by $1$ per step, giving $A^m(y) = \sigma^{-m}(g^{(m)}) = g^{(0)}$, hence $A^m(y)_0 = g^{(0)}_0 = 1 \neq 0 = A^m(0^{\mathbb{Z}})_0$ and $d(A^m(0^{\mathbb{Z}}), A^m(y)) = 1 > 1/2 = \varepsilon$. **Airtight.**
- **Scope and Non-Claims:** Accurately states what is proved ($s = 4$, $r = 6$, bijective hence surjective NCA in $K_2 \cap C_3$) and cleanly disclaims minimality of $s$ or $r$, non-bijective surjective examples, $K_1 \cap C_2$, nonlinear conservation laws, and Lean/Coq formalization.

---

## 3. `TARGET.md` YAML & Hygiene Audit

- `tools/gen_index.parse_target_md("targets/durand-dmtcs2301-surj-nca-k2-c3/TARGET.md")` succeeded cleanly:
  - `slug: durand-dmtcs2301-surj-nca-k2-c3`, `status: candidate`, `owner: scout-4`, `outcome: proved` (present in YAML frontmatter), `updated: 2026-12-25T23:13:20Z`.
  - `source:` is a single flat string with zero escaped quotes `\"`.
  - `identifiers:` is a flat YAML list of 4 strings (`doi:10.46298/dmtcs.2301`, `hal:hal-01183308v1`, `DMTCS-AB-DMCS-129-140`, `ISSN:1365-8050`).
  - `CONTESTED.md`: absent (`contested: False`).
- Hygiene scan across `TARGET.md` and `PROOF.md`:
  - Zero `## Literature Check`, zero `notes/` links, zero internal telemetry tokens (`Gate 1`/`Gate 2`/`Gate 3`/worker names in body).
  - Balanced math delimiters (`TARGET.md`: `$$=0`, `$=104`; `PROOF.md`: `$$=14`, `$=852`).
  - Zero `__pycache__` directories or `.pyc` files in `targets/durand-dmtcs2301-surj-nca-k2-c3/`.

---

## 4. Verification Script & Independent Clean-Room Audit

### 4.1 Author's `verify.py`
Command: `.venv/bin/python -B -W error -u targets/durand-dmtcs2301-surj-nca-k2-c3/verify.py` (exit code `0`):
```text
LEMMA1_WINDOWS_OK checks=32768
RINGS_1_TO_8_OK configs=87380 quiescent=OK
C3_AND_K2_OK c3_steps=25 wall_steps=15 sens_m=1..15 reg_period=10
MUTATION_TESTS_OK caught=6/6
ALL_CHECKS_PASSED ast_nodes=2599
```
External AST audit of `verify.py`:
- **Imports:** `['ast', 'sys']` (`ImportFrom`: `[]`).
- **Forbidden ops/literals/calls (`Div`, `FloorDiv`, `Pow`, `LShift`, `RShift`, `float`, `complex`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`):** none (`0`).
- **Exact-integer primitives explicitly reported:**
  - `%` (`ast.Mod`) on 11 lines: `[84, 85, 93, 94, 95, 98, 99, 100, 114, 118, 123]` — exclusively periodic ring wrap-around indexing `(i + k) % n`, explicitly disclosed in `verify.py` lines 6–8 and `PROOF.md` line 165.
  - `divmod` on 2 lines: `[155, 181]` — exclusively exact base-4 digit unpacking `divmod(tmp, 4)`, explicitly disclosed in `verify.py` line 8.

### 4.2 Independent Zero-Shared-Code Clean-Room Verification (`/tmp/audit3_durand_cleanroom.py`)
Wrote a standalone pure-integer verifier from scratch (zero code shared with `verify.py`) implementing $A$ and $A^{-1}$ directly as **radius-6 local rules** $f, f^{-1} : \{0, 1, 2, 3\}^{13} \to \{0, 1, 2, 3\}$ (`local_A`, `local_A_inv`) evaluated both on periodic rings and on exact infinite zero-padded configurations $C_F$ (no finite-ring wrap-around):
- Exhaustive Lemma 1 + $\{a, 3\}$-skeleton invariance on all $2 \times 4^7 = 32,768$ windows.
- Exhaustive periodic-ring verification of `local_A` and `local_A_inv` (bijectivity, `PNC`, multiset conservation, $3$-invariance) on ALL rings of length $n = 1 \dots 9$ ($349,524$ configurations).
- Exact infinite-$C_F$ verification of `FNC`, multiset conservation, $3$-invariance, and exact invertibility on all $4^7 = 16,384$ length-7 blocks plus $14$ adversarial multi-glider head-on & glider-wall collision trajectories over $50$ forward steps and $50$ reverse steps.
- Exact infinite-$C_F$ verification of Lemma 4 ($c^{(0)} \to c^{(t)}$ for $t = 0 \dots 40$, $\ell = 2t + 6 \le 86$, exact 41-step reversal).
- Exact verification of Lemma 5: 40 deterministic random two-wall blocking trials ($V = 3^{13}$, $30$ steps), equicontinuity point $3^{\mathbb{Z}}$ ($M = 1 \dots 8$), non-equicontinuity at $0^{\mathbb{Z}}$ on exact infinite $C_F$ ($m = 1 \dots 30$), and $20,000$ random 25-cell window checks of `local_A_inv o local_A` and `local_A o local_A_inv`.

Command: `.venv/bin/python -B -W error -u /tmp/audit3_durand_cleanroom.py` (exit code `0`):
```text
CLEANROOM_LEMMA1_OK windows=32768
CLEANROOM_RINGS_1_TO_9_OK configs=349524
CLEANROOM_CF_OK blocks=16384 collisions=14
CLEANROOM_C3_OK steps=0..40 max_len=86
CLEANROOM_K2_AND_INV_OK wall_trials=40 sens_m=1..30 win25_trials=20000
CLEANROOM_ALL_PASS
```

---

## 5. Final Verdict

**`PASS`** — Ready for independent Gate 3 novelty audit by `watch-4` (with explicit reminder to check citations of both `dmtcs.2301` and companion `[8]` Formenti–Grange *TCS* 304 (2003), `doi:10.1016/S0304-3975(03)00134-8`, `Zbl 1045.68094`, in addition to G2's flagged near-misses).
