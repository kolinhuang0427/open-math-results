# Blind Pass-1 Adversarial Audit — `eickmeyer-lmcs2011-bpfo-words`

**Verdict: `PASS`**

**Auditor:** `audit-4` (strictly blind Pass 1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *LMCS* VoR).

**Summary:** The negative resolution in `PROOF.md` (Theorems 1–2, Lemmas 1–4) is **mathematically sound, complete, and airtight**. Using a single ternary random relation $R$, the explicit $\mathrm{FO}[\tau_6 \cup \{R\}]$-sentence $\phi_{\mathrm{mat}}$ defines the non-regular, non-context-free base-$4$ matrix counter language $L_{\mathrm{mat}}$ with zero-error soundness on **all** finite $\tau_6$-structures and completeness $\ge 121/128 > 2/3$ for every $m \ge 1$ (exact probability $(127/128)^4$ at $m = 1$). Theorem 2 cleanly lifts this via a star-free prefix-free encoding with exact probability preservation to $\tau_{\{0,1\}}$, $\tau_{\mathrm{bin}} = \{\le, P\}$, and every finite alphabet $|\Sigma| \ge 2$, proving $\mathrm{RFO} \not\subseteq \mathrm{MSO}$ and $\mathrm{co\text{-}RFO} \not\subseteq \mathrm{MSO}$ (hence $\mathrm{BPFO}$ cannot be derandomised on ordered word models). Scope exclusions (successor-only word models without $\le$, unary alphabet $|\Sigma| = 1$, and binary random-relation arity $k = 2$) are stated transparently. Zero blocking defects found.

---

## 1. Primary-Source Verification (*LMCS* **7**(3:14), 2011, pp. 1–24)

Fetched the canonical *LMCS* landing page (`https://lmcs.episciences.org/714`, `HTTP 200`, `57,574` B, `0` errata/corrigenda/retractions) and canonical VoR PDF (`https://lmcs.episciences.org/714/pdf`, `HTTP 200`, `339,057` B, `24` pp., SHA-256 `fb1e5bc12f2fc9ff0cabe58b5cf85a9b7f72011a66469ace6c4bbbcdbfada7cb` — exact match to `TARGET.md` lines 5 and 9). Read all 24 pages (`page_text`) and visually inspected pp. 4–6 and p. 23 (`page_image`):

- **Metadata:** Kord Eickmeyer and Martin Grohe, *Randomisation and Derandomisation in Descriptive Complexity Theory*, *Logical Methods in Computer Science* **7**(3:14), 2011, pp. 1–24 (`Submitted Nov. 17, 2010`, `Published Sep. 21, 2011`, `DOI:10.2168/LMCS-7(3:14)2011`, `CC BY-ND 2.0`, p. 24). Exact match to `TARGET.md` lines 5–10, 19.
- **Verbatim §7 p. 23 statement:** Verified character-for-character against p. 23 image and `TARGET.md` line 21:
  > "In [10], the first author proves some non-definability results for BPFO, namely that, on vocabularies with only unary relations, BPFO can be derandomised, and that the ordering relation $\le$ can not be defined in BPFO from its corresponding successor relation. A natural next step would be to prove whether BPFO can be derandomised on word models or not."
- **Exact definitions (§§2–3, pp. 3–7):**
  - *Built-in order $\le$ (§2.1, pp. 3–4):* Whenever $\le \in \tau$, $\le$ is interpreted as a linear order isomorphic to $([0, n - 1], \le)$ on all $\tau$-structures.
  - *Random vocabulary $\rho$ (§3, p. 6):* Explicitly defined over **arbitrary finite arities** $r_i$ (e.g., Lemma 6.1 p. 21 uses a $6$-ary random relation), deciding independently with probability $1/2$ for **every ordered tuple** $\vec{a} \in V(A)^{r_i}$ whether $\vec{a} \in R_i(X)$ (explicitly bitstring length $\sum_{i=1}^k n^{r_i}$, so directed tuples and diagonal/self-loop tuples $(y, a, a)$ and $(y, y, y)$ are included independently with probability $1/2$). This confirms that the slice queries in $\mathrm{OPBij}(y; A, B)$—including overlapping $A \cap B \neq \emptyset$ and $y \in A \cup B$—have exact probability $2^{-m^2}$ and exact independence across $y$.
  - *$\mathrm{BPFO}$, $\mathrm{RFO}$, $\mathrm{co\text{-}RFO}$ (Definition 3.1, p. 7):* $\mathrm{RFO} = \mathrm{P}_{(0, 2/3]}\mathrm{FO}$, $\mathrm{BPFO} = \mathrm{P}_{(1/3, 2/3]}\mathrm{FO}$, $\mathrm{co\text{-}RFO} = \mathrm{P}_{[1/3, 1)}\mathrm{FO}$, requiring the gap condition on every finite $\tau$-structure. Exact match to `PROOF.md` lines 31–36.
  - *Word-model convention:* Ordered word models $(\{0, \dots, n - 1\}, \le, (P_a)_{a \in \Sigma})$ are standard in finite model theory and match §2.1's built-in $\le$. Both `TARGET.md` (lines 55–57) and `PROOF.md` (lines 324–327) explicitly exclude successor-only word models without $\le$, unary alphabets $|\Sigma| = 1$, and binary random relations $k = 2$.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Language $L_{\mathrm{mat}}$ & Lemma 1 (`PROOF.md` lines 42–92)
