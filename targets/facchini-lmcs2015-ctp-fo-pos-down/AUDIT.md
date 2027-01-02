# Blind Pro Adversarial Audit — `facchini-lmcs2015-ctp-fo-pos-down`

- **Auditor:** `audit-5` (strictly blind Pass 1 & Pass 2; read only [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), the compiled *LMCS* VoR PDF `lmcs_1564.pdf`, and compiled `arXiv:1503.02210v2.pdf`).
- **Audited File Checksums (Pass 2):**
  - [TARGET.md](TARGET.md): `fd48b4a6082f81441c2a40b352968d78c06fc8584dd67527a08ac54517d342d4` (`sha8=fd48b4a6`, `34` lines)
  - [PROOF.md](PROOF.md): `085dae4990723885dc8bd6a1813d5eb98a30a3e8bdea9a222ac6c3e3c766504e` (`sha8=085dae49`, `111` lines)
  - [verify.py](verify.py): `49d94dae2c01cf243be9609014e93ff82ed580dc89659e3c27a4679689845c69` (`sha8=49d94dae`, `466` lines, `3524` AST nodes)
- **Verdict:** **`PASS`** (Pass 2: `0` blockers, `0` nits; Pass 1 was `NEEDS_REVISION` with `3` blockers and `3` nits, all cleanly resolved in Pass 2 with zero regressions). The refutation separating $\mathrm{FO} \cap \text{positive downward }\mathbf{FO}^*(c, s)$ from unions of $\bot$ and $\mathrm{CTP}$ path formulas with node disjunctions via $\varphi_1'(c, s) := \mathrm{TC}_{u,v}(\mathrm{child}(u, v) \land (a(u) \lor d(u) \lor d(v)))(c, s)$ and the period-$3$ tree pair $(T_{\mathrm{yes}}, T_{\mathrm{no}})$ over $\{a, d, e\}$, together with primary-source citations and [verify.py](verify.py), is mathematically sound, primary-source aligned, genuinely novel, and independently verified.

---

## 1. Pass-2 Resolution of Pass-1 Blockers and Nits

All `3` Pass-1 blockers and all `3` Pass-1 nits were independently verified as **RESOLVED** with zero regressions:

- **Blocker 1 ([PROOF.md](PROOF.md) `L8, L18` binary $\mathbf{FO}^*$ citation) — RESOLVED:** Removed the false claim that the binary `TC` definition is absent from the 25-page VoR PDF; both `L8` and `L18` now cite **VoR PDF Section 5, p. `23`** and `arXiv:1503.02210v2` Section 5, p. `23`, quoting verbatim *"First-order logic extended with a transitive closure operator that can be applied to formulas with exactly two free variables"*.
- **Blocker 2 ([verify.py](verify.py) `L29–98` hardened `ast_self_audit()`) — RESOLVED:** Now rejects `ast.ImportFrom` (`L61–62`), import aliases (`alias.asname is None`, `L58`), `float`/`complex` constants (`L64`), `(ast.Div, ast.FloorDiv, ast.Pow)` (`L65–66`), `argv` attribute access (`L67–68`), `forbidden_names` including `float`, `complex`, `round`, `eval`, `exec`, `compile`, `__import__`, `pow`, `input`, `random`, `bytes`, `bytearray`, `chr`, `ord`, `argv` (`L34–50`), enforces `open_calls == 1 and open_names == 1` targeting `__file__` (`L70–76, L89, L92`), enforces exact `signal.alarm(30)` AST call (`L77–86, L93`), and asserts `found_imports == {"ast", "signal", "sys"}` (`L91`). Updated SHA-256 (`49d94dae...`), line count (`466`), and AST node count (`3524`) match across [TARGET.md](TARGET.md) (`L34`), [PROOF.md](PROOF.md) (`L7, L111`), and [verify.py](verify.py).
- **Blocker 3 ([TARGET.md](TARGET.md) `L24` internal pipeline slug) — RESOLVED:** Removed the internal repo directory slug and replaced it with a clean primary-source bibliographic distinction (*"Distinct from the Regular Tree Pattern containment complexity question posed in Section 5, p. 23."*).
- **Nit 1 ([PROOF.md](PROOF.md) `L27` 3-free-variable `TC` parenthetical) — RESOLVED:** Clearly distinguishes strictly 2-free-variable $\mathrm{desc}(c, s) \land \varphi_1'(c, s)$ inside binary $\mathbf{FO}^*$ from the semantic parameterized-$\mathrm{FO}+\mathrm{TC}$ $c$-guard (explicitly noting the latter introduces a third free variable $c$ and is not needed for binary $\mathbf{FO}^*$).
- **Nit 2 ([PROOF.md](PROOF.md) `L18, L30` irreflexive `TC+` vs. reflexive `TC*` robustness) — RESOLVED:** Explicitly establishes convention independence under ten Cate `[17]`'s reflexive-transitive $\mathrm{TC}^*_{u,v}$, where both $\mathrm{TC}^*_{u,v}(\theta)(c, s) \equiv (c = s) \lor \varphi_1'(c, s)$ and $\mathrm{desc}(c, s) \land \mathrm{TC}^*_{u,v}(\theta)(c, s) \equiv \varphi_1'(c, s)$ lie in $\mathrm{FO} \cap \text{positive downward }\mathbf{FO}^*(c, s)$ with strictly two free variables inside $\mathrm{TC}^*_{u,v}$ and fail $\mathrm{CTP}^\lor$ on the exact same trees $T_{\mathrm{yes}}, T_{\mathrm{no}}$ ($c \neq s$).
- **Nit 3 ([PROOF.md](PROOF.md) `L7, L90` monotonicity citation) — RESOLVED:** Accurately cites VoR PDF Section 1, p. `3` and Proposition 2.6(i), Section 2.3, p. `8`.

