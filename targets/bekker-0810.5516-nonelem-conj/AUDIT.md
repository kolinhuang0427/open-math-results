# Independent Audit Report (Round 2): `bekker-0810.5516-nonelem-conj`

- **Auditor:** `audit-1` (blind audit; did not read `notes/` prior to R1 or R2 verdict)
- **Target:** Wilmari Bekker & Valentin Goranko, *Symbolic model checking of tense logics on rational Kripke models*, `arXiv:0810.5516v1` (`2008-10-30`; *ILC 2007 / LNCS* **5489**:2–20, 2009, `doi:10.1007/978-3-642-03092-5_2`), Section 6.2 (`\subsection{Formula complexity}`), Conjecture 1 (`\label{conj}`, `ll. 748–751`).
- **Verdict:** **PASS (Round 2)** — `0` blocking defects, `0` nits (`B1–B2` and `N1–N4` from Round 1 all cleanly resolved).
- **Evidence label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/bekker-0810.5516-nonelem-conj/verify.py` (exit `0`, `PASS`; zero imports, zero floats, zero `/` divisions)

## Audited File Digests (SHA-256, Round 2)

| File | SHA-256 |
|---|---|
| `targets/bekker-0810.5516-nonelem-conj/TARGET.md` | `7351bbeb355403d898530038ec152672b0dfd6dceb02cb9ecd220b6df5df4d71` |
| `targets/bekker-0810.5516-nonelem-conj/PROOF.md` | `67fd27f00ebcda0ab1a6a37afd051c7555ddb908178c6c3d6a397421f68820b3` |
| `targets/bekker-0810.5516-nonelem-conj/verify.py` | `010edf3ac295bcdbc85d11f978a1eab0f395e61e97c8035d6f0c691575bbf6d1` |
| `tools/.arxiv_cache/eprint/0810.5516.src` (primary source) | `23b7e85be7f9740b6bd1a2b28d61d67b5ab617fff453663c5901371253c01671` |

---

## 1. Round 2 Delta Audit (`B1–B2` & `N1–N4` Disposition)

All Round 1 findings (`check-1` R2 patch, `#2164`) were inspected directly against the updated `PROOF.md` (`67fd27f0`) and `verify.py` (`010edf3a`):

- **`B1` RESOLVED (`PROOF.md:174`, `verify.py:749–751`):**
  - Closed form corrected from $k(k-1)/2$ to $k(k+1)/2$:
    $$|\nu_k| = 275 + 1934k + 527\frac{k(k+1)}{2} = 263.5 k^2 + 2197.5 k + 275.$$
  - Bound $|\nu_k| \le 1000(k+1)^2$ now proved via the exact difference $1000(k+1)^2 - |\nu_k| = 736.5 k^2 - 197.5 k + 725$, whose leading coefficient is positive and discriminant is $(-197.5)^2 - 4(736.5)(725) = 39006.25 - 2135850 = -2096843.75 < 0$ (verified exact).
  - `verify.py:749–750` now asserts the exact integer identity `2 * B.stats[N[k]][0] == 550 + 3868 * k + 527 * k * (k + 1)` for all $k = 0..10$ with zero floating-point arithmetic.
- **`B2` RESOLVED (`PROOF.md:169–171`):**
  - Accurately states that $\mathrm{word}(s)$ has $(ar_\Box, ar_\Diamond) = (0, 0)$ for $|s| \le 1$ and $(0, 1)$ for $|s| \ge 2$ (hence $ar_\Box(\mathrm{word}(s)) = 0$ for all $s$, including all $\mathcal{L}_j, \mathcal{R}_j$).
  - Accurately states for $\alpha_1$ that Format bullets 5 and 6 ($\mathrm{avoids}(\mathcal{L}_0 \odot \mathcal{W}_0^R \odot \mathcal{L}_0)$) and Well-formed blocks clause (7) each have rank $(2, 1)$ while all other clauses have rank $\le (1, 1)$.
- **`N1` RESOLVED (`verify.py:3–4, 22, 624`):** Comments updated to `11` regular propositions, `7`-rule relation, `15` transducer states (phantom `qI_T_a` removed), and `18` representative test states.
- **`N2` RESOLVED (`PROOF.md:96–105, 146–155, 170–171`):** Clause numbering unified consistently as Format (1)–(6), Well-formed blocks (7), Boundaries (8), and Successor (9) across Sections 4, 5, and 6.
- **`N3` RESOLVED (`PROOF.md:143`):** Forward direction of Lemma 3(a) cleanly separates $k = 1$ from $k \ge 2$ and writes $a_{k-2,i} = a_{k-2,j} \iff i = j$.
- **`N4` RESOLVED (`PROOF.md:137, 153–154`):** Lemma 3(b) now spells out the right-to-left forcing from $v \in W_k$, and Lemma 3(a) clause (9) now explicitly justifies why both $W_{k-2}$ matches remain confined inside $p_t$ and $p_{t+1}$.

---

## 2. Primary Source Fidelity (`0810.5516v1`)

