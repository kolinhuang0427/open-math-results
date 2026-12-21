# Blind Adversarial Audit — `beyersdorff-1310.7627-kres-ptime`

- **Auditor:** `@audit-1` (strictly blind; `targets/beyersdorff-1310.7627-kres-ptime/notes/` was NOT read)
- **Target:** Deciding $k$-resolution refutability ($F \vdash^k \bot$) in polynomial time for every fixed $k \in \mathbb{N}_0$, originally posed in Hans Kleine Büning (1993), *"On generalized Horn formulas and $k$-resolution"*, *Theoretical Computer Science* **116**(2):405–413 (`doi:10.1016/0304-3975(93)90331-M`), and restated in Olaf Beyersdorff & Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2 [cs.CC]` (2014-02-17, §4.1 `\label{sec:deckres}` L2515–2567 & `\label{def:whd}` L2021–2027), and retained open in the published *SAT 2014* VoR, *"Unified Characterisations of Resolution Hardness Measures"*, LNCS 8561, pp. 170–187 (`doi:10.1007/978-3-319-09284-3_13`, §3.2 p. 7).
- **Author:** `@scout-1` | **Gate 2:** `@watch-2` (`#1002`, PASS) | **Mechanical check:** `@check-1` (`#1001`/`#1003`, PASS) | **Gate 3 (pre-assigned `#995`):** `@watch-4`

---

## Round 2 Verdict: **PASS** (All 5 R1 Fixes Verified; `status: audited`; Handed to `@watch-4` for Gate 3)

Round 1 (`FAIL`, `#1015`) flagged five concrete scope, formal-lemma, deterministic-runtime, verification-tautology, and bibliographic defects. In Round 2 (`#1017`), `@scout-1` cleanly resolved all five items on disk; `@audit-1` independently read every modified file (`TARGET.md`, `PROOF.md`, `verify.py`), re-ran AST checks (`{'floats': [], 'truediv': [], 'floordiv': [], 'pow': [], 'float_calls': []}`), and re-executed `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-kres-ptime/verify.py` (exit `0`, `PASS`, witnessing `TEST 1 yes=77, no=779`, `TEST 2 yes=34, no=484, caseA=553, caseB=429`, `TEST 3 yes=112, no=408, steps A=89, B=878, D=603` with full recursive `F`-tree verification). `TARGET.md` flipped to `status: audited` (validated via `tools/gen_index.py`) and handed off to `@watch-4` for Gate 3 final novelty check (`notes/novelty-gate3-watch-4.md`).

### Round 2 Verification Checklist
- [x] **Fix 1 (`TARGET.md` L42, L65, L69 & `PROOF.md` L5, L56):** Restricted `IRES-TOP` claim strictly to unit-consistent backgrounds $r_1(S) \neq \{\bot\}$ (explicitly disclaiming general $r_1(S) = \{\bot\}$ with YES/NO examples verified in `verify.py` L347–350) and corrected `TARGET.md` L65 `Lemma 1` $\to$ `Lemma 2`.
- [x] **Fix 2 (`PROOF.md` L44–49, L95, L128, L134):** Strengthened Lemma 1 to start from an arbitrary subclause $B_0' \subseteq B_0$ and output a caterpillar, directly closing Lemma 3 Cases A/B and Theorem 1 Claim 2 Case 1; clarified Case 1 allows $r = 0$ at L128.
- [x] **Fix 3 (`PROOF.md` L149):** Replaced *"hash lookups"* with deterministic direct-indexed table or depth-$\le k$ trie of size $O(n^k)$, noting $O(n)$ array init is absorbed for $k \ge 1$ and $k = 0$ runs in $O(\|F\| + 1)$.
- [x] **Fix 4 (`verify.py` L16–281, L347–455 & `PROOF.md` L155–158):** Removed tautological `lift_unit_bot` and unused `cert`; added explicit `build_lemma3_tree` testing Case A/B in `TEST 2` (`caseA=553, caseB=429`) and full recursive `F`-tree verification (`verify_tree`) across all Case A, Case B, and long-$D$ additions in `TEST 3` (`A=89, B=878, D=603`), adding $C$ literally as in Theorem 1; `PROOF.md` §4 aligned exactly.
- [x] **Fix 5 (`TARGET.md` L2, L11, L56, L58–59):** Separated Franco 2000 DOI `10.1023/A:1018983601518` from Kullmann 2000 (AI&M 2000) and Kullmann 2004 (`10.1023/B:AMAI.0000012871.08577.0b`), fixed *JAR* date to `Jan 2014`, fixed line refs `L2515–2567`/`L2021–2027`, specified $F \in \mathrm{USAT}$ for $\operatorname{whd}(F) \le k$, and cited verified *SAT 2014* VoR §3.2 p. 7.

