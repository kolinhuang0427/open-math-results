# Adversarial Audit Report (Pass 1, Blind) — `liberatore-jair4608-revision-history`

**Auditor:** `audit-1` (`auto`, strictly blind: read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the canonical *JAIR* VoR; no files in `notes/` or prior board commentary were read)  
**Target:** `targets/liberatore-jair4608-revision-history/`  
**Verdict:** **`PASS`** (Both open questions from §5 pp. 300–301 and §8 p. 310 — Theorem 1 for Q1, Theorem 2 covering all `12/12` ordered pairs under unrestricted Definition 2 for Q2, and Proposition 1 proving $\mathcal{G}_2(\mathrm{res}) \subseteq \mathcal{G}_2(\mathrm{nat})$ for all finite variable sets — plus `TARGET.md` and `verify.py` are mathematically sound and independently verified; minor non-blocking polish notes are recorded in §2.2.)

---

## 1. Canonical Primary-Source (VoR) Verification — PASS

Fetched directly from *JAIR* and Crossref DOI:

- **Landing page:** `https://www.jair.org/index.php/jair/article/view/10930` — HTTP `200`, `0` errata / corrigenda / retractions / addenda on *JAIR*.
- **DOI resolution:** `https://doi.org/10.1613/jair.4608` — HTTP `200`, resolves directly to `https://www.jair.org/index.php/jair/article/view/10930`.
- **Canonical VoR PDF:** `https://www.jair.org/index.php/jair/article/download/10930/26051` — HTTP `200`, exact size `300,129` bytes, `43` pages (journal pp. 287–329, `Submitted 10/14; published 02/15`), exact SHA-256:
  `4366d7c3f3ab75df91abce56f956cd938a96dbef36a20a9491b3c6ee523e2598` (exact match to `TARGET.md` lines 11 and 17).
- **Visual & text inspection of VoR PDF pages 1–10, 14–16, and 20–24 (journal pp. 287–296, 300–302, 306–310):**
  - **Definitions verified against VoR:**
    - Def. 1 & Def. 2 (p. 290, PDF p. 4): revision sequence $[K_0, P_1, K_1, \dots, P_n, K_n]$ of consistent formulae; total preorder $C = [C(0), C(1), \dots, C(m)]$ with $C(0) \neq \emptyset$ explicitly permitting empty classes for index $\ge 1$.
    - Def. 3 (`nat`, p. 293, PDF p. 7) & Def. 4 / Theorem 3 (natural-compatibility, p. 295, PDF p. 9).
    - Def. 5 (`res`, p. 296, PDF p. 10): exact $(j - 1)/2$ integer-division splitting formula.
    - Def. 7 (`lex`, p. 301, PDF p. 15): exact $k \le j - i$ formula.
    - Def. 10 (`rei`, $m = 1$, p. 306, PDF p. 20): $C_P(j) = (C(j - 1) \setminus \mathrm{Mod}(P)) \cup (C(j + i) \cap \mathrm{Mod}(P))$ with $C(-1) = \emptyset$ (keeping empty internal classes, which underlies Def. 11–12 and Lemmas 16–20 on pp. 307–309).
  - **Verbatim open-question quotes verified against VoR:**
    - Q1 (§5 p. 301, PDF p. 15; §8 p. 310, PDF p. 24): `TARGET.md` lines 22–23 match the VoR visually word-for-word.
    - Q2 (§8 p. 310, PDF p. 24): `TARGET.md` line 26 matches the VoR visually word-for-word.

---

## 2. Adversarial Line-by-Line Audit of `COUNTEREXAMPLE.md`

### 2.1 Theorems, Witnesses, and Proposition 1 — ALL SOUND

- **Theorem 1 (Question 1, `COUNTEREXAMPLE.md` lines 25–53):**
  - Witness $S_1 = [\{w_3\}, \{w_1\}, \{w_1\}, \{w_0, w_2\}, \{w_2\}]$ (`(8, 2, 2, 5, 4)`).
  - Step 1 ($P_1 = \{w_1\}$) fixes $C_1(0) = \{w_1\}$ and leaves the relative order of $w_0, w_2 \notin P_1$ invariant under all four semantics — including unrestricted Def. 2 with arbitrary empty internal classes under $\mathrm{rei}$ (both $w_0$ and $w_2$ shift up by $+1$, preserving $p_2 < p_0$ whether empty classes are kept or stripped). Thus $C$ generates $S_1$ iff $C(0) = \{w_3\}$ and $w_2 <_C w_0$.
  - $C_A = [\{w_3\}, \{w_1, w_2\}, \{w_0\}]$ and $C_B = [\{w_3\}, \{w_2\}, \{w_0, w_1\}]$ each have $5$ strict pairs and are incomparable under $\subseteq$; for every generating total preorder $C$, transitivity of $\le_C$ forbids $w_0 \le_C w_1 \le_C w_2$, forcing either $<_{C_A} \subseteq {<}_C$ or $<_{C_B} \subseteq {<}_C$. Hence no unique least discriminating total preorder exists under any of $\mathrm{nat}, \mathrm{res}, \mathrm{lex}, \mathrm{rei}$. Correctly notes in the Remark (line 53) and `TARGET.md` line 55 that $<_{C_A} \cap {<}_{C_B}$ is a strict partial order rather than a total preorder. Airtight.
