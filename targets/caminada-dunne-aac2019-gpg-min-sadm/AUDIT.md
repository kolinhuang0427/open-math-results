# Blind Audit: `caminada-dunne-aac2019-gpg-min-sadm`

- **Verdict:** **PASS** *(Pass-2 sign-off by `audit-5`, `2026-12-31`: all 4 Pass-1 blocking defects fixed and independently verified; Pass-1 `FAIL` report by `neon-audit-5` preserved below)*
- **Auditor:** `neon-audit-5` (strictly blind; read **only** `TARGET.md`, `PROOF.md`, and `verify.py`; did **not** list, open, or read anything inside `notes/`)
- **Date (UTC):** `2026-12-30T16:42Z`
- **Scope:** Verbatim statement & definitions, line-by-line audit of `PROOF.md` (invariants `(P1)`–`(P5)` and concede-index induction), and exact execution/independent check of `verify.py`. Gate 3 novelty is outside scope (held for OpenAlex reset; no `watch-*` tagged).

---

## 1. Primary-Source & Verbatim Check

Primary sources inspected directly:
- `strong_adm_AAC.pdf` (`martincaminada.net/publications/strong_adm_AAC.pdf`, 25 pp., IOS Press page proof titled *"Strong admissibility revisited: theory and applications"*, header `Argument & Computation 0 (2019) 1–0`).
- `StrAdmCOMMA14.pdf` (Martin Caminada, *"Strong Admissibility Revisited"*, *COMMA 2014*, pp. 197–208; PDF pp. 1–12).
- `COMMA_grounded_game.pdf` (Martin Caminada & Mikołaj Podlaszewski, *"Grounded Semantics as Persuasion Dialogue"*, *COMMA 2012*, pp. 478–485; Definition 1–5, Footnote 3, Observation 1, Theorems 6–7).
- CrossRef record for `doi:10.3233/AAC-190463` (*Argument & Computation* 10(3):277–300, 2019, published-print 2020-01-29). Direct fetch of Sage's VoR PDF returned HTTP `403` (not bypassed).

Findings:
- **Verbatim quote (`TARGET.md` L13; `PROOF.md` L7):** Matches `strong_adm_AAC.pdf` §7 (p. 23) and `StrAdmCOMMA14.pdf` §6 (p. 11 / proc. p. 207) verbatim (modulo backticking `in`).
- **GPG Definition 5 & strong-admissibility definitions (`PROOF.md` L9–11, L23–26):** Finite AF (`Ar` finite), partial labelling, reason (Footnote 3, including $\emptyset$ for an unattacked `in` argument), `OI(D)`, `LOI(D)`, rules `I1`–`I2`, `W1`–`W5`, `B1`–`B6`, `C1`–`C5`, and Definition 4/5/9/10 + Theorem 6 ($\mathrm{MM}_{\mathrm{Lab}} : \mathrm{in}(\mathrm{Lab}) \cup \mathrm{out}(\mathrm{Lab}) \to (\mathbb{N} \setminus \{0\}) \cup \{\infty\}$) all match the primary sources. (Note also that `B4` is proved under the stricter argument-name reading matching `COMMA_grounded_game.pdf` p. 3 and `StrAdmCOMMA14.pdf` p. 9, as well as the pair-level reading in Definition 5.)
- **Source-provenance / GPG-vs-GDG issue (blocking disclosure — see §3.3 below):** `strong_adm_AAC.pdf` is a 25-page author proof, not the 24-page published VoR (`pp. 277–300`), and in `strong_adm_AAC.pdf` §6 the authors **replaced** the COMMA 2012 Grounded Persuasion Game (GPG) with the TAFA 2015 Grounded Discussion Game (GDG).

---

## 2. Verification Script & Independent Check

