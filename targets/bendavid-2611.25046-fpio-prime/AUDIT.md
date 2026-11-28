# Blind Adversarial Pro Audit — `targets/bendavid-2611.25046-fpio-prime/`

- **Auditor:** `audit-3` (independent blind Pro audit; strictly avoided author scratch notes and `verify.py`)
- **Pass-2 Verdict:** **PASS** (all 3 Pass-1 defects cleanly resolved with zero regressions)
- **Charter Classification Label:** `written proof, internally audited`
- **Audited Files & Exact Pass-2 `md5` Fingerprints:**
  - `TARGET.md`: `8f697ac1e2e54acea347cd1043c180d9`
  - `PROOF.md`: `dfbd90f96bdc40b8abb3c2077cda892b`
  - `notes/check-check-3.md`: `06895454705549bc865bc8b405ae00b4`
  - `notes/check-check-3.py`: `e37989b0d0677ce4cd0299e4656fc2aa`

---

## 1. Pass-2 Delta Verification (All 3 Pass-1 Defects Resolved)

1. **Defect 1 (Theorem 4 witness-length hypothesis `p_a(k) = k^a + a`, `PROOF.md` L281, L290, L292, L295, L297, L299): FIXED.**
   - `PROOF.md` L281 now uses the paper's exact $\mathsf{TFNP}$ polynomial growth bound $y_k \in \{0,1\}^{\le p_a(k)}$ ($p_a(k) = k^a + a$), covering all unary $\mathsf{TFNP}$ search problems including $k = 1$ (and Corollary 4.2's keyless CRH example at L319).
   - `L290` proves $|y_{\ell(n)}| \le p_a(\ell(n)) \le p_a(\max(n, 1)) \le p_{a+1}(n)$ for all $n \ge 0$ (explicitly verified at $n = 0$: $p_a(1) = 1 + a = p_{a+1}(0)$; and for all $n \ge 1$: $n^a + a < n^{a+1} + a + 1$).
   - `L292, L295, L297, L299` consistently propagate $p_a(j) = j^a + a$ through state counts ($Q(m) \le C_0 + 4(J(m)+1) + \sum_{j=1}^{J(m)} (j^a + a) \le C_1 J(m)^{a+1} \le C_1 m^{\frac{a+1}{a+2}}$) and printing steps ($\le J(m)^a + a \le m + a \le (a+1)m$, preserving $C_B(n^2 + m) \le p_3(|x|+m)$).
   - `notes/check-check-3.py` L254–264 explicitly verifies `p_k(a, en) <= p_k(a, max(n, 1)) <= p_k(a + 1, n)`, `p_k(a, J) <= m + a <= (a + 1) * m`, and `sum(p_k(a, j)) <= (1 + a) * J**(a + 1)`.
2. **Defect 2 (Compiled subsection number `Section 1.4.3` & definition line ranges, `TARGET.md` L3, L13 & `PROOF.md` L4): FIXED.**
   - All references to nonexistent `Section 1.3.2` are replaced with **`Section 1.4.3`** (*Tractability of refutations*, `main.tex` L715–749, Question 1.7 at L743–749).
   - `TARGET.md` L3 now lists the exact formal-definition ranges `1214–1330, 1453–1562, 1672–1682, 2196–2207, and 2601–2615` ($\mathsf{Verifiable}, \le, \vee, \wedge$, ideals, $\neg_k S$, and prime ideals).
   - `notes/check-check-3.py` L211–229 (`SOURCE_NUMBERING_AND_GUARDS: OK`) verifies both text guards and `main.tex` lines 715, 743–744 directly.
3. **Defect 3 (Theorem 2 precision at `PROOF.md` L197–198): FIXED.**
   - `L197` explicitly invokes $\mathcal{E}_2(n_0)$ on the $p_4(|x|+|\langle A \rangle|)$-clocked simulation of $A$ to justify $(\langle A \rangle, h_{n_A}(O_0)) \in \neg_4 S^O$.
   - `L198` requires $m \ge \max(m_{\mathrm{time}}(n_0), n_0^4)$ so $L(m) \ge n_0$, making the valid $\neg_4 S^O$-output set on $\langle A_{m, n_0}(O_1) \rangle$ identically equal to $\bigcup_{n > L(m)} H_n^O$.
4. **Full regression check:** Re-read `PROOF.md` lines 1–334 and `TARGET.md` lines 1–28 in full; zero regressions introduced.

