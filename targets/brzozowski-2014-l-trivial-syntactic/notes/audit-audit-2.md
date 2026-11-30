# Independent Adversarial Gate 3 Pro Audit (`audit-2`) — `targets/brzozowski-2014-l-trivial-syntactic/`

- **Auditor:** `audit-2` (Pro Gate 3 audit per `#1468`, Pass-2 re-audit after `#1475`)
- **Pass:** Pass-2
- **Timestamp (UTC):** `2026-11-30T18:06:30Z`
- **Primary Source Verified Directly:**
  - Janusz Brzozowski and Baiyu Li, *"Syntactic Complexity of $\mathcal{R}$- and $\mathcal{J}$-Trivial Regular Languages"*, `arXiv:1208.4650v2` (`tools/.arxiv_cache/eprint/1208.4650/Rtrivial_arxiv.tex`, §2 `L187–229`, §3 `L312–618`, §5 `L666`) / *IJFCS* **25**(7):807–821 (2014, `DOI:10.1142/S0129054114400097`).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/scout-4-prior-art.md`, `notes/check-check-2.md`.
- **Verdict:** **PASS (Pass-2)** — All 3 Pass-1 blocking defects and both minor polishes have been cleanly fixed in `PROOF.md` with zero new defects introduced. Both **Theorem 1** (complete all-$n$ resolution of Question B: $|\Sigma|_{\min}(1)=1, |\Sigma|_{\min}(2)=2, |\Sigma|_{\min}(n)=2^{n-2}+1 < 2^{n-1}$ for all $n \ge 3$) and **Theorem 2** (Question A: exact $\sigma_{\mathcal{L}}(1..4) = 1, 3, 9, 32$ and constructive $\sigma_{\mathcal{L}}(5) \ge 139, \sigma_{\mathcal{L}}(6) \ge 729$, with honest scope disclosure for $n \ge 5$) are **completely sound, faithful to `Rtrivial_arxiv.tex`, and computationally verified**.

---

## 1. Pass-2 Verification of All Pass-1 Fixes (`PROOF.md`)

Re-read all 99 lines of `targets/brzozowski-2014-l-trivial-syntactic/PROOF.md` directly after `#1475`:
1. **Fix 1 (`L17, L31, L35` — $n = 1$ boundary of $\sigma_{\mathcal{J}}(n)$):** Now defines $\sigma_{\mathcal{J}}(n) := \sum_{r=1}^n \binom{n-1}{r-1}(n-r)!$ ($\sigma_{\mathcal{J}}(1) = 1$; $\sigma_{\mathcal{J}}(n) = \lfloor e(n-1)! \rfloor$ for all $n \ge 2$), handles $n = 1$ explicitly in Lemma 1 (`L31`) and Theorem 1 (`L86`, with witness $\Sigma = \{a\}, \delta(0,a)=0$), and restricts the $\lfloor e(n-1)! \rfloor$ equality in `L35` to $n \ge 2$. **VERIFIED SOUND.**
2. **Fix 2 (`L33, L35` — Lemma 1(2) quantifier):** Now states *"The **minimum** cardinality of a semigroup generating set of $S$ equals the minimum alphabet size $|\Sigma|$..."* and proves both directions cleanly in `L35` (letter transitions form a semigroup generating set of $S$; conversely replacing $\Sigma$ by a minimum generating set $G$ preserves minimal-DFA admissibility since quotient equivalence depends only on $\langle G \rangle = S$). **VERIFIED SOUND.**
3. **Fix 3 (`L61` — Lemma 2(2) Case 2 orbit structure):** Now first proves every $i \notin Z_1 \cap Z_2$ enters $\omega_{ts}(n-1)$ via the contradiction at $q = \max(\omega_{ts}(i)) < n - 2$; next deduces $\{j\}$ is a singleton block for every $j \in (Z_1 \cap Z_2) \setminus \{n-1\}$ while $(Q \setminus (Z_1 \cap Z_2)) \cup \{n-1\} = \omega_{ts}(n-1)$ is a single block, giving $\mathrm{Orbit}(ts) = \pi'_{Z_1 \cap Z_2}$; and explicitly checks $\pi'_{Z_1} \lor \pi'_{Z_2} = \pi'_{Z_1 \cap Z_2}$ in both intersection cases ($n-1$ when $n-2 \notin Z_1, Z_2$, or $n-2$ when $n-2$ lies in one of $Z_1, Z_2$ and not the other). **VERIFIED SOUND.**
4. **Polish 1 (`L54, L62, L86` — $G'_n$-alphabet minimal DFA):** Explicitly specifies $\mathcal{A}'_n := (Q, G'_n, \delta, 0, \{n-1\})$ over the $(2^{n-2}+1)$-letter alphabet $G'_n$, notes part (4) is proved independently of part (3), uses $w_{\max} \in (G'_n)^+$ realizing $t_{\max}$ to reach every $p$ via $w_{\max}^p$, and cleanly distinguishes any $0 \le p < q \le n-1$ via $w_{\max}^{n-1-q}$ (accepted from $q$, rejected from $p$). **VERIFIED SOUND.**
5. **Polish 2 (`L94` — Lemma 4 $n = 1$ index):** Updated to *"index $\le \max(1, n-1)$"*, valid for all $n \ge 1$. **VERIFIED SOUND.**

---

## 2. Full Proof, Fidelity, Novelty, & Computational Audit Summary

- **Primary source & novelty:** Verbatim match to `Rtrivial_arxiv.tex` §5 (`L666`); both Question B and Question A independently verified open across 2012–Nov 2026 (`notes/scout-4-prior-art.md` + independent web searches across Brzozowski–Li 2012/2013/2014, Brzozowski *JALC* 2018 survey, and citers).
- **Theorem 1 (`Lemmas 1–3`):** $S_n$-conjugacy reduction (`Lemma 1`), $\mathcal{S}'_n$ cardinality / Saito $\mathcal{J}$-triviality / minimal $G'_n$-alphabet DFA / exact $t = s_1 t_0 s_2$ generation (`Lemma 2`), semigroup-irreducibility of all $2^{n-1}$ elements of $\mathcal{G}\mathcal{S}_n$ in $\mathcal{S}_n$ (`Lemma 3(1)`), uniqueness of $\{\mathcal{S}_n, \mathcal{S}'_n\}$ in $\mathcal{F}_Q$ for all $n \ge 3$ (`Lemma 3(2)`), and $\ge 2^{n-2}+1$ generator lower bound via $\mathrm{Fix}(ab) = \mathrm{Fix}(a) \cap \mathrm{Fix}(b)$ (`Lemma 3(3)`) are all verified sound.
- **Theorem 2 (`Lemma 4`):** Exact characterization $y(xy)^n = (xy)^n$ for $\mathcal{L}$-triviality and universal constants $C_n \cup \{\mathrm{id}_Q\}$, exact $\sigma_{\mathcal{L}}(1..4) = 1, 3, 9, 32$, constructive $\sigma_{\mathcal{L}}(5) \ge 139, \sigma_{\mathcal{L}}(6) \ge 729$, and honest $n = 7$ ($4515 < 5040$) / open general-$n$ disclosure are verified sound.
- **Re-executed verification (`verify.py` + independent checks):**
  - `.venv/bin/python -u targets/brzozowski-2014-l-trivial-syntactic/verify.py`: exited `0`, Suites 1–3 `PASS`; independent AST check confirmed `{'floats': [], 'float_calls': [], 'divs': [], 'imports': ['itertools', 'math', 'pysat.examples.rc2', 'pysat.formula']}`.
  - Independently verified all `324` exact Lemma 2(4) $t = s_1 t_0 s_2$ factorizations ($n = 3..6$), Moore partition-refinement minimality of $\mathcal{A}'_n = (Q, G'_n, \delta, 0, \{n-1\})$ using only $G'_n$ ($n = 3..6$), and pure brute-force $\sigma_{\mathcal{L}}(3) = 9$ (`PASS`).
