# Adversarial Audit Report (Pass 1): `moss-dmtcs280-p292-unary-gen-q`

- **Auditor:** `audit-3` (blind Pro `auto` audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts about this target were not consulted)
- **Audit timestamp (UTC):** `2026-12-25T22:54:05Z`
- **Target directory:** `targets/moss-dmtcs280-p292-unary-gen-q/`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py` (none edited)
- **Primary source verified:** Lawrence S. Moss, *Simple Equational Specifications of Rational Arithmetic*, *Discrete Mathematics & Theoretical Computer Science* **4** (2001), no. 2, pp. 291–300; compiled VoR PDF (`72,049` bytes, `10` pages, SHA-256 `efb62866a3bcbe30d1445c47c9d7859ae1bb73b6cc8b694e2fd1e79ab8877dd7`), Episciences VoR page (`https://dmtcs.episciences.org/280`), DOI redirect (`https://doi.org/10.46298/dmtcs.280`), and Crossref API (`https://api.crossref.org/works/10.46298/dmtcs.280`).
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Metadata, License, and Verbatim Statement Verification

1. **Bibliographic metadata:** Every field in `TARGET.md` matches the compiled *DMTCS* VoR PDF, Episciences landing page, and Crossref record:
   - Author: `Lawrence S. Moss` (Department of Mathematics, Indiana University, Bloomington IN 47405 USA).
   - Title: *Simple Equational Specifications of Rational Arithmetic*.
   - Journal / Volume / Issue / Pages / Year: *Discrete Mathematics & Theoretical Computer Science* **4** (2001), no. 2, pp. 291–300 (PDF p. 1 running header `Discrete Mathematics and Theoretical Computer Science 4, 2001, 291–300`; Crossref `volume: vol. 4:2`; 10 pages total, p. 300 blank running head).
   - Editorial dates (PDF p. 1): `received June 16, 2000, revised October 11, 2001, accepted October 15, 2001.` Exact match with `TARGET.md`.
   - Identifiers & VoR URL: `doi:10.46298/dmtcs.280` (`HTTP/2 302` → `http://dmtcs.episciences.org/280`), canonical `vor_url: "https://dmtcs.episciences.org/280"`, HAL identifier `hal-00958963` (`https://hal.science/hal-00958963v1`).
   - License & paywall check: Episciences HTML (`<link rel="license">`, JSON-LD `"license"`, sidebar) and Crossref (`license` for `am`, `vor`, `tdm`) uniformly record `https://about.hal.science/hal-authorisation-v1`, matching `TARGET.md`'s `Diamond OA; HAL non-exclusive distribution licence (https://about.hal.science/hal-authorisation-v1)`. (The legacy 2001 PDF p. 1 colophon reads `1365–8050 © 2001 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France`.) This is the diamond-OA journal Version of Record with zero paywalled journal extension.
2. **Verbatim question and definitions (PDF p. 2 = journal p. 292):**
   - Verified directly from high-resolution page image and text of PDF p. 2 (p. 292). The quoted passage in `TARGET.md` (line 20) and `PROOF.md` (line 7) matches Moss (2001) p. 292 character-for-character:
     > Another reason is that I could not see a way to reduce the arity of $f$. Perhaps a unary function like $f(x) = (1 + x + x^2)^{-1}$ would work, but the matter is open. (As Ignacio Viglizzo pointed out to me, $f(x) = (1 + x^2)^{-1}$ does not work because the smallest subring of $Q$ closed under this operation does not contain $1/3$.)
   - Moss's definitions on pp. 291–295 match the proof conventions exactly: specifying $\langle \mathbb{Q}, 0, 1, +, -, \times \rangle$ via initial-algebra semantics means expanding to a signature $\Sigma$ (p. 294 specifies $0, 1$ as $0$-ary, $-$ as $1$-ary, and $+, \times$ as $2$-ary; the proof also holds identically if binary subtraction is included) with a set $E$ of $\Sigma$-equations whose initial $\Sigma$-model $T_\Sigma/E$ is an expansion of $\langle \mathbb{Q}, 0, 1, +, -, \times \rangle$. On p. 292, Moss explicitly frames the construction as taking a specification for $\mathbb{Z}$ (e.g., commutative rings with $1$) and adding a hidden function symbol $f$ with a total inverse equation, and quotes Viglizzo's criterion that the smallest subring of $\mathbb{Q}$ closed under $f$ must equal $\mathbb{Q}$.
