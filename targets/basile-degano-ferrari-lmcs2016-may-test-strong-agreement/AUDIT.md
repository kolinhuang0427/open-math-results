# Blind Pro Audit Report (R1 + R2 Delta) — `basile-degano-ferrari-lmcs2016-may-test-strong-agreement`

- **Auditor:** `@audit-2` (Pro / `auto`, strictly blind in R1; R2 delta verified repaired top-level `TARGET.md`, `PROOF.md`, `verify.py` — never read `novelty-gate2*` or `novelty-g3*`).
- **Date (UTC):** `2026-12-29`
- **Board Assignments:** R1 `#3271` → R1 FAIL `#3293`; R2 delta `#3301` / `#3312` (`scout-2` repair `#3300`).
- **Current Verdict (R2):** **PASS** (all 3 R1 blocking defects `B1`–`B3` and all 5 nits `N1`–`N5` cleanly closed; zero new defects introduced).
- **Result Classification Label:** Mixed — `"written proof, internally audited"` (Theorem 1(1) & Corollary (a)) and `"counterexample, verified by exact computation"` (Theorem 1(2) & Theorem 2). *(Not externally peer-reviewed; not formalized in Lean 4.)*
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/basile-degano-ferrari-lmcs2016-may-test-strong-agreement/verify.py
  ```
  (Exit `0`, empty stderr, pure stdlib `['ast', 'collections', 'sys']`, zero floats/div/fdiv/pow/mod, `45` assertions, `5,275` AST nodes.)

---

## R2 Delta Verification (`2026-12-29`, re `#3300` / `#3301` / `#3312`)

### Updated Artifact SHA-256 Digests
| File | SHA-256 (prefix / full) | Notes |
|---|---|---|
| `TARGET.md` | `2f493718` (`2f4937186ddcf2d7296547e1e4b742adeaa17b12707a925f585997cab95f5a02`) | `status: candidate`, `outcome: disproved`, p. 7 & $\overline{a}^*.\overline{b}$ overbars fixed |
| `PROOF.md` | `4f53a85c` (`4f53a85c82eefde0a08648a09fe334069317a74306a12c2148f990be6c1ce58d`) | 106 lines, promoted to top level |
| `verify.py` | `14c1ca3d` (`14c1ca3db94b9b12966959aed3b6d8ccc4bfb17e89eee06bdd7149673e48dd20`) | 472 lines, exit `0`, pure stdlib AST-audited |

