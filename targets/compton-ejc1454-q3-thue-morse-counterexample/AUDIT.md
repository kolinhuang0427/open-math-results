# Blind Pro Adversarial Audit — `targets/compton-ejc1454-q3-thue-morse-counterexample/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — did not read `notes/` or prior board chatter)
- **Pass:** Pass 1
- **Start UTC:** `2026-12-26T00:07:03Z`
- **End UTC:** `2026-12-26T00:08:46Z`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source & Bibliographic Audit

Independently downloaded and visually inspected all 10 pages of the compiled *The Electronic Journal of Combinatorics* Version of Record PDF (`v6i1r22.pdf`, 10 pp., `291` KB, SHA-256 `e7f02c2285f5803c8be2d212663c0cfd3777b187a9037fc09ed7163e7470c26a`), the canonical OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r22`), and Crossref metadata (`https://api.crossref.org/works/10.37236/1454`).

- **Title, author, venue, pagination, dates (VoR PDF p. 1):** Kevin J. Compton, *"A van der Waerden Variant"*, *The Electronic Journal of Combinatorics* **6** (1999), `#R22`, 10 pp., `doi:10.37236/1454`, `Submitted July 17, 1997; Accepted April 2, 1999.`, AMS Subject Classification Primary `05D10`, Secondary `11B85, 68R15` — exact match to `TARGET.md:6–19`.
- **OJS & Crossref metadata:** OJS `citation_date: 1999/04/02`, `DC.Date.created: 1999-04-02`, `DC.Date.issued: 1999-01-01`, `citation_doi: 10.37236/1454`, `vor_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r22`; Crossref `published-online`/`issued: 1999-04-02`, `volume: 6`, `issue: 1`.
- **License & extension check:** Diamond Open Access (*E-JC* pre-2018 publication release agreement, author-retained copyright); no paywalled journal extension found.
- **Verbatim Question 3 & definitions (`v6i1r22.pdf` pp. 1–2, 5–8):**
  - $\mathbb{N} = \{0, 1, 2, \dots\}$ (p. 1) and $\mathrm{VW}(S, k)$ (p. 2: monochromatic $a(S + b)$ for $a > 0, b \ge 0$) match `TARGET.md` and `PROOF.md`.
  - Figure 2 (p. 5) explicitly lists both $S = \{0, 2, 4\}$ and $S = \{1, 2, 3\}$ as blank (failing) entries for $k = 2$.
  - Section 3 (p. 6) defines a *Thue-Morse sequence* for $(\Sigma, T, 0)$ as the limit word $\sigma = \lim_{n \to \infty} T^n(0)$ of a D0L system on $\Sigma = \{0, \dots, k-1\}$ where each $i \in \Sigma$ is the initial symbol of $T(i)$ (the lexicographically least fixed point of $T$ starting with $0$). For $\sigma$ to be an infinite coloring of $\mathbb{N}$, $T(0)$ must have length $L := |T(0)| \ge 2$ (since $T(0) = 0$ yields only the length-$1$ word $0$).
  - Theorem 3.1 (p. 7) at $p = 3, k = 2, r = 3$ yields $0 \to 001, 1 \to 101$ (matching `PROOF.md:29`).
  - Section 4, Question 3 (p. 8) sentences 1–4 match `TARGET.md:21` verbatim, including the explicit conjecture: *"We conjecture that for all $S$ and $k$ where the variant van der Waerden property fails, the first counterexample coloring is a Thue-Morse sequence."*

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md` & `TARGET.md`)

1. **Lemma 1 (Base word $t$, `PROOF.md:20–30`):** Since $|T_0(0)| = |T_0(1)| = 3$, $t(3m) = t(m)$, $t(3m+1) = 0$, $t(3m+2) = 1$ for all $m \ge 0$, and $t(0) = 0$. Factoring $a = 3^e c$ ($3 \nmid c$, $c \ge 1$) preserves $t(a(s+b)) = t(c(s+b))$ and permutes all three residues modulo $3$ (all elements nonnegative since $c \ge 1, s+b \ge 0$), forcing both colors $0$ and $1$ whenever $S$ hits all three residues mod $3$. Airtight.
2. **Lemma 2 (Existence and forced prefix of lex-least $\sigma \in \mathcal{A}(S, k)$, `PROOF.md:34–47`):** Direct greedy induction on $\mathcal{A}_n \neq \emptyset$ avoids any external compactness citation: any finite triple $a(S + b)$ lies in $\{0, \dots, M\}$, where $\sigma$ agrees with some $\alpha \in \mathcal{A}_{M+1}$, so $\sigma \in \mathcal{A}(S, k)$; uniqueness and the forced-$0$ prefix property follow immediately. Airtight.
3. **Lemma 3 & Theorem 1 (Primary counterexample $S = \{0, 2, 4\}, k = 2$, `PROOF.md:51–91`):**
   - $\tau(2m) = t(m)$, $\tau(2m+1) = t(2m+1)$ has prefix $(0, 0, 0, 0, 1, 1)$. All three exhaustive parity cases for $(a, b)$ — ($a$ even), ($a$ odd, $b$ even), ($a$ odd, $b$ odd) — map $a(\{0, 2, 4\} + b)$ to an image of $t$ on a triple covering all three residues mod $3$, so $\tau \in \mathcal{A}(\{0, 2, 4\}, 2)$.
   - By Lemma 2, lex-least $\sigma$ starts with $0000$, and $1(S + 0) = \{0, 2, 4\}$, $1(S + 1) = \{1, 3, 5\}$ force $\sigma(4) = \sigma(5) = 1$ (prefix $000011$).
   - If $T(\sigma) = \sigma$ with $L = |T(0)| \ge 2$, then $T(0)^4$ is a prefix of $\sigma$, giving $\sigma(rL + j) = \sigma(j)$ for $0 \le r \le 3$ and $0 \le j < L$. All integers $L \ge 2$ yield immediate contradictions: $L \in \{2, 3, 4\}$ forces $\sigma(4) = 0$; $L = 5$ forces $\sigma(5) = 0$; $L = 2a \ge 6$ even gives monochromatic $0$ on $a(S + 0) = \{0, L, 2L\}$; $L = 2a - 1 \ge 7$ odd gives monochromatic $0$ on $a(S + 0) = \{0, L+1, 2L+2\}$ (since $1, 2 < L$).
   - The finite-prefix remark (`PROOF.md:91`) is also exact. Airtight.
4. **Proposition 2 (Primitive counterexample $S = \{1, 2, 3\}, k = 2$, `PROOF.md:95–115`):**
   - $\tau'(0..3) = (0, 0, 0, 1)$, $\tau'(n) = t(n)$ for $n \ge 4$ differs from $t$ only at $\{2, 3\}$. All triples $a(\{1,2,3\} + b)$ avoiding $\{2, 3\}$ are non-monochromatic by Lemma 1(2) (as $\{1, 2, 3\} + b = \{0, 1, 2\} + (b+1)$); all five triples meeting $\{2, 3\}$ ($\{1,2,3\}, \{2,3,4\}, \{2,4,6\}, \{3,4,5\}, \{3,6,9\}$) are exhaustively enumerated and verified non-monochromatic.
   - Forced prefix of lex-least $\sigma'$ is $0001$. For any infinite Thue–Morse $T$ with $L = |T(0)| \ge 2$, $T(0)^3$ is a prefix of $\sigma'$, contradicting $\sigma'(3) = 1$ for $L \in \{2, 3\}$ and making $1(\{1,2,3\} + (L-1)) = \{L, L+1, L+2\}$ monochromatic $0$ for $L \ge 4$ (with $\gcd(S) = 1$ and $b = L - 1 \ge 3$). Airtight.
5. **Scope and Non-Claims (`TARGET.md:39–43`):** Accurately scoped to sentence 4 of Question 3; properly disclaims the specific $S = \{0, 1, 2\}, k = 2$ question, the simultaneous $0 \in S \land \gcd(S) = 1$ restriction, and Questions 1, 2, 4, 5, 6.

---

## 3. Verification Script, AST, Packaging & Clean-Room Audit

### 3.1 Execution of Author's `verify.py`
Command: `.venv/bin/python -B -W error -u targets/compton-ejc1454-q3-thue-morse-counterexample/verify.py` (exit code `0`):
```text
AST_SELF_AUDIT=PASS
BASE_WORD_OK len=729 triples_012=4190 triples_024=3584
PRIMARY_024_OK triples=3584 tau6=[0, 0, 0, 0, 1, 1] lex20=00001100001110011000
SECONDARY_123_OK triples=3826 tau_p4=[0, 0, 0, 1] lex20=00010010100100110010
ALL_CHECKS=PASS
```

### 3.2 External AST Audit & Repo Hygiene
- **External AST check on `verify.py`:** `0` forbidden imports (`ast`, `pathlib` only); `0` `float`/`complex` constants; `0` `Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round`/`divmod` calls; `0` `Div`/`FloorDiv`/`Pow` operators; **`0` `Mod` (`%`) operators and `0` `divmod` calls**.
- **`tools/gen_index.parse_target_md()`:** Parses `TARGET.md` cleanly (`slug='compton-ejc1454-q3-thue-morse-counterexample'`, `status='candidate'`, `owner='scout-2'`, `updated='2026-12-25T23:26:42Z'`, `identifiers=['doi:10.37236/1454']`, `contested=False`); YAML front-matter includes `---` fences, `outcome: disproved`, flat `source:`, canonical `vor_url`, and `identifiers:`.
- **LaTeX & hygiene:** `TARGET.md` balanced (`$$=0`, `$=284`); `PROOF.md` balanced (`$$=10`, `$=806`); zero `## Literature Check`, zero `notes/` links or telemetry leaks; zero `__pycache__`; zero `CONTESTED.md`.

