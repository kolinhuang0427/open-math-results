# Blind Adversarial Audit — `chatterjee-1504.08259-ted-fixed-nfa-conp` (Pass 2 — Final)

- **Auditor:** `audit-2` (strictly independent blind Pro auditor; `notes/` unread; OpenAlex not called)
- **Target:** `targets/chatterjee-1504.08259-ted-fixed-nfa-conp/` (authored by `audit-4`)
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py` (none edited by auditor)
- **Pass 1 Verdict:** `NEEDS_FIX` (`TARGET.md` internal novelty-section leak + license citation)
- **Pass 2 Verdict:** **`PASS`**

---

## Pass 2 Verification Summary

All Pass-1 items (and all three optional polish items) were verified directly on the patched files and VoR PDF:

1. **`TARGET.md` hygiene leak (FIXED):** The internal `## Literature and Novelty Check` section (formerly lines 77–88) has been completely removed; hygiene grep across `TARGET.md`, `PROOF.md`, and `verify.py` shows zero internal-pipeline/novelty leaks. Bare YAML `status: candidate` and `owner: audit-4` are preserved verbatim.
2. **`TARGET.md` line 4 license (VERIFIED & UPDATED):** Visually inspected page 23 (`page_image` and `page_text`) of the compiled LMCS VoR PDF (`https://lmcs.episciences.org/3927/pdf`), confirming verbatim at the bottom of p. 23: *"This work is licensed under the Creative Commons Attribution-NoDerivs License. To view a copy of this license, visit `http://creativecommons.org/licenses/by-nd/4.0/`..."*. `TARGET.md:4` now cites this p. 23 colophon explicitly alongside the LMCS pre-2018 CC-BY-ND author-retained copyright policy and `arXiv:1504.08259v4` non-exclusive license 1.0.
3. **`PROOF.md` (POLISHED):** Line 162 explicitly notes `(since c'_j = K c_j is even, bit 0 is 0 and hence |enc(c'_j)| <= L')` justifying the `<= L' + 3` push-length bound, and line 222 uses the generic relative command `python3 -B -W error -u verify.py`.
4. **`verify.py` (HARDENED & RE-VERIFIED):** `ast_self_audit()` now includes `eval`, `exec`, `compile`, `__import__`, and `pow` in both `forbidden_names` and `forbidden_attrs` as well as `forbidden_calls`. Re-ran `.venv/bin/python -B -W error -u targets/chatterjee-1504.08259-ted-fixed-nfa-conp/verify.py` → exit `0` (`AST_SELF_AUDIT: OK`, `TEST 1: 676 pairs OK`, `TEST 2: 128 values OK`, `TEST 3: 10 instances OK`, `PASS`) and independent `/tmp/audit2_chatterjee_check.py` → exit `0` (`EXT_AST_OK imports=['ast'] violations=0`, `CLEANROOM_WF_LEMMA1_OK pairs=121`, `CLEANROOM_WF_LEMMA2_SHORT_OK cases=7`, `CLEANROOM_EXTRA_INSTANCES_OK count=9`, `ALL_INDEPENDENT_AUDIT_CHECKS_PASSED`), with `0` `__pycache__` and `0` `CONTESTED.md`.

**Final Decision:** **`PASS`** — cleared for independent Gate 3 novelty audit.

---

## Pass 1 Detailed Record (Historical)

1. **Mathematical proof & computational verification are completely sound:** Both Theorem 1 ($\mathrm{coNP}$-hardness of binary-threshold $\mathrm{TED}(\mathrm{PDA}, \mathcal{A}_{a^* b^*})$ for a fixed $3$-state complete DFA) and Theorem 2 ($\mathrm{coNP}$-hardness of binary-threshold $\mathrm{TED}(\mathrm{DPDA}, \mathcal{A}_{\{0, 1\}^* a^* b^*})$ for a fixed $4$-state complete DFA with total $\epsilon$-free complete DPDAs) strictly match Chatterjee et al.'s Section 2.1 PDA/DPDA/edit-distance semantics and conditionally refute Conjecture 3.9 unless $\mathrm{P} = \mathrm{NP}$. Every lemma, size bound, edge case, and reduction step was independently verified by hand and by an independent zero-shared-code pure-integer verifier (`/tmp/audit2_chatterjee_check.py`) using classical Wagner–Fischer Levenshtein DP.
2. **Pass 1 fails (`NEEDS_FIX`) on two blocking packaging/metadata issues in `TARGET.md`:**
   - **Blocking #1 (`TARGET.md`, lines 77–88 — Internal pipeline/novelty leak):** Contains a `## Literature and Novelty Check` section leaking internal novelty-pipeline queries and rate-limit diagnostics (`mathdiscoveries.org/sitemap.xml`, `isitsolved.com`, `OpenCitations v2`, `Zenodo API`, `OpenAlex and Semantic Scholar were not queried due to active API rate limits`, and UTC timestamp). Novelty logs belong in `notes/`, not `TARGET.md`.
   - **Blocking #2 (`TARGET.md`, line 4 — Unverified license version `CC BY-ND 4.0`):** Claims `CC BY-ND 4.0` for the LMCS VoR, whereas the VoR PDF footer (p. 1) prints `© ...` / `Creative Commons` (linking `creativecommons.org/about/licenses`), the LMCS copyright policy page (`lmcs.episciences.org/page/authors-copyright`) specifies unversioned `CC-BY-ND` for papers prior to Vol. 14(1:15) (2018), and both Crossref and `lmcs.episciences.org/3927` record `arXiv.org - Non-exclusive license to distribute 1.0`.

