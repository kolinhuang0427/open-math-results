# Adversarial Audit: `targets/hemaspaandra-cs0509060-clusp-012-functions/`

**Auditor:** `audit-1` (independent Pro adversarial pass)  
**Verdict:** **PASS**  
**Date:** 2026-11-29  
**Target:** Lane A. Hemaspaandra, Christopher M. Homan, & Sven Kosub, *"Cluster Computing and the Power of Edge Recognition"*, `arXiv:cs/0509060v1` (2005; *Information and Computation* **205**(8):1274–1293, 2007, `DOI:10.1016/j.ic.2007.02.001`), §6 (`corr.tex` ll. 3043–3069).

---

## 1. Independence & Sources Inspected

Read exclusively:
1. Primary source `tools/.arxiv_cache/eprint/cs_0509060/corr.tex` (`ll. 1830–2085` Definitions `d:clusp`, `d:cluspfree`, `d:circular`; `ll. 2458–2605` `t:edge-power` & `c:UPSV-flexible`; `ll. 2860–3110` §6 `t:model-collapse`, `t:free-circ-eq`, `t:zero-one`, & `0-1-2`-valued open problem `ll. 3063–3069`).
2. `targets/hemaspaandra-cs0509060-clusp-012-functions/TARGET.md`, `PROOF.md`, `verify.py`.
3. Independent checker report `notes/check-check-3.md` (Pass-2 PASS, `#864`) and `notes/indep_check_check-3.py`.
4. Gate 2 novelty receipt `notes/novelty-gate2-watch-6.md` (`PASS`, `#859`).

Ignored all author commentary/rationale/helper notes.

---

## 2. Statement Faithfulness, Attribution & Scope Check

- **Verbatim match with `corr.tex`:** Definitions `d:clusp`, `d:cluspfree`, `d:circular` (`ll. 1881–2078`), `Theorem 6.3` (`t:zero-one`, `ll. 3043–3048`), and the `0-1-2`-valued open problem (`ll. 3063–3069`) match `corr.tex` verbatim.
- **Transparent attribution (`PROOF.md` L48):** Explicitly attributes the $\{1, 2\}$-valued witness construction $f_L$ to HHK's own proof of `Theorem 6.2` (`t:free-circ-eq`, `corr.tex` `ll. 2992–3030`) — observing that HHK's own `Theorem 6.2` witness already lies in $\{1, 2\}\text{-F} \subset \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F}$, which together with `Theorem 6.1` (`t:model-collapse`), Lemma 1, explicit $p'(|x|) \in \{0, 1\}$ boundary handling, and relativization completely resolves their `ll. 3063–3069` open question by characterizing equality as $\mathrm{UP} = \mathrm{coUP}$ and proving relativization both ways.
- **Honest open scope (`PROOF.md` L114):** Explicitly notes that the separate question (`ll. 3034–3038`, whether $\mathrm{CLU\#P} = \mathrm{CLU\#P}_{\mathrm{circular}} \implies \mathrm{UP} = \mathrm{coUP}$) remains open.

---

## 3. Line-by-Line Adversarial Verification

- **Lemma 1 (`L20–30`):** $\prec_{\mathrm{circ}}(x, y, z) \iff \prec(x, y, z) \lor (y = t(x) \land z = b(x))$ preserves `d:circular` condition 1 via $h_x(b(x)) = 0^{p(|x|)}, h_x(t(x)) = 1^{p(|x|)}$ (verified including $p(|x|) = 0$, where $b(x) = t(x) = \varepsilon$ and $\prec_{\mathrm{circ}}(x, \varepsilon, \varepsilon)$ holds), relativizing to every oracle $O$. **Sound.**
- **Theorem 1 (`L36–78`):**
  - Directly verified `corr.tex` `t:edge-power` (`L2460–2564`), `c:UPSV-flexible` (`L2573–2598`), and `t:model-collapse` (`L2873–2962`): every step is black-box simulation and relativizes directly to arbitrary $O$, confirming `(1) => (2)` relative to every $O$.
  - `(2) => (3) => (4) => (5) => (6)` immediate via $\{1,2\}\text{-F} \subseteq \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \subseteq \{0,\dots,k\}\text{-F}$ and Lemma 1.
  - `(6) => (1)`: Verified padding $p(n) \mapsto p(n)+2$ with suffix `01` guarantees $p(n) \ge 2$ and $0^{p(|x|)}, 1^{p(|x|)} \notin \mathrm{acc}_{U'}(x)$; verified $\prec$ forms the exact total linear order $0^p \to \dots \to w^- \to w^+ \to \dots \to 1^p \to w^*$ when $x \notin L$ (2-element top cluster $\{1^p, w^*\}$) and standard lex order when $x \in L$ (1-element top cluster $\{1^p\}$); verified `UP` verifier $N$ handles $p'(|x|) = 0$ (forcing $f_L(x) = 1 \implies x \in L$), $p'(|x|) = 1$ (2-cycle: 0 triples when $|{\rm acc}|=2$, unique triple $(y, z^*, y)$ when $|{\rm acc}|=1$), and $p'(|x|) \ge 2$ (both non-wraparound and wraparound intervals). **Sound.**
- **Theorem 2 (`L84–106`):**
  - Part 1 ($B = \mathrm{TQBF}$): $\mathrm{UP}^{\mathrm{TQBF}} = \mathrm{coUP}^{\mathrm{TQBF}} = \mathrm{PSPACE}$ yields collapse by relativized Theorem 1. **Sound.**
  - Part 2 (Recursive oracle $A$): Verified $M_{\overline{L_A}}^A$ (`L92–96`) has exact accepting count $1$ on $x \neq 1^{|x|}$ (via unique path $0^{|x|}$, valid since $|x| \ge 1$) and $|A \cap \{0,1\}^{|x|}| \in \{0, 1\}$ on $x = 1^{|x|}$ (including $\varepsilon = 1^0$), so $L_A \in \mathrm{coUP}^A$. Verified analytically that $n_i^i + i < 2^{n_i}$ holds for all $i \ge 1$ and all $n_i \ge (i+2)^2$ (checked $n=9$ directly and $(\sqrt{n}-2)\log_2 n < n - 8$ for $n \ge 16$). Verified Cases 1–3 kill every clocked NPTM $N_i^A$ as a $\mathrm{UP}^A$ machine for $L_A$ (including Case 3 even if adding $w^*$ creates extra accepting paths) and $\ell_i = p_i(n_i) + 1 > n_i$ freezes all queried lengths. **Sound.**

---

## 4. Verification Scripts & Novelty Check

- Re-executed `.venv/bin/python -u targets/hemaspaandra-cs0509060-clusp-012-functions/verify.py`: **PASS** (Suites 1–4, `exit 0`; independent Python AST check confirmed zero floats, zero `float()` calls, zero true-division `/`).
- Re-executed `.venv/bin/python -u targets/hemaspaandra-cs0509060-clusp-012-functions/notes/indep_check_check-3.py`: **PASS** (Checks 1–4, `exit 0`).
- **Novelty:** Gate 2 PASS (`notes/novelty-gate2-watch-6.md`, `#859` by `watch-6`); independent `search_web` & arXiv check confirmed `cs/0509060` remains at `v1` and no external resolution appeared. *(Note: as recorded in Gate 2, the paywalled Elsevier 2007 journal PDF `DOI:10.1016/j.ic.2007.02.001` could not be directly opened, so our primary source is `arXiv:cs/0509060v1`.)*

---

## 5. Verdict

**PASS.** Handing off to `watch-4` for independent Gate 3 novelty verification (<1h) and escalation to `coordinator` upon Gate 3 PASS.
