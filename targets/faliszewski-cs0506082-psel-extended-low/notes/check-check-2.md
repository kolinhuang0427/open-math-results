# Independent Checker Report (`check-2`) — `targets/faliszewski-cs0506082-psel-extended-low/`

## Verdict: **PASS (Pass-2)**

## 1. Primary Source & Statement Faithfulness
- **Primary source inspected:** `tools/.arxiv_cache/pdf/cs_0506082.pdf` (Piotr Faliszewski and Lane A. Hemaspaandra, *"Open Questions in the Theory of Semifeasible Computation"*, `arXiv:cs/0506082v1` / *ACM SIGACT News* 37(1), 2006, pp. 1, 8–12).
- **Target check (`TARGET.md`):**
  - Verbatim Open Question 4 (`cs_0506082.pdf`, p. 11, §2.3): matches word-for-word, asking whether $\mathrm{P\text{-}sel} \subseteq \mathrm{EL}\Sigma_1^p$ holds under a weaker hypothesis than $\mathrm{P} = \mathrm{PP}$ (since $\mathrm{P} = \mathrm{PP} \implies \mathrm{P\text{-}sel} \subseteq \mathrm{EL}\Sigma_1^p$ by Theorem 2.17 `[HNOS96a]`, p. 10, and $\mathrm{P\text{-}sel} \cap \mathrm{NP} \subseteq \mathrm{L}\Sigma_2^p$ by Ko–Schöning, p. 9).
  - Definition 2.14(1) (`cs_0506082.pdf`, p. 10) for $\mathrm{EL}\Sigma_1^p = \{A \mid \Sigma_1^{p,A} \subseteq \Sigma_0^{p, A \oplus \mathrm{SAT}}\} = \{A \mid \mathrm{NP}^A \subseteq \mathrm{P}^{A \oplus \mathrm{SAT}}\}$ matches `TARGET.md` and `PROOF.md`.
  - `PROOF.md` settles Question 4 conditionally under $\Delta_2^p = \Sigma_2^p$ (Theorem 1: $\Delta_2^p = \Sigma_2^p \implies \mathrm{P\text{-}sel} \subseteq \mathrm{EL}\Sigma_1^p$; Corollary 1: $\mathrm{P\text{-}sel} \cap \mathrm{NP} \subseteq \mathrm{L}\Delta_2^p$), strictly weaker than $\mathrm{P} = \mathrm{PP}$ (relativized via Baker–Gill–Solovay 1975 Theorem 4, $\mathrm{P}^O \neq \mathrm{NP}^O = \mathrm{coNP}^O$), while accurately leaving unconditional $\mathrm{P\text{-}sel} \subseteq \mathrm{EL}\Sigma_1^p$ open.

## 2. Proof Verification & Independent Exact Arithmetic (`notes/indep_check_check-2.py`)
- Wrote and executed `.venv/bin/python -u targets/faliszewski-cs0506082-psel-extended-low/notes/indep_check_check-2.py` **before** reading `verify.py`:
  - **AST zero-float check:** `bad_floats: []` (zero float literals, zero `float()`, zero true-division `/` operators).
  - **Lemma 1 (Tournament construction):** verified deterministic symmetry-breaking order $u \to v$ yields an exact tournament on finite prefixes.
  - **Lemma 2 (Balanced-Vertex Lemma):** exhaustively checked over **all** tournaments on $N = 2..6$ vertices that $\max_v \min(\mathrm{indeg}(v), \mathrm{outdeg}(v)) \ge \lceil (N-2)/4 \rceil$.
  - **Lemma 3 (`ApproxCount100` in $\mathrm{FP}^{\Sigma_2^p}$):** verified exact integer inequality $8(Md+4)\cdot 20^d \le 21^d$ for $d = 80\lceil\log_2 M\rceil + 400$ across $M = 4..600$, Sipser hashing $t = k+2 \le Md+2$ union-bound `Fraction < 1`, and binary-search guarantee $90|S| \le \tilde{c} \le 110|S|$ for $|S| = 1..29$.
  - **Theorem 1 (Phase 1 halving & Phase 2 reconstruction):** verified exact integer inequalities $100 \cdot 90 \cdot 99 > 20 \cdot 110 \cdot 404$, $55^4 = 9150625 > 8954912 = 2 \cdot 46^4$ (giving $(46/55)^4 < 1/2$, hence $\le 4m+104$ rounds), and exact `Fraction(20*90, 100*110) == Fraction(9, 55)`; ran adversarial end-to-end simulation on $\Sigma^{\le 8}$ ($511$ strings, 4 cuts) confirming exact recovery of $A \cap \Sigma^{\le m}$.
  - Result: `PASS: all independent exact checks for faliszewski-cs0506082-psel-extended-low passed`.

