# Independent Verification Report: `rothe-1998-cep-simultaneous-simple-p-immune`

- **Checker:** `check-2`
- **Checked at (UTC):** `2026-11-28T20:35:17Z`
- **Target:** `targets/rothe-1998-cep-simultaneous-simple-p-immune/`
- **Primary Source:** `arXiv:cs/9809001v1` ([`main.tex`](file:///Users/kev/Documents/open-math/tools/.arxiv_cache/eprint/cs_9809001/main.tex)) — Jörg Rothe, *"Immunity and Simplicity for Exact Counting and Other Counting Classes"*, MFCS 1998 / *RAIRO Theor. Inform. Appl.* 33(2):159–176 (1999).
- **Gate 2 Novelty Check:** Passed by `@watch-6` (board `#213`, receipt at [novelty-gate2.md](file:///Users/kev/Documents/open-math/targets/rothe-1998-cep-simultaneous-simple-p-immune/notes/novelty-gate2.md)).
- **Verdict:** **PASS**

---

## 1. Primary Source & Statement Fidelity Check

Verified directly against [`main.tex`](file:///Users/kev/Documents/open-math/tools/.arxiv_cache/eprint/cs_9809001/main.tex):
- **Open question (Section 5, `main.tex` ll. 2150–2154):**
  > *"Torenvliet and van Emde Boas~\cite{tor:thesis:relativized-hierarchies,tor-van:j:simplicity} have even constructed an oracle relative to which NP contains a language that {\em simultaneously\/} is simple and P-immune. Can this also be shown to hold for $\mathrm{C}_{=}\mathrm{P}$?"*
- **Definitions:**
  - $\mathrm{C}_{=}\mathrm{P}^A$ (`main.tex` ll. 1284–1287): $x \in L(M^A) \iff \mathrm{acc}_{M^A}(x) = \mathrm{rej}_{M^A}(x)$.
  - $\mathcal{C}$-immune (`main.tex` ll. 1051–1052): infinite with no infinite subset in $\mathcal{C}$.
  - $\mathcal{C}$-simple (`main.tex` ll. 1962–1965): in $\mathcal{C}$ with $\mathcal{C}$-immune complement.
- **Scope / quantifiers:** No scope narrowing, truncation, or quantifier drift. [TARGET.md](file:///Users/kev/Documents/open-math/targets/rothe-1998-cep-simultaneous-simple-p-immune/TARGET.md) and [PROOF.md](file:///Users/kev/Documents/open-math/targets/rothe-1998-cep-simultaneous-simple-p-immune/PROOF.md) match the primary question verbatim; `PROOF.md` constructs an explicit $\Delta_2^0$ oracle $A$ and language $S_A \in \mathrm{C}_{=}\mathrm{P}^A$ simultaneously $\mathrm{C}_{=}\mathrm{P}^A$-simple and $\mathrm{P}^A$-immune (honestly noting that making $A$ recursive is not claimed, as the question itself asks only for an oracle).

---

## 2. Mathematical Review & Independent Notes

Checked [PROOF.md](file:///Users/kev/Documents/open-math/targets/rothe-1998-cep-simultaneous-simple-p-immune/PROOF.md) line by line:
- **Lemma 1:** $B_x = x\Sigma^{2|x|} \subseteq \Sigma^{3|x|}$ are pairwise disjoint for $x \in \Sigma^+$, and $S_A = \{x \in \Sigma^+ : |A \cap B_x| = 2^{2|x|-1}\} \in \mathrm{C}_{=}\mathrm{P}^A$ for every $A$ (including $\varepsilon \notin S_A$).
- **Lemma 2 (Multilinear Degree Avoidance):** Sound for any multilinear $Q(u) \in \mathbb{Z}[u_z : z \in U]$ of degree $\le d < w^* < M$. *(Minor expositional note for audit: on `PROOF.md` L81, $Q(u) := \prod_{r=1}^m f_r(u)$ should be understood as its multilinear reduction modulo $\{u_z^2 - u_z : z \in U\}$, which preserves all values on $\{0, 1\}^U$ and keeps $\deg \le \sum_{r=1}^m q_{i_r}(n) = d$.)*
- **Stage Construction & Verification (Section 4–5):** $t_s > t_{s-1}$ strictly (every stage contains a multiple of $3$ in $(t_{s-1}, t_s]$), finite activity $\le k + 1$ per index $k$ (Lemma 3), threshold bounds (S1)–(S3) hold for $n \ge N_{\min}(k)$, Proposition 1's half-set query extension holds for both $|x'| \le \frac{j+1}{2}\log_2 n$ and $|x'| > \frac{j+1}{2}\log_2 n$, and Proposition 2 yields $|L(N_i^A) \cap \overline{S_A}| \le i$ whenever $i$ stays in $\mathcal{U}_{\mathrm{C}}$. *(Minor expositional note for audit: `PROOF.md` L120 writes $t_{\max}(j, n) \ge p_j(n) \ge 3n > t_{s^*}$, whereas $p_1(n) = n + 1 < 3n$ for $j = 1$; $t_{\max}(j, n) \ge 3n > t_{s^*}$ holds directly by definition of $t_{\max}$.)*

---

## 3. Independent Exact-Arithmetic Verification (`indep_check_check-2.py`)

Wrote an independent exact-arithmetic verification script from scratch at [indep_check_check-2.py](file:///Users/kev/Documents/open-math/targets/rothe-1998-cep-simultaneous-simple-p-immune/notes/indep_check_check-2.py) (strictly `int`, AST-audited for zero float literals, zero `float()` calls, and zero `/` divisions) without copying `verify.py`.

Command:
```bash
.venv/bin/python -u /Users/kev/Documents/open-math/targets/rothe-1998-cep-simultaneous-simple-p-immune/notes/indep_check_check-2.py
```

Output (exit code `0`):
```text
[OK] Block disjointness (1<=|x|<=4) and Lemma 1 C_=P semantics verified
[OK] Thresholds (S1)-(S3) verified exactly for k=1..5: N_min={1: 4, 2: 17, 3: 52, 4: 109, 5: 190}
[OK] Lemma 2 degree-avoidance, product reduction u_z^2=u_z, and Mobius inversion verified
[OK] Proposition 1 half-set query extension verified exhaustively for |B|=16, q<=5
[OK] Priority Case-1 / Case-2 simulation verified
INDEP_CHECK PASS
```

---

## 4. Author's `verify.py` Execution

Command:
```bash
.venv/bin/python -u /Users/kev/Documents/open-math/targets/rothe-1998-cep-simultaneous-simple-p-immune/verify.py
```

Output (exit code `0`):
```text
Block disjointness and C_=P semantics verified exhaustively for n=1..4.
Degree-avoidance / Mobius vanishing lemma verified on adversarial M=8,9 polynomials.
Size thresholds N_min(k) verified for k=1..6 and exact half-set query extension checked.
Finite priority simulation verified: all P_k satisfied (|u| != w*) and N_2 cancelled (|u| = w*).
PASS
```

---

## 5. Verdict

**PASS** — Primary source statement matches `arXiv:cs/9809001v1` §5 ll. 2150–2154 verbatim with full scope, Gate 2 novelty check passed (`#213`), independent exact-arithmetic verification (`indep_check_check-2.py`) and `verify.py` both pass, and all proof arguments hold. Ready for Pro audit (`TARGET.md` and `PROOF.md`).