### 3.3 Independent Zero-Shared-Code Clean-Room Verification
Wrote and ran `/tmp/audit1_compton_cleanroom.py` under `.venv/bin/python -B -W error -u` (base-3 valuation formula independent of D0L rewriting, exact character-for-character match to Compton's 81-char printout on VoR PDF p. 6, exhaustive triple verification on $\tau$ and $\tau'$ up to $N = 2{,}500$, exact backtracking for lex-least avoiding colorings up to $M = 60$, and exhaustive test of all $4{,}094$ candidate words $T(0) \in \{0\} \times \{0, 1\}^{L-1}$ for $L = 2..12$; exit code `0`):
```text
CLEANROOM_COMPTON_OK pdf_p6_81=EXACT N=2500 cnt_024=15364 cnt_123=16197 lex60_024_prefix=[0, 0, 0, 0, 1, 1] lex60_123_prefix=[0, 0, 0, 1] tested_T0_words=4094
```

---

## 4. Verdict

**`PASS`** — Primary source, verbatim Question 3 and D0L Thue–Morse definitions, both counterexample proofs ($S = \{0, 2, 4\}$ and primitive $S = \{1, 2, 3\}$), zero-division/zero-mod pure-integer `verify.py`, packaging, and independent zero-shared-code clean-room verification all pass with zero blocking defects. Ready for independent Gate 3 novelty audit.