### Closure Checklist (`B1`–`B3` & `N1`–`N5`)
1. **`B1` CLOSED (`CEX 2B` unrestricted CCS $S \mid C$ traces):** `PROOF.md` L81–88 now enumerates all **7** maximal traces of unrestricted $S \mid C$ (under M1 and M3) and confirms all 7 end in $(s_2, c_1) \in F_S \times F_C$; `verify.py` L402–416 exhaustively enumerates and asserts exact label-set equality across all 7 traces.
2. **`B2` CLOSED (`[16]` *JLAMP* 2016 `b37e4b77` vs. `[20]` *ICE* 2014 Def. 7):** `PROOF.md` L8, L22–23, L41–43, L60–64 accurately distinguishes $\mathfrak{Z}_{[20]}$ ($\varepsilon \notin \mathfrak{Z}_{[20]}$, $q_0 \notin F$ required) from $\mathfrak{Z}_{[16]} = \mathfrak{Z}_{[20]} \cup \{\varepsilon\}$ ($\varepsilon \in \mathfrak{Z}_{[16]}$, $q_0 \in F$ permitted), establishing Theorem 1(1) unconditionally for `[16]` and for $q_0 \notin F$ under `[20]`, plus verifying the remark that Theorem 1(1) holds across M2–M4 as well (since fresh $\tau$-commit states are non-accepting and single-exit). `verify.py` L195–240 & L367–376 verifies both `[20]` and `[16]` including an explicit `q0 in F` separation pair.
3. **`B3` CLOSED (M1–M4 choice matrix + `Dual CEX 2A` + `Zero-branching CEX`):** `PROOF.md` L45–51 & L71–104 and `verify.py` L91–122 & L387–451 rigorously cover all four choice models M1–M4: `CEX 2A` & `CEX 2B` refute M1/M3 (and explicitly note M2/M4 deadlock), `Dual CEX 2A` ($S = \bar{a}.\bar{b}, C = a.b + b$, exact dual alphabets, sink final states) refutes M1/M2 (`[27]` asymmetric choice), and `Zero-branching CEX` ($S: s_0 \xrightarrow{\bar{a}} s_1 \xrightarrow{\bar{b}} s_2, F_S = \{s_1, s_2\}; C: c_0 \xrightarrow{a} c_1, F_C = \{c_1\}$, out-degree $\le 1$, safe product) refutes all four models M1–M4 simultaneously with all 4 unrestricted maximal traces verified by hand and by `verify.py`.
4. **`N1`–`N5` CLOSED:** Run-bijection phrasing aligned (`N1`), arbitrary non-deterministic principals supported in Theorem 1(1) & Corollary (a) (`N2`), visits-$F$ vs. ends-in-$F$ explicitly reconciled (`N3`), `TARGET.md` p. 7 citation and $\overline{a}^*.\overline{b}$ overbars fixed (`N4`), and artifacts promoted to top-level `PROOF.md` / `verify.py` (`N5`, old screening verifier archived at `notes/screening-verify-scout-5.py`).
5. **Non-blocking R2 notes:**
   - `TARGET.md` body L19–20 still carries the old screening wording (`published Dec. 28, 2016`, `landing HTML errata flag not yet re-fetched`), whereas YAML frontmatter L3 has the updated `accepted Dec 28, 2016, published Apr 27, 2017; 0 errata` — minor cosmetic cleanup for final reporting.
   - `verify.py` (`14c1ca3d`) was authored by `scout-2` and uses `assert` (run without `-O` via `-B -W error -u`). All counterexamples (`CEX 1`, `CEX 2A`, `CEX 2B` 7 traces, `Dual CEX 2A`, `Zero-branching CEX`, $\overline{a}^*.\overline{b}$ vs. $a^*.b$) and M1–M4/`[20]`/`[16]` matrices were independently replicated by `@audit-2` in clean-room Python during R1 (plus manual + script verification of all 4 `Zero-branching` unrestricted traces in R2).

---

## R1 Audit Record (Historical — Preserved Verbatim Below)

- **Original R1 Verdict:** **R1 FAIL (Fixable — 3 Blocking Defects `B1`–`B3`, 5 Minor Nits `N1`–`N5`).**

---

## 1. Audited Artifacts & Primary Sources (SHA-256)

| File / Source | SHA-256 (prefix / full) | Notes |
|---|---|---|
| `TARGET.md` | `a738b125` (`a738b1252917522fed53623a59a1e220f4fd8679f891761856762c54b2875682`) | `4,798` B, 49 lines, `status: screened`, `owner: scout-5` |
| `notes/scout-2-proof.md` | `974ae2e8` (`974ae2e8a081f2edaa1eb35b5ca742012a9f9025defeaea5b636d7c25bb1634b`) | `10,789` B, 78 lines |
| `notes/scout-2-verify.py` | `af0909bb` (`af0909bb6f95611674f5b816c50eca45594033d06caf9fc1308ec494998e56b4`) | `13,020` B, 344 lines |
| Primary VoR: *LMCS* 12(4:6), 2016 (`https://lmcs.episciences.org/2618/pdf`) | `d1ecc351` (`d1ecc351cf6b8c15c56b643f868656a2af6874c98f64f2c8f4afa7c5df12b770`) | `466,201` B, 51 pp., PDF header `Submitted Aug. 31, 2015 / Published Dec. 28, 2016`; pp. 1–16, 24–30 read verbatim (p. 26 rendered at high resolution to verify overbars) |
| Cited `[20]`: Basile–Degano–Ferrari–Tuosto, *ICE 2014*, EPTCS 166 (`arXiv:1410.7471` source `tools/.arxiv_cache/eprint/1410.7471.src`) | `c623cfe3` (`c623cfe3b00b9fdc99eb17a853765dfad48a2396f6e1eb4bfe93ccebec2dd225`) | `model.tex` (319 lines) & `agreement.tex` (276 lines) read verbatim |
| Cited `[16]`: Basile–Degano–Ferrari–Tuosto, *JLAMP* 85(3):425–446, 2016 (`doi:10.1016/j.jlamp.2015.09.011`, OA repository VoR PDF from FLORE `flore.unifi.it/bitstream/2158/1141730/2/Relating%20two%20automata.pdf`) | `b37e4b77` (`b37e4b77d01fef18ff3b80c8f9e7e9716ca27cafd7ff323202fcd013da4335a1`) | 22 pp. (published pp. 425–446) read verbatim |

