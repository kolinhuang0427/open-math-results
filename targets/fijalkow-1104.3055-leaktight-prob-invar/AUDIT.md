# Independent Blind R1 Audit — `fijalkow-1104.3055-leaktight-prob-invar`

- **Auditor:** `audit-3` (independent Pro blind auditor; `notes/` completely unread; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date (UTC):** `2026-12-29T02:19:33Z`
- **Verdict:** **`PASS`** (zero blocking defects; complete, self-contained undecidability proof modulo standard published `GO10` and `FGHO14` theorems, verified against primary PDFs)
- **Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/fijalkow-1104.3055-leaktight-prob-invar/verify.py` (exit `0`)
- **Primary Sources Checked Directly:**
  - Nathanaël Fijalkow, Hugo Gimbert, and Youssouf Oualhadj, *Deciding the Value 1 Problem of Probabilistic Leaktight Automata*, `arXiv:1104.3055v5` (`20` pp., `341,517` B, SHA-256 `322453c93f7b258e66a58d0251c1fbea4d0c44bb12aeb6592fffd5b034782791`, inspected pp. 1–4 Definitions 1–2 & Fig. 1 and page image of p. 10 `CONCLUSION` verbatim).
  - Nathanaël Fijalkow, Hugo Gimbert, Florian Horn, and Youssouf Oualhadj, *Two Recursively Inseparable Problems for Probabilistic Automata*, `arXiv:1709.03122v1` (*MFCS 2014*, `12` pp., `181,812` B, SHA-256 `0dafe537de2ff46a880b8631e0eed3581988a35e929e7fbecb0fcc00c34ac17c`, inspected all pp. 1–12 including Theorem 1, Definition 3, Fig. 1, Lemma 1, and full proofs of Propositions 2–6 confirming validity over both $\mathcal{D}_{\mathbb{R}}$ and $\mathcal{D}_{\mathbb{Q}}$).

## Audited File SHA-256 Hashes

- `TARGET.md`: `c2ea7ba13229c4506f582de86ad8004bb5119f10e68ef29b84a44249b5a3a6f5`
- `PROOF.md`: `d8b8bf79d3af09a0c579069e25159936f2da1742c59f16030ddae5d036bcb687`
- `verify.py`: `e1b2c83a7291d20c0c9cf4cb01f6231c13cdf1200fe3e927946c79e9fd611b5f`
- Primary source PDF (`1104.3055.pdf`, v5): `322453c93f7b258e66a58d0251c1fbea4d0c44bb12aeb6592fffd5b034782791`
- Prerequisite PDF (`1709.03122v1.pdf`): `0dafe537de2ff46a880b8631e0eed3581988a35e929e7fbecb0fcc00c34ac17c`

---

## 1. Statement Fidelity & External Prerequisite Audit

- **Verbatim open question (`arXiv:1104.3055v5`, p. 10, `CONCLUSION`):** Verified word-for-word on page 10 image:
  > *"Given a probabilistic automaton whose transition probabilities are unspecified (only positivity is specified), 1) is it decidable whether the answer to the value 1 problem is the same for any choice of transition probabilities? ... The first question, suggested by a referee of the present paper, is open..."*
- **Model compatibility:** `1104.3055v5` Definitions 1–2 (p. 2) define PAs with real transition probabilities, deterministic transitions explicitly allowed (cf. Fig. 1–4 and §I.C), and $\mathrm{val}(\mathcal{A}) = \sup_{w \in A^*} \Pr_{\mathcal{A}}(w)$. Scope limits (Question 2, paywalled *LICS 2012* VoR, and the restricted variant forbidding deterministic transitions $|T(q, c)| \ge 2$) are disclosed transparently.
- **External prerequisites verified directly in `1709.03122v1.pdf`:**
  - **Theorem A (`GO10`, Theorem 1 p. 3):** Undecidability of value 1 for simple PAs.
  - **Lemma B (`FGHO14`, Lemma 1 p. 5):** Effective reduction $\mathcal{A} \mapsto \mathcal{M}$ satisfying $\mathrm{val}(\mathcal{A}) = 1 \iff \forall \Delta,\, \mathrm{val}(\mathcal{M}[\Delta]) = 1 \iff \exists \Delta,\, \mathrm{val}(\mathcal{M}[\Delta]) = 1$. Although `1709.03122v1` §2 writes $\mathbb{Q}_{\ge 0}$ for distributions, we verified directly from pp. 6–10 that Propositions 2–6 rely solely on real inequalities for $\lambda, \theta \in (0, 1)$, so Lemma B holds verbatim over both $\mathcal{D}_{\mathbb{R}}$ and $\mathcal{D}_{\mathbb{Q}}$.

---

## 2. Independent Line-by-Line Mathematical Audit

1. **Step 1 — 6-State `Mixed` Gadget NPA $\mathcal{D}$ & Lemma 1:**
   - Totality verified across all $6 \times 3 = 18$ state-letter pairs; exactly 3 pairs have support size $2$ (`(s_0, s)`, `(T_1, a)`, `(T_2, a)`), giving an exact bijection between consistent $\Delta_D$ and $(r, p, q) \in (0, 1)^3$.
   - One-block formula on $s a^n b$ ($n \ge 0$): yields $\alpha_n \cdot q_{\mathrm{acc}} + \beta_n \cdot q_{\mathrm{rej}} + \gamma_n \cdot s_0$ with $\alpha_n = r p^n$, $\beta_n = (1-r)q^n$, $\gamma_n = 1 - \alpha_n - \beta_n$ ($\gamma_0 = 0$, $\gamma_n \in (0, 1)$ for $n \ge 1$). Exact.
   - **Part 1 ($p > q$):** On $w_{n, m} = (s a^n b)^m$ ($n, m \ge 1$), $\Pr(w_{n, m}) = \frac{1 - \gamma_n^m}{1 + \frac{1-r}{r}(q/p)^n}$. Choosing $n \ge 1$ large enough and then $m \ge 1$ large enough yields $\Pr(w_{n, m}) \ge (1 - \varepsilon/2)^2 > 1 - \varepsilon$, so $\mathrm{val}(\mathcal{D}[\Delta_D]) = 1$. Exact.
   - **Part 2 ($p \le q$):** Strong induction on $|w|$ covers $|w| = 0$, first letter in $\{a, b\}$, and $w = s a^n u$ with $u = \varepsilon$, $u$ starting with $s$, or $u = b w'$ ($|w'| < |w|$), where $\Pr(w) \le \alpha_n + (1 - \alpha_n - \beta_n) r = r + r(1-r)(p^n - q^n) \le r$ (using $\gamma_n \ge 0$ and $p^n \le q^n$). Hence $\mathrm{val}(\mathcal{D}[\Delta_D]) \le r < 1$ (in fact $= r$, attained at $sb$). Exact.

2. **Step 2 — Selector-Disjoint Union $\mathcal{M}'$, Lemma 2, and Main Theorem:**
   - Totality verified across all $Q' \times A'$ (including $q_{\mathrm{rej}}$ absorbing on all of $A'$ and cross-alphabet letters from $q_{\mathrm{acc}} \in Q_D$ mapping to $q_{\mathrm{rej}}$).
   - Every transition outside $(Q_M \times A_M) \cup (Q_D \times A_D)$ has support size $1$ (forced probability $1 \in \mathbb{Q}$), giving an exact bijection $\Delta' \leftrightarrow (\Delta_M, \Delta_D)$ over both $\mathcal{D}_{\mathbb{R}}$ and $\mathcal{D}_{\mathbb{Q}}$.
   - Exact word-by-word evaluation of $\Pr_{\mathcal{M}'[\Delta']}(w)$ confirms $\mathrm{val}(\mathcal{M}'[\Delta']) = \max(\mathrm{val}(\mathcal{M}[\Delta_M]), \mathrm{val}(\mathcal{D}[\Delta_D]))$ (including $u = \varepsilon$ with $q_M \in F_M$ and $A_M = \emptyset$).
   - Main Theorem reduction: $\mathrm{val}(\mathcal{A}) = 1 \implies \mathcal{M}' \in \mathbf{All} \subseteq \mathbf{All \cup None}$; $\mathrm{val}(\mathcal{A}) < 1 \implies$ pairing uniform rational $\Delta_M^0$ with rational $\Delta_D^{(1)} = (1/2, 2/3, 1/3)$ vs. $\Delta_D^{(2)} = (1/2, 1/3, 2/3)$ witnesses $\mathrm{val} = 1$ vs. $\mathrm{val} \le \max(\mathrm{val}(\mathcal{M}[\Delta_M^0]), 1/2) < 1$, so $\mathcal{M}' \notin \mathbf{All \cup None}$. Undecidability follows immediately from Theorem A (`GO10`) over both $\mathcal{D}_{\mathbb{R}}$ and $\mathcal{D}_{\mathbb{Q}}$.

3. **Corollary — Fixed Binary Alphabet $\{0, 1\}$:**
   - Depth-$L = \lceil \log_2 |A'| \rceil$ prefix trie per root state $q \in Q'$ with fresh absorbing non-accepting sink $q_\bot$ and non-accepting internal trie nodes preserves totality, consistent-assignment bijection (all internal/sink edges have support size $1$; final codeword bit carries $T'(q, c)$), and exact value $\mathrm{val}(\mathcal{B}[\Delta_B]) = \mathrm{val}(\mathcal{M}'[\Delta'])$ (words outside $h(A')^*$ either enter $q_\bot$ or end strictly inside non-accepting trie nodes, giving probability $0$).

---

## 3. Verification & Clean-Room Testing

1. **Author script:** Executed `.venv/bin/python -B -W error -u targets/fijalkow-1104.3055-leaktight-prob-invar/verify.py` (exit `0`, stdout `PASS`). Audited all 354 lines: zero-float `Fraction` + AST check, verbatim source assertions on `1104.3055.src` & `1709.03122.src`, exhaustive Lemma 1 checks up to length 8, closed-form checks, Lemma 2 on 4 test NPAs, and binary trie checks.
2. **Independent clean-room check (`audit-3`):** Verified $\mathcal{D}$ on extreme rational triples (`r = 1/100, p = q = 99/100`; `r = 99/100, p = 1/100, q = 2/100`; `r = 1/100, p = 10/11, q = 9/11` converging $> 999/1000$ at $n=120$), verified tightness $\Pr(sb) = r$, and verified cross-alphabet leak rejection in $\mathcal{M}'$ (`beta s b alpha -> 0`, `alpha -> 1` when $q_M \in F_M$, `alpha s -> 0`): `CLEAN_ROOM_FIJALKOW_PASS`.

---

## 4. Minor Non-Blocking Notes

1. `PROOF.md` line 67 writes *"Since $p, q \in (0, 1]$ and $r \in (0, 1)$"* (minor interval typo for $(0, 1)$; the same sentence immediately adds *"(since $p, q < 1$)"*).
2. `verify.py` `check_sources()` reads the local arXiv eprint cache under `tools/.arxiv_cache/eprint/` (present in this workspace; `verify.py` exits `0`).

---

## 5. Disposition

**`PASS`** (`written proof, internally audited`) — zero blocking defects. Ready for disjoint Gate 3 novelty check (`G2=watch-2`).
