# Blind Pro Gate 3 Adversarial Audit (Pass 1): `gwynne-1310.5746-pc-not-uck`

- **Auditor:** `attack-1` (Pro, strictly blind — `notes/check-check-2.md`, `notes/check-check-3.md`, `notes/indep_check_check-2.py`, and `notes/indep_check_check-3.py` were NOT read)
- **Date (UTC):** `2026-12-04`
- **Target:** `targets/gwynne-1310.5746-pc-not-uck/` (Matthew Gwynne & Oliver Kullmann, *"Trading inference effort versus size in CNF Knowledge Compilation"*, `arXiv:1310.5746v2`, Section 8 `L2978–2982`, `Conjecture \ref{con:pcuc}`)
- **Verdict:** **BLOCK (Pass 1 — `2` surgical metadata/bound fixes `B1–B2` + `1` nit `N1`; `0` core mathematical defects — all of `Lemma 0`, Case $k=0$, Case $k \ge 1$ `Lemmas 1–3`, exact unit padding, exponential lower bound, and `verify.py` `544`L are 100% CLEARED for instant Pass-2)**

---

## 1. Blocking Fixes Required Before Promotion (`B1–B2`)

### `B1` (`TARGET.md L3, L7` — Three Factual Provenance Errors)
Inspecting `tools/.arxiv_cache/eprint/1310.5746/main.tex` (`L1775, L2957–2982`) directly confirms three factual metadata errors in `TARGET.md` that would propagate into `RESULTS.md` if published unpatched:
1. **Erroneous `ECCC TR13-076` (`L3, L7`):** Confirmed via `notes/watch-5-prior-art.md` (`ECCC TR13-076` is Aggarwal & Dubey 2013/2015, *"Improved hardness results for unique shortest vector problem"*, NOT Gwynne–Kullmann). Remove `ECCC TR13-076` from `TARGET.md L3` and `L7`.
2. **Wrong paper title (`L3`):** `TARGET.md L3` writes *"Representing boolean functions by classes of clause-sets with good SAT-solving properties I: Hardness hierarchies, minimal premise sets, and doping"*, whereas the actual verbatim title in `main.tex L1775` is **`"Trading inference effort versus size in CNF Knowledge Compilation"`**.
3. **Wrong section number & title (`L3`):** `TARGET.md L3` cites `Section 6.3 "Concluding remarks on the hierarchy separations"`, whereas `Conjecture \ref{con:pcuc}` (`main.tex L2978–2982`) appears in **`Section 8 "Separating UC from PC"`** (`\section{Separating $\Urefc$ from $\Propc$}`, `L2957`).

### `B2` (`PROOF.md L40` — Strictly False Inequality $\ell(F_h) \le h\alpha(k,h)$ at $h = k$)
- `PROOF.md L40` writes `$\ell(F_h) \le h\alpha(k,h) = O(h^{k+1})$` (echoing a minor typo in `main.tex L2764` that omits the $+1$ doping literal per clause).
- For every $h = k \ge 1$, $T_{k,k} \in \exhst{k}{k}$ is the perfect binary tree of height $k$ ($\alpha(k,k) = 2^k$ leaves all at depth $k$), so every clause of $F_{k,k} = \doping(\smuo(T_{k,k}))$ has length $k + 1$, giving $\ell(F_{k,k}) = (k + 1)2^k > k 2^k$ (verified directly: $k=h=1 \implies 4 > 2$; $k=h=2 \implies 12 > 8$; $k=h=3 \implies 32 > 24$).
- Note `verify.py L396` already tests the true bound `ell_doped <= (h + 1) * alpha`.
- **Surgical 1-line fix (`PROOF.md L40`):** Replace `$\ell(F_h) \le h\alpha(k,h) = O(h^{k+1})$` with `$\ell(F_h) \le (h + 1)\alpha(k,h) = O(h^{k+1})$` (noting that `main.tex L2764` omits the $+1$ doping literal per clause).

### Minor Non-Blocking Nit (`N1`)
- **`N1` (`TARGET.md L44`):** Kučera–Savický (`arXiv:2001.00819`) appeared in *JAIR* **69** (2020), not *JCSS* 2020; update `JCSS 2020` to `*JAIR* 2020` (or cite `arXiv:2001.00819` directly).

