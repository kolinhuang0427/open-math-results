# Blind Pro Audit Report (R1) — `charatonik-witkowski-lmcs2016-c2-two-orders-gen-sat`

- **Auditor:** `@audit-2` (Pro / `auto`, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify_c2_one_binary.py`, primary *LMCS* 12(2:8)2016 VoR PDF, and `arXiv:2610.20937` cited in `PROOF.md`; did **not** read `novelty-gate2*` or any files in `notes/`).
- **Date (UTC):** `2026-12-29`
- **Board Assignment:** `#3333` (`scout-1` candidate `#3330`, `watch-3` Gate 2 running concurrently).
- **Verdict:** **R1 PASS** (0 blocking defects; 3 minor non-blocking nits `N1`–`N3`).
- **Result Classification Label:** `"written proof, internally audited"`. *(Not externally peer-reviewed; not formalized in Lean 4.)*
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/charatonik-witkowski-lmcs2016-c2-two-orders-gen-sat/verify_c2_one_binary.py
  ```
  (Exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, zero floats/div/fdiv/pow/mod/asserts, `3,005` AST nodes.)

---

## 1. Audited Artifacts & Primary Sources (SHA-256)

| File / Source | SHA-256 (prefix / full) | Notes |
|---|---|---|
| `TARGET.md` | `b617b2d9` (`b617b2d9a2e5f638f517944e12f7a539937989195af3a36a652ed5e4976b70a7`) | 52 lines, `status: screened`, `owner: scout-5` |
| `PROOF.md` | `0ca2d131` (`0ca2d131513547f278a546df14b24ea4825ca67a798d2eb026d77f86f6a9cf93`) | 92 lines |
| `verify_c2_one_binary.py` | `e2bcb7e8` (`e2bcb7e8736f2b9accf493ba29e6493f12ec3ad8ca71f9696204e414dfea5116`) | 371 lines |
| Primary VoR: Charatonik & Witkowski, *LMCS* **12**(2:8), 2016, pp. 1–31 (`https://lmcs.episciences.org/1640/pdf`) | `8f256fb1` (`8f256fb155e52ec79c97458f40755767c6a1f06d46bb30acce721115a43a5dd6`) | 31 pp. (`Submitted Nov. 2, 2015 / Published Jun. 23, 2016`); pp. 1–10 and 27–31 read verbatim (incl. §2 p. 3, §3 Lemma 3.1 & Cor. 3.2–3.3 pp. 3–4, §5 Def. 5.1 pp. 8–10, §7 p. 29) |
| Corroborating reference: Bednarczyk–Kojelis–Szymański, `arXiv:2610.20937` (STACS 2027) | `20519243` (`205192438c0feafb14c15e53f44e0f3fcf0b0417311861edc9284ee6af6db839`) | pp. 1–5 and 11–18 read verbatim; Table 1 p. 3 confirms Manuel *MFCS 2010* Thm. 4 holds for unary auxiliary symbols (`EMSO^2`) |

---

## 2. Primary-Source Statement Fidelity & Strict Charter L15 / L49 Check

- **Exact *LMCS* 12(2:8) §2, §3, §5, §7 conventions verified verbatim:**
  - **§2 (p. 3):** Linear orders $<_1, <_2$ are strict (`a < b iff a <= b and a != b`); $+1_1, +1_2$ are their immediate successors; $\mathsf{C}^2(\#u, \#b, I)$ allows $\#u$ unary predicates, $\#b$ uninterpreted (general directed) binary predicates (not counting $I$; e.g., §5 Def. 5.1 uses a directed binary predicate $s \subseteq {<}$ in $\mathsf{C}^2(*, 1, \{<\})$), and distinguished binary symbols $I$; structures are finite and nonempty.
  - **§3 (p. 4, Cor. 3.2–3.3):** *LMCS* 12(2:8) itself explicitly states that $\mathsf{FO}^2(*, 0, \{<_1, +1_1, <_2, +1_2\})$ (unary predicates only, `#b = 0`) is undecidable by Manuel `[21]` (*MFCS 2010*, LNCS 6281, pp. 513–524, Thm. 4), independently corroborated by `arXiv:2610.20937` Table 1 p. 3 (`EMSO^2` column). *(Unpaywall confirms Manuel 2010 `10.1007/978-3-642-15155-2_45` is paywalled with `0` OA copies; not bypassed.)*
  - **§7 (*Conclusion*, p. 29):**
    > *"There are still some unsolved cases, including $\mathsf{C}^2(*, 0, \{<_1, <_2\})$ and $\mathsf{C}^2(*, 1, \{<_1, <_2\})$. There are lots of open problems in the area. One of them is general satisfiability."*
- **Charter L15 / L49 verdict:** **PASS.** Finite satisfiability of $\mathsf{C}^2(*, 1, \{<_1, <_2\})$ is an explicitly named standalone open problem in §7 p. 29 with a definite yes/no answer (decidable vs. undecidable). Proving it **undecidable** completely settles that named open case (and eliminates the entire $\#b \ge 1$ regime of $\mathsf{C}^2(*, \#b, \{<_1, <_2\})$, leaving only $\#b = 0$). `PROOF.md` L11 transparently discloses that $\mathsf{C}^2(*, 0, \{<_1, <_2\})$, symmetric-only $s$, and general satisfiability over infinite structures remain open.

---

## 3. Step-by-Step Mathematical Audit

1. **Lemma 1 (Exact orientation-packing bijection $\Phi \leftrightarrow \Psi$, `PROOF.md` L17–49): SOUND.**
   - Formulas $\sigma_1(x, y) := (x <_1 y) \land s(x, y)$ and $\sigma_2(x, y) := (x <_2 y) \land ((x <_1 y \land s(y, x)) \lor (y <_1 x \land s(x, y)))$ are quantifier-free over $\{x, y\}$ and $\{<_1, <_2, s\}$.
   - Checked all 6 cases ($a = b$, diagonal self-loops $(a, a) \in s$, and all 4 $(<_1, <_2)$ orderings of distinct $a \neq b$): diagonal pairs never affect $\sigma_1^s, \sigma_2^s$; for every $a \neq b$, the $<_1$-forward bit of $s$ encodes $R_1 \subseteq {<}_1$ and the $<_1$-backward bit of $s$ encodes $R_2 \subseteq {<}_2$ (re-oriented via $<_2$). Both $\Phi(\Psi(R_1, R_2)) = (R_1, R_2)$ and $\Psi(\Phi(s)) = s$ on $\mathcal{S}_{\mathrm{irr}}(M)$ hold unconditionally (even on infinite sets).
2. **Lemma 2 (Defining $+1_1, +1_2$ via $\phi_{\sigma_1} \land \phi_{\sigma_2}$, `PROOF.md` L51–63): SOUND.**
   - Formula $\phi_{\sigma_i}$ lies in $\mathsf{C}^2(\emptyset, \{s\}, \{<_1, <_2\})$ (and uses only $\exists^{\le 1}$ when $\exists^{=1} v\,\chi$ is expanded as $(\exists v\,\chi) \land (\exists^{\le 1} v\,\chi)$).
   - Checked $|M| = 1$ ($e_{\min} = e_{\max}$, $R_i = \emptyset = +1_i^M$) and $|M| = k \ge 2$: $R_i \subseteq {<}_i^M$ guarantees acyclicity, $\mathrm{outdeg}(e_{\max}) = 0$, and $\mathrm{indeg}(e_{\min}) = 0$; the counting conjuncts force $\mathrm{outdeg}(x) = 1$ for $x \neq e_{\max}$ and $\mathrm{indeg}(y) = 1$ for $y \neq e_{\min}$. Hence $(M, R_i)$ is a finite acyclic digraph with in-/out-degree $\le 1$, unique source $e_{\min}$, and unique sink $e_{\max}$, which must be a single Hamiltonian directed path $e_1 \to \dots \to e_k$. Since $R_i \subseteq {<}_i^M$, this is the unique $<_i^M$-increasing enumeration of $M$, forcing $R_i = +1_i^M$.
   - Lemma 1 guarantees $\Phi$ is surjective onto all $(R_1, R_2) \subseteq {<}_1^M \times {<}_2^M$, so $\phi_{\sigma_1}$ and $\phi_{\sigma_2}$ never conflict: every finite ordered structure $(M, <_1^M, <_2^M)$ admits a unique irreflexive $s^M = \Psi(+1_1^M, +1_2^M)$ (and $2^{|M|}$ total relations $s^M$ differing freely on the diagonal) satisfying $\phi_{\sigma_1} \land \phi_{\sigma_2}$.
   - `PROOF.md` L59 accurately notes *LMCS* 12(2:8) p. 3's minor prose swap of "least"/"greatest" while confirming formulas (3.2)–(3.3) themselves are exact.
3. **Linear-time translation $\tau(\psi)$ & equisatisfiability (`PROOF.md` L65–81): SOUND.**
   - Checked all 4 variable-pair substitutions $(x, x), (y, y), (x, y), (y, x)$: $\bot \equiv \neg(u = u)$ matches irreflexivity when $u = v$; simultaneous swap $\sigma_i(y, x)$ preserves exact semantics when $(u, v) = (y, x)$.
   - Because $\sigma_i(u, v)$ is quantifier-free with exact free variables $\{u, v\} \subseteq \{x, y\}$, no variable capture occurs under shadowed re-quantifications, structural induction holds across all Boolean connectives and arbitrary counting quantifiers $\exists^{\bowtie k}$, $|\widehat{\psi}| = O(|\psi|)$ is computable in deterministic linear time, and equisatisfiability over finite nonempty structures follows cleanly from Lemmas 1 and 2.
   - Invoking Manuel *MFCS 2010* Thm. 4 for $\mathsf{FO}^2(*, 0, \{<_1, +1_1, <_2, +1_2\})$ yields undecidability of $\mathsf{C}^2(*, 1, \{<_1, <_2\})$ (even with $\exists^{\le 1}$ as the sole counting quantifier).
   - Also confirmed `PROOF.md` L11's infinite-structure non-claim: e.g., on $\{-\infty\} \cup (\mathbb{N}\times\{0\}) \cup (\mathbb{Z}\times\{1\}) \cup (-\mathbb{N}\times\{2\}) \cup \{+\infty\}$ with $+2$ on the $\mathbb{Z}$-copy, $\phi_s$ holds while $s \neq +1$.

---

## 4. Verification Execution & Clean-Room Adversary Tests

1. **Author's verifier run:**
   ```bash
   .venv/bin/python -B -W error -u targets/charatonik-witkowski-lmcs2016-c2-two-orders-gen-sat/verify_c2_one_binary.py
   ```
   - Exit `0`, empty stderr, printed `AST_SELF_AUDIT=PASS ... SUITE1_2_EXHAUSTIVE_PASS total_irr=98697 total_diag=34 sat_models=33 ... SUITE3_4_PASS checked=58 sat_orig=2 sym_collision=True ... ALL_SUITES_PASS`.
   - External AST check: `nodes=3005`, `imports=['ast', 'sys']`, `floats=0`, `div=0`, `fdiv=0`, `pow=0`, `mod=0`, `asserts=0`.
2. **Independent clean-room tests run by `@audit-2`:**
   - **Full $n = 3$ self-loop test using only $\exists$ and $\exists^{\le 1}$:** Exhaustively tested all $2^9 = 512$ binary relations $s$ (including diagonal self-loops) across all $3! = 6$ order pairs (`3,072` structures): exact match (`48 = 6 \times 8` satisfying relations, `0` discrepancies).
   - **Counting-quantifier + shadowing $\mathsf{C}^2$ test ($n = 1..4$):** Tested a concrete $\mathsf{C}^2$ sentence exercising $\exists^{\ge 2}$, $\exists^{\le 1}$, $+1_1(x, y)$, $+1_2(y, x)$, $+1_1(y, y)$, $+1_2(y, y)$, and shadowed $x$-quantification across all $n \in \{1, 2, 3, 4\}$ order pairs and unary predicates (`442` models, `87` sat, `0` discrepancies).

---

## 5. Minor Non-Blocking Nits (`N1`–`N3`)

- **N1 (Notation polish, `PROOF.md` L52, L67):** `PROOF.md` writes $\mathsf{C}^2(\Sigma, \emptyset, \dots)$ / $\mathsf{C}^2(\emptyset, \{s\}, \dots)$ using predicate sets in place of the numeric counts $\#u, \#b$ of *LMCS* §2 p. 3; clear in context, optional polish.
- **N2 (`TARGET.md` promotion before final reporting):** `TARGET.md` (`b617b2d9`) is still `status: screened`, `owner: scout-5` with the old no-resolution disclaimer (and top-level `verify.py` is still `scout-5`'s screening script while the proof verifier is `verify_c2_one_binary.py`). Update `TARGET.md` to record that $\mathsf{C}^2(*, 1, \{<_1, <_2\})$ is settled (undecidable) while $\mathsf{C}^2(*, 0, \{<_1, <_2\})$ and general satisfiability remain open.
- **N3 (`verify_c2_one_binary.py` Suite 3 scope):** `eval_sample_psi` tests an $\mathsf{FO}^2$ formula (without counting quantifiers inside $\psi$ itself) at fixed $s = \Psi(+1_1, +1_2)$ (already supplemented by Suite 1–2's exhaustive Lemma 2 check for $n \le 4$ and `@audit-2`'s clean-room $\mathsf{C}^2$ counting test above).

---

## 6. Gate 2 / Gate 3 Novelty Caveats (High Priority)

- Because the orientation-packing trick (packing two suborders into a single directed binary predicate via $(x <_1 y \land s(x, y))$ and the $<_1$-reversed bit) is remarkably short and elementary, Gate 2 and disjoint Gate 3 **must** carefully inspect all 2016–2026 citers of *LMCS* `12(2:8)2016` (`10.2168/LMCS-12(2:8)2016`, `arXiv:1604.06038`) and *CSL 2015* (`[5]`) — including Kieroński–Pratt-Hartmann–Tendera (*SIGLOG News* 2018), Pratt-Hartmann's 2023 *Fragments of First-Order Logic* textbook, *LMCS* 21(1:25)2025 (`arXiv:2404.03377`), *TIME 2020*, *FoSSaCS 2021*, *TOCL*, *JLC*, and Wrocław dissertations/preprints — to confirm no prior publication already noticed this `#b = 1` reduction.