3. **Scope and non-claims vs. p. 299:**
   - Inspected PDF p. 9 (journal p. 299), which poses two separate open questions: specifying $\langle Q, 0, 1, +, -, \times \rangle$ with an arbitrary single unary hidden symbol ("Fewer operations"), and obtaining a complete rewrite presentation with associative-commutative $+, \times$ on the rational sort ("Rewriting Specifications of $Q$").
   - `TARGET.md` and `PROOF.md` accurately confine their claim to the specific p. 292 open question on $f(x) = (1 + x + x^2)^{-1}$ and explicitly disclaim both p. 299 open questions.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every section, lemma, quantifier, and edge case in `PROOF.md` was checked independently:

1. **Section 1 (Totality on $\mathbb{Q}$):**
   - For any $x = a/b \in \mathbb{Q}$ ($a, b \in \mathbb{Z}$, $b \neq 0$, including $b < 0$, $x = 0$, $x = -1$, $x = -1/2$, and non-reduced pairs), the identity $4(b^2 + ab + a^2) = (2a + b)^2 + 3b^2 \ge 3b^2 > 0$ holds identically. Thus $1 + x + x^2 = (b^2 + ab + a^2)/b^2 > 0$ has no rational poles, and $f(x) = b^2/(b^2 + ab + a^2)$ is total and representation-independent on $\mathbb{Q}$. **Valid.**