---

## 2. Primary-Source Alignment & Prior-Art Check

Verified directly against the compiled *LMCS* VoR PDF (`https://lmcs.episciences.org/1564/pdf`, `25` pp., `653,402` bytes, SHA-256 `83bda80c9bc91ec138c9912b7b85ad46dea1c001194a2ae15397d4f3bbf2fdff`) and compiled `arXiv:1503.02210v2.pdf` (`25` pp.):

- **Metadata & authorship:** Title (*Containment for Conditional Tree Patterns*), author names/order (*Alessandro Facchini, Yoichi Hirai, Maarten Marx, and Evgeny Sherkhonov*), venue (*Logical Methods in Computer Science*, Vol. **11**(2:4)2015, pp. `1–25`), publication date (`Jun. 9, 2015`), DOI (`10.2168/LMCS-11(2:4)2015`), VoR PDF byte size, SHA-256, and `CC BY-ND 2.0` license statement on VoR PDF p. `25` all match [TARGET.md](TARGET.md).
- **Verbatim open problem & definitions:** Open problem excerpt ([TARGET.md](TARGET.md) `L28`; [PROOF.md](PROOF.md) `L14`) matches VoR PDF Section 3, p. `12` word-for-word; Definition 2.1 (p. `6`), Definition 2.3 (p. `7`), Proposition 2.6(i) (p. `8`), Definition 3.1 (p. `9`), Definition 3.2 & Theorem 3.3 (p. `10`), Theorem 3.5 (pp. `11–12`), binary $\mathbf{FO}^*$ definition (Section 5, p. `23`), and Ref. `[17]` (p. `23`) all verified.
- **Brief prior-art check:** Web search surfaced Facchini–Hirai–Marx–Sherkhonov (LMCS 2015), ten Cate (PODS 2006), and ten Cate–Segoufin (JACM 2010), with no published resolution of the Section 3 p. `12` expressiveness converse.

---

## 3. Audit of Core Proofs (Claims 1 & 2 — Sound)

