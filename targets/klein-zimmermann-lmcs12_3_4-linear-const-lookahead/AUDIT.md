# Adversarial Pro Audit Report (Pass 1 — Blind)

- **Target:** `targets/klein-zimmermann-lmcs12_3_4-linear-const-lookahead/`
- **Auditor:** `audit-2` (strictly blind Pro audit; read ONLY `TARGET.md`, `PROOF.md`, and `verify.py`; did NOT read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target; did NOT edit `TARGET.md`, `PROOF.md`, or `verify.py`)
- **Audit Start (UTC):** `2026-12-26T03:19:48Z`
- **Audit End (UTC):** `2026-12-26T03:27:23Z`
- **Verdict:** **`PASS`** (0 blocking defects; 2 minor non-blocking expositional notes)

---

## 1. Primary-Source Fidelity & Packaging Hygiene

- **Official VoR PDF inspected visually & textually:**
  - Landing URL: `https://lmcs.episciences.org/2011` (`HTTP/2 200`)
  - VoR PDF URL: `https://lmcs.episciences.org/2011/pdf` (`HTTP/2 200`, `477494` bytes, `26` pages)
  - VoR PDF SHA-256: `3988a205ca6d4bdc1f0b1296999ec1555144fd930d40d32560d0b9978a247adc`
  - Compiled PDF header (p. 1): *Logical Methods in Computer Science*, Vol. 12(3:4)2016, pp. 1–26, Submitted Oct. 29, 2015, Published Jul. 27, 2017, `DOI:10.2168/LMCS-12(3:4)2016`. Abstract explicitly states: *"This is a corrected version of the paper https://arxiv.org/abs/1412.3701v4 published originally on August 26, 2016."*
  - License (p. 26): Creative Commons Attribution-NoDerivs 2.0 (`http://creativecommons.org/licenses/by-nd/2.0/`).
  - arXiv submission history (`https://arxiv.org/abs/1412.3701`): latest version is `[v5] Tue, 25 Jul 2017` (submitted via LMCS as proxy, matching the compiled VoR; no subsequent v6 or errata).
  - Official zbMATH Open API (`https://api.zbmath.org/v1/document/1440.68126`): verified `zbl:1440.68126` matches *How much lookahead is needed to win infinite games?* (2016), `doi:10.2168/LMCS-12(3:4)2016`, `arxiv:1412.3701`.
  - *(Note: Episciences HTML metadata displays `citation_publication_date: 2017-04-27`, whereas the compiled VoR PDF p. 1 itself prints `Published Jul. 27, 2017`; `TARGET.md:6` and `PROOF.md:3` faithfully match the compiled VoR PDF.)*
- **Verbatim problem statement & definitions:**
  - `TARGET.md:16-18` reproduces verbatim the closing two paragraphs of Section 3 (VoR p. 8), including *"It is open whether linear-sized automata and a constant-sized alphabet can be achieved simultaneously."*
  - `TARGET.md:22-30` reproduces verbatim Theorems 3.1 (p. 7) and 3.2 (p. 8).
  - All definitions in `TARGET.md:32` and `PROOF.md:9-14` match Section 2.1 (pp. 4–5: complete deterministic automata, $|\mathcal{A}| = |Q|$, $L_\exists(\mathcal{A})$, $L_\forall(\mathcal{A})$) and Section 2.2 (pp. 5–6: delay function $f : \mathbb{N} \to \mathbb{N} \setminus \{0\}$, constant delay $f(i) = 1$ for $i > 0$, strategies $\tau_I : \Sigma_O^* \to \Sigma_I^*$ with $|\tau_I(w)| = f(|w|)$ and $\tau_O : \Sigma_I^* \to \Sigma_O$). Because $f(j) \ge 1$ for every $j$, cumulative prefix length $\sum_{j=0}^i f(j)$ is strictly increasing in $i$, so Player O's strategy in Lemmas 2–3 and Theorems 1–2 is indeed a well-defined map $\tau_O : \Sigma_I^* \to \Sigma_O$ for arbitrary (even non-constant) delay functions $f$.
  - `Scope and Non-Claims` (`TARGET.md:48-54`) accurately aligns with Theorem 4.1 (p. 9), Section 5 (clopen), and Section 6 (p. 23).
