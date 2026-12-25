# Blind Adversarial Audit — `zantema-1008.2590-tl-conjecture`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the compiled *LMCS* VoR PDF)
- **Target:** `targets/zantema-1008.2590-tl-conjecture/`
- **Primary Source Verified:** Hans Zantema, *Well-definedness of Streams by Transformation and Termination*, *Logical Methods in Computer Science* **6**(3:21):1–27 (2010; published Sep. 7, 2010), `doi:10.2168/LMCS-6(3:21)2010`, `https://lmcs.episciences.org/1107/pdf` (27 pp., `CC-BY-ND 2.0` verified p. 27; SHA-256 `413b380d61f139636779b616b774063a66e7d0045c1b02a9e850a88530dcfeb6` byte-for-byte identical to `arXiv:1008.2590`; extended version of *RTA 2009* / *CALCO 2009*, no paywalled journal extension).
- **Verdict:** **`PASS` (Pass 2 — all Pass-1 blocking defects and notation/proof slips resolved)**

---

## 1. Pass-2 Resolution Check

All three Pass-1 blocking defects from Pass 1 (`NEEDS_FIX`) were re-audited line by line across the patched `TARGET.md` (50 lines), `COUNTEREXAMPLE.md` (115 lines), and `verify.py` (366 lines):

1. **Defect 1 (VoR quote, raw `\ref{secex}`, wrong VoR section numbers, `str.tex:...` refs, license) — RESOLVED:**
   - `TARGET.md` L17–21 quotes **Section 9 *Conclusions and Further Research*, p. 26** verbatim from the compiled *LMCS* VoR PDF (using `Section 8` and `\mathsf{tail}`), records `vor_url: "https://lmcs.episciences.org/1107/pdf"`, `license: "CC-BY-ND 2.0"`, byte-identity to `arXiv:1008.2590`, exact page range `1–27`, and preserves bare `status: candidate`.
   - Grep across `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` confirmed zero raw `\ref{...}`, `\label{...}`, `.tex`, `secex`, or wrong `Section 7`/`Section 8 Conclusion` references.
   - All citations match the compiled *LMCS* **6**(3:21):1–27 (2010) VoR PDF exactly: Section 2 / Definitions 2.1–2.4 (pp. 5–7), Example 3 (p. 12, accurately distinguished from Reading A), Lemma 5.5 proof (p. 15), Section 3 (p. 8) / Section 8 & Example 7 (`Fib`, pp. 19–21), Section 8 `tail`-closure assumptions & Lemma 8.1 proof (pp. 19–20), Section 9 (p. 26), and `CC-BY-ND 2.0` (p. 27).
2. **Defect 2 (`verify.py` L48 `ast.FloorDiv`) — RESOLVED:**
   - Replaced `n // d` in `norm()` with an exact division-free repeated-prefix loop (`while len(rep) < n: rep.extend(sub)`).
   - AST inspection confirmed 366 lines, 0 `float`, 0 `complex`, 0 `ast.Div`, 0 `ast.FloorDiv` (and 0 `%`).
3. **Defect 3 (`COUNTEREXAMPLE.md` §3 L103–109 `h(u)` case split + notation/completeness) — RESOLVED:**
   - Fixed the `h(u)` induction case split to semantic **`[u]_2 = 0:0:1^\omega`** vs. **`[u]_2 \neq 0:0:1^\omega`** (covering e.g. $u = h(c)$).
   - Fixed `k_1` notation to $[k_1](0, s) = 0:1:\phi(s)$, $[k_1](1, s) = 1:\phi(s)$, removed the stray tilde (`[k](s) = \phi(s)`), explicitly derived $[h](d:s) = 0:1:\phi(s)$ via semantic-tail closure on $h(x:\sigma) = 0:1:k(\sigma)$, and added explicit *Existence* of the unique model for $(\mathcal{S}_0)_{\mathsf{tail}}$.

---

## 2. Mathematical & Proof Soundness Summary

1. **Compiled *LMCS* VoR PDF conjecture (Section 9, p. 26):**
   > "In Section 8 we used the technical assumption that the model is closed under $\mathsf{tail}$. This was forced by assuming the equation $\mathsf{tail}(x : \sigma) = \sigma$. We conjecture that for the validity of the approach this is not essential. More precisely, we conjecture that a stream specification $(\Sigma_d, \Sigma_s, R_d, R_s)$ with $\mathsf{tail} \notin \Sigma_s$ is well-defined if and only if the extended specification $(\Sigma_d, \Sigma_s \cup \{\mathsf{tail}\}, R_d, R_s \cup \{\mathsf{tail}(x : \sigma) = \sigma\})$ is well-defined."