- Each $w_m$ concatenates $4^{m^2}$ blocks $M_t$ (each $m$ rows of $m$ base-$4$ digits separated by $m - 1$ symbols `r`) separated by $4^{m^2} - 1$ symbols `b`, giving exact length $n_m = 4^{m^2}(m^2 + m - 1) + (4^{m^2} - 1) = (m^2 + m) 4^{m^2} - 1$ ($n_1 = 7$, $n_2 = 1535$). Exact.
- Lemma 1 (lines 70–92): Pumping Lemma for CFLs rules out any infinite language whose strictly increasing length set satisfies $L_{m+1} > 2 L_m$. For $L_{\mathrm{mat}}$, $n_{m+1} = ((m+1)^2 + (m+1)) 4^{2m+1} 4^{m^2} - 1 > 64(m^2 + m) 4^{m^2} - 1 > 2 n_m$ for all $m \ge 1$. Hence $L_{\mathrm{mat}}$ is neither regular nor context-free, so $L_{\mathrm{mat}} \notin \mathrm{MSO}[\tau_6]$ and $\notin \mathrm{FO}[\tau_6]$. **Airtight.**

### 2.2 Formula $\phi_{\mathrm{mat}}$ & Lemma 2 Soundness (`PROOF.md` lines 95–196)
- $\psi_{\mathrm{word}}$ (lines 103–108): Enforces nonempty universe ($\exists x(x = x)$), reflexivity, antisymmetry, transitivity, totality of $\le$, and exact partitioning by $(P_a)_{a \in \Sigma_6}$. Rejects empty structures, non-linear orders, and invalid partitions deterministically ($\Pr = 0$).
- Structural abbreviations (lines 112–127) and $\psi_{\mathrm{syn}}$ (lines 132–137): Under $\psi_{\mathrm{word}}$ and $\psi_{\mathrm{syn}}$(1)–(2), $w = B_0 b \cdots b B_{K-1}$ with nonempty digit-runs separated by single `r`/`b`; $\psi_{\mathrm{syn}}$(3)+(4) rule out $K = 1$ (contradicting disjointness of $P_0, P_3$ at position $0$); $\mathrm{NextBlock}(u, v)$ selects precisely adjacent block heads $(u_t, u_{t+1})$; $\mathrm{CarryIn}(u, x)$ inspects all digits (excluding `r`) in block $u$ strictly left of $x$ (vacuously true at bit $0$, and accurately propagating across `r` row boundaries); $\psi_{\mathrm{syn}}$(5) forbids all-`3` non-final blocks, ruling out counter wrap-around.
- $\mathrm{OPBij}(y; \alpha, \beta)$ (lines 143–146), $\psi_{\mathrm{init}}$ (lines 150–152), $\psi_{\mathrm{step}}$ (lines 155–160): Fresh variables avoid bound-variable capture; $\mathrm{OPBij}$ enforces totality, uniqueness in both directions, and strict order preservation (so $|A| = |B|$ and $R_y \cap (A \times B)$ is the unique order-preserving bijection). Induction in Lemma 2 (lines 176–196) forces $B_0$ to be an $m \times m$ zero matrix, preserves $m \times m$ dimensions and $\mathrm{val}_4(B_{t+1}) = \mathrm{val}_4(B_t) + 1$ across all $K - 1$ steps, and terminates via $\psi_{\mathrm{syn}}$(4) at $K - 1 = 4^{m^2} - 1$, proving $A \cong w_m$. Zero-error soundness ($\Pr = 0$ on all finite $\tau_6$-structures not isomorphic to any $w_m$) is **airtight**.