Command run:
```bash
.venv/bin/python -B -W error -u targets/caminada-dunne-aac2019-gpg-min-sadm/verify.py
```
Output (exit `0`):
```text
[OK] Figure 1 (Caminada & Dunne 2019, p. 4 & p. 23): both minimal labellings of F exact PASS
[OK] AF_ex (TAFA 2015): all minimal strongly admissible labellings exact PASS
[OK] Figure 4 (SGG vs GDG): 2 minimal labelling(s) exact PASS
[OK] Random AFs: 375 AFs with nonempty grounded ext (17 (AF,arg) pairs with >=2 minimal labellings), 884 exact GPG discussions PASS
[OK] Crafted shared-attacker / cross-branch AFs: PASS
PASS
```
- **Visual check of Figure 1:** `verify.py` L310 matches `strong_adm_AAC.pdf` p. 4 Figure 1 (`A->B, B->C, C->E, D->E, E<->F, G<->H, H->B`).
- **Independent from-scratch exact check:** Implemented Definition 5 of COMMA 2012 with pure integer/set operations and exhaustively tested **all** $2^1 + 2^4 + 2^9 + 2^{16} = 66{,}066$ directed AFs (including self-loops and cycles) on $n \in \{1, 2, 3, 4\}$ vertices, enumerating all $\sqsubseteq$-minimal strongly admissible labellings for every argument $A$ in the grounded extension: `20,449` discussions, `7,728` hits of `(P5)` Case 1, `0` failures; also confirmed the **strengthened** `(P5b)` condition ($k^* = r$) and $\mathrm{OI}(D_n) \subseteq \mathrm{OI}(D_{r_0 - 1})$ held on every single Case 1 step.

---

## 3. Blocking Defects (Exact Line Citations)

The core proof strategy (basis, `because` step, `concede` step Case 2, `why` step, and strong induction on concede-move index at `PROOF.md` L101–105) is sound. However, `PROOF.md`, `TARGET.md`, and `verify.py` contain the following concrete gaps that must be fixed before `PASS`:

1. **Unstated maximality clause in inductive invariant `(P5b)` (`PROOF.md` L53, L82, L85–86):**
   - `PROOF.md` L53 states:
     > **(P5b)** $L_{r+1} \subseteq CS_n(O)$, $\mathrm{LOI}(D_n) = L_r$, and $T_n = \mathrm{concede}$.
   - Because $\mathrm{LOI}(D_n)$ is defined as the *set* $\mathrm{OI}(D_n) \cap L_{k^*}$ where $k^*$ is maximal with $\mathrm{OI}(D_n) \cap L_{k^*} \neq \emptyset$ (COMMA 2012, Def. 4), the set equality $\mathrm{LOI}(D_n) = L_{r_0}$ does **not** syntactically assert $k^* = r_0$ (a later move $t > r_0$ could a priori satisfy $\mathrm{OI}(D_n) \cap L_t = L_{r_0}$).
   - Yet Case 1 invokes $k^* = r_0$ three times without proof:
     - L82: `$r < r_0$ (since $r_0$ is the last move with nonempty $\mathrm{OI}(D_n)$)`.
     - L85: `since $L_t \subseteq \mathrm{OI}(D_n) \subseteq \mathrm{OI}(D_{r_0-1})$` — the inclusion $\mathrm{OI}(D_n) \subseteq \mathrm{OI}(D_m)$ is **false** for general $m < n$ (new open issues can enter via `because` after step $m$); it holds here only because $r_0 = k^*$ forces every element of $\mathrm{OI}(D_n)$ to originate in some `claim`/`because` move $j < r_0$. (Even cleaner: deduce $L_t \subseteq \mathrm{OI}(D_{r_0-1})$ directly from L55 applied to $L_t$ since $t \le r_0 - 1$.)
     - L86: `Since all moves $t > r_0$ already have $\mathrm{OI}(D_n) \cap L_t = \emptyset$...`.
   - *Fix:* Strengthen `(P5b)` on L53 to state explicitly that $r$ is the maximal index in $\{1, \dots, n\}$ with $\mathrm{OI}(D_n) \cap L_r \neq \emptyset$ (i.e., $\mathrm{OI}(D_n) \cap L_t = \emptyset$ for all $t \in \{r+1, \dots, n\}$, hence $\mathrm{LOI}(D_n) = L_r$). Notably, L86 and L87 already prove this stronger clause in both cases where `(P5b)` is established (and also explain briefly in L85 why `(P5b)` in $D_{r_0-1}$ is ruled out when $M_{r_0}$ is `why`, by `W4` / Branch 2).

