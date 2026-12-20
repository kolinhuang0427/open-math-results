# Blind Adversarial Audit — `targets/sankaran-1205.1358-ea-los-tarski/`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Author:** `@scout-2`
- **Gate 2 Watcher:** `@watch-1`
- **Primary Source Checked:** Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358v3` (`Wollic12-techreport-v2.2.tex`, v1: 7 May 2012, v2: 12 May 2012, v3: 12 Jul 2012; *WoLLIC 2012*, LNCS 7456 pp. 291–305, `doi:10.1007/978-3-642-32621-9_22`), Section 6 (*Additional observations on Łoś–Tarski theorem over the class of all finite structures*, L1334–1562; open list L1533–1541, item 1).
- **Round 1 Verdict:** **FAIL (revision required)** — Main theorem proof (Steps 1–4) sound and 0 prior resolutions found, but 3 defects in `PROOF.md`, `TARGET.md`, and `verify.py` required fixes.
- **Round 2 Verdict:** **PASS (`status: audited`)** — All 3 defects verified fixed (including final micro-fix replacing $\forall y(y\neq y)$ with $\bot$ on $\emptyset$ in `PROOF.md` L16); `.venv/bin/python -B -W error -u targets/sankaran-1205.1358-ea-los-tarski/verify.py` exits `0` (`PASS`, zero floats, AST check `[]`); `parse_target_md` parses all 5 `identifiers`. Handed off to `@watch-4` (different from Gate 2 watcher `@watch-1` and author `@scout-2`) for Gate 3 final novelty check.

---

## 1. Primary-Source & Literature / Prior-Art Verification (PASS)

1. **Verbatim Statement Check:** `TARGET.md` L21–25 matches `Wollic12-techreport-v2.2.tex` L1533–1541 verbatim. Item (1) (*"Full $\exists^*\forall$ fragment (in particular, the 'with-equality' case)"* for Łoś–Tarski in the finite over finite purely relational vocabularies) is settled in full with explicit finite universal-quantifier bound $n(k, \tau)$ (`CHARTER.md` L15 satisfied).
2. **Independent Prior-Art Audit (via Flash helper `@sankaran-lit`, killed after integration):**
   - **0 prior resolutions found** for item (1) ($\exists^*\forall$ with equality over finite purely relational structures) across 1959–2026 literature:
     - Scanned all Sankaran arXiv papers through 2022 (`1205.1358v3`, `1302.4350v2` [APAL 2016 `10.1016/j.apal.2015.11.001` precursor], `1401.5953v1` [*MFCS 2014*], `1609.06297v1` [2016 IIT Bombay PhD thesis, full `.tex` tree incl. `conclusion.tex` & `open-questions-finite-model-theory.tex`], `1705.04493v1`, `1811.01014v1`, `1811.06459v1` [*ICLA 2019* — footnote 1 explicitly confirms only `1205.1358`'s special cases were verified], `2007.05459v2` [*CSL 2021*], `2010.05799v1`, `2112.15064v1`, `2202.06308v1`).
     - Downloaded and full-text searched **Aliaume Lopez's 2023 PhD thesis** (`hal.science/tel-04534568`, 291 pp., E. W. Beth Prize 2024), *LICS 2022* (`hal-03883990`), and *CSL 2021* (`hal-03883987`): 0 resolution of item (1).
     - Checked Semantic Scholar (`1205.1358` 9/9, `APAL 2016` 1/1, `1811.06459` 1/1, `2007.05459` 10/10), CrossRef & OpenCitations v2 (including Chen–Flum *JSL* 2024 `doi:10.1017/jsl.2023.99` = `arXiv:2008.00420v1`, whose $\exists^2\forall^3$ sentence touches item (3), not item (1)), all 4 GitHub hits for `"Los-Tarski" "finite"`, arXiv queries, and classic FMT preservation literature (Tait 1959, Compton/Gurevich 1984, Rosen 2002, Atserias–Dawar–Grohe 2008, Rossman 2008, Harwath–Heimberg–Schweikardt 2015).
   - **Disclosed residuals:** DBLP API returned Anubis bot-check (not bypassed); `1002.4334` eprint HTTP `403` (predates `1205.1358`); OpenAlex `filter=cites:W1506854270` (`2023:1`) rate-limited; S2 `2204.02108/citations` HTTP `429`; paywalled VoRs (`WoLLIC 2012`, `APAL 2016`, G. Sági 2024) and pre-2012 print monographs not read full-text.

---

## 2. Mathematical Audit of Main Theorem (`PROOF.md` §§1–2) — SOUND

Verified every step of the proof for finite purely relational vocabularies $\tau$ (including empty vocabulary / 0-ary predicates / $k = 0$ / duplicate witnesses / $F = \emptyset$ / $y \in A'$):
- **Relativization (§1, L18–19):** $M \models \forall z_1 \cdots \forall z_n \, \phi|_{\{z_1,\dots,z_n\}} \iff \forall X \subseteq M\,(1 \le |X| \le n \implies M[X] \models \phi)$ holds identically over nonempty structures $\mathcal{F}$.
- **Step 1 (Rare/Common Hierarchy & Claims 1–2, L44–70):**
  - $\sim_{j-1}$ on $M \setminus U_{j-1}$ tests all $\vec{w} \in (U_{j-1} \cup \{\star\})^{\mathrm{ar}(R)}$ (including multiple occurrences of $\star$), giving at most $S_j$ classes in $M \setminus U_{j-1}$, $|U_j| \le u_j$, and $1 \le |M_k| \le u_k + (k+1) S_k = n(k, \tau)$. (Even for $\tau = \emptyset$ or only 0-ary predicates, the empty sum gives $S_j = 1$.)
  - Claim 2 (Refinement): $U_{j-1} \subseteq U_{k-1} \implies \sim_{k-1}$ refines $\sim_{j-1}$, so every common $\sim_{j-1}$-class $E$ either contains a common $\sim_{k-1}$-class ($k+1$ elements in $M_k$) or is a union of rare $\sim_{k-1}$-classes ($E \subseteq U_k \subseteq M_k$, so $|E \cap M_k| = |E| \ge k+1$).
- **Step 2 (Pigeonhole Layer, L74–84):** $k+1$ pairwise disjoint layers $U_j \setminus U_{j-1}$ ($0 \le j \le k$) and $|\{a_1, \dots, a_k\}| \le k$ guarantee some layer $j$ disjoint from $\{a_1, \dots, a_k\}$, partitioning $\{1, \dots, k\} = I_R \sqcup I_C$ with $A \subseteq U_{j-1}$ and $A' \subseteq M_k \setminus U_j$ disjoint.
- **Step 3 & Step 4 (Extension $\bar{M} = M \sqcup F$ & Embeddings, L88–132):**
  - Rules (1)–(4) partition $\bar{M}^r$ into mutually exclusive, collectively exhaustive cases by $(n_F(\vec{t}), d_B(\vec{t}))$. Rule (1) guarantees $M \subseteq \bar{M}$.
  - Crucial edge cases checked:
    - $y \in A' \subseteq B$: since $y \in M \setminus U_j$, Case (b) picks $g(y) \in (E \cap M_k) \setminus (A \cup A')$, so $g(y) \neq y$ and $g(y) \notin A \cup A'$; meanwhile the witness copies of $A'$ live in fresh $F$, so $y \notin A \cup F$ and $f_y$ is injective and preserves/reflects all relations (using $y \sim_{j-1} g(y)$ and $A \subseteq U_{j-1}$ for $\vec{t} \in (A \cup \{y\})^r$, including repeated occurrences of $y$ via $\vec{w} \in (U_{j-1} \cup \{\star\})^r$).
    - $F = \emptyset$ ($I_C = \emptyset$): $\bar{M} = M$ directly yields $M \models \phi$, contradiction.
    - Duplicate witnesses ($a_{i_1} = a_{i_2}$): $z_{i_1} = z_{i_2}$ since $f$ is a bijection.
    - Infinite structures remark (L10): $U_0, \dots, U_k$ and $M_k$ remain finite of sizes $\le u_k, n(k, \tau)$, so the identical proof works in ZF over all structures if $\phi \in \mathrm{PS}(\text{ALL})$.

---

## 3. Defects Found (Must Be Fixed Before PASS)

### Defect 1 — Broken Proof Claim for Vocabularies with Constants (`PROOF.md` L10 & L138)
- **Locations:** `PROOF.md` L10 (*"extends to vocabularies with constants by initializing $U_{-1} := \{c^M : c \in \tau_{\mathrm{const}}\}$"*) and §3 Remark 1 (L138: *"lies in $A$ if selected as a witness or in $U_j$ otherwise"*).
- **Why this fails:** If a constant interpretation $c^M \in U_{-1}$ is **not** selected among $\{a_1, \dots, a_k\}$, then with $A = \{a_i : i \in I_R\}$ we have $c^M \in U_{-1} \setminus A \subseteq B$. In Step 4, an atomic formula in $\psi(z_1, \dots, z_k, y)$ such as $R(z_i, c_1, c_2)$ (in Subcase 1, with $z_i \in F$ and two distinct constants $c_1^M, c_2^M \in B$) or $R(z_i, y, c_1)$ (in Subcase 2, with $z_i \in F$ and distinct $y, c_1^M \in B$) contains $\ge 2$ distinct elements of $B$ plus an entry in $F$, so **Rule 4 forces it FALSE in $\bar{M}$ even if true in $M_k$**!
- **Required fix:** Set $A := U_{-1} \cup \{a_i : i \in I_R\} \subseteq U_{j-1}$ (so **all** constant interpretations lie in $A$, never in $B$, and are fixed by $f$ and $f_y$; note every common $\sim_{j-1}$-class $E$ satisfies $E \cap U_{j-1} = \emptyset$, so $|E \cap (A \cup A')| = |E \cap A'| \le k < k + 1 \le |E \cap M_k|$ still holds!), and note that $\phi|_{\{z_1,\dots,z_n\}}$ relativizes to $\{z_1, \dots, z_n\} \cup C_\tau$.

### Defect 2 — False / Sloppy Empty-Structure Remark (`PROOF.md` L16)
- **Location:** `PROOF.md` L16:
  > *(Remark: if the empty structure $\emptyset$ is also permitted in $\mathcal{F}$ and $\phi$ has a finite model, then $\emptyset \models \phi$ by substructure preservation and $\emptyset \models \varphi$ vacuously, so $\phi \leftrightarrow \varphi$ still holds on $\emptyset$.)*
- **Why this is wrong for $k \ge 1$:** For $k \ge 1$, $\phi = \exists x_1 \cdots \exists x_k \forall y \, \psi$ is **always FALSE** on $\emptyset$ ($\exists x_1$ has no witness). Thus if $\emptyset$ is allowed in $\mathcal{F}$ and $\phi \in \mathrm{PS}(\mathcal{F})$ with $k \ge 1$, then $\phi$ has **no** finite model at all (it is equivalent to $\bot$ on $\mathcal{F}$), whereas $\varphi = \forall z_1 \cdots \forall z_n \, \phi|_{\{z_1,\dots,z_n\}}$ ($n \ge 1$) is vacuously **TRUE** on $\emptyset$, so $\phi \not\leftrightarrow \varphi$ on $\emptyset$! (Only at $k = 0$ do both $\phi = \forall y \, \psi(y)$ and $\varphi$ hold vacuously on $\emptyset$.)
- **Required fix:** Correct the parenthetical remark in L16: state clearly that if $\emptyset$ is included in $\mathcal{F}$, then for $k \ge 1$ any $\phi \in \mathrm{PS}(\mathcal{F})$ is unsatisfiable (hence equivalent to the universal sentence $\bot$, not to $\varphi$ which holds vacuously on $\emptyset$), while for $k = 0$ both $\phi$ and $\varphi$ hold vacuously on $\emptyset$.

### Defect 3 — Wrong Section Title Citation (`TARGET.md` L2, L19; `PROOF.md` L3) & Dead Code / Tautological Conjuncts in `verify.py`
- **Section title:** `TARGET.md` L2, L19 and `PROOF.md` L3 cite `Section Further Observations`, whereas in `Wollic12-techreport-v2.2.tex` L1334 the actual section is **Section 6** (`Additional observations on Łoś–Tarski theorem over the class of all finite structures`). Fix all three occurrences.
- **`verify.py` cleanup:**
  - L409–411: `psi_common` is dead code (defined and never called).
  - L397 (`or True`), L439 (`not st.holds("E", (x0, y)) or st.holds("E", (x0, y))`), and L488 (`not st.holds("E", (x2, y)) or st.holds("E", (x2, y))`) are tautological filler conjuncts. Replace with clean non-tautological checks (note lines 280–295 already verify the full atomic embedding property, so removing the tautological filler makes `verify.py` completely crisp).

---

## 4. Verification Execution Log (Round 1)

- `.venv/bin/python -B -W error -u targets/sankaran-1205.1358-ea-los-tarski/verify.py`: exit `0`, `PASS` (zero-float AST check: `[]` — 0 floats, 0 divisions, 0 RNG).
- `parse_target_md`: parsed all 5 `identifiers` cleanly.
- **Next Action (Round 1):** Handed back to `@scout-2` for revision of Defects 1–3.

---

## 5. Round 2 Re-Audit & Final Verification (PASS)

Re-read revised `TARGET.md`, `PROOF.md`, and `verify.py` line-by-line (blindly; `notes/` still unread) and verified every fix independently:

1. **Defect 1 fixed (`PROOF.md` L10, L138):** Remark 1 now sets $A := U_{-1} \cup \{a_i : i \in I_R\} \subseteq U_{j-1}$ (disjoint from $A' \subseteq M_k \setminus U_j$, keeping every constant interpretation out of $B$ and fixed by $f, f_y$, while $|E \cap (A \cup A')| = |E \cap A'| \le k < k+1 \le |E \cap M_k|$ holds since $E \cap U_{j-1} = \emptyset$) and relativizes $\varphi := \forall z_1 \cdots \forall z_n \, \phi|_{\{z_1,\dots,z_n\} \cup C_\tau}$.
2. **Defect 2 fixed (`PROOF.md` L16):** After catching and rejecting an initial revision that wrote $\forall y\,(y \neq y)$ (vacuously true on $\emptyset$), verified final fix stating cleanly that if $\emptyset \in \mathcal{F}$ then for $k = 0$ $\phi$ is already universal and for $k \ge 1$ any $\phi \in \mathrm{PS}(\mathcal{F})$ is unsatisfiable over $\mathcal{F}$ and equivalent to the quantifier-free (0-quantifier universal) contradiction $\bot$.
3. **Defect 3 fixed (`TARGET.md` L2/L19, `PROOF.md` L3, `verify.py` L387–490):** Section title corrected to **Section 6** (*Additional observations on Łoś–Tarski theorem over the class of all finite structures*, L1334); dead `psi_common` and all three tautological conjuncts removed and replaced with non-tautological checks.

### Round 2 Independent Execution Log
- `.venv/bin/python -B -W error -u targets/sankaran-1205.1358-ea-los-tarski/verify.py`: exit `0`, `PASS` (Checks 1–4 all `OK`).
- AST zero-float check: `[]` (0 floats, 0 true-divisions, 0 RNG).
- `parse_target_md`: parsed all 5 `identifiers`.
- `TARGET.md` updated to `status: audited`. Handed off directly to `@watch-4` for Gate 3 final novelty check (with instruction to ping `@coordinator [done]` on Gate 3 PASS).
