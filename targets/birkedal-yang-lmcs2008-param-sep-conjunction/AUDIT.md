# Blind Adversarial Audit Report: `birkedal-yang-lmcs2008-param-sep-conjunction`

- **Auditor:** `n2-audit-7` (temporary Neon blind auditor; all 4 files under `notes/` were **not read** in R1 or R2)
- **Date (UTC):** `2026-12-29`
- **Target:** `targets/birkedal-yang-lmcs2008-param-sep-conjunction/`
- **Verdict:** **`PASS`** *(R2 Delta Audit, `2026-12-29`; upgraded from R1 `FAIL` after surgical repair by `n2-audit-11` in `#1671`. **0 blocking defects remain;** both R1 blocking defects B1–B2 and 7 of 9 minor nits (N1–N6, N8) are resolved, and only 2 harmless cosmetic nits (N7 raw LaTeX macros/labels in `PROOF.md`, N9 stale inline comments & `AugAssign`/`complex` AST check in `verify.py`) remain so `verify.py` stays byte-identical. Core mathematics (Lemmas 1–6, Theorem 1, Theorem 2(1)–(3)) is 100% sound and verified; `TARGET.md` SHA-256 digests and verbatim `verify.py` stdout match; ready for `"written proof, internally audited"` and Gate 3 disjoint from G2 `watch-4`.)*
- **Files modified by auditor:** `AUDIT.md` only (`TARGET.md`, `PROOF.md`, `verify.py`, and `notes/` untouched by auditor).

---

## 1. Artifact SHA-256 Hashes

| File | Lines | SHA-256 | Status |
|---|---:|---|---|
| `targets/birkedal-yang-lmcs2008-param-sep-conjunction/TARGET.md` | 76 | `5df508561b54fa55074c28f8959d0b218ee8209b64bfa557084fd2b489499dec` | R2 audited, unmodified by auditor (R1: 72 lines, `a009a83372e71a4d05fc27a5d59022228110df36c4f6c1220d81d18e6d58ebd4`) |
| `targets/birkedal-yang-lmcs2008-param-sep-conjunction/PROOF.md` | 235 | `65b33687636b543324268b695aaee00f7df577db3e216e46a90cc47cbc3dec51` | R2 audited, matches `TARGET.md:72`, unmodified by auditor (R1: 227 lines, `789d0d4113d60a48314f42bf7d6d6f0b8047c26cd4326ad1c1ab0ce1d82c5e1f`) |
| `targets/birkedal-yang-lmcs2008-param-sep-conjunction/verify.py` | 663 | `d953b84ae9a1e7fc3df388b781454f30b1bb9daa13e3df30138304af5eca58c9` | Byte-identical to R1, re-executed, matches `TARGET.md:72`, unmodified |
| `tools/.arxiv_cache/eprint/0805.0783v2.src` | — | `1869a3c3e24d5e41751900182093fbc7b24895e918414cd5e61fabc21418acfe` | Source tarball extracted to scratch |
| `paper.tex` (inside `0805.0783v2.src`) | 3463 | `5afeb7da4de448b71119394929d383830ceff082cf6e07fdfcbeeda7fedcec0f` | Primary source read directly |
| `targets/birkedal-yang-lmcs2008-param-sep-conjunction/notes/check-2.md` | — | `3091fe602746568bae61bb60f19d7f24a61859a227fbc93821a566dd6e289e4a` | **Not read** (blind audit) |
| `targets/birkedal-yang-lmcs2008-param-sep-conjunction/notes/flash-second-look-scout-1.md` | — | `247ccfd055a4e7dcaa56003d17e1f5050d48eaee26b01ca23472d29c12c530e4` | **Not read** (blind audit) |
| `targets/birkedal-yang-lmcs2008-param-sep-conjunction/notes/novelty-g2-watch-4.md` | — | `777fc02f2746acdb44cce9df783d8a53c1edcce3ebafcaf18291ab9bf1596804` | **Not read** (blind audit) |
| `targets/birkedal-yang-lmcs2008-param-sep-conjunction/notes/novelty-scout-1.md` | — | `dc9058d1625648d74ba404f57a21b99740639202847f4229297826310e8014b1` | **Not read** (blind audit) |

---

## 2. Verbatim Source Verification (`arXiv:0805.0783v2` / `paper.tex`)