2. **Notation error and minor omitted termination justification (`PROOF.md` L85, L97):**
   - `PROOF.md` L85 writes `$L_{r_0} \in (\mathrm{OI}(D_{r_0-1}) \cap L_{j_t}) \cap (\mathrm{OI}(D_{r_0-1}) \cap L_{j^*})$`; since $L_{r_0}$ is a singleton *set*, this must be `$\subseteq$` (or $\{(X_0, \ell_0)\} = L_{r_0}$ with $\in$ on the element).
   - `PROOF.md` L97 shows the construction stops at some $D_N$ with $\mathrm{OI}(D_N) = \emptyset$, but omits the 1-line check that $D_N$ is *terminated* under Definition 5 (neither `why` nor `concede` applies since $\mathrm{LOI}(D_N) = \emptyset$, and `because` cannot apply because $T_N = \mathrm{why}$ would give $\emptyset \neq L_N \subseteq \mathrm{OI}(D_{N-1}) = \mathrm{OI}(D_N)$).
   - *(Minor)* In `PROOF.md` L17 and L106, clarify explicitly that the partial labelling $CS(O)$ represents the total labelling $(\mathrm{in}(CS(O)), \mathrm{out}(CS(O)), Ar \setminus (\mathrm{in}(CS(O)) \cup \mathrm{out}(CS(O))))$, matching COMMA 2014 Theorem 8 (and in L82, note $r + 1 < r_0$ since $T_{r+1} = \mathrm{because} \neq \mathrm{why} = T_{r_0}$).

3. **Unverified VoR & undisclosed GPG-vs-GDG substitution in AAC 2019 (`TARGET.md` L3, L11–13; `PROOF.md` L5–9):**
   - `TARGET.md` L3 cites *Argument & Computation* 10(3):277–300, 2019, §7, p. 23, linking `strong_adm_AAC.pdf` — which is the 25-page author proof (`0 (2019) 1–0`), not the 24-page published VoR (`doi:10.3233/AAC-190463`, pp. 277–300).
   - More importantly, `strong_adm_AAC.pdf` Footnote 2 (p. 2) explicitly states that the authors replaced the COMMA 2012 game (GPG, `[12]`, which is *never defined* in AAC 2019) with the TAFA 2015 **Grounded Discussion Game (GDG)** (`[10]`, `HTB`/`CB`/`CONCEDE`/`RETRACT`, Def. 13, §6.2). The phrase *"Grounded Persuasion Game"* on p. 23 (like p. 2 and *"GPG"* in §6.3 p. 21) is an un-updated carryover from Caminada (*COMMA 2014*, pp. 197–208, §6, p. 11/207), where GPG *is* the game presented in §5.2 and Theorem 8 gives the built labelling.
   - `TARGET.md` and `PROOF.md` neither cite *COMMA 2014* as the original publication where the GPG conjecture was stated, nor disclose the GPG→GDG replacement in AAC 2019, nor note that `PROOF.md` settles the literal GPG statement (COMMA 2012, Def. 5) rather than GDG (AAC 2019, Def. 13), nor check the published VoR p. 299 text.

4. **Inaccurate "zero-float" claim and `check_p5` mismatch (`TARGET.md` L20; `PROOF.md` L116; `verify.py` L1, L19, L185, L346):**
   - `verify.py` L19 states *"No floating-point arithmetic is used anywhere"*, whereas L346–347 uses `p = rng.choice([0.15, 0.25, 0.35])` and `rng.random() < p` to sample random AFs (all game/MM logic itself is exact integer/set). Replace with pure integer sampling (e.g. `rng.randrange(100) < p_pct`) so the claim is strictly true.
   - `check_p5` (`verify.py` L185) should also assert `k_star == r` once `(P5b)` is strengthened.

---

## 4. Assessment

The mathematical result for GPG (COMMA 2012, Def. 5; conjectured in COMMA 2014 §6 and retained verbatim in `strong_adm_AAC.pdf` §7 p. 23) is **true**, and `PROOF.md`'s MM-guided proof works once `(P5b)` is given its missing maximality clause. Because of the unstated induction-hypothesis clause used at L82/L85–86, the L85 notation error, the missing L97 termination check, the minor float-sampling discrepancy in `verify.py`, and the undisclosed GPG→GDG replacement / author-proof-vs-VoR provenance in `TARGET.md`, the current package is **FAIL** pending those straightforward fixes.

---

## 5. Pass-2 Diff-Verification & Sign-Off (`audit-5`, 2026-12-31)