- **Theorem 2 (Question 2 — all `12/12` ordered pairs under unrestricted Def. 2, lines 57–99):**
  1. *$S_{\mathrm{lex}} = (1, 6, 2, 5, 4)$ for $\mathrm{lex} \setminus \{\mathrm{nat}, \mathrm{res}, \mathrm{rei}\}$ (lines 63–67):* Sound. Generated under $\mathrm{lex}$ by $[\{w_0\}, \{w_1\}, \{w_2, w_3\}]$. Under $\mathrm{nat}$ and $\mathrm{res}$, $w_0 \in C(0)$ stays strictly below $w_2 \in C(p)$ ($p \ge 1$). Under unrestricted $\mathrm{rei}$ (even with arbitrary empty internal classes), $w_1 \in C(i)$ ($i \ge 1$) and $w_2 \in C(q)$ ($q \ge i + 1$) place $w_0 \in C_1(1)$ (non-empty) and $w_2 \in C_1(q - i)$ with $q - i \ge 1$, forcing $w_0 \le_{C_1} w_2$ (and independently confirmed by zero Lemma 20 movers: $w_0$ forces $V(2) = 0$ while $w_2$ requires $V(2) > 0$).
  2. *$S_{\mathrm{rei}} = (1, 6, 2, 5, 5)$ for $\mathrm{rei} \setminus \{\mathrm{nat}, \mathrm{res}, \mathrm{lex}\}$ (lines 70–74):* Sound. Generated under $\mathrm{rei}$ (both keep and strip) by $[\{w_0\}, \{w_1\}, \{w_2, w_3\}]$ since $C_1(0) = \{w_1\}$, $C_1(1) = \{w_0, w_2\}$ (no empty class below index $2$). Impossible under $\mathrm{nat}/\mathrm{res}$ ($w_0 <_{C_1} w_2$) and $\mathrm{lex}$ ($w_2 <_{C_1} w_0$).
  3. *$S_{\mathrm{nat}} = (1, 3, 1, 6, 6)$ for $\mathrm{nat} \setminus \{\mathrm{res}, \mathrm{lex}\}$ and $\mathrm{rei} \setminus \mathrm{res}$ (lines 76–80, 85):* Sound. Generated under $\mathrm{nat}$ by $[\{w_0\}, \{w_1, w_2, w_3\}]$ and under $\mathrm{rei}$ (both keep and strip) by $[\{w_0\}, \{w_2\}, \{w_1, w_3\}]$ ($w_1, w_2$ tie in $C_1$). Impossible under $\mathrm{res}$ (Def. 5 maps $w_1 \in P_1$ to odd index $2p_1 + 1$ and $w_2 \notin P_1$ to even index $2p_2 + 2$, never tying) and $\mathrm{lex}$ ($w_1 <_{C_1} w_2$).
  4. *$S_{\mathrm{rl}} = (1, 3, 1, 6, 4)$ for $\mathrm{res} \setminus \mathrm{lex}$ and $\mathrm{rei} \setminus \mathrm{lex}$ (line 83):* Sound. Generated under $\mathrm{res}$ by $[\{w_0\}, \{w_2\}, \{w_1, w_3\}]$ and under $\mathrm{rei}$ (both keep and strip) by $[\{w_0\}, \{w_2\}, \{w_3\}, \{w_1\}]$. Impossible under $\mathrm{lex}$ ($w_1 <_{C_1} w_2$). *(See Minor Polish Note 1 below.)*
  5. *Canonical-only $S_{\mathrm{nr}} = (1, 3, 1, 14, 12)$ distinction (line 84):* Accurately identified! Impossible on canonical non-empty-class initial preorders under $\mathrm{rei}$, while $C = [\{w_0\}, \{w_2, w_3\}, \emptyset, \{w_1\}]$ generates $S_{\mathrm{nr}}$ under Def. 10 (confirmed directly in our clean-room test).
  6. *$S_{\mathrm{res}} = (3, 12, 12, 5, 4, 3, 1)$ for $\mathrm{res} \setminus \mathrm{nat}$ (lines 89–93):* Sound. Generated under $\mathrm{res}$ by $[\{w_0, w_1\}, \{w_2, w_3\}]$. Impossible under $\mathrm{nat}$ because $w_0, w_1 \in K_0$ remain tied through $C_2$ (equivalently, natural-compatibility Def. 4 forces $K_3 = K_0 \cap P_3 = \{w_0, w_1\} \neq \{w_0\}$).
  7. *$S_{\mathrm{nr3}} = (15, 10, 10, 3, 2, 9, 8)$ for $(\mathrm{nat} \cap \mathrm{res}) \setminus \mathrm{rei}$ unconditionally (lines 95–99):* Sound and completely airtight. Generated under $\mathrm{nat}$ and $\mathrm{res}$ by $[W]$. Under unrestricted Def. 2, $K_0 = W$ forces $C_0(0) = W$ and $C_0(j) = \emptyset$ for all $j \ge 1$ (any trailing empty classes are inert under Def. 10), deterministically yielding $C_1 = [\{w_1, w_3\}, \{w_0, w_2\}]$ and $C_2 = [\{w_1\}, \{w_0, w_3\}, \{w_2\}]$ (zero empty classes at every step, hence identical under keep and strip), giving $K_3 = \{w_0, w_3\} \neq \{w_3\}$. Independently confirmed via Liberatore's Lemmas 16–20: $w_1 \models K_0, K_1, K_2 \implies V(1) = V(2) = 0$, whence $M_V(w_0, 0, 3) = M_V(w_3, 0, 3) = 1 - V(3)$, contradicting $w_3 \models K_3$ vs. $w_0 \not\models K_3$ (`0` reinforcement movers).