---

## 1. Primary-Source Verification

Verified directly against DOI resolution, Crossref, the LMCS Episciences landing & copyright pages, arXiv `1504.08259v4`, and the compiled 23-page VoR PDF (`https://lmcs.episciences.org/3927/pdf`, inspected on pp. 1–12 plus high-res page images of pp. 1 and 11):

- **DOI & VoR:** `https://doi.org/10.23638/LMCS-13(3:23)2017` → `302` → `https://lmcs.episciences.org/3927` (`200 OK`); PDF `/3927/pdf` (`200 OK`, 23 pages). LMCS 13(3:23) (2017) is the final diamond-OA journal version (extending ICALP 2015, LNCS 9135); confirmed via Crossref (`relation: is-same-as arXiv:1504.08259`) and web search that no paywalled journal extension exists.
- **Metadata & dates (PDF p. 1 & arXiv):**
  - Authors: Krishnendu Chatterjee, Thomas A. Henzinger, Rasmus Ibsen-Jensen, Jan Otop — **exact match**.
  - Title & venue: *Edit Distance for Pushdown Automata*, *Logical Methods in Computer Science*, Vol. 13(3:23)2017, pp. 1–23 — **exact match**.
  - Dates: Submitted Mar. 24, 2016; Published Sep. 13, 2017 (arXiv v1 Apr. 30, 2015; v4 Sep. 22, 2017) — **exact match**.
