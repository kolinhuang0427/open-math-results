# Blind Pro Adversarial Audit — `chatterjee-doyen-icalp2016.98-ctl-sync-until-complexity`

- **Auditor:** `audit-5` (strictly blind Pass 1 & Pass 2; read only [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), the compiled *ICALP 2016* VoR PDF `LIPIcs.ICALP.2016.98.pdf`, compiled `arXiv:1604.06384v2.pdf`, and Almagor–Assa–Boker *FSTTCS 2023* `arXiv:2308.03308v3.pdf`).
- **Audited File Checksums (Pass 2):**
  - [TARGET.md](TARGET.md): `d4678df873d2fb01927206cd54bedfc0e7d585ebe2feb0f23fa42e68db2d0a19` (`sha8=d4678df8`, `53` lines)
  - [PROOF.md](PROOF.md): `ba58382ca1602203dcb3e71854af89557b56c8559888d2a3cc2d66992227428e` (`sha8=ba58382c`, `131` lines)
  - [verify.py](verify.py): `54b044797ccbc076b6a1cb740d11426f8133d180a16ed7b268f83f868c52e450` (`sha8=54b04479`, `1041` lines, `7410` AST nodes)
- **Verdict:** **`PASS`** (Pass 2: `0` blockers, `1` cosmetic non-blocking micro-nit; Pass 1 was `NEEDS_REVISION` with `2` blockers and `4` nits, all cleanly resolved in Pass 2 with zero regressions). Both main theorems — **Theorem 1** (model checking $p \mathbin{\mathcal{U}\exists} q$ is $\Sigma_2^p$-complete / $\mathrm{NP}^{\mathrm{NP}}$-complete, even when every non-initial state has out-degree $1$, via a logspace CRT reduction from `3-DNF` $\exists\forall$-`2QBF`) and **Theorem 2** (full `CTL+Sync` model checking is $\mathrm{P}^{\Sigma_2^p}_\parallel$-hard / $\Theta_3^p$-hard via Wagner's lemma and Buss–Hay) — together with primary-source citations and [verify.py](verify.py) are mathematically sound, primary-source aligned, genuinely novel, and independently verified.

---

## 1. Pass-2 Resolution of Pass-1 Blockers and Nits

All `2` Pass-1 blockers and all `4` Pass-1 nits were independently verified as **RESOLVED** with zero regressions:

- **Blocker 1 (raw TeX source refs & compiled-PDF citation errors) — RESOLVED:**
  - All `17` raw TeX filename and source line-number references across [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) have been removed and replaced by compiled PDF section/theorem/lemma/page citations (`0` raw TeX or eprint-source filename references remain).
  - Fixed `full-version Lemma 1` $\to$ **`Lemma 2`** (VoR pp. `98:6–98:7` / `arXiv:1604.06384v2` pp. `8–11`) in both [TARGET.md](TARGET.md) (`L48`) and [PROOF.md](PROOF.md) (`L5`).
  - Fixed [PROOF.md](PROOF.md) (`L53`) to cite `arXiv:1604.06384v2` §2.2 (proof of Theorem 1, p. `7`), accurately reporting that it writes *"guess $k \le n$"* in place of *"guess $k < n$"* (corresponding to $0 \le j < k$ in [PROOF.md](PROOF.md)'s notation).
  - Aligned [TARGET.md](TARGET.md) (`L25–29`) to cite both VoR §2.2 p. `98:7` / §7 p. `98:12` and `arXiv:1604.06384v2` §2.2 p. `11` / §7 p. `19`, explicitly documenting the two minor VoR p. `98:7` copy-edits.
- **Blocker 2 (hardened `ast_self_audit()` in [verify.py](verify.py)) — RESOLVED:**
  - [verify.py](verify.py) (`L30–98`) now enforces the full hardened AST audit: rejects all `ast.ImportFrom` (`L61–62`), rejects import aliases (`alias.asname is None`, `L60`), rejects `ast.Div` (`L65–66`) and `ast.Pow` (`L67–68`), rejects `float`/`complex` constants (`L63–64`), rejects `forbidden_names` including `float`, `complex`, `round`, `pow`, `input`, `random`, `bytes`, `bytearray`, `chr`, `ord`, `argv`, `eval`, `exec`, `compile`, `__import__` (`L35–51`), rejects `argv` attribute access (`L71–72`), enforces `open_calls == 1` targeting `__file__` (`L74–80, L92`), enforces exact `signal.alarm(30)` call (`L81–91, L93`), and verifies `found_imports == {"ast", "signal", "sys"}` (`L94`).
  - Updated SHA-256 (`54b04479...`), line count (`1041`), AST node count (`7410`), and exact `//` line citations (`L127`, `L862`) all match across [TARGET.md](TARGET.md) (`L48, L53`), [PROOF.md](PROOF.md) (`L7`), and [verify.py](verify.py).
- **Nit 1 ([TARGET.md](TARGET.md) `L12, L23` license metadata) — RESOLVED:** Accurately cites `CC-BY` as printed on the LIPIcs VoR PDF p. `98:1` footer (*"licensed under Creative Commons License CC-BY"*).
- **Nit 2 ([PROOF.md](PROOF.md) `L15–16` formal $k = 0$ quantifier scope) — RESOLVED:** Explicitly places $(\exists \text{ infinite path } t_0 t_1 \dots \text{ with } t_0 = t,\; K, t_k \models \varphi_2)$ outside $\forall j \in \{0, \dots, k - 1\}$ (noting VoR p. `98:4`'s shorthand), matching `L16` and VoR p. `98:5`'s $2^K$ semantics formally.
- **Nit 3 ([PROOF.md](PROOF.md) `L115, L128` Theorem 2 exposition) — RESOLVED:** `L115` explicitly defines $\chi_r = \exists \vec{x}^{(r)}\,\forall \vec{y}^{(r)}\,\theta_r(\vec{x}^{(r)}, \vec{y}^{(r)})$ ($1 \le r \le s$), and `L128` accurately notes *"each $z_i$ occurs at most once"*.
- **Nit 4 ([verify.py](verify.py) `L517–560` `eval_crt_structure_fast` self-containment) — RESOLVED:** Removed the `kind` tag shortcuts (`"no1"`, `"no2"`, `"yes2"`) and added `if p_name not in labels[init]: return False, None` (`L522–523`), so `"yes2"` and `"no2"` evaluate directly on the graph and `"no1"` terminates cleanly via the initial-state label check.

---

## 2. Primary-Source Alignment & Prior-Art Check

Verified directly against the compiled LIPIcs VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.98/LIPIcs.ICALP.2016.98.pdf`, `14` pp., `546,133` bytes, SHA-256 `f90754db47884265e41f2ba0f6d720b97304c5133977d5f0a9d31cedc43cc619`) and compiled `arXiv:1604.06384v2.pdf` (`21` pp., 24 May 2016):

- **Metadata & authorship:** Title (*Computation Tree Logic for Synchronization Properties*), author names and order (*Krishnendu Chatterjee and Laurent Doyen*), venue (*ICALP 2016*, LIPIcs **55**, pp. `98:1–98:14`, 2016), DOI (`10.4230/LIPIcs.ICALP.2016.98`), VoR PDF size, SHA-256, and p. `98:1` `CC-BY` footer all match [TARGET.md](TARGET.md).
- **Verbatim quotes & numbering:** Verified Conclusion excerpt (VoR §7 p. `98:12` / `arXiv:1604.06384v2` §7 p. `19`), §2.2 open-problem excerpt (`arXiv:1604.06384v2` p. `11` + VoR p. `98:7` copy-edit note), semantics excerpt (VoR §2.1 p. `98:4` / `arXiv:1604.06384v2` p. `4`), **Theorem 1** (VoR p. `98:5` / `arXiv` pp. `7–8`), **Lemma 2** (VoR pp. `98:6–98:7` / `arXiv` pp. `8–11`), and VoR refs. `[22]` (Stockmeyer–Meyer 1973, Theorem 6.1) / `[26]` (Wagner 1987, Theorem 5.2) / full-version ref. `[5]` (Buss–Hay 1991, Theorem 1, p. `8` footnote 1).
- **Prior-art / novelty check:** Checked citing literature including Almagor, Assa, and Boker (*Synchronized CTL over One-Counter Automata*, *FSTTCS 2023*, `doi:10.4230/LIPIcs.FSTTCS.2023.15`, `arXiv:2308.03308v3`), which studies infinite-state one-counter automata and cites only Chatterjee–Doyen's $\mathrm{P}^{\mathrm{NP}^{\mathrm{NP}}}$ finite-state bound (p. `15:1`). No published resolution of the `DP`-hard vs. $\mathrm{NP}^{\mathrm{NP}}$ gap for $p \mathbin{\mathcal{U}\exists} q$ or $\Theta_3^p$-hardness for full `CTL+Sync` was found.

---

## 3. Audit of Core Proofs (Theorem 1 & Theorem 2 — Sound)

- **Section 1 (`3-DNF` $\exists\forall$-`2QBF` completeness, `L24–26`):** Verified Tseitin on $\lnot\theta(\vec{x}, \vec{y})$ yields per-assignment equisatisfiable `3-CNF` $\gamma(\vec{x}, \vec{y}, \vec{w})$, whose De Morgan negation $\lnot\gamma$ yields a `3-DNF` matrix $\psi(\vec{x}, \vec{y}, \vec{w})$ with $\vec{w}$ grouped into $\vec{y}' = (\vec{y}, \vec{w})$. Sound.
- **Theorem 1 upper bound ($\Sigma_2^p = \mathrm{NP}^{\mathrm{NP}}$, `L32–53`):**
  - *Dead-end pruning:* Preserves infinite paths on surviving states; rejecting if $t_I$ is pruned is exact under the infinite-path semantics.
  - *Forward-backward shortening ($0 \le k < 2^{|T|}$):* Verified all three pigeonhole splice cases ($0 = a < b = k$, $0 < a < b = k$, and $0 \le a < b < k$); stepping backward from any $u_{j'} \in S'_{j'} \cap \llbracket p \rrbracket$ to $S'_0 = \{t_I\}$ and forward to $S'_{k'} \subseteq \llbracket q \rrbracket$ reconstructs a length-$k'$ witness path for every $0 \le j' < k'$, contradicting minimality of $k$.
  - *$\mathrm{NP}^{\mathrm{coNP}}$ algorithm:* Explicit $k = 0$ check ($t_I \models q$), binary guess $1 \le k < 2^{|T|}$, and $\mathrm{coNP}$ check guessing $0 \le j < k$ and computing Boolean matrix powers $M^j, M^{k-j}$ ($M^0 = I$) by repeated squaring in polynomial time. Exact for all $j$, including $j = 0$.
- **Theorem 1 $\Sigma_2^p$-hardness (CRT reduction, `L55–98`):**
  - *Step 1 preprocessing:* Cleanly handles duplicate literals, contradictory terms, empty terms ($K_{\mathrm{yes}}$), empty formulas ($K_{\mathrm{no}}$), and $n_x = 0$ or $n_y = 0$.
  - *Step 2–3 construction & logspace constructibility:* Distinct odd primes $p_1, \dots, p_{n_x}, q_1, \dots, q_{n_y} \ge 3$ ensure $\gcd(P_c, R_c) = 1$, non-binary residues $i \ge 2$ on every $N_b$, and $q_b - 1 \ge 2 > 1$. Verified left-totality, out-degree $1$ on all non-initial states, $|T| = O(m(n_x + n_y)^3 \log^3(n_x + n_y)) = \mathrm{poly}(|\psi|)$, and $O(\log |\psi|)$-space constructibility.
  - *Step 4 correctness:* Verified ($\Rightarrow$) ($k \ge \prod q_b \ge 5 \ge 3$, never $0$; covers $j = 0$, non-binary $r = j - 1$ via $N_b$, and binary $r$ via active $C_c$) and ($\Leftarrow$) (handles $k = 1$, empty $Y_{\mathrm{all}}$ via $j = 0$, non-empty $Y_{\mathrm{all}}$ via $r \le Q_{\mathrm{all}} - 2 \le k - 2$ and $1 \le j = r + 1 \le k - 1$ excluding all $N_b$ and forcing $Y_c \subseteq Y_{\mathrm{all}}$, non-binary $(k - 1)\bmod p_a \ge 2$ via $x_a^* = 0$, and pure-$\vec{x}$/pure-$\vec{y}$ terms).
  - *Independent adversarial fuzz check:* Independent Python implementation built directly from [PROOF.md](PROOF.md) (without importing [verify.py](verify.py)) matched brute-force `2-QBF` truth values on `210/210` random instances across $(n_x, n_y) \in \{(0,1),(1,0),(1,1),(2,1),(1,2),(2,2)\}$.
- **Theorem 2 ($\Theta_3^p$-hardness of full `CTL+Sync`, `L108–131`):** Verified Wagner (1987, Theorem 5.2) + Buss–Hay (1991, Theorem 1) at $\Sigma_2^p$, $2$-state $k = 0$-isolating gadgets, zero incoming edges into merged $t_I$, disjoint $(p_i, q_i)$ isolation across components, and exactness + $O(s)$ size of $\varphi = \bigvee_{0 \le a \le s,\, s-a \text{ odd}} (\lnot z_a \land z_{a+1})$ (including $c = 0$, $c = s$, $s = 1$).

---

## 4. Verification Script & Hygiene Audit (Pass 2)

- **Execution:** Ran `.venv/bin/python -u -B -W error targets/chatterjee-doyen-icalp2016.98-ctl-sync-until-complexity/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=[0, 0]`, `DET=True` (byte-identical stdout, zero warnings):
    - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=7410`
    - `SUITE1_THEOREM1_EDGES=PASS total=24 yes=16 no=8 nonbin_checked=5`
    - `SUITE2_THEOREM1_LCG_BALANCED=PASS total=42 yes=21 no=21`
    - `SUITE3_THEOREM2_WAGNER=PASS patterns=126 merged=9 phi_sizes_s1_6=[4, 4, 9, 9, 14, 14]`
    - `SUITE4_SHORTENING_DEADENDS=PASS k_gt_n=5_gt_4 nu_kmin=2 splice_mid_bk=OK`
    - `ALL_CHECKS_PASSED`
  - SHA-256 `54b044797ccbc076b6a1cb740d11426f8133d180a16ed7b268f83f868c52e450` (`sha8=54b04479`), `1041` lines, `7410` AST nodes — matches [TARGET.md](TARGET.md) (`L48, L53`) and [PROOF.md](PROOF.md) (`L7`). Zero `__pycache__` directories.
- **Independent AST & exact-arithmetic audit of [verify.py](verify.py):**
  - `imports=['ast', 'signal', 'sys']`, `aliases=[]`, `ImportFrom=[]`, `ast.Div=0`, `ast.Pow=0`, `float/complex constants=[]`, `forbidden_names=[]`, `sys` attributes=`[(1041, 'exit')]` (zero `sys.argv`), `open` calls=`[31]` (`__file__` only), `signal.alarm(30)` active at `L27`.
  - **Every `//` (`ast.FloorDiv`) operator (`2` lines — both exact, zero silent truncation):**
    1. **`L127`** (`ilcm(a, b)`): `return (a // igcd(a, b)) * b` — exact integer division (`igcd(a, b) | a`, positive cycle lengths only).
    2. **`L862`** (`suite3_theorem2_wagner()`): `assert sz == 5 * ((s + 1) // 2) - 1` — exact mathematical floor $\lfloor (s + 1) / 2 \rfloor$, equal to $|\{a \in \{0, \dots, s\} : s - a \text{ odd}\}|$ for every integer $s \ge 1$.
  - Verified all evaluators are genuine, non-tautological implementations with zero tag shortcuts.
- **Hygiene & math-balance scan on [TARGET.md](TARGET.md) & [PROOF.md](PROOF.md):**
  - Zero raw TeX filename references, zero raw eprint-source extensions, zero local file-scheme URIs, zero absolute home paths, zero stray at-signs, zero broken relative links, zero unbalanced `$`/`$$` lines, and zero internal pipeline leaks (excluding mandatory YAML `status:`/`owner:` metadata in [TARGET.md](TARGET.md)).

---

## 5. Cosmetic Non-Blocking Micro-Nit (`1` Note)

1. **[PROOF.md](PROOF.md) (`L19`):** Cites `VoR §2.1, p. 98:4` for the `CTL+Sync` syntax grammar; in the LIPIcs VoR PDF, Section 2.1 spans pp. `98:3–98:4` with the grammar on p. `98:3` (and the synchronizing until semantics on p. `98:4`; in `arXiv:1604.06384v2`, both are on p. `4`). Purely cosmetic; zero impact on soundness or `PASS`.