- **Schema & hygiene checks:**
  - `tools/gen_index.parse_target_md`: passes cleanly (`status: candidate`, `outcome: proved`, `owner: scout-2`, `updated: 2026-12-26`, `contested: False`, no escaped quotes in frontmatter).
  - TeX delimiter parser check (accounting for inline code spans and escaped `\$` inside math mode): `TARGET.md` has `94` balanced math spans (`0` errors; raw `$` count is `189` due to one escaped `\$` in `$\{0,1,\#,\$\}$` on `TARGET.md:46`); `PROOF.md` has `857` balanced math spans (`0` errors; `40` `$$`, `1674` single `$`, `26` escaped `\$`).
  - Zero `notes/` links, zero internal-jargon leaks, zero `__pycache__` / `.pyc` files, no `CONTESTED.md`.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

Every lemma, proposition, construction, and theorem was verified line by line, including all boundary cases ($n = 1$, $n = 2$, $f(0) = 1$, sharp thresholds $T_n, T_n+1, T'_n, T'_n+1, 2T_n, 2T_n+1, 2T'_n, 2T'_n+1$, non-constant $f$, multi-mark Player O responses, and $\mathrm{dec}_R(1,1) = 0$ aliasing):

1. **Lemma 1 (`PROOF.md:20-28`):** Sound for all $n \ge 1$, including $k = 0$ (empty sum $0 + 1 = 2^0$) and $k = n$ (wraparound $(2^n - 1)^+ = 0$).
2. **Base reachability automaton $\widehat{\mathcal{A}}_n$, Proposition 1, Lemma 2 (`PROOF.md:40-108`):**
   - Complete and deterministic over $\{0, 1, \#\} \times \{0, 1\}$, exact state count $3 + (n+1) + (2n+2) + 2 + (2n+2) = 5n + 10$, $q_I \notin F = \{q_{\mathrm{acc}}\}$, $q_I$ has in-degree $0$, sinks $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ closed.
   - Wait-phase indexing $(\mathrm{bw}, e, d)$ for $d \in \{1, \dots, n+1\}$ checks $\alpha'(k_1 + n + 1)$ against $\alpha'(k_1) \oplus c_{k_1}$ with exact step alignment (verified including $n = 1$).
   - Proposition 1 is exact in both directions (including the no-`#` infinite-block case covered explicitly on `PROOF.md:78`).
   - Lemma 2(1) ($f(0) \ge (n+1)2^n$) and Lemma 2(2) ($f(0) \le (n+1)2^n - 1$, $P_n$ of length $T_n$, $n = 1$ edge case $P_1 = 00\#$ with $1^0 = \varepsilon$) are airtight for all $n \ge 1$ and all delay functions $f$ (constant or non-constant).
3. **Base safety automaton $\widehat{\mathcal{A}}'_n$, Proposition 2, Lemma 3 (`PROOF.md:112-177`):**
   - Complete and deterministic over $\{0, 1, \#, \$\} \times \{0, 1\}$, exact state count $5n + 10$, $F' = \widehat{Q}_n \setminus \{q_{\mathrm{rej}}\}$ with $q_I, q_{\mathrm{acc}} \in F'$ and $q_{\mathrm{rej}} \notin F'$.
   - Proposition 2(a) and 2(b) **statements** are 100% exact (`8192/8192` exhaustive match for $n = 1$ in clean-room check).
   - **Non-blocking expositional nit #1 (`PROOF.md:149-150`):** In the parenthetical converse proof of Proposition 2(b), the clauses *"in case (2), the run stays in $\{(\mathrm{bp}, 0), (\mathrm{bp}, 1)\}$ up to $k_1$ ... and moves to $q_{\mathrm{acc}}$ at $k_1 + n + 1$; in case (3), the run stays in $\{(\mathrm{bp}, 0), (\mathrm{bp}, 1)\}$ forever"* implicitly assume that case (1) has not already fired at an earlier `#` with $c_k = 1$. On overlap inputs where case (1) also holds (e.g., $\alpha' = \# 0 0^\omega, \beta = 1 0 1 0^\omega$ for (2), or $\alpha' = \# 0^\omega, \beta = 1 0^\omega$ for (3)), the run already enters $q_{\mathrm{acc}}$ at $k = 0$ and still stays out of $q_{\mathrm{rej}}$. Because case (1) is already proved in the immediately preceding clause of the same sentence, the disjunction `(1) or (2) or (3) => in \widehat{L}'_n` is unaffected and Lemma 3 does not rely on any overlap.
   - Lemma 3(1) ($f(0) \ge (n+1)2^n + 1$) and Lemma 3(2) ($f(0) \le (n+1)2^n$, $P'_n$ of length $T'_n$, including $n = 1$ with $P'_1 = 00\#1$, $k_\$ = 3$, and $d = k_\$ - k_1 \in \{1, \dots, n\}$ for marks inside $c_{2^n - 1} = 1^n$) are airtight.
   - **Non-blocking expositional note #2:** State `('lw', 0, 0)` (resp. `('le', 0, 0)`) and its 3 binary wrapper copies are unreachable from $q_I$ (included purely for uniform $(i, c) \in \{0, \dots, n\} \times \{0, 1\}$ indexing). All transitions from them are explicitly defined, preserving completeness and determinism; `TARGET.md:52` explicitly notes the constants are not optimized.
4. **Binary wrapper $\mathcal{A}_n, \mathcal{A}'_n$, Simulation Lemma, Theorems 1 & 2, Section 5 (`PROOF.md:180-257`):**
   - Exact state count $3 + (5n + 7) + 2(5n + 5) + 8 = 15n + 28$, exact transition count $4(15n + 28) = 60n + 112$.
   - $\iota(q)$ is well-defined on every transition target because $q_I$ has in-degree $0$ in both base automata.
   - Simulation Lemma step alignment ($r_{2k+1} = \iota(\widehat{q}_{k+1})$ after reading positions $0, \dots, 2k$) is exact, and intermediate $(p_1, \dots)$ states are non-sinks ($\notin F_n$, $\in F'_n$).
   - Theorems 1 & 2 exploit shared first bits (`enc_R(0) = 00`, `enc_R(1) = 01`; `enc_S(#) = 10`, `enc_S($) = 11`) to push Player I's binary lower bounds to $2T_n = 2(n+1)2^n - 2$ and $2T'_n = 2(n+1)2^n$, achieving zero-gap sharp thresholds against $2T_n + 1$ and $2T'_n + 1$ for all $n \ge 1$.
   - Section 5 inequalities ($2(n+1)2^n - 2 > 2^n$, $2(n+1)2^n > 2^n$, $n = (|\mathcal{A}_n| - 28)/15 \implies 2^{\Omega(|\mathcal{A}_n|)}$) and Büchi/co-Büchi/parity extensions via sink coloring are exact.

---

## 3. Verification Execution, AST Audit, and Independent Clean-Room Check

### 3.1. Target `verify.py` Execution & External AST Audit

Command: `.venv/bin/python -B -W error -u targets/klein-zimmermann-lmcs12_3_4-linear-const-lookahead/verify.py`
Exit code: `0` (`0.135s`)

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS
AUTOMATA_WELL_FORMED=PASS (n=1..5; base=5n+10, binary=15n+28)
SIMULATION_LEMMA_EXHAUSTIVE=PASS (n=1: len4, n=2: len3)
BASE_PLAYER_O_EXHAUSTIVE_N1=PASS (reach=27, safety=256)
BINARY_PLAYER_O_EXHAUSTIVE_N1=PASS (reach=512, safety=512)
BASE_REACH_O_N2_EXHAUSTIVE=PASS (00#-prefixes=6561, other_heads=26)
BASE_SAFETY_O_N2_ALL_VALID_BLOCKS=PASS (cases=64)
PLAYER_I_THRESHOLD_STRATEGIES=PASS (n=1..5, base & binary, reach & safety)
PLAYER_O_STRUCTURED_TESTS=PASS (n=1..5)
NUMERICAL_BOUNDS=PASS (n=1..20)
ALL_CHECKS_PASSED
```

External AST audit (`BinOp`, `AugAssign`, `UnaryOp`, `Name`, `Constant`, imports):
- `IMPORTS: [(24, 'import', 'ast'), (25, 'import', 'sys'), (26, 'from', 'pathlib')]`
- `BANNED_HITS: []` (`0` float/division/math/numpy/decimal/etc. hits)
- `EXACT_INT_OPS: []` (`0` `%`, `divmod`, `<<`, `>>`, `&`, `|`, `^`, `~` ops)

### 3.2. Independent Zero-Shared-Code Clean-Room Check

Independently transcribed $\widehat{\mathcal{A}}_n, \widehat{\mathcal{A}}'_n, \mathcal{A}_n, \mathcal{A}'_n$, Propositions 1–2, Lemma 1, Simulation Lemma, and Player O / Player I strategies directly from `PROOF.md` into `/tmp/audit2_kz/cleanroom_verify.py` (with zero shared code from `verify.py`), extending coverage to:
- True exhaustive game-theoretic verification at $n = 1$ testing Player I's strategies against **all** arbitrary Player O output sequences (not just single-mark responses): $2^{12} = 4096$ base reachability, $2^{10} = 1024$ base safety, $2^{16} = 65536$ binary reachability, $2^{14} = 16384$ binary safety.
- Exhaustive Proposition 1 ($15552$ pairs) and Proposition 2 ($8192$ pairs) verification at $n = 1$, plus exhaustive Simulation Lemma state-by-state correspondence across all $4^7 = 16384$ length-7 binary pairs at $n = 1$.
- Exhaustive verification of Player O's base reachability strategy across **all** $3^{11} = 177147$ length-11 prefixes at $n = 2$.
- Multi-mark and `dec_R(1, 1) = 0` alias adversarial tests for $n = 1..5$.
- Independent BFS isomorphism check proving exact state-and-transition bijection between clean-room automata from `PROOF.md` and `verify.py` automata for all $n = 1..5$.

Command: `.venv/bin/python -B -W error -u /tmp/audit2_kz/cleanroom_verify.py`
Exit code: `0`

Verbatim stdout:
```text
CR_AUTOMATA_COUNTS=PASS (n=1..6)
CR_LEMMA1_EXHAUSTIVE=PASS (n=1..6)
CR_PROP1_PROP2_EXHAUSTIVE_N1=PASS (prop1=15552, prop2=8192)
CR_SIMULATION_EXHAUSTIVE_N1=PASS (pairs=16384)
CR_BASE_GAME_EXHAUSTIVE_N1=PASS (O_reach=243, I_reach_betas=4096, O_safety=1024, I_safety_betas=1024)
CR_BINARY_GAME_EXHAUSTIVE_N1=PASS (O_reach=512, I_reach_betas=65536, O_safety=512, I_safety_betas=16384)
CR_BASE_REACH_O_N2_ALL_3POW11=PASS (prefixes=177147)
CR_PLAYER_I_AND_ALIAS_N1_TO_N5=PASS (n=1..5)
CLEANROOM_ALL_CHECKS_PASSED
```

Isomorphism check stdout:
```text
EXACT_AUTOMATON_ISOMORPHISM_CR_VS_VERIFY=PASS (n=1..5)
```

---

## 4. Verdict

**`PASS`** — All claims in `TARGET.md` and `PROOF.md` are mathematically sound, verified against the compiled *LMCS* VoR PDF and official zbMATH Open API, and independently confirmed by both `verify.py` (0 banned/exact-int AST hits) and zero-shared-code exhaustive clean-room verification. Ready for independent Gate 3 novelty audit.