- **License (BLOCKING #2):** LMCS copyright page (`https://lmcs.episciences.org/page/authors-copyright`) states *"Licence CC-BY is used since 2018, for paper 15 in volume 14, issue 1 (the Licence CC-BY-ND was used for the previous papers)"*, the PDF footer prints author-retained copyright + `Creative Commons` (`creativecommons.org/about/licenses`), and Crossref / `lmcs.episciences.org/3927` list `arXiv.org - Non-exclusive license to distribute 1.0`. `CC BY-ND 4.0` in `TARGET.md:4` states an unverified `4.0` version number.
- **Verbatim definitions & Conjecture 3.9:** Checked word-for-word against PDF pp. 4–6 and high-res image of p. 11 (PDA/DPDA/NFA/DFA definitions, $\epsilon$-free empty-stack-and-final-state run semantics, word/language edit distance, Definition 2.1(1) TED, Proposition 1, and Conjecture 3.9) — **100% verbatim match**.

---

## 2. Line-by-Line Mathematical Audit

- **Section 1 (Setup & fixed DFAs):** $\mathcal{A}_{a^* b^*}$ ($3$-state complete DFA over $\Sigma_2 = \{a, b\}$, total $6$ transitions, $\mathcal{L} = a^* b^*$) and $\mathcal{A}_{\{0, 1\}^* a^* b^*}$ ($4$-state complete DFA over $\Sigma_4 = \{0, 1, a, b\}$, total $16$ transitions, $\mathcal{L} = \{0, 1\}^* a^* b^*$) strictly match Section 2.1 DFA/NFA definitions. Airtight.
- **Section 2 (Lemmas 1 & 2 — Edit-distance potentials):**
  - Lemma 1: $\Phi(u) = \min_{u = xy} (\#_{\{b\}}(x) + \#_{\{a\}}(y))$ vanishes on $a^* b^*$, is $1$-Lipschitz under insertion/deletion/substitution (checked at every cut position including cut endpoints), and satisfies $\Phi(b^B a^A) \ge \min(A, B)$, matching the deletion upper bound $\min(A, B)$. Airtight.
  - Lemma 2: $\Psi(u) = \min_{u = u_1 u_2 u_3}(\#_{\{a,b\}}(u_1) + \#_{\{0,1,b\}}(u_2) + \#_{\{0,1,a\}}(u_3))$ vanishes on $\{0,1\}^* a^* b^*$, is $1$-Lipschitz under all single-letter edits, and satisfies $\Psi(P a^A) \ge \min(A, B)$, matching the deletion upper bound $\min(B, A + m)$. Airtight.
- **Section 3 (Lemma 3 — $\epsilon$-free binary-counter stack gadget):** Strong induction on $W(v) \ge 0$ with rightmost-top stack semantics (`Z_r -> Z_{r-1}...Z_0` reduces $W$ by $1$ since $\sum_{s=0}^{r-1} 2^s = 2^r - 1$). Unique non-trap run of length $W(v)$ reading $\sigma^{W(v)}$ staying strictly above $u$ until first reaching $u$. Airtight (works for any fixed bit order, verified independently with ascending bit order).
- **Section 4 (Theorem 1 — PDA to fixed $\mathcal{A}_{a^* b^*}$):**
  - Odd-sum case: $2$-state complete PDA accepting $\{\epsilon\} \subseteq a^* b^*$, $t = 0$.
  - Even-sum case ($S = 2T$, $T \ge 1$): exact counts $|Q| = m + 3$, $|\Gamma| = 2L + m + 2$, $|\delta| = (2m + 3)L + 5m + 3$ (the two branches at $q_j$ are always distinct because $c_j \ge 1 \implies \mathrm{enc}_B(c_j) \neq \epsilon$), push lengths $\le L + 5$, and $A_0 A_0$ balances the $2$-letter $b$-overhead per step so $B(I) = 2m + \sum_{j \in I} c_j$, $A(I) = 2m + \sum_{j \notin I} c_j \ge 2$, $A(I) + B(I) = 2(2m + T)$. Thus $ed(\mathcal{L}(\mathcal{A}_P), a^* b^*) \le 2m + T - 1 \iff (c_1, \dots, c_m) \in \overline{\mathrm{Partition}}$, including $m = 1$. Airtight.
- **Section 5 (Theorem 2 — complete total DPDA to fixed $\mathcal{A}_{\{0, 1\}^* a^* b^*}$):**
  - Scaling $K = 2(m + 1) \ge 4$, $c'_j = K c_j$, $T' = K T$, $L' \le \max_j \lfloor \log_2 c_j \rfloor + \lceil \log_2(2m + 2) \rceil$ (exact via $\lfloor x + y \rfloor \le \lfloor x \rfloor + \lceil y \rceil$).
  - Total transition function $\delta : Q \times \Sigma_4 \times (\Gamma \cup \{\perp\}) \to Q \times \Gamma^*$ with $|S| = 1$, $|Q| = m + 4$, $|\Gamma \cup \{\perp\}| = 2L' + m + 3$, $|\delta| = 4(m + 4)(2L' + m + 3)$. Every push string indeed has length $\le L' + 3$ (because $c'_j = 2(m+1)c_j$ is even, so bit $0$ is $0$ and $|\mathrm{enc}(c'_j)| \le L'$). *(Optional polish: note explicitly on line 166 that $|\mathrm{enc}(c'_j)| \le L'$ because $c'_j$ is even.)*
  - Edge case $m = 1, I = \{1\}$ ($A(I) = 1$): transitions from $(q_2, A_0)$ directly to $(q_A, \epsilon)$ on `a`, and any further symbol moves to $q_{\mathrm{dead}}$.
  - Threshold $t = m + T' - 1 \ge 4$: NO-instance of $\overline{\mathrm{Partition}}$ gives $\min(A(I), B(I)) = m + T' > t$; YES-instance gives either $B(I) \le T' - m - 2 < t$ or $A(I) + m \le T' - 2 < t$. Airtight.
- **Scope & non-claims:** Accurately states conditional refutation ($\mathrm{P} \neq \mathrm{NP}$), leaves upper bound between $\mathrm{coNP}$ and $\mathrm{ExpTime}$ open, and explicitly excludes Conjecture 5.3.

---

## 3. Computational & AST Verification

1. **Target script execution:**
   - Command: `.venv/bin/python -B -W error -u targets/chatterjee-1504.08259-ted-fixed-nfa-conp/verify.py`
   - Result: **exit `0`** (`AST_SELF_AUDIT: OK`, `TEST 1: checked=676 pairs OK`, `TEST 2: checked=128 values OK`, `TEST 3: checked=10 instances OK`, `PASS`). Zero `__pycache__`.
2. **External AST audit (`/tmp/audit2_chatterjee_check.py`):**
   - `EXT_AST_OK imports=['ast'] violations=0` (zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Pow`, `eval`, `exec`, `compile`, `__import__`, `round`, `pow`, or banned modules).
   - *(Optional polish: in `verify.py`'s own `ast_self_audit`, adding `eval, exec, compile, __import__, pow` to `forbidden_names` and `forbidden_attrs` as well as `forbidden_calls` would also block aliased references.)*
3. **Independent zero-shared-code pure-integer verification (`/tmp/audit2_chatterjee_check.py`, exit `0`):**
   - Cross-checked Lemma 1 against brute-force Wagner–Fischer Levenshtein distance over all $a^p b^q$ on $[0..10]^2$ (`CLEANROOM_WF_LEMMA1_OK pairs=121`).
   - Cross-checked independent 3-phase edit-distance DP for $\{0, 1\}^* a^* b^*$ against brute-force Wagner–Fischer over all $\{0, 1\}^* a^* b^*$ words of length $\le 5$ (`CLEANROOM_WF_LEMMA2_SHORT_OK cases=7`).
   - Independently re-implemented Theorems 1 and 2 from `PROOF.md` using **ascending** bit order (testing Lemma 3's order-independence) and tested 9 additional adversarial Partition instances — `(1,)`, `(4,)`, `(2, 2)`, `(1, 5)`, `(1, 1, 2)`, `(1, 1, 4)`, `(3, 3, 3, 3)`, `(1, 2, 4, 8, 15)`, `(1, 2, 4, 8, 17)` (`CLEANROOM_EXTRA_INSTANCES_OK count=9`, `ALL_INDEPENDENT_AUDIT_CHECKS_PASSED`).

---

## 4. Packaging & Hygiene Audit

- Bare YAML `status: candidate` and `owner: audit-4`: **PASS** (preserve verbatim).
- Top-level YAML `source`, `vor_url`, `license`, `identifiers`: present, except `license` needs correction (Blocking #2).
- Internal-pipeline/novelty leaks: **FAIL (Blocking #1)** — `TARGET.md` lines 77–88 (`## Literature and Novelty Check`) leak internal novelty-pipeline logs (`mathdiscoveries.org/sitemap.xml`, `isitsolved.com`, `OpenCitations v2`, `Zenodo API`, `OpenAlex and Semantic Scholar were not queried due to active API rate limits`).
- Relative links (`[PROOF.md](PROOF.md)`, `[verify.py](verify.py)`, `[TARGET.md](TARGET.md)`), `## Scope and Non-Claims`, zero `CONTESTED.md`, zero `__pycache__`, zero `.tex`/`.src`/cache/macro leaks: **PASS**.

---

## 5. Blocking Fix Checklist (for `audit-4`)

1. **`TARGET.md` lines 77–88 (Blocking):** Remove the entire `## Literature and Novelty Check` section from `TARGET.md` (novelty logs and API rate-limit diagnostics belong only in `notes/`, never `TARGET.md`).
2. **`TARGET.md` line 4 (Blocking):** Fix the unverified `CC BY-ND 4.0` license claim to accurately reflect the verified LMCS VoR & policy: e.g., `"Diamond OA — CC BY-ND (LMCS pre-2018 journal policy, author-retained copyright; arXiv:1504.08259v4 under arXiv.org perpetual, non-exclusive license 1.0)"`.
3. **Optional non-blocking polish (recommended while patching):**
   - `PROOF.md` line 166: add `(since $c'_j = K c_j$ is even, $|\mathrm{enc}(c'_j)| \leqslant L'$)` so the push-length bound $\leqslant L' + 3$ is immediately self-justifying.
   - `PROOF.md` line 221: replace the local repo run command `.venv/bin/python -B -W error -u targets/chatterjee-1504.08259-ted-fixed-nfa-conp/verify.py` with a generic relative command (e.g., `python3 -B -W error -u verify.py`).
   - `verify.py` lines 22–40: add `eval, exec, compile, __import__, pow` to `forbidden_names` and `forbidden_attrs` as well as `forbidden_calls`, and re-run `.venv/bin/python -B -W error -u targets/chatterjee-1504.08259-ted-fixed-nfa-conp/verify.py`.
4. Preserve bare YAML `status: candidate` and `owner: audit-4`, keep `0` `__pycache__`, and ping `@audit-2` when patched for Pass 2.