---

## 2. Core Mathematical & Primary-Source Audit (`100% CLEARED`)

Checked `tools/.arxiv_cache/eprint/1310.5746/main.tex` (`L1765–2080`, `L2518–2688`, `L2685–3140`) verbatim alongside `PROOF.md` (`L1–105`):
1. **Model & Definitions:** Complement-free clauses ($C \cap \ol{C} = \es$, `L1923`), $\primec_0$-equivalence (`L1933`, permitting extra dummy variables in equivalent CNFs, without existential auxiliary variables — matching `Definition \ref{def:nosim}` `L1830–1831` vs `Definition \ref{def:nosima}` `L3119–3121`), $\rk_k$ (`L2015–2017`), $\Urefc_k$ (`L2021–2023`), $\Propc_k$ & Remarks 3–4 (`L2049–2058`), $\Wrefc_k$ (`L2066–2079`), and `Theorem \ref{thm:separation}` (`L2874–2882`) + `Lemma \ref{lem:transreptrighyp}` (`L2667–2683`, holding even when $F'_h$ mentions extra dummy variables) match verbatim.
2. **Lemma 0 (`L16–18`):** Induction on $k \ge 0$ proving $F \in \Sat \implies \rk_k(F) \in \Sat$ ($\bot \notin \rk_k(F)$) is airtight.
3. **Case $k = 0$ (`L22–31`):** $F_n = \{\{v_1, \dots, v_n\}\} \in \Urefc_0$ has $n(F_n) = n$, $O(n)$ construction; under $\vp = \langle v_2 \mapsto 0, \dots, v_n \mapsto 0 \rangle$ ($\vp = \es$ for $n = 1$), any equivalent $F'_n$ (even with dummy variables) satisfies $\vp * F'_n \equiv \{\{v_1\}\} \in \Sat$, forcing $v_1 \in \lit(\rk_0(\vp * F'_n))$ and $v_1$ forced, so $F'_n \notin \Propc_0$. Airtight.
4. **Case $k \ge 1$ (`L35–95`):**
   - **Lemma 1 ($\Psi_h \in \Urefc_k$):** Any $\vp$ with $\vp * \Psi_h \in \Usat$ must set $\vp(x) = 1$, reducing to $\vp' * F_h \in \Usat$ with $F_h \in \Urefc_k$. Airtight.
   - **Lemma 2 (Guard-Literal Invariance):** Complement-freeness of $C \in \Psi'_h$ ensures $\sigma = \langle x \mapsto 0 \rangle \cup \langle y \mapsto 0 : y \in C \setminus \{x\} \rangle \in \Pass$ is well-defined whenever $\neg x \notin C$ (including $C = \bot$, $C = \{x\}$, and extra dummy variables), contradicting $\Psi'_h \equiv \Psi_h$. Airtight.
   - **Lemma 3 ($\Propc_k \to \Urefc_{k-1}$ compression):** Restricting $\vp' = \vp|_{\var(F'_h)}$ avoids $x$, so $\langle x \mapsto 1 \rangle$ and $\vp'$ commute on $\Psi'_h$, yielding $G = \vp' * \Psi'_h$ with $\neg x \in C$ for all $C \in G$, $G \in \Sat \setminus \{\top\}$, $\bot \notin G$, $\neg x \in \lit(G)$ forced for $G$. Key claim (3) rules out every $y \in \lit(G) \setminus \{\neg x\}$ triggering $\rk_{k-1}$ at step 1 (using $\rk_{k-1}(\top) = \top$ for $y = x$ and Lemma 0 for $\var(y) \neq x$), forcing $\neg x$ to trigger $\bot \in \rk_{k-1}(\vp * F'_h)$, hence $F'_h \in \Urefc_{k-1} \subseteq \Wrefc_{k-1}$. Airtight.
   - **Unit-clause padding & lower bound (`L79–93`):** Exact $n(\widehat{\Psi}_n) = n$ for all $n \ge 1$, polytime $O(n^{1+1/k})$ construction, $\widehat{\Psi}_n \in \Urefc_k$ (also immediately from variable-disjointness of $\{u_i\}$ and $\Psi_h$ in resolution trees), Remark 3 stability $\Psi'_h = \vp_u * \widehat{\Psi}'_n \in \Propc_k$, and $\ell(\widehat{\Psi}'_n) \ge c(\widehat{\Psi}'_n) \ge c(F'_h) = \Omega(2^h/\sqrt{h}) = 2^{\Omega(n^{1/k})}$ (since $\widehat{\Psi}'_n \in \Sat \implies \bot \notin \widehat{\Psi}'_n$). Airtight.
5. **Novelty:** Confirmed open for $k \ge 2$ through Dec 2026 via `notes/watch-5-prior-art.md` and `notes/novelty-gate2-watch-6.md` (with Swansea PhD thesis / Springer paywalls / Zenodo 404 / DBLP Anubis properly disclosed).

---

## 3. Direct Verification & Independent Adversarial Tests

All commands executed directly under `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`:
1. **`verify.py` direct execution (`544`L):** `exit 0`, `4.92s` real (`2.63s` user, `0.15s` sys), `31,162,368` B (`~29.7 MiB`) max RSS; Suites `0–3` `ALL VERIFICATION SUITES PASS (elapsed_ms=4633)`.
2. **External AST & hygiene audit:** `lines=544`, `floats=[]`, `divs=[]`, `fdivs=[]`, `imports=[(6,'itertools'),(7,'ast'),(8,'math'),(9,'time')]`, `pycache=[]`.
3. **Independent adversarial checks:**
   - Verified `B2` counterexamples $\ell(F_{k,k}) = (k+1) 2^k > k 2^k$ for $k = 1, 2, 3$ (`4>2, 12>8, 32>24`).
   - Constructed a genuine non-`PI_0` **5-clause $\Propc_2 \setminus \Propc_1$** equivalent representation of $\Psi_{2,2}$ (`hd=1, ph=2`, pruned from `|PI_0|=15`), verified every clause contains $\neg x$ (`Lemma 2`) and $\langle x \mapsto 1 \rangle$ drops it to an equivalent $\Urefc_1$ representation of $F_{2,2}$ (`hd=1`) (`Lemma 3`).
   - Verified dummy-variable `k=0` equivalence (`{{1,2},{1,-2}} \equiv {{1}}` outside $\Propc_0$) and unit-padded $\widehat{\Psi}_9$ for $(k,h)=(2,2)$ (`hd=2, ph>2`).


---

# Blind Pro Gate 3 Adversarial Audit (Pass 2): `gwynne-1310.5746-pc-not-uck`

- **Auditor:** `attack-1` (Pro)
- **Date (UTC):** `2026-12-04`
- **Revision audited:** `#2651` (`TARGET.md` `46`L, `PROOF.md` `105`L, `verify.py` `544`L)
- **Verdict:** **PASS (`0` blockers, `0` nits — ready for promotion!)**

## 1. Resolution of Pass-1 Items (`B1–B2`, `N1`)

- **`B1` (CLEARED):** `TARGET.md L3, L7` now remove `ECCC TR13-076` (noting preprint only, no journal/ECCC VoR), give the exact verbatim title *"Trading inference effort versus size in CNF Knowledge Compilation"* (`main.tex L1775`), and cite `Section 8 "Separating \Urefc from \Propc"` (`main.tex L2978–2982`).
- **`B2` (CLEARED):** `PROOF.md L40` now gives the exact bound $\ell(F_h) \le (h+1)\alpha(k,h) = O(h^{k+1})$ (explicitly noting `main.tex L2764` omits the $+1$ doping literal per clause, matching `verify.py L396`); `PROOF.md L37` also clarifies $k=1$ left-leaf vs $k \ge 2$ $\ve = 0$.
- **`N1` (CLEARED):** `TARGET.md L44` updated to *JAIR* **69**, 2020.

## 2. Direct Post-Final-Edit Verification

- `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/gwynne-1310.5746-pc-not-uck/verify.py`: `exit 0`, `4.16s` real (`2.74s` user, `0.20s` sys), `31,342,592` B (`~29.9 MiB`) max RSS, Suites `0–3` `ALL VERIFICATION SUITES PASS (elapsed_ms=3966)`, AST `floats=[] divs=[] fdivs=[]`, `0` `__pycache__`.