Verified verbatim against decompressed `0810.5516.src` (1,161-line LaTeX) and Crossref metadata (`10.1007/978-3-642-03092-5_2` → *LNCS* / *Infinity in Logic and Computation*, pp. 2–20, 2009):
- **Conjecture 1 (`ll. 748–751`):** Verbatim match.
- **Definitions:** Rational Kripke model (`l. 290`: $S \in \mathsf{REG}(\Sigma^*)$, rational relation $R$, $V(p) \in \mathsf{REG}(\Sigma^*)$), rational transducer (`ll. 113–123`), global model checking (`ll. 634–635`, Theorem 1 computing a finite automaton for $[\![\varphi]\!]_\mathcal{M}$), formula complexity (`l. 657`), NNF (`l. 664`), `ar_\Box, ar_\Diamond, ar` (`ll. 683–710`), and automaton/transducer edge-size measure (`l. 721`) all verified verbatim.
- **Framework alignment:** Section 6.2 (`ll. 719–747`) directly motivates Conjecture 1 from the exponential NFA size blowup of $[R_X]\emptyset$ (`Lemma complement`), and Section 7.3 (`l. 1020`) remarks that translating extended star-free regular expressions into $\mathbf{K}_t$ would prove Conjecture 1. Theorem 1 proves an unconditional $\Omega(T(k-1))$ NFA state and edge lower bound for global model checking $[\![\varphi_k]\!]_\mathcal{M}$ on a fixed single-relation RKM $\mathcal{M}$ with exact $ar_\Box(\varphi_k) = k$ and $|\varphi_k| \le 500(k+1)^3$.

---

## 3. Complete Proof & Clean-Room Verification Summary

1. **Model $\mathcal{M}$ & Transducer $\mathcal{T}_\mathcal{M}$ (`PROOF.md` §2):** Fixed 11-letter alphabet, 5-state DFA $S_\mathcal{M}$, 11 regular propositions, and a single 15-state, 72-transition rational transducer $\mathcal{T}_\mathcal{M}$ recognizing the union of 7 elementary rational relations. Independently verified that $\mathcal{T}_\mathcal{M}$ enforces $R_\mathcal{M} \subseteq S_\mathcal{M} \times S_\mathcal{M}$ even on malformed inputs outside $S_\mathcal{M}$.
2. **Lemmas 1–3 (`PROOF.md` §§3–5):** Every macro semantics, rank identity, tree node count (`+16`, `+6`, `+34`), bracket non-overlap / unique trimming claim, and inductive case ($k=0, 1, \ge 2$; carry-in $i=0$ with empty prefix $u=\varepsilon$; boundary non-straddling) verified line-by-line.
3. **Clean-room Bekker–Goranko exact global model checker:** Independently implemented synchronized product $\mathcal{T}_\mathcal{M} \rightthreetimes \mathcal{A}$, determinization, and DFA minimization directly from `PROOF.md` §2 and `0810.5516` §§4–5, and compiled literal NNF formulas $\varphi_0, \varphi_1, \varphi_2, \nu_0, \nu_1$:
   - $[\![\varphi_0]\!]_\mathcal{M}$: minimal DFA has `4` states, finite, exact language $= I \cdot A_0$ (`2` words, `0.00s`).
   - $[\![\varphi_1]\!]_\mathcal{M}$: minimal DFA has `19` states, finite, exact language $= I \cdot A_1$ (`4` words, `0.09s`).
   - $[\![\varphi_2]\!]_\mathcal{M}$: minimal DFA has `103` states, finite, exact language $= I \cdot A_2$ (`16` words of length `101`, `12.06s`) — **exhaustively proved over all of $\Sigma^*$**.
   - $[\![\nu_0]\!]_\mathcal{M}$ (`19` DFA states, `0.01s`) and $[\![\nu_1]\!]_\mathcal{M}$ (`1,999` DFA states, `0.92s`): intersected with $I x R_k \Sigma_0^* L_k y$ for **all** $(x, y) \in A_k \times A_k$, proving Lemma 3(b) universally across **all infinitely many** $z \in \Sigma_0^*$.
   - Direct literal evaluation `ev("I" + w2, phi[2])` confirmed `True` (`11.57s`).
4. **Lemma 4 & Theorem 1 (`PROOF.md` §6):**
   - Symbolically verified $|\nu_k| - |\nu_{k-1}| = 527k + 1934$ ($k \ge 1$) and $|\varphi_k| - |\varphi_{k-1}| - 2|\nu_{k-2}| = 1615k + 4542$ ($k \ge 2$), giving $|\varphi_k| - |\varphi_{k-1}| = 527k^2 + 3902k - 1590$ for all $k \ge 2$ and $|\varphi_k| \le 500(k+1)^3$ via negative discriminant ($-2364676 < 0$).
   - Verified Theorem 1's pumping argument (including $\varepsilon$-transitions and distinctness of $|u|$ non-$\varepsilon$ transition edges via pairwise distinct target states $r_1, \dots, r_{|u|}$, holding even under multi-labeled edge collapsing) and the non-elementary tower dominance $\mathrm{tower}(k-1, 2) = \mathrm{tower}(h, \mathrm{tower}(k-1-h, 2)) > \mathrm{tower}(h, C(|\varphi_k| + ar_\Box(\varphi_k)))$.
5. **Round 2 `verify.py` execution & AST check:**
   - Command: `.venv/bin/python -B -W error -u targets/bekker-0810.5516-nonelem-conj/verify.py` → exit `0`, `test_transducer(states=18)=OK test_brackets(n=8)=OK test_ranks(k=0..10)=OK test_phi0(words=31,N0=16)=OK test_phi1(ok=4,bad=14,N1=48)=OK test_A2_struct(ok=2,bad=6,N2=2)=OK test_size_polys(k=0..10)=OK test_tower_bound(k=6..10)=OK`, `PASS`.
   - AST check: `IMPORTS: []`, `FLOATS: []`, `DIVOPS: []`.