2. **Refutation audit (`COUNTEREXAMPLE.md` §§1–4):**
   - **Properness (§2.1):** Verified all 5 bullets of Definition 2.1 (p. 6) for $\mathcal{S}$ (9 rules, $\mathsf{tail} \notin \Sigma_s$), $\mathcal{S}_{\mathsf{tail}}$ (10 rules), and $\mathcal{S}_0$ (5 rules, $\mathsf{tail} \notin \Sigma_0$) over $\Sigma_d = \{0, 1\}, R_d = \emptyset$. Airtight.
   - **Reading A (§2.2–§2.3, refuting `⇒`):** Strong induction forces $[\tilde{k}] = \phi$, $[\tilde{h}](d:s) = 0:1:\phi(s)$, $[\tilde{c}] = 0:1^\omega$, $[\tilde{g}](s) = [\tilde{g}_1](d, s) = 0^\omega$ on streams containing `0`, and structural induction forces every ground term of $\mathcal{S}$ to contain `0` ($1^\omega \notin S$), yielding a unique term-generated model. Adding $\mathsf{tail}(x:\sigma) = \sigma$ puts $1^\omega = [\mathsf{tail}(c)] \in S_{\mathsf{tail}}$, allowing $[g]_{s^*}(1^\omega) := s^*$ for any $s^* \in \{0, 1\}^\omega$ ($2^{\aleph_0}$ pairwise distinct term-generated models distinguished by $[g(\mathsf{tail}(c))]_{s^*} = s^*$). Airtight.
   - **Reading C (§3, refuting `⇐`):** On 5-rule $\mathcal{S}_0$, $\mathcal{N}_1$ ($[c]_1 = 0:1^\omega$) and $\mathcal{N}_2$ ($[c]_2 = 0:0:1^\omega$, every ground term having $\ge 2$ zeros so no ground substitution yields $0:0:1^\omega$) are distinct term-generated models, whereas $(\mathcal{S}_0)_{\mathsf{tail}}$ is uniquely determined under semantic-tail closure. Airtight.
   - **Reading B remark on `Fib` (§4):** Coinductive $[f](u \cdot 0:1^\omega) = \phi_{\mathrm{fib}}(u) \cdot 0:1^\omega$ and $[f](s) = \phi_{\mathrm{fib}}(s)$ otherwise yields an extra term-generated model of Zantema's `Fib` with $[\mathsf{Fib}] = 0:1^\omega$ under literal ground-substitution satisfaction without semantic-tail closure, confirming Reading A and Reading C are the coherent semantics of the conjecture. Airtight.

---

## 3. Verification Runs

- **Target verifier (Pass-2 re-run):** `.venv/bin/python -B -W error -u targets/zantema-1008.2590-tl-conjecture/verify.py` -> exit `0` (verbatim stdout):
  ```
  PASS properness checks (S: 9 rules, S_tl: 10 rules, S_0: 5 rules; orthogonal & exhaustive)
  PASS Reading A (exact periodic streams; 10 eqs x 24 streams x 3 models; |S|@depth3=80, all contain 0; g(tl(c))={0^w, 1^w, (01)^w})
  PASS Reading C (S_0 N_1 [c]=0:1^w != N_2 [c]=0:0:1^w; 76 depth-3 terms in N_2 all have >=2 zeros, avoiding 0:1^w)
  PASS Reading B remark on fib ([fib]=0:1^w satisfies all 4 rules on 42 depth-3 ground terms, all containing 0)
  ALL CHECKS PASSED
  ```
- **AST audit (`verify.py`):** 366 lines, 0 `float`, 0 `complex`, 0 `ast.Div`, 0 `ast.FloorDiv`.
- **Independent zero-shared-code verifier (`/tmp/audit4_zantema_independent.py`):** exit `0` (`INDEPENDENT_ZANTEMA_AUDIT_PASSED`) — independent minimal-lasso ultimately-periodic stream implementation with doubling-search period reduction verified Reading A across 5 distinct $s^*$ and depth-4 ground closure ($|S|@4 = 242$, all containing `0`), Reading C ($\mathcal{N}_1$ $|S_1|@4 = 121$ vs. $\mathcal{N}_2$ $|S_2|@4 = 237$, all with $\ge 2$ zeros), and Reading B on `Fib` ($|S_{\mathrm{Fib},2}|@4 = 137$, all containing `0`).