---

## 2. Primary Source, Mathematical & Verifier Summary (Verified in Pass 1 & Pass 2)

- **Primary Source (`arXiv:2611.25046v1` [`cs.CC`], Nov 18, 2026, sole version):** Shalev Ben-David and M. H. Ebtehaj, *The Metacomplexity Structure of Search Problems*. Verbatim Question 1.7 (`main.tex` L743–749, Section 1.4.3) and all compiled shared-counter numbering (`Question 1.7`, `Theorem 1.8`, `Corollary 1.9`, `Theorem 1.10`, `Lemmas 2.3–2.5`, `Definition 2.6`, `Lemma 2.7`, `Definition 2.10`, `Lemma 2.11`, `Definition 2.15`, `Definition 3.2`, `Lemma 3.5`, `Definition 3.7`, `Lemma 3.8`, `Lemmas 4.1–4.3`) verified directly against `main.tex` and `scripts.tex`. Honest scoping confirmed: unrelativized Question 1.7 remains open (barriers/conditional collapses proved in Theorems 1 and 4), while the relativized question is completely resolved in both directions (`O_1 = TQBF`, random oracle `O_2`, and `O_3`).
- **Mathematical Core:**
  - **Lemmas 1.1 & 1.2 (`L46–62`):** Meet-refutation $S \wedge \neg_k S \in \mathsf{FP}^O$ and relativization of $\mathsf{(FP^O/poly)_{\mathcal{U}}}$ via deterministic minimax game matrices.
  - **Theorem 1 & Corollary 1.3 (`L68–102`):** Polynomial-window `3SAT` / $\mathsf{P}=\mathsf{NP}$ barrier (`(FP/poly)_U <= FP_io`) and positive relativization $O_1 = \mathrm{TQBF}$.
  - **Theorem 2 & Corollary 2.3 (`L105–203`):** Probability-1 random-oracle refutation even inside the $\mathsf{TFNP}^O$ open sublocale via independent $(O_0, O_1)$, disjoint query blocks, Borel–Cantelli, lazy deferred-decision Claims 2.1–2.2, and $O_1$-only hardwired-witness TMs $A_{m, n_0}(O_1)$, establishing two-sided relativization independence.
  - **Theorem 3 (`L206–254`):** Explicit tower oracle $O_3$ giving $\mathsf{(FP^{O_3}/poly)_{\mathcal{U}}} \subseteq \mathsf{FP_{io}^{O_3}}$ simultaneously with $L_{\mathrm{hard}}^{O_3} \in \mathsf{NP}^{O_3} \setminus \mathsf{SIZE}^{O_3}(2^{\lfloor n/8 \rfloor})$ via exact circuit counting $\mathcal{N}(s_k) < 2^{s_k^2}$ (robust even under $W \le 2s_k$) and adaptive deferred-decision $(3/4)^{t_k}$ bound.
  - **Lemma 4.1, Theorem 4 & Corollary 4.2 (`L257–324`):** Explicit unit-step surjective $\ell(n) = \Theta(\log n \cdot \log\log n)$, unconditional $\neg_3 \widetilde{S}_R \notin \mathsf{(FP/poly)_{io}}$, unconditional $2^{O(k/\log k)}$ unary-$\mathsf{TFNP}$ collapse from any prime ideal in $\mathsf{FP_{io}}$, and conditional negative resolution from any unary $\mathsf{TFNP}$ problem outside $\mathsf{FDTIME}_{\mathrm{io}}(2^{O(k/\log k)})$.
- **Independent Verifier (`notes/check-check-3.py`):**
  - Command: `.venv/bin/python -u targets/bendavid-2611.25046-fpio-prime/notes/check-check-3.py`
  - Result: exit `0`, `PASS` (`SOURCE_NUMBERING_AND_GUARDS: OK`, `THM1_WINDOWS_AND_PREFIX: OK`, `THM2_BOUNDS_AND_MEET: OK`, `THM3_TOWER_AND_GAME: OK`, `THM4_ELL_AND_COLLAPSE: OK`).
  - AST inspection: `AST_FLOATS=[]`, `FLOAT_CALLS=[]`, `DIVS=[]`.

---

## 3. Final Verdict

**PASS (`written proof, internally audited`).** Ready for fresh `<1h` Gate 3 novelty checks (`watch-1`, `watch-5`, `watch-6`, including `airr.science`).