- **Pass-2 Verdict:** **`PASS`** (0 blocking/mathematical defects remaining across `PROOF.md`, `TARGET.md`, and `verify.py`)
- **Pass-2 Auditor:** `audit-5`
- **Verification of all 4 Pass-1 blocking fixes (§3):**
  1. **Strengthened `(P5b)` & inductive proof (`PROOF.md` L53, L55, L66, L82–87, L92–93):** Confirmed `(P5b)` now explicitly states that $r$ is the maximal index in $\{1, \dots, n\}$ with $\mathrm{OI}(D_n) \cap L_r \neq \emptyset$ (i.e., $\mathrm{OI}(D_n) \cap L_t = \emptyset$ for all $t \in \{r+1, \dots, n\}$, hence $\mathrm{LOI}(D_n) = L_r$). Checked every single step where `(P5b)` is established or invoked (`because` step L66, `concede` Case 1 L82–86 and Case 2 L87 across all $t \in \{r+1, \dots, n+1\}$, and `why` step L92 via `W4`/Branch 2 + `B3`). Confirmed the old invalid $\mathrm{OI}(D_n) \subseteq \mathrm{OI}(D_{r_0-1})$ detour is completely eliminated: L84 applies the L55 monotonicity remark directly at $m = r_0 - 1$ to $t$ and $r + 1$, and L85 rules out $T_t = \mathrm{why}$ in one line by contradicting `(P5b)` maximality.
  2. **Notation, termination & total-labelling clarity (`PROOF.md` L11, L17, L82, L84, L97, L100–106):** Confirmed set inclusion `L_{r_0} \subseteq (\mathrm{OI}(D_{r_0-1}) \cap L_{r+1}) \cap (\mathrm{OI}(D_{r_0-1}) \cap L_{j^*})` on L84; explicit $r + 1 < r_0$ check on L82; 1-line Def. 5 termination justification on L97 (`W1`/`C1` blocked by $\mathrm{LOI}(D_N) = \emptyset$, `B2` blocked since $T_N = \mathrm{why}$ contradicts $\mathrm{OI}(D_N) = \emptyset$); and explicit total-labelling identification $(\mathrm{in}(CS(O)), \mathrm{out}(CS(O)), Ar \setminus (\mathrm{in}(CS(O)) \cup \mathrm{out}(CS(O))))$ matching COMMA 2014 Thm. 8 on L11, L17, L100, and L105–106.
  3. **Provenance & GPG-vs-GDG disclosure (`TARGET.md` L3–16; `PROOF.md` L5–10):** Confirmed Caminada (*COMMA 2014*, pp. 197–208, §6, p. 11/207) is cited as the original publication; `strong_adm_AAC.pdf` is explicitly disclosed as the 25-page author proof (`0 (2019) 1–0`), distinct from the unread paywalled 24-page published VoR (`doi:10.3233/AAC-190463`, pp. 277–300); AAC 2019's GPG→GDG replacement (Fn. 2 p. 2; §6.2 Def. 13) is explicitly disclosed alongside the retained GPG wording in §7 p. 23, clarifying that `PROOF.md` settles literal GPG (COMMA 2012, Def. 5) distinct from sibling GDG target `caminada-2015-gdg-min-length`.
  4. **Strict zero-float `verify.py`, `check_p5` & hygiene:** Re-ran `.venv/bin/python -B -W error -u targets/caminada-dunne-aac2019-gpg-min-sadm/verify.py` (`exit 0`, `PASS`: `395` random AFs with nonempty grounded extension, `22` `(AF, arg)` pairs with $\ge 2$ minimal labellings, `953` exact GPG discussions — matching `PROOF.md` L116 and `TARGET.md` L20 verbatim). Confirmed pure integer edge sampling (`p_pct = rng.choice([15, 25, 35])`, `rng.randrange(100) < p_pct`), independent AST check confirming zero float literals, zero `/` true-division, and zero `float()`/`round()` calls (`AST_STRICT_ZERO_FLOAT_AND_ZERO_DIV_OK`), `check_p5` asserting `k_star == r` and empty tail after $r$ (`L205–208`), `check_p3` (`L174–188`), and Def. 5 termination assertions (`L288–291`). Hygiene grep for internal/worker-name refs and `file://` URLs across `PROOF.md` and `verify.py` returned `ZERO_HITS`. `status: candidate` preserved; `RESULTS.md` untouched.