- **Claim 1 ($\varphi_1'(c, s) \in \mathrm{FO} \cap \text{positive downward }\mathbf{FO}^*(c, s)$, `L25–32`):**
  - Strictly two free variables (`u, v`) inside $\mathrm{TC}_{u,v}$, positive downward `child`, atomic labels `a, d`, $\land$, $\lor$, $\mathrm{TC}_{u,v}$ (zero $\neg, \forall, \exists$), equivalent to positive forward Regular XPath $((?(a \lor d); \downarrow) \cup (\downarrow; ?d))^+$ and convention-independent between $\mathrm{TC}^+$ and $\mathrm{TC}^*$.
  - Equivalent in $\mathrm{FO}(\mathrm{child}, \mathrm{desc}, =, \Sigma)$ on all trees (finite and infinite) to $\mathrm{desc}(c, s) \land \forall u\,\forall v\big(((u = c \lor \mathrm{desc}(c, u)) \land \mathrm{child}(u, v) \land (v = s \lor \mathrm{desc}(v, s))) \to (a(u) \lor d(u) \lor d(v))\big)$ by uniqueness of directed paths in trees.
- **Claim 2 ($\varphi_1'(c, s)$ not in unions of $\bot$ and $\mathrm{CTP}$ paths with disjunctions, `L36–103`):**
  - Distributivity of $\cup$ over `;` and $\langle \cdot \rangle$ reduces any candidate to $\Psi = \alpha_1 \cup \dots \cup \alpha_r$ ($r \ge 1$).
  - On the period-$3$ single-labeled chain $T_{\mathrm{yes}}$ ($3n + 1$ nodes, $n = \max_j |\alpha_j| + 2 \ge 3$), $T_{\mathrm{yes}} \models \varphi_1'(c, s)$, and pigeonhole yields a strictly interior untouched block $I_m = \{3m, 3m+1, 3m+2\}$ ($1 \le m \le n - 1$) disjoint from $\{i_0, \dots, i_t\}$.
  - Mutating $v_{3m+2}$ from $\{d\}$ to $\{a\}$ and attaching fresh clones $w' \cong T_{\mathrm{yes}}.v_{3m+2}$ under $v_{3m+1}$ and $w \cong T_{\mathrm{yes}}.v_{3m+1}$ under $v_{3m+2}$ yields $T_{\mathrm{no}} \not\models \varphi_1'(c, s)$ (failing at edge $(v_{3m+1}, v_{3m+2})$) while preserving all four injective rooted child-preserving label-preserving subtree embeddings — critically $T_{\mathrm{yes}}.v_{3m} \hookrightarrow T_{\mathrm{no}}.v_{3m+2}$.
  - By mutual structural induction, all $\mathrm{CTP}^\lor$ formulas are monotone under child-preserving label-preserving embeddings; reusing $i_0, \dots, i_t$ on $T_{\mathrm{no}}$ (using $i_{p-1} \le 3m - 1 < 3m < 3m+2 < i_p$ whenever a conditional step crosses $3m+2$) gives $(c, s) \in \llbracket \alpha_j \rrbracket_{T_{\mathrm{no}}}$, contradiction.
  - Verified the 2-label multi-labeled remark (`L103`) and uniform validity across finite/infinite, ordered/unordered (no sibling axes), single-/multi-labeled trees, and finite/infinite $\Sigma$ ($|\Sigma| \ge 3$).

---

## 4. Verification Script & Hygiene Audit (Pass 2)

- **Execution:** Ran `.venv/bin/python -u -B -W error targets/facchini-lmcs2015-ctp-fo-pos-down/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=[0, 0]`, `DET=True` (byte-identical stdout, zero warnings):
    - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=3524`
    - `SUITE1_AST_EMB_SPINE=PASS emb_checks=130 spine_checks=213`
    - `SUITE2_RANDOM_AND_MONO=PASS trees=120 desc_pairs=1550 true=1068 false=482 mono=120`
    - `ALL_CHECKS_PASSED`
  - SHA-256 `49d94dae2c01cf243be9609014e93ff82ed580dc89659e3c27a4679689845c69` (`sha8=49d94dae`), `466` lines, `3524` AST nodes — matches [TARGET.md](TARGET.md) (`L34`) and [PROOF.md](PROOF.md) (`L7, L111`). Zero `__pycache__` directories.
- **Independent AST & exactness check of [verify.py](verify.py):**
  - `imports=['ast', 'signal', 'sys']`, `aliases=[]`, `ImportFrom=[]`, `ast.Div=0`, `ast.FloorDiv=0` (`0` `//` operators), `ast.Pow=0`, `float/complex constants=[]`, `forbidden_names=[]`, `sys` attributes=`[(466, 'exit')]`, `open` calls=`[30]` (`__file__` only), `signal.alarm(30)` active at `L26`.
  - All three independent evaluators, all four rooted embedding verifiers, pigeonhole spine checks, and `120`-tree random equivalence & monotonicity tests are genuine and non-tautological.
- **Hygiene & math-balance scan on [TARGET.md](TARGET.md) & [PROOF.md](PROOF.md):**
  - Zero raw TeX/eprint-source filename or line refs, zero local file-scheme URIs, zero absolute home paths, zero stray at-signs, zero internal pipeline leaks (excluding exempt YAML `status:`/`owner:` metadata in [TARGET.md](TARGET.md)), zero broken relative links, and zero unbalanced `$`/`$$` lines.
