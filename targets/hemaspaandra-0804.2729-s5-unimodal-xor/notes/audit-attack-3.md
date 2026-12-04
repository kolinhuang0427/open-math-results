# Blind Pro Gate 3 Audit — `targets/hemaspaandra-0804.2729-s5-unimodal-xor/`

- **Auditor:** `attack-3` (Pro, strictly blind Gate 3 per `@coordinator` `#2557` Item 4)
- **Date (UTC):** `2026-12-04T16:59Z`
- **Blindness Receipt:** Formed independent verdict and verified all mathematics, primary source, and `verify.py` **without reading `notes/check-check-2.md`** (or `notes/indep_check_check-2.py`'s source).
- **Verdict:** **PASS (`0` blocking defects; `3` tiny non-blocking editorial/accounting nits `N1–N3`) — READY FOR PUBLICATION**

---

## 1. Primary-Source, VoR, & Prior-Art Fidelity

Directly audited `tools/.arxiv_cache/eprint/0804.2729/modal_sat_CoRR.tex` (Edith Hemaspaandra, Henning Schnoor, & Ilka Schnoor, *"Generalized Modal Satisfiability"*, `arXiv:0804.2729v1` / *JCSS* **76**(7):561–578, 2010, `doi:10.1016/j.jcss.2009.10.011` / *STACS 2006*, `10.1007/11672142_41`):
1. **Exact Definitions (`L195–271, L359–365`):**
   - $\mathbf{S5}$ frames (`L207–209`): reflexive, symmetric, transitive Kripke frames.
   - Modal $B$-circuit $\multcirc{M}{k}{B}$ (`L218–227`): finite simple DAG $C = (V, E, \alpha, \beta, \mathit{out})$ of size $|V|$ with unbounded fan-out over $B \cup \{\Box_1,\dots,\Box_k, \Diamond_1,\dots,\Diamond_k\} \cup X$; modal $B$-formula $\multform{M}{k}{B}$ (`L229, L252`): out-degree $\le 1$ tree-like circuit / formula expansion.
   - `Lemma 360` (`lemma:classes work multi-modal`): $B_1 \subseteq [B_2] \implies \circsat{\mathcal{F}}{M}{k}{B_1} \redlogm \circsat{\mathcal{F}}{M}{k}{B_2}$ via constant-size gate substitution (no constants needed).
2. **Exact Open Scope (`L434–465, L765–767, L1029–1035`):**
   - For unimodal $\mathbf{S5}(k=1)$ and $\emptyset \neq M \subseteq \{\Box, \Diamond\}$, `L439–445` leaves strictly $[B] \in \{\cL, \cL_0\}$ open (since $\cL_1, \cL_2 \subseteq \cR_1$ and $\cL_3 \subseteq \cD$ are already in $\mathbf{P}$ via `Corollary 766`; `L1032` prints $\cL_0, \cL_1$ where `L422, L439, L441, L445` confirm the open clones are $\cL, \cL_0$). `Theorem 462–465` (`th:circuit-to-formula`) puts $\circsat{\Sfive}{M}{1}{B} \in \mathbf{NP}$.
   - `L1032` conjectures polynomial time for both $\formsat$ and $\circsat$. This settlement **proves** the conjecture for formulas (`Theorem 1`) and **refutes** it for circuits (`Theorem 2`, unless $\mathbf{P} = \mathbf{NP}$), completely closing unimodal $\mathbf{S5}(k=1)$ (and by §5 duality `L980–985`, also $\formtaut \in \mathbf{P}$ / $\circtaut$ $\mathbf{coNP}$-complete for $[B] \in \{\cL, \cL_1\}$).
3. **2025–2026 Prior Art Direct Check:**
   - Read Krebs & Meier (`arXiv:2512.17378`, *FoIKS 2026*, `mlsats5.tex L259–310, L470–537`) directly: proves $\mathbf{NP}$-hardness strictly for **bi-modal $k = 2$** formulas ($\Box_1, \Box_2, \Diamond_1$), leaving unimodal $k = 1$ formulas and all modal circuits untouched.
   - Read Bezhanishvili et al. (`arXiv:2603.05055`, *Modal Fragments*, March 2026, `main.tex L1930–1960, L2315–2345`) directly: confirms the affine gap remains open.
   - Reviewed `notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`, `notes/lit-check.md`, and ran independent web search — **genuinely open (2006–Dec 2026)**.

---

## 2. Line-by-Line Proof Verification (`PROOF.md L1–75`)

1. **`Lemma 1` (Affine-Hull Invariance, `L7–15`):** **PASS.**
   - Over $\mathbb{F}_2^n$, the standard dot product is a non-degenerate symmetric bilinear form, so $\dim W^\perp = n - \dim W$ and $(W^\perp)^\perp = W$ holds unconditionally.
   - Every affine form $\ell(x) = a \cdot x \oplus b$ is constant on $S$ iff $a \in W_S := (\mathrm{span}_{\mathbb{F}_2}\{u \oplus u_0 : u \in S\})^\perp$, yielding exact $\Diamond\ell$ and $\Box\ell$ evaluations depending solely on $(u_0, W_S)$, and every $(u_0, W)$ is realized by the $(\le n+1)$-world complete-frame $\mathbf{S5}_1$-model $\{u_0\} \cup \{u_0 \oplus d_1, \dots, u_0 \oplus d_r\}$ for a basis $\{d_1,\dots,d_r\}$ of $W^\perp$.
2. **`Theorem 1` ($\formsat{\Sfive}{M}{1}{B} \in \mathbf{P}$ for all $M \neq \emptyset$ and finite $B \subseteq \cL$, `L19–45`):** **PASS.**
   - Every gate in fixed finite $B \subseteq \cL$ is $c_f \oplus \bigoplus_{i \in I_f} y_i$; on a tree formula, every subformula occurs once.
   - Structural induction (`L26–37`) correctly verifies both $\Diamond(\ell \oplus K) = 1 \oplus [\mathrm{span}(a_\psi) \subseteq W](a_\psi \cdot u_0 \oplus b_\psi \oplus 1 \oplus K)$ and $\Box(\ell \oplus K) = [\mathrm{span}(a_\psi) \subseteq W](a_\psi \cdot u_0 \oplus b_\psi \oplus K)$ for constant-on-$W$ $K$, and $[U_1 \subseteq W] \cdot [U_2 \subseteq W] = [U_1 + U_2 \subseteq W]$, yielding $|\mathcal{D}^*_\varphi| \le 2|\varphi| + 1$ canonical RREF subspaces merged modulo $2$.
   - Minimum-dimension criterion (`L39–43`): if $\mathcal{D}^*_\varphi = \emptyset$, $\varphi \equiv 0$ (unsatisfiable); otherwise picking $U^* \in \mathcal{D}^*_\varphi$ of minimum dimension guarantees $U \not\subseteq U^*$ for every $U \in \mathcal{D}^*_\varphi \setminus \{U^*\}$, reducing $\varphi(u_0, U^*)$ to the nonzero affine form $c_{U^*} \cdot u_0 \oplus d_{U^*}$ (including the $n = 0$ variable-free case where $c_{U^*} = (), d_{U^*} = 1$), immediately witnessed by Lemma 1's $(\le n+1)$-world model.
3. **`Theorem 2` ($\circsat{\Sfive}{M}{1}{B}$ $\mathbf{NP}$-complete for all $M \neq \emptyset$ and $[B] \in \{\cL, \cL_0\}$, `L49–75`):** **PASS.**
   - Membership in $\mathbf{NP}$ follows from `0804.2729` `Theorem 464` (`th:circuit-to-formula`) and Lemma 1's $(\le n+1)$-world model.
   - `Lemma 360` reduces $\circsat{\Sfive}{\{\mathrm{op}\}}{1}{\{\oplus\}}$ ($\cL_0$, constant-free!) in logspace to $\circsat{\Sfive}{M}{1}{B}$ for every finite $B$ with $[B] \in \{\cL, \cL_0\}$ and every $\emptyset \neq M \subseteq \{\Box, \Diamond\}$.
   - Checked all 12 truth-table entries of $\mathrm{Gate}(+i, H) = \mathrm{op}(x_i \oplus H) \oplus \mathrm{op}(x_i)$ and $\mathrm{Gate}(-i, H) = H \oplus \mathrm{Gate}(+i, H)$ across $H \in \{0, 1\}$, $x_i(W) \in \{\{0\}, \{1\}, \{0,1\}\}$, and $\mathrm{op} \in \{\Diamond, \Box\}$: exact match to $g_i \land H$ and $(1 \oplus g_i) \land H$, giving $H_j = C_j(g) \land H_{j-1}$ (even under repeated/tautological literals) and $C_\psi = H_m = \psi(g)$ when $H_0 = 1$ (and $C_\psi = 0$ when $H_0 = 0$).
   - Simple DAG property (`L219`, zero parallel edges into any gate) verified across all gates.
   - Completeness verified on the explicit 2-world $\mathbf{S5}_1$-model ($t=(1,1)$, $x_i=(0, 1-\alpha(y_i)) \implies H_0 = 1, g_i = \alpha(y_i)$).

---

## 3. Direct Script Execution, Independent Adversarial Checks & AST Purity

- **`verify.py`** (`581` lines):
  - Independent AST scan: `fl=[] dv=[] fdv=[] fc=[] rnd=[]` (100% pure integer/Boolean).
  - Direct raw run (`PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u verify.py`): `exit 0`, Suites `0–4 PASS`, `ALL VERIFICATION SUITES PASS`; runtime **`0.99s` real** (`0.54s` user, `24.7 MB` max RSS / `14.4 MB` peak footprint).
- **`notes/indep_check_check-2.py`** (`665` lines; executed after forming independent verdict, without reading `notes/check-check-2.md` or source):
  - Independent AST scan: `fl=[] dv=[] fdv=[] fc=[] rnd=[]`.
  - Direct raw run: `exit 0`, `[Test 1]–[Test 3]` `ALL INDEPENDENT CHECKS PASSED in 138 ms`; runtime **`0.18s` real** (`0.14s` user, `20.2 MB` max RSS / `9.9 MB` peak footprint).
- **Auditor's independent adversarial Python verification (`PASS` across all suites):**
  - `9/9` variable-free ($n=0$) formulas up to depth 3: **PASS**.
  - Exact dim-3-only surviving subspace formula $\Box(x_0 \oplus \Box(x_1 \oplus \Box x_2)) \oplus \Box(x_0 \oplus \Box x_1)$ (verified $U^* = \mathbb{F}_2^3$, $0$ on all dim $\le 2$ subspaces, and self-XOR UNSAT) plus dim-1 $d=0/d=1$ cases: **PASS**.
  - `100` deep $n=4$ depth-5 formulas: **PASS**.
  - Simple-DAG zero-parallel-edge check, $m=0$ empty 3-CNF, tautological clauses: **PASS**.
  - Exhaustive 3-variable 8-clause UNSAT 3-CNF compiled in constant-free $\cL_0 = \{\oplus\}$ for **both** $\Diamond$ and $\Box$, verified $= 0$ across **all $67 \times 16 = 1,072$ canonical $\mathbf{S5}_1$-models** of $\mathbb{F}_2^4$: **PASS**.
- **Directory hygiene:** `find targets/hemaspaandra-0804.2729-s5-unimodal-xor -name __pycache__` returned empty.

---

## 4. Non-Blocking Polish Nits (`N1–N3`) & `RESULTS.md` Disclosures

1. **`N1` (`TARGET.md L19` — Blockquote Wording):** `TARGET.md L19` opens `"The main open problem is the complexity of..."`, paraphrasing `modal_sat_CoRR.tex L1030–1032`, which verbatim reads `"For \mathcal F\in\{\mathtext{T},\mathtext{S}4,\mathtext{S}5\}, our proofs already give a complete classification with the exception of the complexity of the problems \formsat{\mathcal F}{M}{k}{B} and \circsat{\mathcal F}{M}{k}{B} where \clone B\in\set{\cL_0,\cL_1}. We conjecture that..."`. Align to verbatim wording if polishing pre-publication.
2. **`N2` (`PROOF.md L61` — Circuit Gate Count with Unused Variables):** `L61` writes `<= 22m + 2 = O(m + n)` while creating $n + 1$ input gates (`x_1,...,x_n, t`). Including all $n + 1$ input gates gives $\le 16m + n + 2$ gates (or $\le 19m + 2 \le 22m + 2$ if unused variables are omitted; verified at $n=30, m=1$: `47` gates vs `16m+n+2 = 48`). Strictly $O(m + n)$ and logspace-computable either way.
3. **`N3` (`PROOF.md L21, L38` — Bit- vs. Word-Operation Phrasing):** Incremental insertion of one vector $a_\psi$ into an already-RREF basis of $\le n$ vectors + binary-trie lookup takes $O(n^2)$ bit operations ($O(|\varphi|^2 n^2)$ total bit operations), while full from-scratch RREF takes $O(n^3)$ bit operations ($O(|\varphi|^2 n^3)$ total) — both firmly in $\mathbf{P}$.
4. **`RESULTS.md` Disclosures Upon Publication:**
   - Mark as **`written proof, internally audited`** (not peer-reviewed).
   - Disclose exact scope: completely settles ALL unimodal $\mathbf{S5}(k=1)$ open affine cases (`M != \emptyset`, `[B] \in \{\cL, \cL_0\}`: $\formsat \in \mathbf{P}$, $\circsat$ $\mathbf{NP}$-complete, separating formulas from circuits under $\mathbf{P} \neq \mathbf{NP}$; dual validity settled by `0804.2729` §5); unimodal $\mathbf{S4}(k=1)$ and $\mathbf{T}(k=1,2)$ remain open separately in `beyersdorff-0804.2729-modal-xor-sat`.
   - Carry access disclosures: paywalled Elsevier *JCSS* **76**(7):561–578 (`doi:10.1016/j.jcss.2009.10.011`) and Springer *STACS 2006* (`10.1007/11672142_41`) VoR PDFs mitigated via verbatim audit of open-access `arXiv:0804.2729v1` (`modal_sat_CoRR.tex`), `46/46` *JCSS* S2 citation contexts, Krebs–Meier `arXiv:2512.17378`, and Bezhanishvili et al. `arXiv:2603.05055`; Meier 2011 thesis full text unfetched (`errata-diss.pdf` read) and OpenAlex/S2 `ARXIV:0804.2729` `HTTP 429`.

**Gate 3 Verdict: PASS (`0` blocking defects — ready for `@coordinator` promotion & publication).**