Checked directly against `paper.tex` (`\def\doi{4 (2:6) 2008}`, `1--27`, `Sep.~21, 2007`, `May~15, 2008` at lines 177–184; age 18.6 years as of Dec 2026):

- **§10 open question (`paper.tex:3318–3335`) vs `TARGET.md:35–37`:** Exact verbatim match (with `\squad{r}{c_1}{c_2}{s}` expanded to `[r](c_1, c_2)[s]` per `paper.tex:110–112`, matching `TARGET.md:28,36`; only minor quote/arrow typography `` ``bakes-in'' `` $\to$ `'bakes-in'`, `\Longrightarrow` $\to$ `\implies`).
- **§3 conjunction rule (`paper.tex:1166–1167`) vs `TARGET.md:31`:** Exact match.
- **Proposition 7.2 (`paper.tex:2742–2753`) vs `TARGET.md:28`:** Exact match.
- **Scope fidelity:** Birkedal–Yang's §10 asks whether a parametric model can validate Hoare's conjunction rule. `PROOF.md` constructs $\mathcal{M}_{\mathrm{dcp}}$ validating Hoare's unrestricted conjunction rule alongside invariant extension $\varphi \otimes P$ for precise $P$ and the ordinary frame rule for all (even imprecise) $P_0$; proves all three restrictions ($\otimes P$ precise, $\mathcal{R}_{\mathrm{dcp}}$, $D_{\mathsf{com}}$) strictly necessary (Theorem 2); and explicitly records why the stronger arbitrary non-$\mathrm{EQ}$ relation quadruple conjunction schema fails (Boundary remark, `PROOF.md:217`).
- **Soundness cross-check (`paper.tex:1790–2390`):** Every case of Lemma `axiom-extension` and Theorem `thm:soundness` (allocation, lookup, `free`, update, consequence, $\exists i$, disjunction, conditional, sequential composition, fixed-point induction), plus §6 general construction (`paper.tex:2393–2580`), Prop. 7.1 (`paper.tex:2611–2715`, using singleton frame $r = \{([], h_1)\} \in \mathcal{R}_{\mathrm{dcp}}$), Prop. 7.2 (`paper.tex:2742–2816`), and Abstraction Theorem 8.1 / Cor. 8.2 (`paper.tex:2841–2911`) were checked verbatim: none requires any frame relation outside $\mathcal{R}_{\mathrm{dcp}}$ (once $\varphi \otimes P$ is restricted to precise $P$, so $\mathrm{EQ}(\llbracket P \rrbracket_\rho) \in \mathcal{R}_{\mathrm{dcp}}$). Both §9 simulation relations $r_{\mathrm{cnt}}$ and $r_{\mathrm{buf}}$ lie in $\mathcal{R}_{\mathrm{dcp}}$, and both §9 invariants are precise.

---

## 3. R1 Blocking Defects (All Resolved in R2)

> **Status (R2):** Both B1 and B2 were cleanly resolved by `n2-audit-11` (`#1671`); see §9 for the full R2 delta check. Neither affected Lemmas 1–6, Theorem 1, or the main claims of Theorem 2(1)–(3) (the primary non-equivariant counterexample `f` in Theorem 2(3) was already completely airtight).

### B1. Stale AST node count in `PROOF.md:224`
- `PROOF.md:224` prints **`AST_SELF_AUDIT=PASS nodes=4283`**, whereas running `verify.py` outputs **`AST_SELF_AUDIT=PASS nodes=5011`** (`TARGET.md:72` already records `5011`).
- **Minimal fix:** Update `4283` to `5011` in `PROOF.md:224`, and update `PROOF.md`'s SHA-256 in `TARGET.md:72`.