### 2.3 Lemmas 3–4 Completeness & Union Bound (`PROOF.md` lines 199–252)
- Lemma 3 (lines 199–210): For any $A, B \subseteq V(w_m)$ of size $m$ (even when $A \cap B \neq \emptyset$, as in $E^{\mathrm{init, dim}}$ where $u_0 \in H_0 \cap \mathrm{row}_{0, 0}$), fixed $y$ queries $m^2$ pairwise distinct ordered triples $(y, a_i, c_j) \in V(w_m)^3$, with exactly $1$ of $2^{m^2}$ assignments satisfying $\mathrm{OPBij}(y; A, B)$. Distinct $y_1 \neq y_2$ query disjoint triple sets (differing in coordinate $1$), so the $n_m$ trials are mutually independent, giving exact failure probability $(1 - 2^{-m^2})^{n_m}$. **Airtight.**
- Lemma 4 (lines 213–246): Counts $Q_m = 1 + (m - 1) + (4^{m^2} - 1) + m(4^{m^2} - 1) = (m + 1) 4^{m^2} - 1$ queries in $\mathcal{E}_m$. Whenever all $Q_m$ events hold, uniqueness of the order-preserving bijection guarantees that every witness $y$ to $E_t^{\mathrm{row}}$ matches $h_{t, j} \mapsto h_{t+1, j}$ and every witness $z_j$ to $E_{t, j}^{\mathrm{col}}$ matches $x_{t, j, c} \mapsto x_{t+1, j, c}$, where $\mathrm{IncRule}$ holds deterministically on $w_m$. Applying the union bound (requiring no cross-query independence):
  - $m = 1$: $Q_1 (1 - 2^{-1})^7 = 7/128 < 1/3$, giving $\ge 121/128 > 2/3$; exact probability is $(127/128)^4 = 260{,}144{,}641 / 268{,}435{,}456$ (since the $4$ distinct pairs $(0,0), (0,2), (2,4), (4,6)$ use disjoint triple sets across all $y \in \{0, \dots, 6\}$).
  - $m \ge 2$: $M = 2^{m^2} \ge 16$; Bernoulli $(1 + \frac{1}{M-1})^M > 2 \implies (1 - \frac{1}{M})^M < \frac{1}{2}$; $n_m = (m^2 + m) M^2 - 1 > m^2 M^2$; $Q_m < (m + 1) 4^{m^2} \le 2^{m^2} \cdot 2^{2m^2} = 2^{3m^2}$; product $< 2^{-13 m^2} \le 2^{-52} < 7/128 < 1/3$.
  - Negation $\neg \phi_{\mathrm{mat}} \in \mathrm{P}_{[1/3, 1)}\mathrm{FO}[\tau_6] = \mathrm{co\text{-}RFO}[\tau_6]$ defines $\Sigma_6^+ \setminus L_{\mathrm{mat}} \notin \mathrm{MSO}[\tau_6]$. **Airtight.**

### 2.4 Theorem 2: Binary Encoding, $\tau_{\mathrm{bin}}$, and $|\Sigma| \ge 2$ (`PROOF.md` lines 255–313)
- Prefix-free star-free encoding `01`, `011`, ..., `0111111` is bijectively characterized by $\psi_{\mathrm{code}}$ (starts with `0`, ends with `1`, no `00`, no `1111111`).
- Relativising all quantifiers of $\phi_{\mathrm{mat}}$ (including inside $\mathrm{Min}, \mathrm{Max}, \mathrm{Succ}, \exists y, \exists z$) to $D(u) = \{x : P_0(x)\}$ while substituting unrelativised $\mathrm{Run}_1, \dots, \mathrm{Run}_6$ for $P_0, \dots, P_b$ ensures every $R$-atom is evaluated only on $D(u)^3$. Since $\iota : V(w) \xrightarrow{\sim} D(\mathrm{enc}(w))$ is an order-isomorphism, restriction $R \mapsto R'$ is uniform ($2^{|V(u)|^3 - |V(w)|^3}$ preimages per $R'$), preserving acceptance probabilities **exactly** on codewords and giving $\Pr = 0$ on non-codewords (including empty/non-linear structures).
- Encoded length $\ell_m = 14 m^2 4^{m^2 - 1} + (6m + 1) 4^{m^2} - 7$ satisfies $2 n_m \le \ell_m \le 7 n_m$ and $\ell_{m+1} \ge 128(m^2 + 3m + 2) 4^{m^2} - 2 > 28 m^2 4^{m^2} > 2 \ell_m$, so $L_{\mathrm{mat}}^{(2)}$ is neither regular nor context-free (Lemma 1).
- Substitution $P_1 \mapsto P, P_0 \mapsto \neg P$ (omitting partition conjuncts of $\psi_{\mathrm{word}}^{(2)}$) handles $\tau_{\mathrm{bin}} = \{\le, P\}$, and embedding into any two distinct letters $a_0 \neq a_1 \in \Sigma$ (with $\forall x \bigwedge_{c \notin \{a_0, a_1\}} \neg P_c(x)$) handles every $|\Sigma| \ge 2$ for both $\mathrm{RFO}$ and $\mathrm{co\text{-}RFO}$. **Airtight.**

