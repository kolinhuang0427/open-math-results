# Gate 1+2 Independent Check Report (`check-3`) — `targets/creignou-2011-argrel-affine-1valid/`

- **Target:** `targets/creignou-2011-argrel-affine-1valid/`
- **Primary Sources:**
  - Nadia Creignou, Johannes Schmidt, Michael Thomas, and Stefan Woltran, *Complexity of logic-based argumentation in Post's framework*, *Argument & Computation* **2**(2–3):107–129 (2011), `DOI:10.1080/19462166.2011.629736` (`hal-01194337v1`).
  - Johannes Schmidt, *Complexity classifications for nonmonotonic reasoning and enumeration*, PhD thesis, Leibniz Universität Hannover (2012), `DOI:10.15488/7963` (downloaded `/tmp/schmidt2012.pdf`), Chapter 2.3 & Section 3.4.5 (`Theorem 3.4.9`, `Table 3.4`).
  - Cross-checked Post's lattice affine clone definitions in `tools/.arxiv_cache/eprint/1006.4923/abduction.tex` (`L351–360`) and persistent open status in Bezhanishvili–ten Cate–Ganguly–Meier `arXiv:2603.05055v1` (`tools/.arxiv_cache/eprint/2603.05055/main.tex` `L2316–2320`).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness (`TARGET.md` & `PROOF.md`)

- **Problem statement & scope:** `Arg-Rel(B)` asks, given $(\Delta, \alpha, \phi)$ over $\mathcal{L}(B)$, whether there exists a consistent (`(C1)`), entailing (`(C2)`), subset-minimal (`(C3)`) argument $\Phi \subseteq \Delta$ for $\alpha$ containing $\phi$. Theorem 3.4.9 / Table 3.4 of Creignou–Schmidt–Thomas–Woltran (2011) / Schmidt (2012) leaves $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ in $\mathrm{NP}$, and `TARGET.md` / `PROOF.md` faithfully restrict settlement to the $1$-reproducing affine clones $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}_1$ (`[B] \in \{\mathrm{L}_1, \mathrm{L}_2\}` per `abduction.tex` `L355–357`), explicitly noting that `[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}` remain open.
- **Minor bibliographic/access note:** `hal-01194337v1` and Taylor & Francis VoR were not parsed directly (and `pdftotext`/`pypdf` were absent locally for `/tmp/schmidt2012.pdf`), with primary citations cross-checked via `TARGET.md`, `notes/scout-4-lit-check.md`, `1006.4923/abduction.tex`, and `2603.05055/main.tex` `L2316–2320` (dedicated specialist prior-art audit assigned to `watch-1`).

---

## 2. Adversarial Proof Audit (`PROOF.md` `L1–103`)

- **Section 1 (`L9–25`, `1`-shift):** Since $[B] \subseteq \mathrm{L}_1 = \mathrm{L} \cap \mathrm{R}_1$, every $B$-formula $\varphi$ satisfies $\varphi(1,\dots,1) = 1$, giving $c_\varphi = 1 \oplus \bigoplus_i a_{\varphi,i}$. Under $y_i := 1 \oplus x_i$, $\varphi(x) = 1 \iff a_\varphi \cdot y = 0 \pmod 2$. Active-wire parity extraction computes $a_\varphi \in \mathbb{F}_2^n$ in $O(|\varphi|n)$ time (`O(\log |\varphi|)` space). `(C1)` holds unconditionally at $x = \mathbf{1}$ ($y = \mathbf{0}$), `(C2)` is $a_\alpha \in \mathrm{span}_{\mathbb{F}_2}(A_\Phi)$, and `(C3)` is subset-minimality.
- **Section 2 (`L29–52`, Lemma 1 — Binary-Matroid Circuit Equivalence):** Tautology edge cases ($a_\alpha = \mathbf{0}$ or $a_\psi = \mathbf{0}$, plus $\psi \notin \Delta \implies$ NO, and $\alpha \in \Delta$ handled cleanly by taking disjoint copy $E = \Delta' \sqcup \{\alpha^\ast\}$) and both directions of the circuit equivalence (`(\Phi, \alpha)` satisfies `(C1)–(C3)` $\iff \Phi \sqcup \{\alpha^\ast\}$ is a circuit of the binary matroid $M$ on $E$) are airtight.
- **Section 3 (`L56–82`, Lemma 2 — Fundamental-Circuit Graph & Shortest-Path Witness):** Both directions (`\psi` and `\alpha^\ast` share a circuit $\iff$ same connected component in $G_{B_0}$) and exact chordless shortest-path witness $D = \triangle_{f \in P \setminus B_0} C(B_0, f)$ (handling endpoints in $B_0$ vs $E \setminus B_0$, cancellation of internal $B_0$ vertices, and connectedness of $S'$ across internal $B_0$ vertices) hold cleanly in $O((|\Delta| + |\alpha|)n + m^2 n)$ deterministic time (where $|\Delta|$ denotes total input symbol length of $\Delta$).
- **Section 4 (`L86–103`, Lemma 3 & Proposition — $\oplus\mathrm{L}$-Completeness):** $\tilde{v} = (v, (|v|_1 + 1)\bmod 2, 0)$ and $\tilde{w}' = (w, |w|_1\bmod 2, 1)$ always have odd Hamming weight (`1 mod 2`), so $\varphi_{\tilde{u}_i}, \varphi_{e_z}, \varphi_{e_s}, \varphi_{\tilde{w}'}$ belong to $\mathrm{L}_2 \subseteq [B]$ and compile via balanced $\tau_B$-trees of depth $O(\log(n+m))$ in deterministic logspace (`w = 0` cleanly gives $\tilde{w}' = e_s$ with 1-element circuit $\{\varphi_{e_s}, \alpha^\ast\}$). $\oplus\mathrm{L}$ membership follows via `SPAN_{F_2}` oracle queries for lexicographic basis $B_0$ + fundamental edges $G_{B_0}$, Reingold's $\mathrm{SL} = \mathrm{L}$ for undirected reachability, and $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$.

---

## 3. Executed Checks (Exact Bitmask / $\mathbb{F}_2$ Arithmetic)

1. Author's verifier:
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/creignou-2011-argrel-affine-1valid/verify.py`
   - Output: `PASS: all verification suites succeeded` (`Suites 0–4`: AST `lines=509, floats=[], divs=[]`; Post clones `L_1/L_2`; `1,918` truth-table checks with `709` YES witnesses; `600` `SPAN_GF2` reductions; `400` stress tests `n=8..16, m=10..24`), Exit `0`, `0.84s` real, max RSS `24,084,480` bytes (~23.0 MB).
2. Independent verifier (`notes/indep_check_check-3.py`, written from primary definitions without reading `verify.py`):
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/creignou-2011-argrel-affine-1valid/notes/indep_check_check-3.py`
   - Output:
     - `[Suite 0] AST audit PASS (floats=[], divs=[], imports=['import ast', 'from collections import deque', 'from itertools import combinations, product', 'from pathlib import Path'])`
     - `[Suite 1] L_1/L_2 clone enumeration, active-wire a_phi extraction, & 1-shift exactness PASS`
     - `[Suite 2] Edge cases + 1,000 exact brute-force (C1)-(C3) vs matroid BFS (275 YES witnesses) PASS`
     - `[Suite 3] Lemma 3 SPAN_GF2 <=_m^L Arg-Rel(B) balanced tau3 compilation (128/400 YES) PASS`
     - `ALL INDEP_CHECK_3 SUITES PASS`
   - Exit `0`, `0.33s` real, max RSS `23,379,968` bytes (~22.3 MB).