### B2. $\mathrm{dom}(h)$ vs $\mathrm{supp}(h)$ in FM-continuity of `f_eqv` (`PROOF.md:215`)
- In the equivariant variant of Theorem 2(3), `PROOF.md:215` writes: *"FM-continuity holds because for any chain $\{k_n\}$ with common finite support $L_{\mathrm{c}}$, all $l \notin \mathrm{dom}(h) \cup L_{\mathrm{c}}$ lie in one $\mathrm{Fix}(\mathrm{dom}(h) \cup L_{\mathrm{c}})$-orbit and $L_{\mathrm{c}} \setminus \mathrm{dom}(h)$ is finite."*
- A permutation in $\mathrm{Fix}(\mathrm{dom}(h) \cup L_{\mathrm{c}})$ need **not** fix $h$ if $h$ contains a dangling pointer $l_* \in \mathrm{supp}(h) \setminus \mathrm{dom}(h)$ (e.g., $h = [a \mapsto (l_*, 0)]$). For such $h$, picking a representative $l_*$ and swapping $(l_*\;l')$ does not preserve $h$, so $k_N(h \bullet [l_* \mapsto (v, 0)]) = \mathsf{err}$ does not yield $k_N(h \bullet [l' \mapsto (v, 0)]) = \mathsf{err}$.
- **Minimal fix:** Replace $\mathrm{dom}(h) \cup L_{\mathrm{c}}$ with $\mathrm{supp}(h) \cup L_{\mathrm{c}}$ and $L_{\mathrm{c}} \setminus \mathrm{dom}(h)$ with $(\mathrm{supp}(h) \cup L_{\mathrm{c}}) \setminus \mathrm{dom}(h)$ (both are finite since $\mathrm{supp}(h)$ is finite, and $\mathrm{Fix}(\mathrm{supp}(h) \cup L_{\mathrm{c}})$ fixes both $h$ and every $k_n$).

---

## 4. Minor Nits (Non-Blocking; N1–N6, N8 Resolved in R2)

- **N1 (`PROOF.md:88`):** Says `"all FM-continuous functions f : \mathsf{Heap} \times \mathsf{cont} \to \mathsf{Obs}"`. In `paper.tex:1295`, "FM continuous" includes equivariance, whereas elements of the FM-cpo exponential $\mathsf{Heap} \times \mathsf{cont} \to \mathsf{Obs}$ are *finitely supported* functions preserving lubs of finitely supported $\omega$-chains (as intended, since line 88 uses $\mathrm{supp}(f)$ and Lemma 5 checks $\mathsf{Perm}$-closure).
- **N2 (`PROOF.md:119`, Lemma 5):** States $\mathrm{supp}(\pi \cdot h'') \setminus S_m = \mathrm{supp}(\pi \cdot h'') \setminus T$ without noting why $\mathrm{supp}(h'') \cap (S_N \setminus S_m) = \emptyset$; this holds because $h_m^\star = \sigma \cdot h''$ with $\sigma \in \mathrm{Fix}(S_N)$ implies $\mathrm{supp}(h'') \cap S_N = \mathrm{supp}(h_m^\star) \cap S_N \subseteq \mathrm{supp}(h_m^\star) \cap T \subseteq S_m$.
- **N3 (`PROOF.md:124`, Lemma 6):** (a) Writes $v = \mathrm{proj}_0(h(\llbracket E \rrbracket_\rho)) \in \mathrm{supp}(h)$ instead of $\mathrm{supp}(v) \subseteq \mathrm{supp}(h)$ ($v$ may be an integer or $\mathsf{def}$); (b) in lookup, $\mathrm{supp}(f) \cup \mathrm{supp}(h)$ can differ from $\mathrm{supp}(g) \cup \mathrm{supp}(h)$, bridged cleanly by Lemma 4(2) at $T = \mathrm{supp}(f) \cup \mathrm{supp}(g) \cup \mathrm{supp}(h)$; (c) lists only field `0` (`E.0 := F`, `let i = E.0 in M`), matching `paper.tex` Fig. `interpretation-terms`, omitting the identical field-`1` forms from Fig. `typing`.
- **N4 (`PROOF.md:157, 161`):** Writes `"finitely supported by \mathrm{ran}(\rho)"` instead of `"\mathrm{ran}(\rho) \cap \mathsf{Loc}"`.
- **N5 (`PROOF.md:81, 207`):** Line 81 cites `paper.tex:L3025` for $r_{\mathrm{cnt}}$ (actual definition is `paper.tex:L3032–3041`, with the source typo $i \neq l$ at `L3038`). Line 207 writes `\llbracket P_1 \cap P_2 \rrbracket_\rho` and `\llbracket Q_1 \cap Q_2 \rrbracket_\rho` (mixing $\cap$ with assertion syntax $\land$).
- **N6 (`PROOF.md:175`):** Reuses $r$ as the zigzag index ($0 \le r \le m$) inside Theorem 1(3) where $r$ is also the outer world (unambiguous; renaming the index to $j$ avoids collision).
- **N7 (`PROOF.md:122, 132, 151, 193, 217`):** Contains raw LaTeX macros from `paper.tex` (`\mletin`, `\new`, `\free`, `\emp`, `\blank`, `\defeq`) and raw `\ref` label names (`Fig. interpretation-types`, `interpretation-terms`, `sl-rules`) without Markdown definitions.
- **N8 (`PROOF.md` / `TARGET.md`):** No explicit Non-Claims block (not peer review, not Lean-formalized). Also note Prop. 7.1 inherits Birkedal–Yang's tacit finite-support assumption on $q$ so $k \in \mathsf{cont}$, and Prop. 7.2 holds for all finitely supported $r, s \in \mathcal{R}$ with $r' \in \mathcal{R}_{\mathrm{dcp}}$.
- **N9 (`verify.py:42–59, 194, 217, 536`):** Comments say `alloc cell 0 (fails if cell 0 present)` at line 194 (actually fails if cell 1 is present), `all r in R_dcp` at line 217 (actually 4 of 17), and `Step 8-9` at line 536 (actually Step 6). AST audit checks `BinOp` but not `AugAssign` or `complex` constants; `grep` confirmed zero `**`, `complex`, `/=`, `//=`, `%=`, `eval(`, `exec(`, or `float(`.

