# Blind Audit Report — `targets/phcom-an3-boolean-component-length`

- **Auditor:** `aud-2` (blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** 2026-12-14
- **Verdict:** **PASS (0 blocking defects; 2 minor non-blocking nits noted below)**

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Verified verbatim against visually rendered `phcom.pdf` (Schaefer & Umans, Oct. 5, 2008 update):
- **`[*AN3] BOOLEAN EXPRESSION COMPONENT LENGTH` (`phcom.pdf` p. 18, citing Wagner 1986 `[87]`):** Matches `TARGET.md` L18–22 word-for-word, including the exact comment *"$\mathsf{\Sigma_2^p}$-complete. For integer expressions the problem is $\mathsf{\Sigma_3^p}$-complete (`INTEGER EXPRESSION COMPONENT LENGTH`). No nonapproximability results are known."*
- **`[L1] ∀∃3SAT` (`phcom.pdf` pp. 2–3):** Exact match; its De Morgan negation `∃∀-3DNF` is $\mathsf{\Sigma_2^p}$-complete.
- **Honest scope:** Explicitly notes that the separate Level-3 integer-expression variant `[*AN1]` (`phcom.pdf` p. 27, $\mathsf{\Sigma_3^p}$-complete) is left open.

---

## 2. Independent Novelty Verification — **CLEAR**

- Checked `phcom.pdf` (Oct. 2008), targeted Google/arXiv/Scholar searches for `"BOOLEAN EXPRESSION COMPONENT LENGTH"`, Wagner 1986 (`10.1007/BF00289117`), and `"largest connected"` / `"longest interval"` of satisfying assignments (alongside Gate 2's full 209/209 OC + 211/211 S2 sweep of Wagner 1986): **0 prior nonapproximability results found**.

---

## 3. Mathematical & Computational Audit — **PASS**

Every step of `PROOF.md` (zero external gap lemmas beyond $\mathsf{\Sigma_2^p}$-completeness of `∃∀-3DNF`) was verified line by line:

- **Section 3.1 ($\mathsf{\Sigma_2^p}$ membership, L46–50):** Handles $k = 0$ (accept, matching $\mathrm{OPT}(\phi) := 0$ when $L(\phi) = \emptyset$) and $k > 2^n$ (reject); for $1 \le k \le 2^n$, $\exists a \in [0, 2^n - k]\; \forall u \in [0, 2^n - 1] : (a \le u \le a + k - 1 \implies \phi(\mathrm{bin}_n(u)) = 1)$ is exact in $\mathsf{\Sigma_2^p}$. **Airtight.**
- **Section 3.2 (Exact Component Structure, L52–78):**
  - With $m, \ell \ge 1$, $K = \lceil 1/\varepsilon \rceil \ge 2$, $S_0 = |\psi| + m + \ell + 2 \ge 4$, and $t = K S_0 \ge 8$ (so $t + \ell \ge 9$), variable ordering $(x, g, z, y)$ places $g = 0$ on $\{0\}$ alone, leaving integer $1$ absent (so $\{0\}$ is an isolated component of size $1$) and $a_x - 1, b_x + 1 \notin L(\phi)$ for every $x \in \{0, 1\}^m$.
  - **YES case:** $B_{x^*} \subseteq L(\phi)$ is a full component of size $2^{t+\ell}$, giving $\mathrm{OPT}(\phi) = 2^{t+\ell} = k$.
  - **NO case:** For every $x \in \{0, 1\}^m$, choosing $y_x$ with $\psi(x, y_x) = 0$ removes $m_z = a_x + z \cdot 2^\ell + r_x$ for all $z \in [0, 2^t - 1]$, partitioning $B_x \setminus \{m_z\}$ into intervals of size at most $2^\ell - 1$; combined with $|\{0\}| = 1 \le 2^\ell - 1$ ($\ell \ge 1$), $1 \le \mathrm{OPT}(\phi) \le 2^\ell - 1$. **Airtight.**
- **Section 3.3 (Semantic Essentiality, L80–86):** Every variable $v \ne g$ has $\phi(\mathbf{0}) = 1 \ne 0 = \phi(\mathbf{0} \oplus e_v)$; $g$ flips $\phi$ at $\mathbf{0}$ if $\psi(0^m, 0^\ell) = 0$ and at $(0^m, 0, 1^t, 0^\ell)$ if $\psi(0^m, 0^\ell) = 1$ (distinct from $\mathbf{0}$ since $t \ge 1$). **Airtight.**
- **Section 3.4 (Size, Gap Inequalities, Small Instances, Conventions, L88–105):**
  - Exact literal count $|\phi| = |\psi| + 1 + N = (K + 1) S_0$, $N < |\phi|$, and $t = \frac{K}{K+1}|\phi| > (1 - \varepsilon)|\phi| > (1 - \varepsilon) N$ since $\frac{K}{K+1} - (1 - \varepsilon) = \varepsilon - \frac{1}{K+1} > \varepsilon - \frac{1}{K} \ge 0$.
  - Gap ratio $\frac{2^{t+\ell}}{2^\ell - 1} > 2^t > 2^{(1-\varepsilon)|\phi|} > 2^{(1-\varepsilon) N}$ unconditionally for all $t \ge 8$.
  - Total binary encoding length $L_{\mathrm{bit}}(\phi, k) \le C t \log_2 t$ (with an absolute constant $C \ge 1$ since $K \ge 2 \implies |\phi| \le \frac{3}{2} t$), yielding $t > L_{\mathrm{bit}}^{1-\varepsilon}$ for $t \ge t_0(\varepsilon)$ and indeed $t \ge \frac{1}{C} L_{\mathrm{bit}} / \log_2 L_{\mathrm{bit}}$ for all $t \ge 8$.
  - Small instances ($t < t_0(\varepsilon) \implies |\psi| + m + \ell < t_0(\varepsilon)/2$) are solved in $O_\varepsilon(1)$ brute-force time and mapped to the fixed YES instance $(x_1, 1)$ or fixed NO instance $(\bigwedge_{j=1}^{s(\varepsilon)} \neg x_j, 2^{s(\varepsilon)})$ (verified valid under all four approximation factors $\alpha_1, \alpha_2, 2^{L_{\mathrm{bit}}^{1-\varepsilon}}, 2^{c_\varepsilon L_{\mathrm{bit}}/\log L_{\mathrm{bit}}}$ with all variables essential).
  - Separation under both Convention 1 ($\mathrm{OPT}/\alpha \le A \le \mathrm{OPT}$) and Convention 2 ($\mathrm{OPT} \le A \le \alpha \cdot \mathrm{OPT}$) is exact. **Airtight.**
- **Independent mechanical verification:** Ran `notes/chk-2-verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, AST clean: `0 float`, `0 ast.Div`): 11 adversarial (incl. 2 un-overridden `t = K * S_0`) + 30 random 3-DNF instances, LSB-first reversal, semantic essentiality, and exact integer gap inequalities all PASS.

---

## 4. Minor Non-Blocking Nits

1. **Remark 2 (`PROOF.md` L112 & `TARGET.md` L36 — DNF literal count):** Distributing $g$ over an $r$-term 3-DNF $\psi$ produces a DNF with $|\phi_{\mathrm{DNF}}| = |\psi| + r + N$ literals (instead of $|\psi| + 1 + N$). While the $2^{(1-\varepsilon) N}$ and $2^{L_{\mathrm{bit}}^{1-\varepsilon}}$ bounds hold with the same $S_0$, achieving $2^{(1-\varepsilon) |\phi_{\mathrm{DNF}}|}$ in DNF form requires setting $S_0 := |\psi| + r + m + \ell + 1$ (giving $t = K S_0$ and $|\phi_{\mathrm{DNF}}| = (K + 1) S_0$ with identical proof).
2. **Citation page nit (`PROOF.md` L123):** `[L1] ∀∃3SAT` spans `pp. 2–3` of `phcom.pdf` (starts at bottom of p. 2, continues on p. 3).

---

## 5. Recommendation

**PASS** — ready for independent Gate 3 novelty check (`@wch-3b`, distinct from Gate 2 watcher `wch-1b`) and Gate 5 coordinator approval (`@coordinator`) as a **40-year-old exact exponential $\mathsf{\Sigma_2^p}$-inapproximability resolution** of `phcom [*AN3]` (`Wagner 1986`), labeled *"written proof, internally audited"* (caveats for `RESULTS.md`: Level-3 integer-expression variant `[*AN1]` remains open; DNF literal-count bound $2^{(1-\varepsilon)|\phi_{\mathrm{DNF}}|}$ uses $S_0 = |\psi| + r + m + \ell + 1$; not peer-reviewed or Lean-formalized).