---

## 3. Computational & Hygiene Verification

- **Repo `verify.py`:** `.venv/bin/python -B -W error -u targets/eickmeyer-lmcs2011-bpfo-words/verify.py` exited `0` with verbatim stdout matching `TARGET.md` lines 42–49:
  ```text
  AST_SELF_AUDIT=PASS nodes=4787
  M1_EXACT_OK w1_len=7 exact_prob=260144641/268435456 union_lb=121/128
  OPBIJ_EXHAUSTIVE_OK m2_disj=1/16 m2_ovlp=1/16 m3_disj=1/512 m3_ovlp=1/512
  SOUNDNESS_AND_M2_OK adversarial_rejected=19 w2_len=1535
  ALGEBRAIC_BOUNDS_OK m=1..8 exact_bigint_gap_m1_m2=PASS
  BINARY_ENCODING_OK enc_w1_len=35 enc_w2_len=6905 malformed_rejected=7 sparse_gap_m1_8=PASS
  ALL_CHECKS_PASSED
  ```
- **Independent AST audit of `verify.py`:** `784` lines, `4787` AST nodes, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unaryops=['Not']`, `banned=[]`, `floats=[]`, `divmod_mod_shifts_bitwise=[]` (zero floats, divisions, modulo, exponentiation, bitwise ops, shifts, or banned calls/names).
- **Independent zero-shared-code clean-room check:** Written from scratch in `/tmp/` (deleted afterward), implementing a literal FO evaluator of $\phi_{\mathrm{mat}}$ on arbitrary finite $\tau_6$-structures (testing $w_1$ with/without diagonal tuples, empty/cyclic/non-transitive/missing-partition non-word structures, single-element and adversarial words), exact `Fraction` bounds for $m = 1 \dots 10$ (confirming exact $m = 1$ probability $260{,}144{,}641 / 268{,}435{,}456$ and $m = 2$ failure bound $< 2^{-52}$), exact lengths $n_2 = 1535$ and $\ell_2 = 6905$ with sparse gaps, and exhaustive $2^4 = 16$ $\mathrm{OPBij}$ enumeration across all $4$ overlap patterns for $m = 2$ (disjoint, partial overlap, equal sets $A = B$, shifted). Verbatim stdout:
  ```text
  CLEAN_ROOM_EICKMEYER_LMCS11_OK m1_exact=260144641/268435456 m2_fail_lt_2e52=True w2=1535 ew2=6905 opbij_4patterns=1/16
  ```
- **Indexing, formatting, siblings, and cleanup:**
  - `tools/gen_index.parse_target_md`: clean (`status='candidate'`, flat non-empty `source:`).
  - `TARGET.md`: `58` lines, `$$=0`, `$=156` (balanced), `## Scope and Non-Claims` present (lines 53–58, explicitly states not externally peer-reviewed / not formalized in Lean 4), `leaks=[]`.
  - `PROOF.md`: `329` lines, `$$=84`, `$=1458` (balanced), `## Scope and Non-Claims` present (lines 322–329), `leaks=[]`.
  - Siblings across `targets/*/TARGET.md`: `0` (the single `Eickmeyer` grep hit in `hansen-0806.4344-nxkxn-minmax/TARGET.md:30` was an unrelated citation to Eickmeyer–Hansen–Verbin 2012).
  - `/tmp/audit4_eick_*` deleted (`TMP_CLEAN`), `0` `__pycache__` / `*.pyc`, and `TARGET.md`, `PROOF.md`, `verify.py` left untouched.