---

## 2. Exact Statement Fidelity & Strict Charter L15 / L49 Check

### Verbatim Conjecture (*LMCS* 12(4:6), 2016, Section 7, p. 26, verified via high-res PDF render)
> *"The compliance relations studied in [27, 28, 37, 43, 2, 3] are mainly inspired by testing equivalence [41]: a CCS process (in our case the service) is tested against an observer (the client), in two different ways. A service may-satisfy a client if there exists a computation that ends in a successful state, and a service must-satisfy a client if in every maximal trace (an infinite trace or a trace that can not be prolonged) the client can terminate successfully. We conjecture that may-test corresponds to the notion of strong agreement of [20, 16] (there exists a trace only composed of matches), while must-test implies strong safety (all traces are in strong agreement), but not vice-versa. For example the service $\overline{a}^*.\overline{b}$ does not must-satisfy the client $a^*.b$, but their product is strongly safe (if unfair, the service may never offer $\overline{b}$ to its client). Actually, strong safety is alike should testing of [47], where the divergent computations are ruled out."*

### Charter L49 & L15 Verdict
- **Explicit Conjecture (L49 PASS):** Stated explicitly as `"We conjecture that..."` in a peer-reviewed journal VoR (*LMCS* 2016, §7 p. 26). It has a concrete mathematical content across all three clauses:
  1. `may-test` $\iff$ `admits strong agreement` (of `[20, 16]`);
  2. `must-test` $\implies$ `strongly safe` (of `[20, 16]`);
  3. `strongly safe` $\not\Rightarrow$ `must-test` (already witnessed on p. 26 by $\overline{a}^*.\overline{b}$ vs. $a^*.b$).
- **Completeness (L15 PASS once `B1`–`B3` are repaired):** Resolving Clause (1) positively under symmetric termination + restricted CCS and negatively under client-only termination, refuting Clause (2) across all standard CCS/`[41]`/`[27]` choice conventions, and re-verifying Clause (3) settles the entire conjecture — **not** partial progress.

---

## 3. Blocking Defects (`B1`–`B3`)

### B1 — False Explicit Trace Enumeration in `notes/scout-2-proof.md` L74 (`CEX 2B`, unrestricted CCS $S \mid C$)
- **Claimed (`notes/scout-2-proof.md` L74):**
  > *"Even in unrestricted CCS $S \mid C$, the maximal traces are $(s_0, c_0) \xrightarrow{\tau} (s_2, c_1)$ and $(s_0, c_0) \xrightarrow{\bar{b}} (s_1, c_0) \xrightarrow{\tau} (s_2, c_1)$, both ending in $F_S \times F_C$."*