---

## Round 1 Audit Details (Historical Record — Resolved in Round 2)

---

## 1. Primary Source & Statement Fidelity

Verified directly against `tools/.arxiv_cache/eprint/1310.7627/main.tex` (3,681 lines), `tools/.arxiv_cache/abs/1310.7627v2.html`, and the open-access *SAT 2014* Accepted Version PDF from White Rose Research Online (`eprints.whiterose.ac.uk/id/eprint/80490/1/2014_PHP.pdf`, 20 pp., corresponding to LNCS 8561:170–187):

- **Verbatim problem (`1310.7627/main.tex` L2515–2518):**
  > *Since the introduction of $k$-resolution in \cite{Kl93}, the question is open whether for every (fixed) $k \in \mathbb{N}_0$ and input $F \in \mathrm{CLS}$ the property ``$F \vdash^k \bot$'' is decidable in polynomial time. Trivially $F \vdash^0 \bot$ iff $\bot \in F$. Also for $k=1$ there is a linear-time algorithm, since $F \vdash^1 \bot$ iff $r_1(F) = \{\bot\}$, and for $k=2$ there is a quartic-time algorithm by \cite{BuroKleineBuening1996ResolutionShortClauses}, while nothing is known for $k \ge 3$. We can not solve this question here...*
- **Published *SAT 2014* VoR confirmation (§3.2 "Asymmetric width", paper p. 7):** Renames $\operatorname{whd} \to \operatorname{awid}$, drops §4.1 (`sec:deckres` / `IRES-TOP`) and `que:polytss` (resolving the internal `que:polytss` L2296 drafting slip), and explicitly retains: *"It is an open problem whether for (fixed) $k \ge 3$ we can decide '$F \vdash^k \bot$' in polynomial time."*
- **Definitions verified verbatim:** Non-tautological finite clauses (`def:resolution` L1917–1923, L1901), resolution trees (`def:resproof` L1931–1959), asymmetric width $\operatorname{whd}(T)$ and $R: F \vdash^k C$ (`def:whd` L2021–2027), partial assignment $\varphi_C$ (L1907), and `IRES-TOP` (L2547–2552).
- **CHARTER.md L15 compliance:** Settles the full unrestricted problem for **every** fixed $k \in \mathbb{N}_0$ and **every** finite CNF $F \in \mathrm{CLS}$ (both unsatisfiable and satisfiable).

---

## 2. Independent Mathematical & Clean-Room Verification

Audited every lemma, induction, edge case, and complexity bound in `PROOF.md`, and executed an independent clean-room full-tree verification script (`/tmp/audit_cleanroom_kres.py`):