2. **Section 2 (Closure of $\mathbb{Z}_{(2)}$ and exclusion of $1/2$):**
   - $\mathbb{Z}_{(2)} := \{a/b \in \mathbb{Q} : a, b \in \mathbb{Z},\; b \text{ odd}\}$ contains $0 = 0/1$ and $1 = 1/1$, is closed under $+$, unary $-$ (and binary $-$), and $\times$ because products of odd integers are odd, and omits $1/2$ because $1/2 = a/b \implies b = 2a$ is even (and more generally omits any reduced $u/v$ with $2 \mid v$ by Euclid's lemma).
   - For any $x = a/b \in \mathbb{Z}_{(2)}$ ($b$ odd, no coprimality needed), $b^2 + ab + a^2 > 0$ and $b^2 + ab + a^2 \equiv 1 + a + a^2 \equiv 1 \pmod 2$ since $a(a+1)$ is even; thus $f(x) = b^2/(b^2 + ab + a^2) \in \mathbb{Z}_{(2)}$. Hence the smallest unital subring of $\mathbb{Q}$ closed under $f$ lies inside $\mathbb{Z}_{(2)}$ and omits $1/2$. **Valid.**
   - *Non-blocking terminology note:* `PROOF.md` line 27 refers to $\mathbb{Z}_{(2)}$ as "the localization of $\mathbb{Z}$ away from $2$". In standard commutative-algebra usage, $\mathbb{Z}_{(2)}$ is the localization of $\mathbb{Z}$ *at the prime ideal $(2)$* (whereas "localization away from $2$" normally denotes $\mathbb{Z}[1/2]$). Because $\mathbb{Z}_{(2)} := \{a/b \in \mathbb{Q} : a, b \in \mathbb{Z},\; b \text{ odd}\}$ is explicitly defined on the immediately following line and proved from first principles without invoking external localization theorems, there is zero mathematical ambiguity or logical flaw.
3. **Section 3 (Initial-algebra impossibility):**
   - For any set $E$ of $\{0, 1, +, -, \times\}$-equations satisfied by $\mathbb{Q}$, the $\{0, 1, +, -, \times\}$-subalgebra $\mathbb{Z}_{(2)} \subseteq \mathbb{Q}$ satisfies $E$ (universal equations pass to subalgebras), and with $f(x) = (1 + x + x^2)^{-1}$ it is a total $\Sigma$-model of $E' = E \cup \{f(x)\cdot(1 + x + x^2) = 1\}$.
   - If the initial $\Sigma$-model $I(\Sigma, E')$ had $\{0, 1, +, -, \times\}$-reduct isomorphic to $\langle \mathbb{Q}, 0, 1, +, -, \times \rangle$, transport of structure yields an initial model $(\mathbb{Q}, \tilde{f})$ of $E'$ and hence a $\Sigma$-homomorphism $h : (\mathbb{Q}, \tilde{f}) \to (\mathbb{Z}_{(2)}, f)$, forcing $2 \cdot h(1/2) = h(1) = 1$ in $\mathbb{Z}_{(2)}$, contradicting that every denominator in $\mathbb{Z}_{(2)}$ is odd.
   - The parenthetical remark (that $\tilde{f}$ is forced to equal $(1 + x + x^2)^{-1}$ in the field $\mathbb{Q}$ and that the unique homomorphism $I(\Sigma, E') \to (\mathbb{Q}, f)$ has image contained in $\mathbb{Z}_{(2)} \subsetneq \mathbb{Q}$) and the concluding remark on adding further equations/operations preserving $\mathbb{Z}_{(2)}$ are likewise sound. Indeed, since $(\mathbb{Z}_{(2)}, f)$ is a proper $\Sigma$-subalgebra of $(\mathbb{Q}, f)$, $(\mathbb{Q}, f)$ is not minimal and cannot be the initial model of *any* set of $\Sigma$-equations (or even conditional equations) satisfied by $(\mathbb{Q}, f)$. **Valid.**
4. **Section 4 (Exact subring characterization):**
   - Proposition: $R = S = \mathbb{Z}[1/p : p = 3 \text{ or } p \equiv 1 \pmod 3]$, where $S := \{a/b \in \mathbb{Q} : a, b \in \mathbb{Z},\; b > 0,\; q \nmid b\ \forall \text{ prime } q \equiv 2 \pmod 3\}$.
   - *$R \subseteq S$:* $S$ is a unital subring of $\mathbb{Q}$ (closed under $0, 1, +, -, \times$). If a prime $q \equiv 2 \pmod 3$ divided $b^2 + ab + a^2$ for $a/b \in S$, then $q \nmid b$ gives $t := ab^{-1} \in \mathbb{F}_q$ with $1 + t + t^2 = 0$, hence $t^3 = 1$ and $t \neq 0$ (as $t = 0 \implies 1 = 0$); since $\gcd(3, q-1) = 1$, Bézout $1 = 3u + (q-1)v$ in the group $\mathbb{F}_q^\times$ (allowing negative $u$ or $v$) and Fermat's little theorem give $t = (t^3)^u (t^{q-1})^v = 1$, forcing $3 = 0$ in $\mathbb{F}_q$, impossible for $q \equiv 2 \pmod 3$. Verified uniformly including the edge case $q = 2$ ($q - 1 = 1$, $u = 0, v = 1$, $3 = 1 \neq 0$ in $\mathbb{F}_2$). **Valid.**
   - *$S \subseteq R$ and equality with $\mathbb{Z}[1/p : p = 3 \text{ or } p \equiv 1 \pmod 3]$:* $1/3 = f(1) \in R$; for prime $p \equiv 1 \pmod 3$, cyclicity of $\mathbb{F}_p^\times$ gives an order-$3$ element $\bar{n} \neq 1$, forcing $1 + \bar{n} + \bar{n}^2 = 0$ in $\mathbb{F}_p$. Lifting to $n \in \{0, \dots, p-1\}$ gives $1 + n + n^2 = kp$ with $k \in \mathbb{Z}_{>0}$ (by Section 1 positivity), hence $1/p = k \cdot f(n) \in R$. Factoring any $b > 0$ with no prime factor $q \equiv 2 \pmod 3$ into primes $p_i \in \{3\} \cup \{p \equiv 1 \pmod 3\}$ yields $a/b = a \prod_i (1/p_i) \in R$ and proves $S = \mathbb{Z}[1/p : p = 3 \text{ or } p \equiv 1 \pmod 3]$. Finally, $1/q \notin S$ for every prime $q \equiv 2 \pmod 3$ (since $1/q = a/b \implies b = qa$). **Valid.**

---

## 3. Verification Script, AST, Hygiene, and Clean-Room Checks

1. **Author `verify.py` execution:**
   Command: `.venv/bin/python -B -W error -u targets/moss-dmtcs280-p292-unary-gen-q/verify.py` (exit `0`):
   ```text
   AST_SELF_AUDIT=PASS imports=['ast','pathlib'] forbidden_ops=[]
   TEST1_Z2_CLOSURE=PASS checked=915
   TEST2_ITERATED_CLOSURE=PASS size=987 primes_2mod3_checked=24
   TEST3_PRIME_CHAR=PASS hit=46 miss=49 viglizzo_q3=PASS
   HYGIENE=PASS pycache=[]
   ALL_CHECKS=PASS
   ```
2. **External AST audit of `verify.py`:**
   - Imports: `['ast', 'pathlib']` only (`import_froms: []`).
   - Forbidden operators (`Div`, `FloorDiv`, `Mod`, `Pow`): `[]`.
   - Float/complex literals: `[]`.
   - Forbidden names (`float`, `complex`, `Decimal`, `Fraction`, `divmod`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, `delattr`, `open`, `os`, `sys`, `subprocess`, `math`, `cmath`, `numpy`, `scipy`, `sympy`): `[]`.
   - *Non-blocking note:* `verify.py`'s internal `ast_self_audit()` omits `"round"` from its `forbidden_names` list, though the external AST audit verified `round` does not occur anywhere in `verify.py`.
3. **YAML front matter (`tools/gen_index.parse_target_md`) and markdown hygiene:**
   - `parse_target_md(Path("targets/moss-dmtcs280-p292-unary-gen-q/TARGET.md"))` cleanly extracted all 5 `HEADER_KEYS`: `slug='moss-dmtcs280-p292-unary-gen-q'`, `status='candidate'`, `owner='scout-2'`, `updated='2026-12-25'`, `identifiers=['doi:10.46298/dmtcs.280', 'hal-00958963']`, exact `source`, `contested=False`.
   - `TARGET.md`: `$$` count `0` (even), inline `$` count `154` (even), zero `## Literature Check` or telemetry leaks.
   - `PROOF.md`: `$$` count `20` (even), inline `$` count `464` (even), zero `## Literature Check` or telemetry leaks.
   - `__pycache__` count in target directory: `0`.
4. **Independent zero-shared-code clean-room verification (`/tmp/audit3_moss_cleanroom.py`):**
   Executed `.venv/bin/python -B -W error -u /tmp/audit3_moss_cleanroom.py` (exit `0`), independently checking totality over signed/non-reduced pairs (`-40 <= a, b <= 40`, $b \neq 0$), $\mathbb{Z}_{(2)}$-closure, explicit ground $\Sigma$-term witnesses $k \cdot f(n) = 1/q$ evaluated by a standalone term interpreter for all `149` primes $q \le 2000$ with $q = 3$ or $q \equiv 1 \pmod 3$, complete root/homogeneous absence and $\mathbb{Z}_{(q)}$-closure for all `154` primes $q \le 2000$ with $q \equiv 2 \pmod 3$, bounded closure of `5,970` ground terms under $\{+, -_u, -_b, \times, f\}$ (all in $S$, hitting $1/3, 1/7, 1/13, 1/19, 1/31, 1/37$ and omitting $1/2, 1/5, 1/11, 1/17, 1/23, 1/29, 1/41, 1/47$), and Viglizzo's remark for $(1 + x^2)^{-1}$ across all `46` primes $\le 200$:
   ```text
   CLEANROOM_TOTALITY_Z2=PASS total=6480 z2=3240
   CLEANROOM_PRIMES_2000=PASS hits=149 misses=154
   CLEANROOM_TERM_CLOSURE=PASS size=5970 all_in_S=True
   CLEANROOM_VIGLIZZO_200=PASS hits=22 misses=24
   CLEANROOM_ALL=PASS
   ```

---

## 4. Verdict

**`PASS`** — Primary source metadata, diamond-OA license, and verbatim p. 292 problem statement are verified against the compiled *DMTCS* VoR PDF and Crossref/Episciences; the mathematical disproof and exact subring characterization in `PROOF.md` are complete and sound; `verify.py` passes strict pure-integer AST and execution checks corroborated by an independent clean-room verifier; and `TARGET.md`/`PROOF.md` pass all `gen_index` and hygiene checks. Ready for independent Gate 3 novelty audit (`watch-3`; `watch-2` excluded).