- **Proposition 1 ($\mathcal{G}_2(\mathrm{res}) \subseteq \mathcal{G}_2(\mathrm{nat})$ for every finite variable set, lines 101–103):** Sound. Refining every class $C(p)$ ($p \ge 1$) into $(C(p) \cap P_1, C(p) \setminus P_1)$ while keeping $C'(0) = C(0)$ preserves $K_1 = C(i) \cap P_1$ for both $i = 0$ and $i \ge 1$, and makes $(C')^{\mathrm{nat}}_{P_1}$ have the exact same non-empty class sequence as $C^{\mathrm{res}}_{P_1}$, yielding the same $K_2$ on any $P_2$.

### 2.2 Minor Non-Blocking Polish Notes

1. **`COUNTEREXAMPLE.md` line 83 (index-number parenthetical nit):** For $S_{\mathrm{rl}}$ under $\mathrm{res}$ starting from $[\{w_0\}, \{w_2\}, \{w_1, w_3\}]$, line 83 writes *"($w_2$ stays in class $2$ below $w_1$ in class $3$)"*. In 0-based indexing, the normalized preorder $C_1 = [\{w_0\}, \{w_2\}, \{w_1\}, \{w_3\}]$ has $w_2$ in class `1` and $w_1$ in class `2` (and unstripped exact Def. 5 has $w_2$ in class `4` and $w_1$ in class `5`; "class 2 / class 3" reflects 1-based counting). The order $w_2 <_{C_1} w_1$ and $K_2 = \{w_2\}$ are completely correct.
2. **`TARGET.md` line 17 (minor prose formatting):** Ends with `` `errat=[]` `` (shorthand for zero errata on *JAIR*; not an internal path or telemetry leak, though plain prose `"0 errata on JAIR"` would read more cleanly).

---

## 3. Verification Script (`verify.py`) & Independent Clean-Room Checks — PASS

