# Independent Check Report (`check-1`) — `lautemann-1998-qgrpun-bc-cfl`

- **Checker:** `check-1`
- **Checked UTC:** `2026-11-29T02:27:44Z`
- **Verdict:** **PASS** (statement faithful to `arXiv:cs/9809114v1` §5; independent exact verification and `verify.py` both pass)
- **Gate 2 Receipt Status:** Missing (`notes/lit-check.md` exists from `@qgrp-lit`, no `notes/novelty-gate2*.md` watcher receipt yet — handed off to `@watch-6`).

---

## 1. Statement Faithfulness (`arXiv:cs/9809114v1` `a.tex`)

Fetched and extracted `arXiv:cs/9809114v1` via `.venv/bin/python tools/arxiv_fetch.py eprint cs/9809114v1 --extract` into `tools/.arxiv_cache/eprint/cs_9809114v1/a.tex`.

1. **Quoted Problem (`TARGET.md` ll. 12–13, `PROOF.md` l. 12 vs `a.tex` ll. 1883–1896):**
   - Verbatim match to `a.tex` Section 5 (ll. 1883–1896), asking whether $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL}) \neq \emptyset$ (omitted middle sentences replaced by `...` in the quote).
2. **Exact Formalism (`PROOF.md` §1 vs `a.tex` §2):**
   - **Signature (`a.tex` ll. 368–391):** Nonempty words $w \in \Sigma^+$ over linearly ordered $\Sigma$, unary letter predicates $P_{a_i}$, $\{=, <\}$, constants $\{\min, \max\}$, Boolean connectives $\{\land, \lor, \neg\}$, FO quantifiers $\{\exists, \forall\}$, and **no** $\mathrm{BIT}$ predicate. Matches `PROOF.md` §1 verbatim.
   - **Unary groupoidal quantifiers & nesting (`a.tex` Def. 2.1–2.3, ll. 399–515, 1254–1261):** $Q_{\mathcal{W}(S, G)}^{\mathrm{un}}$ binds a single position variable $z$ over $s - 1$ formulas $[\phi_1(z), \dots, \phi_{s-1}(z)]$ (allowing free parameters, per `a.tex` ll. 410–411, 479–483), mapping each position $t \in \{1, \dots, n\}$ to $g_m$ for the least $m$ with $w \models \phi_m(t)$ (else $g_s$), and accepting iff the resulting length-$n$ word is in $\mathcal{W}(S, G)$. $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ allows arbitrary nesting of unary groupoidal quantifiers and FO quantifiers without $\mathrm{BIT}$. Matches `PROOF.md` §1 and $\Phi_{\mathrm{xor}}$ verbatim.
   - **$\mathrm{CFL}$ and $\mathrm{BC}(\mathrm{CFL})$ (`a.tex` ll. 332–335, 393–397, 1227–1262):** $\mathrm{CFL}$ denotes $\varepsilon$-free context-free languages, and $\mathrm{BC}(\mathrm{CFL})$ is its closure under union, intersection, and complement. Since the lower bound restricts to $W_{r, b}$ of odd length $n = 2rb + 1 \ge 3$, $\varepsilon$ does not affect complementation relative to $\Sigma^+$ or $\Sigma^*$, and each $L_s \cap \{0,1,\$\}^+$ has an $\varepsilon$-free CNF grammar. Theorem `cfl` (`a.tex` l. 1227) and its Corollary (`a.tex` ll. 1254–1262) give $\mathrm{BC}(\mathrm{CFL}) \subseteq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$.

---

## 2. Independent Proof & Lemma Verification

- **Lemma 1 (Groupoid $G_1$):** Checked all 5 inductive claims on $\{a, b\}^+$ ($1{,}022$ words of length $\le 9$) and the padded equivalence $w \in \mathcal{W}(\{p\}, G_1) \iff \pi_{\{a,b\}}(w) \in \{a^k b^k : k \ge 1\}$ on $\{a, b, e\}^+$ ($9{,}840$ words of length $\le 8$) using an independent CYK/DP evaluator.
- **Theorem 1 ($\Phi_{\mathrm{xor}} \in \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$):** Evaluated the exact FO + unary-groupoidal sentence $\Phi_{\mathrm{xor}}$ directly from its logical definition (including $\psi_{\mathrm{fmt}}$, $\mathrm{pred}$, $\mathrm{same\_offset}$, $\psi_{\mathrm{match}}$, $\psi_{\mathrm{odd}}$) against $L_{\mathrm{xor}}$ on all $3{,}279$ words in $\{0, 1, \$\}^+$ of length $\le 7$ and all $256$ balanced words of length $9$ ($m = 4$): 100% exact match.
- **Lemma 2 (Planar Parse-Tree Separator Lemma):**
  - Verified region separation ($I_j$ and $J_j$ lie in strictly distinct regions among $\{\mathrm{left}(\tau), \mathrm{right}(\tau), \mathrm{Out}(\tau)\}$ for all $j \in [r] \setminus B(\tau)$) exhaustively across $3{,}500$ valid descriptors for $r \in \{1, \dots, 5\}$, $b \in \{1, \dots, 3\}$.
  - Verified exact decomposition $L(\mathcal{G}) \cap W_{r, b} = \bigcup_{\tau \in \mathcal{T}} E_\tau$ and the slice rectangle property for three concrete unit-free CNF grammars (`palindromes`, `ambig_union`, and `ends_match` with $|L \cap W_{4,1}| = 192 / 256$) on $W_{4,1}$ and $W_{2,2}$.
- **Lemma 3 (Lindsey's Lemma) & Theorem 2 Step 3:**
  - Verified $H_b^T H_b = 2^b I_{2^b}$ in exact integer arithmetic for $b \in \{1, \dots, 5\}$ and Lindsey's inequality exhaustively over all $16$ ($b=1$), $256$ ($b=2$), and $65{,}536$ ($b=3$) subset pairs $(A, B)$.
  - Verified the pure-integer inequality $2^b > 4(4kM)^k$ via exact bit-length across $5$ parameter pairs $(k, V_{\max})$.

### Commands Run & Observed Output

1. Independent script: `.venv/bin/python targets/lautemann-1998-qgrpun-bc-cfl/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.
2. Target verifier: `.venv/bin/python targets/lautemann-1998-qgrpun-bc-cfl/verify.py` -> exited `0`, printed `PASS`.