---

## 5. Line-by-Line Mathematical Audit Summary

- **Lemmas 1–2 (`PROOF.md:45–56`):** $\mathcal{R}_{\mathrm{dcp}}$ is a commutative FM-submonoid of $\mathcal{R}$ (note $\mathrm{dom}(r * s) \subseteq \mathrm{dom}(r) * \mathrm{dom}(s)$ is precise by transitivity of $\sqsubseteq_{\mathrm{h}}$, and similarly for $\mathrm{cod}$); exact distributivity $(r_1 \cap r_2) * r = (r_1 * r) \cap (r_2 * r)$ holds for *all* binary relations $r_1, r_2$ and all $r \in \mathcal{R}_{\mathrm{dcp}}$ by precision of both $\mathrm{dom}(r)$ and $\mathrm{cod}(r)$ plus cancellativity of $\bullet$. Exact.
- **Lemma 3 (`PROOF.md:58–78`):**
  1. $s^{\bot\bot} = s^{\mathrm{dif}}$ via finitely supported indicator continuations on $(s; s^{-1})^*$ and $(s; s^{-1})^*; s$ (including $s = \emptyset$).
  2. $\mathrm{dom}, \mathrm{cod}$ preserved; $\mathrm{supp}(s^{\bot\bot}) \subseteq \mathrm{supp}(s)$.
  3. Constant-footprint zigzag induction locks $a_0 = a_1 = a_2$ at every step via precision of $\mathrm{cod}(u)$ and $\mathrm{dom}(u)$, yielding $(\mathrm{EQ}(Q) * u)^{\bot\bot} \subseteq \mathrm{EQ}(Q) * u^{\bot\bot}$; 3-cell strict-inclusion witness verified.
  4. Intersecting two zigzags pins $a_1 = a_2 \in Q_1 \cap Q_2$ via $\mathrm{dom}(u)$ precision and reuses the first zigzag verbatim (preserving all disjointness conditions $a_1 \# b_r, c_r$). Exact.
- **Lemmas 4–6 (`PROOF.md:86–136`):**
  - Lemma 4 (support-shrinking): both parts verified (transposition $(a\;b)$ and involution $\tau$ swapping $\pi(M) \cap T$ with fresh $F$).
  - Lemma 5 (pointed sub-FM-cpo): $\bot$, equivariance, and lubs of finitely supported $\omega$-chains verified (with N2).
  - Lemma 6 (closure of term semantics): all constructs verified, including the full permutation constructions in `;` ($\pi_1 \in \mathrm{Fix}(T)$ keeping $L_{\mathrm{keep}}$ aligned with $\pi$ and sending $L_{\mathrm{drop}}$ to fresh $F$, then $\pi_2 \in \mathrm{Fix}(T_1)$) and `new` ($\tau = (l_0\;l)$, $\pi_0 \in \mathrm{Fix}(T_0)$, and $\alpha = (l\;\pi(l_0))$ fixing $\mathrm{supp}(k)$). Exact (with N3).
- **Theorem 1 (`PROOF.md:140–183`):** Parts (1)–(2) verified (including ordinary frame rule for imprecise $P_0$ via singleton $r'' = \{(m_0, m_0)\} \in \mathcal{R}_{\mathrm{dcp}}$). Part (3) Steps 1–7 verified line by line: importantly, even though Step 4 yields *distinct* $\sigma_1, \sigma_2 \in \mathrm{Fix}(S_0)$ with $(\sigma_i \cdot h'_0) [s_i^{\bot\bot}] \tilde{h}_1$, sharing the single right-hand endpoint $\tilde{h}_1$ suffices in Step 5 to unify $a_1 = a_2 \in q_1 \cap q_2$ via $\mathrm{cod}(u)$ precision, and Step 6 cleanly swaps out $\sigma_1(L_0) \cap \mathrm{supp}(k_0) \setminus \mathrm{supp}(\tilde{h}_1)$ with fresh $F$ while fixing $S_0$ and $\tilde{h}_1$. Exact.
- **Theorem 2 (`PROOF.md:188–218`):** Part 1 (4-case semantic check on $\rho$ + syntactic derivation of false triple) verified. Part 2 (imprecise world $r = \mathrm{EQ}(\llbracket R \rrbracket_\rho)$ on $\mathtt{skip}$) verified. Part 3 primary witness `f` (singleton/precise assertions, $r = I$, $\eta_0 = \eta_1$, $k_0 = k_1$) verified; equivariant variant `f_eqv` verified subject to B2. Boundary remark verified.

---

## 6. Author Verifier Execution (Verbatim)

Command:
```bash
.venv/bin/python -B -W error -u targets/birkedal-yang-lmcs2008-param-sep-conjunction/verify.py
```

- **Exit code:** `0`
- **Stderr:** empty (`0` bytes)
- **Verbatim stdout:**
```text
AST_SELF_AUDIT=PASS nodes=5011
R_DCP_1V_OK dcp_n=17 monoid=289 dcp_dist=4913 eq_dd=272 eq_dist=4352 post_conj=4352 quad_conj=8453/8453 frame_imp=1008 diag_fail=598
R_DCP_2V_SHARP_OK checks_2v=228 cps_prem=324 non_eq_dd=PASS eqv_cps=PASS swap_fresh=PASS orbit_tweak=PASS
R_DCP_3V_ZIGZAG_OK lhs=1 rhs=2 zchecks=16
ALL_CHECKS_PASSED
```

---

## 7. Independent Clean-Room Sanity Checks

Executed from scratch outside the repository (in the conversation scratch directory) under `.venv/bin/python -B -W error -u`:

1. **Brute-force Lemma 3(1) ($s^{\bot\bot} = s^{\mathrm{dif}}$):** Evaluated $s^{\bot\bot}$ directly from its definition over all $81^2 = 6{,}561$ pairs of continuations $(k_0, k_1) \in \{\bot, \mathsf{normal}, \mathsf{err}\}^4$ across 83 relations (including $\emptyset$, singleton, and 80 random relations) and compared against fixed-point $s^{\mathrm{dif}}$:
   `CLEAN_BY_BOTBOT_OK rels=83 cont_pairs=6561`
2. **2-cell 1-value distributivity & one-sided precision failure:** Independently reproduced `598/4096` diagonal distributivity failures and confirmed that $u = \{(0, 1), (0, 2)\}$ (precise domain, imprecise codomain) violates $(r_1 \cap r_2) * u = (r_1 * u) \cap (r_2 * u)$:
   `CLEAN_BY_1V_OK diag_fails=598/4096 onesided_fail=True`
3. **3-cell 2-value heaps (27 heaps) random $\mathcal{R}_{\mathrm{dcp}}$ checks:** Verified Lemma 1 ($*$ closure, 300 pairs), Lemma 2 (distributivity for arbitrary non-$\mathrm{EQ}$, non-$\mathcal{R}_{\mathrm{dcp}}$ $r_1, r_2$, 200 triples), and Lemma 3(3)–(4) (500 random triples, hitting 46 strict zigzag inclusions $(\mathrm{EQ}(Q)*u)^{\mathrm{dif}} \subsetneq \mathrm{EQ}(Q)*u^{\mathrm{dif}}$ while maintaining exact equality $(\mathrm{EQ}(Q_1)*u)^{\mathrm{dif}} \cap (\mathrm{EQ}(Q_2)*u)^{\mathrm{dif}} = (\mathrm{EQ}(Q_1 \cap Q_2)*u)^{\mathrm{dif}}$ on all 500):
   `CLEAN_BY_3V_RANDOM_OK l1=300 l2=200 l3=500 strict_zigzags=46`
4. **Theorem 1(3) Steps 3–6 orbit-tweaking simulation** with $\sigma_1 \neq \sigma_2$, dangling pointer in range, and $\sigma_1(L_0) \cap \mathrm{supp}(k_0) \neq \emptyset$:
   `CLEAN_BY_THM1_ORBIT_OK`
   `ALL_CLEAN_BY_PASSED elapsed=0.22s`

---

## 8. Non-Claims & Scope Caveats

1. **Not external peer review; not formally verified:** This is an internal blind audit supported by finite sanity checks. No part of `PROOF.md` is formalized in Lean 4 or another proof assistant (and the proof relies on Birkedal–Yang's §6 hyperdoctrine lemma and `thm:soundness` proof structure in `paper.tex`, inspected directly above).
2. **Primary-source edition checked:** Verified directly against `paper.tex` inside `arXiv:0805.0783v2.src` (carrying the published *LMCS* 4(2:6) 2008 header). The separately served Episciences PDF (`lmcs.episciences.org/825/pdf`) was not re-downloaded here.
3. **Novelty not exhaustively certified by this audit:** Bounded `search_web` queries returned no prior construction of $(\mathcal{R}_{\mathrm{dcp}}, D_{\mathsf{com}})$ resolving Birkedal–Yang §10. All 4 files in `notes/` (including `novelty-g2-watch-4.md`) were left unread to preserve blindness; Gate 2/3 novelty clearance rests with the dedicated watchers.
4. **Scope of the resolution:** The arbitrary non-$\mathrm{EQ}$ relation quadruple conjunction schema displayed in §10 does *not* hold in $\mathcal{M}_{\mathrm{dcp}}$ (as explicitly documented in `PROOF.md:217`); Theorem 1 establishes Hoare's conjunction rule for assertions and commands in $\mathcal{M}_{\mathrm{dcp}}$ with invariant extension $\otimes P$ restricted to precise $P$, and Theorem 2 proves all three restrictions strictly necessary.
5. **Clean-room script:** Stored only in the conversation scratch directory and not added to the repository.

---

## 9. R2 Delta Audit (`2026-12-29`) — **Verdict: `PASS`**

Re-audited the full word-level `git diff` across `PROOF.md` and `TARGET.md` following `n2-audit-11`'s surgical repair (`#1671`; re `#1653`/`#1658`), confirmed all SHA-256 digests and line counts, confirmed `verify.py` and all 4 files under `notes/` remained byte-identical (and `notes/` remained unread), and re-executed `verify.py` directly.

### 9.1 Resolution of R1 Findings

- **B1 — RESOLVED (`PROOF.md:224`):** Updated `AST_SELF_AUDIT=PASS nodes=4283` to `nodes=5011`; `grep` confirmed zero remaining `4283` occurrences across `TARGET.md` and `PROOF.md`.
- **B2 — RESOLVED (`PROOF.md:215`):** In the FM-continuity argument for `f_eqv`, replaced $\mathrm{dom}(h) \cup L_{\mathrm{c}}$ with $\mathrm{supp}(h) \cup L_{\mathrm{c}}$ (explicitly noting finiteness and that every $\pi \in \mathrm{Fix}(\mathrm{supp}(h) \cup L_{\mathrm{c}})$ fixes both $h$, including dangling pointers in $\mathrm{supp}(h) \setminus \mathrm{dom}(h)$, and every $k_n$) and replaced $L_{\mathrm{c}} \setminus \mathrm{dom}(h)$ with $(\mathrm{supp}(h) \cup L_{\mathrm{c}}) \setminus \mathrm{dom}(h)$ (finite, and covers all remaining $l \in \mathsf{Loc} \setminus \mathrm{dom}(h)$ since $\mathrm{dom}(h) \subseteq \mathrm{supp}(h)$).
- **N1 — RESOLVED (`PROOF.md:88`):** Changed "all FM-continuous functions" to "all finitely supported functions $f : \mathsf{Heap} \times \mathsf{cont} \to \mathsf{Obs}$ preserving least upper bounds of finitely supported $\omega$-chains" (which also implies monotonicity via 2-element $\omega$-chains).
- **N2 — RESOLVED (`PROOF.md:119`):** Added explicit 1-line derivation of $\mathrm{supp}(h'') \cap (S_N \setminus S_m) = \emptyset$ and $\mathrm{supp}(h'') \cap (T \setminus S_N) = \emptyset$ with $\pi \in \mathrm{Fix}(T)$, yielding $\mathrm{supp}(\pi \cdot h'') \setminus S_m = \mathrm{supp}(\pi \cdot h'') \setminus T$.
- **N3 — RESOLVED (`PROOF.md:124`):** Noted field-`1` symmetry for update and lookup, corrected $v \in \mathrm{supp}(h)$ to $\mathrm{supp}(v) \subseteq \mathrm{supp}(h)$ ($v$ may be an integer or $\mathsf{def}$), and explicitly bridged $\mathrm{supp}(g) \cup \mathrm{supp}(h)$ to $\mathrm{supp}(f) \cup \mathrm{supp}(h)$ via the Lemma 4 parenthetical (`PROOF.md:100`, shifting $g$'s witness to avoid $T = \mathrm{supp}(f) \cup \mathrm{supp}(g) \cup \mathrm{supp}(h)$ outside $\mathrm{supp}(g) \cup \mathrm{supp}(h)$) followed by Lemma 4(2) — verified completely sound against `PROOF.md:96–100`.
- **N4 — RESOLVED (`PROOF.md:157, 161, 165`):** Updated $\mathrm{ran}(\rho)$ to $\mathrm{ran}(\rho) \cap \mathsf{Loc}$ in all three places.
- **N5 — RESOLVED (`PROOF.md:81, 207`):** Updated $r_{\mathrm{cnt}}$ citation to `paper.tex:L3032–3041` with `L3038` noted for the $i \neq l$ source typo (confirmed directly against `paper.tex:3032–3041`); changed $P_1 \cap P_2$ and $Q_1 \cap Q_2$ inside assertion brackets to $P_1 \land P_2$ and $Q_1 \land Q_2$.
- **N6 — RESOLVED (`PROOF.md:175`):** Renamed the Step 5 zigzag index from $r$ to $j$ with explicit bounds $(b_j, c_j) \in u$ ($0 \le j \le m$) and $(b_{j+1}, c_j) \in u$ ($0 \le j < m$), avoiding collision with the outer world $r$.
- **N8 — RESOLVED (`PROOF.md:231–235`, `TARGET.md:74–76`):** Added explicit Scope and Non-Claims sections covering non-peer-reviewed / non-Lean status, inherited Birkedal–Yang (2008) framework (including Prop. 7.1's tacit finite-support assumption on $q$ and Prop. 7.2's scope), and non-holding of the stronger arbitrary non-$\mathrm{EQ}$ relation quadruple conjunction schema.
- **Remaining harmless minor nits (non-blocking):** **N7** (raw LaTeX macros/labels in `PROOF.md`) and **N9** (minor inline comments & `AugAssign`/`complex` AST check in `verify.py`, intentionally untouched so `verify.py` stays byte-identical; R1 `grep` already confirmed zero disallowed ops/constants).

### 9.2 Hash & Receipt Consistency

- `TARGET.md:72` records `PROOF.md` SHA-256 `65b33687636b543324268b695aaee00f7df577db3e216e46a90cc47cbc3dec51` — **exact match**.
- `TARGET.md:72` records `verify.py` SHA-256 `d953b84ae9a1e7fc3df388b781454f30b1bb9daa13e3df30138304af5eca58c9` — **exact match** (byte-identical to R1).
- All 4 files under `notes/` have SHA-256 digests identical to R1 (untouched, unread).
- No regressions introduced by any hunk of the diff.

### 9.3 R2 Author Verifier Execution (Verbatim)

Command:
```bash
.venv/bin/python -B -W error -u targets/birkedal-yang-lmcs2008-param-sep-conjunction/verify.py
```

- **Exit code:** `0`
- **Stderr:** empty (`0` bytes)
- **Verbatim stdout** (matches `TARGET.md:72` and R1 verbatim):
```text
AST_SELF_AUDIT=PASS nodes=5011
R_DCP_1V_OK dcp_n=17 monoid=289 dcp_dist=4913 eq_dd=272 eq_dist=4352 post_conj=4352 quad_conj=8453/8453 frame_imp=1008 diag_fail=598
R_DCP_2V_SHARP_OK checks_2v=228 cps_prem=324 non_eq_dd=PASS eqv_cps=PASS swap_fresh=PASS orbit_tweak=PASS
R_DCP_3V_ZIGZAG_OK lhs=1 rhs=2 zchecks=16
ALL_CHECKS_PASSED
```