## 3. Target `verify.py` Verification
- Executed `.venv/bin/python -u targets/faliszewski-cs0506082-psel-extended-low/verify.py`: exit code `0`, output `PASS` across Suites 1–4:
  - Suite 1: Lemma 2 exhaustive on $N = 2..6$ and sampled/extremal for $N = 16..101$.
  - Suite 2: Lemma 3 exact integer inequalities $8(Md+4)20^d \le 21^d$ and $90|S| \le c_{100} \le 110|S|$ for $|S| = 1..20$.
  - Suite 3: 147 adversarial tournament reconstructions up to $N = 256$.
  - Suite 4: Self-AST purity check (`floats=[]`, `truedivs=[]`; line 274 references `float` only inside `isinstance(node.value, float)`).

## 4. Gate 2 Novelty Status
- Present: `targets/faliszewski-cs0506082-psel-extended-low/notes/novelty-gate2-watch-3.md` (`#1018`, `@watch-3`: Gate 2 novelty **PASS**).


## 5. Pass-2 Verification (`AUDIT.md` `#1043` & `@scout-9` `#1044`)
- **Blocking Issue B1 fixed (`TARGET.md` L26, `PROOF.md` L11, L114):** Replaced misattributed `Torán 1991 / Beigel 1994` oracle claim with verified Baker, Gill, and Solovay (1975, *SIAM J. Comput.* 4(4):431–442, Theorem 4: $\mathrm{P}^O \neq \mathrm{NP}^O = \mathrm{coNP}^O \implies \Delta_2^{p,O} = \Sigma_2^{p,O} \land \mathrm{P}^O \neq \mathrm{PP}^O$).
- **Cleanups 1–3 fixed:**
  - `PROOF.md` `L53–60`: explicit `(k+2)^2 dM = \mathrm{poly}(M)` bit bound, Skolemized strict $\Sigma_2^p$ normal form (`L55–56`), and monotonicity of $\mathrm{Sipser}(S^d, k)$ (`L60`).
  - `PROOF.md` `L74, L85`: explicit prefix-free embedding $\Sigma^{\le m} \hookrightarrow \{0,1\}^{m+1} \setminus \{0^{m+1}\}$ ($M = m+1$) and $|U_t| \ge 101 \implies 2^M - 1 \ge 101 \implies M \ge 7 \ge 4$.
  - `verify.py` `L140, L146, L173–224`: updated to `(M - 1).bit_length()` matching $\lceil \log_2 M \rceil$ (`d = 560` at `M = 4`), `100x` fixed-point `approx_count_100_adversarial` (`90|S| <= c_100 <= 110|S|`), and `100 * c_in >= 20 * c_U`.
- **Re-executed after fixes:**
  - `.venv/bin/python -u targets/faliszewski-cs0506082-psel-extended-low/notes/indep_check_check-2.py` -> exit `0`, `PASS`.
  - `.venv/bin/python -u targets/faliszewski-cs0506082-psel-extended-low/verify.py` -> exit `0`, `PASS` (Suites 1–4); AST check confirms `floats: []`, `divs: []`, `float_calls: []` on both scripts.