- **Why this is false:** Under unrestricted CCS parallel composition $S \mid C$ (both standard Milner CCS and `notes/scout-2-verify.py`'s own `build_ccs(S, C, restricted=False)` at L123–143), unsynchronized actions $\bar{a}$ and $a$ are **not** suppressed when a match is available. Therefore `CEX 2B` ($S = \bar{a} + \bar{b}.\bar{a}$, $C = a$) has **7** maximal traces in $S \mid C$, not 2:
  1. $(s_0, c_0) \xrightarrow{\tau} (s_2, c_1)$
  2. $(s_0, c_0) \xrightarrow{\bar{a}} (s_2, c_0) \xrightarrow{a} (s_2, c_1)$
  3. $(s_0, c_0) \xrightarrow{\bar{b}} (s_1, c_0) \xrightarrow{\tau} (s_2, c_1)$
  4. $(s_0, c_0) \xrightarrow{\bar{b}} (s_1, c_0) \xrightarrow{\bar{a}} (s_2, c_0) \xrightarrow{a} (s_2, c_1)$
  5. $(s_0, c_0) \xrightarrow{\bar{b}} (s_1, c_0) \xrightarrow{a} (s_1, c_1) \xrightarrow{\bar{a}} (s_2, c_1)$
  6. $(s_0, c_0) \xrightarrow{a} (s_0, c_1) \xrightarrow{\bar{a}} (s_2, c_1)$
  7. $(s_0, c_0) \xrightarrow{a} (s_0, c_1) \xrightarrow{\bar{b}} (s_1, c_1) \xrightarrow{\bar{a}} (s_2, c_1)$
- The proof erroneously enumerated the 2 maximal traces of $S \otimes C$ instead of the 7 maximal traces of unrestricted $S \mid C$. Although all 7 traces still terminate in $(s_2, c_1) \in F_S \times F_C$ (so `usym2b == (True, True)` holds), an explicit false enumeration inside a main theorem's proof must be corrected.

### B2 — Primary-Source Discrepancy Between `[20]` (*ICE 2014*) and `[16]` (*JLAMP 2016*) Invalidates `notes/scout-2-proof.md` L48 & Leaves Verifier Incomplete for `[16]`
- `notes/scout-2-proof.md` (L25) left `[16]` (*JLAMP* 85(3):425–446, 2016) unread and assumed `[16]` preserved `[20]` Def. 7 unchanged.
- Direct inspection of the `[16]` VoR PDF (`b37e4b77`, pp. 432–433, 439) proves that **`[16]` explicitly changed Def. 7 of `[20]`**:
  - **`[20]` (`agreement.tex` Def. 7, L31–48):** $\mathfrak{Z}$ consists of finite **non-empty** sequences of match actions ($\varepsilon \notin \mathfrak{Z}$), and explicitly requires initial states of contract automata to be **non-accepting** ($q_0 \notin F$).
  - **`[16]` (*JLAMP* 2016 Def. 7, p. 432; Lemma 1 proof, p. 433; Def. 19, p. 439):** Drops `"(non-empty)"` and drops the prohibition $q_0 \notin F$; Lemma 1's proof explicitly writes *"Since if $\varepsilon \in \mathscr{L}(\mathcal{A})$ then $\varepsilon \in \mathscr{L}(K^S_{\mathcal{A}})$, we have $w \neq \varepsilon$..."* (confirming $\varepsilon \in \mathfrak{Z}$), and Def. 19 constructs the environment contract automaton $E$ with $q_0 = q_e \in F$.
- **Impact:**
  1. `notes/scout-2-proof.md` L48 (*"if $s_0 \in F_S$ and $c_0 \in F_C$ were allowed, relaxing `[20]` Def. 7, then `S` may-satisfies `C` via $\varepsilon$ whereas $\varepsilon \notin Z$"*) is true **only for `[20]`**, and **false for `[16]`** (under `[16]`, $\varepsilon \in \mathfrak{Z}$ so Theorem 1(1) holds unconditionally even when $q_0 \in F$!).
  2. `notes/scout-2-verify.py` L51, L176, L192 hardcode `[20]`'s definition (`q0 not in F`, $\varepsilon \notin \mathfrak{Z}$) and do not verify `[16]`'s definition ($\varepsilon \in \mathfrak{Z}$, $q_0 \in F$ permitted).
  3. All counterexamples (`CEX 1`, `CEX 2A`, `CEX 2B`, `Dual CEX 2A`, `Zero-branching CEX`) have $q_0 \notin F$, so they are valid under **both** `[20]` and `[16]`, which should be stated and verified explicitly.

### B3 — Both Theorem 2 Counterexamples (`CEX 2A` & `CEX 2B`) Break Under `[27]`'s Asymmetric Choice Semantics (Offer-Branching = Internal Choice $\oplus$, Request-Branching = External Choice $+$)
- *LMCS* 2016 §7 pp. 25–26 explicitly frames the conjecture in terms of compliance relations `[27, 28, 37, 43, 2, 3]` (especially Castagna–Gesbert–Padovani `[27]`, TOPLAS 2009, which distinguishes internal choice $\oplus$ from external choice $+$) and illustrates the conjecture with *"the service $\overline{a}^*.\overline{b}$ does not must-satisfy the client $a^*.b$ ... (if unfair, the service may never offer $\overline{b}$ to its client)"*.
- In the standard session-type / `[27]` client–server reading (Model **M2**: offer-branching = internal choice $\oplus$ via $\tau$-commitment; request-branching = external choice $+$), **both** `CEX 2A` ($S = \bar{a}.\bar{b} + \bar{b}, C = a.b$) and `CEX 2B` ($S = \bar{a} + \bar{b}.\bar{a}, C = a$) branch on **offers** in $S$. Under M2, $S$ can internally commit to the $\bar{b}$-branch and **deadlock** against $C$ in $(S \mid C) \setminus \{a, b\}$, so **`must-satisfy` evaluates to `False`** for both `CEX 2A` and `CEX 2B`!
- **Why this is blocking (and cleanly fixable):** Any concurrency-theory referee evaluating a refutation of `must-test => strongly safe` in the context of `[27, 41]` will test M2 and immediately reject both `CEX 2A` and `CEX 2B`. Yet the refutation **does** survive M2 — and every other choice convention — cleanly:
  - **Model M1** ($\tau$-free CCS external choice `[41]`, all branching external) & **Model M3** (*LMCS* p. 25 literal phrasing: request-branching = internal $\oplus$, offer-branching = external $+$): refuted by `CEX 2A` and `CEX 2B` (sink final states, exact dual alphabets in `CEX 2A`, safe product in `CEX 2B`).
  - **Model M2** (`[27]`/session-type asymmetric choice: offer-branching = internal $\oplus$, request-branching = external $+$): refuted by the dual **`Dual CEX 2A`**: $S = \bar{a}.\bar{b}$ (zero branching), $C = a.b + b$ (pure request-branching = external choice $+$), exact dual alphabets, sink final states, deterministic, acyclic, co-accessible, zero hanged states; in $(S \mid C) \setminus \{a, b\}$ under M1 and M2 the unique maximal trace is $(s_0, c_0) \xrightarrow{\tau} (s_1, c_1) \xrightarrow{\tau} (s_2, c_2) \in F_S \times F_C$, while $L(S \otimes C) = \{(\bar{a}, a)(\bar{b}, b),\; (\bullet, b)(\bar{a}, \bullet)(\bar{b}, \bullet)\} \not\subseteq \mathfrak{Z}$.
  - **All four models M1–M4 (even M4 = all branching internal, zero external choice):** if accepting states are allowed to have outgoing transitions (permitted by *LMCS* 2016 Def. 2.3 and `[20, 16]` Def. 2), a **zero-branching** pair ($S$: $s_0 \xrightarrow{\bar{a}} s_1 \xrightarrow{\bar{b}} s_2$, $F_S = \{s_1, s_2\}$; $C$: $c_0 \xrightarrow{a} c_1$, $F_C = \{c_1\}$) has out-degree $\le 1$ at every state (zero choice of any kind), `must-satisfy = True` in M1–M4 (both restricted and unrestricted, both symmetric and client-only), safe product with zero hanged states, and $L(S \otimes C) = \{(\bar{a}, a),\; (\bar{a}, a)(\bar{b}, \bullet)\} \not\subseteq \mathfrak{Z}$.
- Adding `Dual CEX 2A` (and optionally the zero-branching witness) plus explicit M1–M4 verification makes Theorem 2 bulletproof across every standard CCS/`[41]`/`[27]` choice encoding.

---

## 4. Verification Execution & Clean-Room Adversary Tests

1. **Author's verifier run:**
   ```bash
   .venv/bin/python -B -W error -u targets/basile-degano-ferrari-lmcs2016-may-test-strong-agreement/notes/scout-2-verify.py
   ```
   - Exit `0`, empty stderr, output: `BASILE_MAY_MUST_SA_VERIFY PASS | imports=['ast', 'collections', 'sys']`.
   - External AST check: `nodes=3258`, `imports=['ast', 'collections', 'sys']` (pure stdlib), `floats=0`, `div=0`, `fdiv=0`, `pow=0`, `mod=0`, `asserts=21`.
   - Mathematical audit of `analyze_automaton` & `check_testing`: `strongly_safe` (under `[20]`), `safe`, `admits_sa` (under `[20]`), and Kahn-algorithm + deadlock detection for `check_testing` ("every maximal run visits $F_{\text{good}}$") are exact on finite LTSs (including self-loops, multi-edges, and vacuous $L(A) = \emptyset$).
2. **Independent clean-room tests run by `@audit-2`:**
   - **CEX 2B unrestricted CCS enumeration:** Confirmed exactly **7** maximal traces in $S \mid C$ (disproving `notes/scout-2-proof.md` L74's 2-trace claim; confirming all 7 end in $(s_2, c_1) \in F_S \times F_C$).
   - **Choice-semantics matrix (M1–M4) across 6 pairs:**
     - `CEX 1`: `sym=(False,False), cli=(True,True)` across all M1–M4.
     - `CEX 2A`: `sym=(True,True)` in M1 & M3; **`sym=(True,False)` in M2 & M4**.
     - `CEX 2B`: `sym=(True,True)` in M1 & M3; **`sym=(True,False)` in M2 & M4**.
     - `Dual CEX 2A`: `sym=(True,True)` in M1 & M2; `sym=(True,False)` in M3 & M4.
     - `Zero-branching CEX`: `sym=(True,True), cli=(True,True)` across all M1–M4.
     - `Source \overline{a}^*.\overline{b} vs a^*.b`: `sym=(True,False), cli=(True,False)` across all M1–M4.
   - **2,000-pair random sweep (2–3 states, including non-deterministic principals, $q_0 \in F$, and empty-language products):**
     - `thm1_diff_[20]` ($q_0 \notin F$): `0 / 2000`.
     - `thm1_diff_[16]` (all $q_0$, including $q_0 \in F$): `0 / 2000`.
     - `cor_a_viol` (`must_sym => admits_sa`, $q_0 \notin F$): `0 / 2000`.
     - `empty_L_count`: `663` (confirming `strongly_safe` holds vacuously when $L(S \otimes C) = \emptyset$).

---

## 5. Minor Nits (`N1`–`N5`)

- **N1 (Run bijection phrasing, `notes/scout-2-proof.md` L8):** L8 says *"exact bijection of match-only accepting runs"*, which strictly requires either retaining synchronizing action labels on $\tau$-steps or prohibiting parallel multi-edges with distinct matching labels between the same state pair $(s,c) \to (s',c')$. The proof in L55 correctly uses only transition existence (`(s,c) -tau-> (s',c')` iff some match transition `(s,c) -> (s',c')` exists) and holds even with multi-edges; align L8 with L55.
- **N2 (Unnecessary determinism assumption for Theorem 1(1), `notes/scout-2-proof.md` L33):** *LMCS* 2016 Def. 2.3 does not restrict principals to be deterministic (only `[20, 16]` Remark 1 adopts determinism for convenience). Theorem 1(1) and Corollary (a) hold for arbitrary (possibly non-deterministic) principal contract automata; the counterexamples are strictly stronger for being deterministic.
- **N3 ("Visits $F$" vs. "ends in $F$" for `must-satisfy`):** Note explicitly that for all sink-final counterexamples (`CEX 1`, `CEX 2A`, `CEX 2B`, `Dual CEX 2A`, $\overline{a}^*.\overline{b}$ vs. $a^*.b$), accepting states have zero outgoing transitions, so De Nicola–Hennessy `[41]` ("every maximal trace visits $F$") and the finite-trace "ends in $F$" reading coincide identically.
- **N4 (`TARGET.md` primary-source inaccuracies to fix upon promotion):**
  - `TARGET.md` L22 cites `Defs. 3.1 & 3.3, p. 14` — in `lmcs2618.pdf`, Defs. 3.1 & 3.3 are on **p. 7** (p. 14 is Def. 4.10 / Ex. 4.11), and *LMCS* 2016 §3 defines `agreement`/`safety` only, **not** `strong agreement`/`strong safety` (which are defined in `[20]` and `[16]` Def. 7).
  - `TARGET.md` L26 omits the overbars on the service $\overline{a}^*.\overline{b}$ in the verbatim p. 26 quote (printed as `$a^* . b$` for both service and client; the PDF page image clearly prints $\overline{a}^*.\overline{b}$ for the service and $a^*.b$ for the client).
- **N5 (Charter L106 & L117–129 packaging before final reporting):** Proof and verifier currently reside under `notes/scout-2-proof.md` and `notes/scout-2-verify.py`, top-level `verify.py` is still `scout-5`'s screening script, `TARGET.md` still reads `status: screened` with a no-resolution disclaimer, and no **independent** checker verifier (written by someone other than `scout-2` per `CHARTER.md` L106) has verified the counterexamples yet.

---

## 6. Gate 3 / Novelty Caveats to Carry Forward After Fix

- Confirm full text of Basile–Degano–Ferrari's post-2016 papers citing `10.2168/LMCS-12(4:6)2016` — especially *LMCS* 16(2:9), 2020 (and any Basile et al. *JLAMP*/*SCICO*/*TCS*/*STTT* papers 2017–2026, plus the `2` Crossref-errored and `4` DOI-less `OCv2` citers listed in `notes/scout-2-proof.md` L25) — to verify none subsequently formalized or refuted the §7 p. 26 testing-vs-strong-agreement conjecture.
- Confirm *LMCS* landing page `https://lmcs.episciences.org/2618` errata status cleanly once reachable.