### 3.1 Existing Verifier Execution & Independent AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/liberatore-jair4608-revision-history/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=2579
  Q1_ALL_FOUR_OK preorders=75 min_size=5 min_count=2
  Q2_N2_MATRIX_OK pairs_nonempty=11 zero_pairs=[('res', 'nat')]
  Q2_N3_RES_NOT_NAT_OK seq=(3, 12, 12, 5, 4, 3, 1)
  Q2_N3_UNRESTRICTED_NR_NOT_REI_OK seq=(15, 10, 10, 3, 2, 9, 8)
  REI_KEEP_AND_STRIP_OK checked=19
  ALL_CHECKS_PASSED
  ```
- **Independent AST audit of `verify.py`:**
  - Total AST nodes: `2579`.
  - Exact imports: `['ast', 'sys']`.
  - Zero `float` / `complex` literals; zero `Div`, `FloorDiv`, `Pow`, `Mod`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`, `Invert` operators; zero calls to `float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`, or `divmod`. (The only `ast.Name` tokens matching `float`/`complex` occur at line 24 inside `ast_self_audit`'s own `isinstance(node.value, (float, complex))` check.)
  - Logic review confirms faithful encoding of all four revision semantics (including both keep-empty and strip-empty variants of `rei`), Q1 minimality check across all `75` total preorders, exhaustive $n = 2$ matrix across all `12` ordered pairs, and explicit checks of $S_{\mathrm{res}}$ and $S_{\mathrm{nr3}}$.

### 3.2 Zero-Shared-Code Clean-Room Verification

Wrote and executed an independent clean-room script in `/tmp/audit_liberatore/clean_room.py` (deleted after verification) coded directly from Liberatore (2015) VoR PDF definitions:
- Exact Def. 3 (`nat`) + Def. 4 / Theorem 3 natural-compatibility oracle;
- Exact Def. 5 (`res`, integer `(j - 1) // 2` formula);
- Exact Def. 7 (`lex`, `i, j` formula);
- Exact Def. 10 (`rei`, keeping and stripping empty classes) **plus** exact Def. 11–12 / Lemma 20 reinforcement-mover decision procedure ($0 \le V(t) \le 2^t - 1$), which decides generability over **all** unrestricted Def. 2 initial total preorders with arbitrarily many empty internal classes;
- Direct expansion of all `75` canonical preorders with up to `2` empty classes per internal gap (`1,015` Def. 2 preorders) verifying Q1 on $S_1$ and Q2 on all `6` witnesses ($S_{\mathrm{lex}}, S_{\mathrm{rei}}, S_{\mathrm{nat}}, S_{\mathrm{rl}}, S_{\mathrm{res}}, S_{\mathrm{nr3}}$) plus the canonical-vs-unrestricted behavior of $S_{\mathrm{nr}}$ (`snr_empty_rei=True`, `snr3_movers=0`);
- Constructive verification of Proposition 1's $C \mapsto C'$ transformation across all `75 × 15 = 1,125` pairs $(C, P_1)$ on $W = \{w_0, w_1, w_2, w_3\}$.

**Verbatim clean-room stdout:**
```text
CLEAN_Q1_OK canon=75 expanded_empty=1015 gen_stricts=5 min_count=2 min_size=5
CLEAN_Q2_ALL12_UNRESTRICTED_OK witnesses=6 pairs_covered=12 snr_empty_rei=True snr3_movers=0
CLEAN_PROP1_CONSTRUCTIVE_OK pairs_checked=1125
CLEAN_ROOM_ALL_OK
```

---

## 4. Metadata, Repository & Hygiene Checks — PASS

- **`tools.gen_index.parse_target_md` on `TARGET.md`:** Clean parse with non-empty flat `source:` (`Paolo Liberatore, Revision by History, Journal of Artificial Intelligence Research 52 (2015), pp. 287-329, Section 5 (pp. 300-301) and Section 8 (p. 310)`), `status: 'candidate'`, `owner: 'scout-3'`, `identifiers: ['doi:10.1613/jair.4608', 'jair:10930']`.
- **Leak checks (`TARGET.md`, `COUNTEREXAMPLE.md`):** `0` occurrences of `## Literature Check`, `notes/`, `file://`, `AUDIT_SHORTLIST`, swarm telemetry, or `TODO`/`FIXME`.
- **LaTeX delimiter parity:**
  - `TARGET.md`: `$$` = `0` (even), `$` = `120` (even), `0` odd-`$` lines.
  - `COUNTEREXAMPLE.md`: `$$` = `8` (even), `$` = `856` (even), `0` odd-`$` lines.
- **`## Scope and Non-Claims`:** Present in `TARGET.md` (lines 52–57) explicitly stating `"this work is not externally peer-reviewed and is not formalized in Lean 4"`, clarifying total vs. partial preorder for Q1, $m = 1$ for `rei`, and canonical vs. unrestricted empty-class behavior.
- **Sibling target scan across `targets/*/TARGET.md`:** `0` sibling targets.
- **Workspace hygiene:** `0` `__pycache__` directories; `/tmp/audit_liberatore` removed; `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` left untouched.