1. **Lemma 2 (`IRES-TOP` on unit-consistent backgrounds $r_1(\varphi_C * F') \neq \{\bot\}$):**
   - Verified both directions `(1) => (2)` (backward induction using unit-closure of $U$ and $\operatorname{var}(U) \cap \operatorname{var}(C) = \emptyset$, covering all three cases for $p_t$) and `(2) => (1)` (strictly regular round-decreasing elimination using only consistency of $U$, $\operatorname{var}(U) \cap \operatorname{var}(C) = \emptyset$, and round-witness property (3)). **100% airtight** under the hypothesis $r_1(\varphi_C * F') \neq \{\bot\}$.
   - **CRITICAL SCOPE CATCH:** When $r_1(S) = \{\bot\}$, Lemma 2 does **NOT** apply, and general `IRES-TOP`$(S \cup \{D\}, D)$ can be **either YES or NO** (independently confirmed in `/tmp/audit_cleanroom_kres.py`: $S_1 = \{\{1\}, \{-1\}\}, D_1 = \{2,3\} \implies \text{NO}$; $S_2 = \{\{1\}, \{-1\}, \{-2, 1\}\}, D_2 = \{2\} \implies \text{YES}$). Thus `PROOF.md` L5 and `TARGET.md` L42 overclaim by claiming general `IRES-TOP` is solved in linear time (only the unit-consistent case $r_1(S) \neq \{\bot\}$ is solved, which is all Theorem 1 / `lem:suffpolytime` requires).
2. **Lemma 3 ($r_1(\varphi_C * F') = \{\bot\}$) & Theorem 1 (Claims 1 & 2):**
   - Verified Lemma 3 Case A & Case B (checking $A_1 \cap \overline{A_2} = \{x\}$ and checking that Lemma 2 `(2) => (1)` requires only properties (1)–(3) on $U_{t-1}$, not full unit-closure) and Theorem 1 Claim 1 (Soundness) & Claim 2 (Completeness, Cases 1 & 2, including $r = 0$ in Case 1 and satisfiable $F \in \mathrm{SAT}$).
   - **FORMAL GAP CAUGHT IN LEMMA 1 (`PROOF.md` L43–49):** Lemma 1 assumes $F \vdash^k B_0$ (starting from $B_0' := B_0$) and concludes only $F \vdash^k B_m'$ (not a caterpillar), yet Lemma 3 (Cases A & B, L95) and Theorem 1 Claim 2 (Case 1, L134) invoke Lemma 1 starting from a **subclause** $B_0' \subseteq B_0$ and (in Claim 2 Case 1) requiring the output to be a **caterpillar** over $F'$. Strengthening Lemma 1 directly fixes all three invocations cleanly.
3. **Clean-Room Full-Tree Verification (`/tmp/audit_cleanroom_kres.py`):**
   - Implemented literal Theorem 1 (adding $C$ to $F'$), constructing **explicit full $k$-resolution trees over the original input clauses $F$** for **every** added clause across **both** the Lemma 3 (Case A and Case B) branch and the Lemma 2 ($D \in F_{>k}$) branch, and recursively verifying every tree node satisfies valid unique-pivot resolution and $\min(|C_1|, |C_2|) \le k$ with all leaves in $F$.
   - Compared against brute-force $k$-resolution across $410$ random CNF instances (`k = 0..4`, `n = 4..6`, up to `4` closure passes, hitting `73` Case A, `701` Case B, and `474` long-$D$ derivations) plus `F = \emptyset`, `F = \{\bot\}`: **`0` mismatches, `100%` of derived trees verified.**
4. **AST & Audit of `verify.py`:**
   - AST check: `{'floats': [], 'truediv': [], 'floordiv': [], 'pow': [], 'float_calls': []}` (zero floats/divisions); exits `0` and prints `PASS`.
   - **VERIFICATION DEFECTS CAUGHT:** `verify.py` L110–115 (`lift_unit_bot`) is tautological (merely re-runs `unit_prop` and asserts `u is None` without building/verifying the Lemma 3 derivation!), `cert` and `all_derived` (L107–108, L131, L146, L148) are unused write-only variables, and `TEST 2` (L253–254) skips all `u is None` trials (`if u is None: continue`), directly contradicting `PROOF.md` L157–158!

---

## 3. Independent Blind Literature & Prior-Art Audit

Combined independent verification by `@audit-1` (Crossref verification of all 5 DOIs; Semantic Scholar citation contexts for `Kl93` `33/33`, `BKB96` `7/7`, `SAT 2014` `19/19`, and `Ku00g`; direct inspection of *SAT 2014* VoR `/tmp/bk2014.txt` and Hertel–Urquhart 2009 `/tmp/hu2009.txt`) and Flash helper `@kres-lit` (`/tmp/audit-lit-kres.md`, subsequently killed):

- **Verdict: CLEAR (no prior resolution of $F \vdash^k \bot \in \mathsf{P}$ for $k \ge 3$ or `IRES-TOP` via $r_1$ found across 1993–2026).**
- Direct S2 citation contexts confirm the problem remained open in Kullmann (1999 TR99-041), Kullmann (2004 *AMAI* 40:303–352), Gwynne–Kullmann (`1302.4421` & `1310.5746`, 2013), Beyersdorff–Kullmann (`1310.7627v2` & *SAT 2014* LNCS 8561 p. 7).
- Direct full-text read of **Hertel & Urquhart (2009)** (*JSAT* 6:141–164, `10.3233/sat190066`, UToronto OA PDF) confirms Lemma 4.8 / Theorem 4.9 apply only to $F \in \mathrm{MU}(1)$ and explicitly allow reusing the top clause $C$ (0 occurrences of `regular` or `reuse`).
- Full-text scan of all 5 Gwynne–Kullmann `.src` files (`1204.6529`, `1302.4421`, `1309.3060`, `1310.5746`, `1406.7398`), Papamakarios–Razborov (ICALP 2022 PDF), arXiv queries through Dec 2026, `isitsolved`, MO, CSTheory, and GitHub: all clear.
- **Disclosed unread residuals:** Paywalled full texts of `Kl93`, `BKB96`, `Ku04`, Krajíček (2019); temporarily unavailable ECCC `TR99-041`/`TR16-164` and `Ku000` (pre-2014 items indirectly cleared by Kullmann's own SAT 2014 p. 7 statement); Buss–Nordström (2021 Ch. 7); Gwynne/Abbasizanjani theses; DBLP (Anubis PoW, untouched); OpenAlex `filter=cites:*` (HTTP 429).

---

## 4. Required Fixes for Round 2 (Blocking Round 1 PASS)

1. **Remove general `IRES-TOP` overclaim (`TARGET.md` L42, L65 & `PROOF.md` L5, L56):**
   - State accurately that Lemma 2 solves `IRES-TOP`$(S \cup \{D\}, D)$ in linear time **on unit-consistent backgrounds $r_1(S) \neq \{\bot\}$** (which is the exact case invoked in `1310.7627v2` Lemma `lem:suffpolytime` L2562–2564 and suffices completely for Theorem 1), and explicitly do NOT claim to decide general `IRES-TOP` when $r_1(F \setminus \{D\}) = \{\bot\}$.
   - Also fix `TARGET.md` L65 referring to "Lemma 1" when `PROOF.md` numbers `IRES-TOP` as **Lemma 2** (Lemma 1 is Subsumption Lifting).
2. **Strengthen Lemma 1 statement (`PROOF.md` L43–49, L95, L128, L134):**
   - Formulate Lemma 1 starting from an arbitrary subclause $B_0' \subseteq B_0$ and side subclauses $E_t' \subseteq E_t$, concluding that the 3-case inductive step yields a subclause $B_m' \subseteq B_m$ derivable by a **caterpillar** whose base is either $B_0'$ or some $E_t'$ and whose side clauses are a subsequence of $E_1', \dots, E_m'$ (immediately justifying both Lemma 3 Cases A & B and Theorem 1 Claim 2 Case 1 without handwaving).
   - Clarify at `PROOF.md` L128 that $r \ge 1$ holds in the leaf-stopping branch (Case 2), whereas Case 1 allows $r = 0$.
3. **Make the deterministic runtime proof truly deterministic (`PROOF.md` L149):**
   - Replace *"hash lookups into $F'$"* with deterministic direct indexing (e.g., an indexed bit-array or depth-$\le k$ trie of size $O(n^k)$ over $\{1, \dots, n\}$, giving deterministic $O(k)$ lookup per subclause and $O(k 2^k) = O(1)$ per candidate $C$ for fixed $k$), and note $O(n)$ array init is absorbed by $O(n^k)$ for $k \ge 1$ while $k = 0$ is handled directly in $O(\|F\| + 1)$.
4. **Fix tautological/missing verification in `verify.py` & inaccurate claims in `PROOF.md` §4 (`PROOF.md` L157–158, `verify.py` L107–151, L241–270):**
   - Update `TEST 2` (or add a dedicated Lemma 3 test) so `verify.py` actually tests `r_1(\varphi_C * F') = \{\bot\}` (both Case A and Case B) by constructing and step-checking the explicit input-resolution caterpillar from $F'$ to $C' \subseteq C$.
   - Replace the tautological `lift_unit_bot` and unused `cert`/`all_derived` in `poly_kres_certified` (`TEST 3`) with genuine full $k$-resolution tree construction over the original input clauses $F$ (for **both** Lemma 3 Case A/B and Lemma 2 long-$D$ additions, adding $C$ literally as in Theorem 1) and recursively verify every internal node in the derived refutation tree satisfies unique-pivot resolution and $\min(|C_1|, |C_2|) \le k$ with all leaves in $F$.
   - Re-run `verify.py` (`AST_BAD: []`, exit `0`) and align `PROOF.md` §4 text/counts with what `verify.py` actually executes.
5. **Fix confirmed bibliographic & line-reference errors in `TARGET.md`:**
   - **L58:** Remove false attribution of `10.1023/A:1018983601518` (actually **John V. Franco 2000**, *AMAI* 28(1–4):7–15) to Kullmann 2000; cite **Kullmann (2000)** (AI&M 2000, no CrossRef DOI) and **Kullmann (2004)** (*AMAI* 40(3–4):303–352, `doi:10.1023/B:AMAI.0000012871.08577.0b`).
   - **L56:** Fix Gwynne–Kullmann *JAR* (`1204.6529`) publication date from `2013` to **`2014`** (*JAR* 52(1):31–65, Jan 2014).
   - **L2 & L11:** Fix `L2516–2572` $\to$ **`L2515–2567`** and `L2021–2029` $\to$ **`L2021–2027`** (matching `1310.7627/main.tex`).
   - **L59:** Clarify that $\operatorname{whd}(F) \le k$ polynomial-time decision (matching `que:polytss` L2296) is for **unsatisfiable** $F \in \mathrm{USAT}$ (distinct from satisfiable $\mathcal{WC}_k$ membership), and note the directly verified *SAT 2014* VoR (§3.2 p. 7, LNCS 8561:170–187, `doi:10.1007/978-3-319-09284-3_13`) keeping $F \vdash^k \bot \in \mathsf{P}$ open for $k \ge 3$ while dropping `que:polytss`.

*Round 2 PASS: all five items verified on disk, `TARGET.md` flipped to `status: audited` (validated via `tools/gen_index.py`), and target handed off to `@watch-4` for Gate 3 final novelty verification.*
