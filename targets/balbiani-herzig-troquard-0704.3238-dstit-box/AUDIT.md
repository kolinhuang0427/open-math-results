# Blind Adversarial Audit Report: `balbiani-herzig-troquard-0704.3238-dstit-box`

- **Auditor:** `n2-audit-18` (temporary Neon blind auditor; `notes/` and prior board messages not consulted)
- **Date:** 2026-12-29
- **Verdict:** **PASS**
- **Summary:** Clean, elementary, and mathematically airtight negative resolution of the open question in Balbiani–Herzig–Troquard (`arXiv:0704.3238v1`, `STIT-lite.tex:1114–1115`). For every nonempty agent set $\mathsf{AGT}$ (finite, countably infinite, or uncountable; both $|\mathsf{AGT}| \ge 2$ and $|\mathsf{AGT}| = 1$), the shared-frame $\text{BT}+\text{AC}$ countermodels $\mathcal{M}_1, \mathcal{M}_2$ satisfy all BT+AC axioms (plus rootedness, historical connection, seriality, NCUH, and $|\mathit{Choice}_i^{w_0}| = 2$ for $|\mathsf{AGT}| \ge 2$), agree on every $\Box$-free formula $\varphi \in \mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ at $w_0/\hat{h}_0$ (even with arbitrary extra free propositional parameters $q_1, \ldots, q_m$), and disagree on $\Box p$ as well as on $[i\text{ cstit}]p$ for every $i \in \mathsf{AGT}$. Zero blocking defects found; five minor non-blocking nits and explicit non-claims are recorded below.

---

## 1. Audited Artifacts & SHA-256 Hashes

All target files were inspected read-only and left unmodified:

| File | SHA-256 | Notes |
| --- | --- | --- |
| `targets/balbiani-herzig-troquard-0704.3238-dstit-box/TARGET.md` | `111b0f6f7d9fb68f4cdbfb9f1422aa4b50d8e883c835ba375e5825bab473342f` | Audited in full (39 lines) |
| `targets/balbiani-herzig-troquard-0704.3238-dstit-box/PROOF.md` | `c6d1fd46c2d3cbdadc3cc926e029fa6249b18155d61fb49d1cd38b10087c3644` | Audited in full (135 lines); matches `TARGET.md:26` |
| `targets/balbiani-herzig-troquard-0704.3238-dstit-box/verify.py` | `4680d0ecb8cc62a610af128e95fbe71393a461ba7122cf43bc5d29912d53829e` | Audited in full (374 lines) & executed; matches `TARGET.md:27` |
| `tools/.arxiv_cache/eprint/0704.3238v1.src` | `fffdd3d7a25d42bdaf5f234c0586353ea7e42ae3a7373e37cb07c7a8e01c66e5` | Primary arXiv source tarball (`2007-04-24`, identical to `0704.3238.src`) |
| `STIT-lite.tex` (extracted from `0704.3238v1.src`, 1452 lines) | `be4a6f1c1422daaa82033360473d4fa8842e50942d2a04a11eb69557c1941ebe` | Read in full (including annex) |
| `notes/check-2.md` | `5a7026e53aa7a166451de89ecbddbd8ca1ea08558fc1ce57d4f5c8739e7d095f` | **Not read** (blind audit) |
| `notes/novelty-g2-watch-4.md` | `1772146edd56334541951aa3f09920d7fb9427be74a04931b6644d3d03552bfc` | **Not read** (blind audit) |
| `/Users/kolin/.gemini/antigravity/brain/5ef51ae5-65b2-486f-acb9-1ef2605aa7d3/scratch/clean_audit_dstit.py` | `2ca69cba23e51c42a763c1366d08337330f98152d34e8560a345ed79c54c955a` | Independent clean-room audit script |

---

## 2. Primary-Source Statement Fidelity

- **Verbatim quote (`STIT-lite.tex:1114–1115`, Section `Conclusion`):**
  > *"We do not know whether the redundancy of historic necessity that we have established for the CSTIT in Section \ref{sec:unsettling} transfers to the deliberative STIT."*
  - Exact verbatim match with `TARGET.md:14` and `PROOF.md:13` (expanding `\CSTIT` $\to$ `CSTIT` and `\STIT` $\to$ `STIT`).
  - Context in Section 4 (`\label{sec:unsettling}`, `STIT-lite.tex:680–781`, *"Historic necessity is superfluous in presence of two agents or more"*): shows that for $|\mathsf{AGT}| \ge 2$, $\Box\varphi$ can be treated as an abbreviation of $[1][0]\varphi$ (`Def(□)`, `L694–696`) and thus eliminated from $\mathcal{L}_{\mathsf{CSTIT}}^{\mathsf{AGT}}$ and its axiomatization. The target's explicit-undefinability formulation (no $\delta \in \mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ with $\models_{\text{BT}+\text{AC}} \Box p \leftrightarrow \delta$, hence no defining schema $\Box\varphi \leftrightarrow \delta(\varphi)$) directly matches the paper's exact notion of redundancy.
- **Definitions & semantics (`STIT-lite.tex:288–411`):**
  - Countably infinite $\mathsf{ATM}$, countable initial subset $\mathsf{AGT} \subseteq \mathbb{N}$ (note `PROOF.md` covers *every* nonempty $\mathsf{AGT}$, strictly subsuming the paper's setting; $\mathsf{AGT} = \emptyset$ has no agency operators and is properly excluded).
  - $\mathcal{L}_{\mathsf{DSTIT}}^{\mathsf{AGT}}$: $p \mid \neg\varphi \mid (\varphi \land \varphi) \mid [i\text{ dstit}:\varphi] \mid \Box\varphi$ (no temporal or group operators; `PROOF.md` writes $[i\text{ dstit}]\varphi$).
  - BT structure $\langle W, < \rangle$ (nonempty, tree-like strict partial order), histories $\mathit{Hist}$ (maximal chains), $H_w$, $\mathit{Choice}_i^w$ (nonempty partition of $H_w$ into nonempty cells satisfying superadditivity), and history-dependent valuation $V : \mathsf{ATM} \to 2^{W \times \mathit{Hist}}$ all match `STIT-lite.tex:339–368` verbatim.
  - Truth clauses for $p, \neg, \land, \Box, [i\text{ cstit}], [i\text{ dstit}]$ match `STIT-lite.tex:379–392` verbatim.
- **Age & citation metadata:** `arXiv:0704.3238v1` submitted `2007-04-24` (19.68 yrs $\approx$ 19.7 yrs as of 2026-12-28; 13 pages excluding annex). Crossref confirms *Journal of Philosophical Logic* **37**(4):387–406 (`doi:10.1007/s10992-007-9078-7`), published online `2008-02-12`, print `2008-08` (see Nit N3).

---

## 3. Independent Mathematical Audit

- **BT structure & histories (`PROOF.md:53–59, 78`):**
  - $W = \{w_0\} \cup (H \times \mathbb{Z}_{\ge 1})$ with $w_0 < (h, t)$ and $(h, t) < (h', t') \iff (h = h' \land t < t')$ is irreflexive, transitive, rooted (hence historically connected), serial (no maximal moments), and tree-like (predecessors of $(h, t')$ are the finite chain $\{w_0\} \cup \{(h, t) : 1 \le t < t'\}$).
  - Since $H$ is nonempty, every maximal chain contains $w_0$ and at least one $(h, t_0)$, forcing all elements $> w_0$ to share the same $h$; thus $\mathit{Hist} = \{\hat{h} : h \in H\}$ with $\hat{h} = \hat{h}' \iff h = h'$, $H_{w_0} = \mathit{Hist}$, and $H_{(h,t)} = \{\hat{h}\}$. Distinct histories intersect only at $\{w_0\}$, so NCUH holds vacuously at every moment. **Airtight.**
- **Choice function & superadditivity (`PROOF.md:61–68, 78`):**
  - Case 1 ($|\mathsf{AGT}| \ge 2$): for each $i$, $C_{i,0}$ and $C_{i,1}$ are disjoint, each of size $\ge 2$ (hence nonempty and distinct), covering $\mathit{Hist}$. Given any strategy profile $s_{w_0}$ with $s_{w_0}(i) \in \{C_{i,0}, C_{i,1}\}$, each $b_i \in \{0,1\}$ with $s_{w_0}(i) = C_{i,b_i}$ is uniquely determined, and $h^*(i) := b_i$ defines $h^* \in H$ without Axiom of Choice (by ZF Separation/Replacement) with $\hat{h}^* \in \bigcap_{i \in \mathsf{AGT}} s_{w_0}(i)$. At $(h, t)$, $\mathit{Choice}_i^{(h,t)} = \{\{\hat{h}\}\}$ is trivially valid.
  - Case 2 ($|\mathsf{AGT}| = 1$, say $\{0\}$): $H = \{0, 1\}$, $\mathit{Choice}_0^{w_0} = \{\mathit{Hist}\}$ is a nonempty singleton partition into a 2-element cell; superadditivity is trivial. **Airtight.**
- **Lemma 1 (`PROOF.md:84–107`):**
  - $E_1, E_0$ are nonempty (e.g., $h_0 \equiv 0$ in $E_1$; $h_1(0) = 1$, $h_1(r) = 0$ for $r \neq 0$ in $E_0$ since $1 \neq 0$; in Case 2, $\hat{0} \in E_1, \hat{1} \in E_0$) and partition $\mathit{Hist}$, so $\{\emptyset, E_0, E_1, \mathit{Hist}\}$ is a 4-element Boolean algebra.
  - None of the modal operators shift the moment $w_0$, so $\llbracket \varphi \rrbracket_k$ depends only on $w_0$-truth.
  - Structural induction on $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$: atoms $p$ ($E_1$ vs $\mathit{Hist}$, $\operatorname{val}=1$) and $q \neq p$ ($\emptyset$ vs $\emptyset$, $\operatorname{val}=0$), negation (swaps $\emptyset \leftrightarrow \mathit{Hist}$ and $E_0 \leftrightarrow E_1$), and conjunction (closure under $\cap$ plus $\hat{h}_0$-membership for fixed $\hat{h}_0 \in E_1$) are all exact.
  - For $[i\text{ dstit}]\varphi$: on $\emptyset$ no nonempty cell is contained in $\emptyset$; on $\mathit{Hist}$ the historic-contingency clause $\exists \hat{h}'' \in H_{w_0}$ outside $\llbracket \varphi \rrbracket_k$ fails. On $S \in \{E_0, E_1\}$ in $\mathcal{M}_1$, for any $\hat{h} \in \mathit{Hist}$: in Case 1, picking $j \in \{0,1\} \setminus \{i\}$ and flipping $h(j)$ stays in $\mathit{Choice}_i^{w_0}(\hat{h})$ while flipping the truth of $h(0) = h(1)$, so $\mathit{Choice}_i^{w_0}(\hat{h})$ intersects both $E_0$ and $E_1$ and cannot lie in $S$; in Case 2, $\mathit{Choice}_0^{w_0}(\hat{h}) = \{\hat{0}, \hat{1}\}$ meets both $E_0$ and $E_1$. Thus $\llbracket [i\text{ dstit}]\varphi \rrbracket_1 = \llbracket [i\text{ dstit}]\varphi \rrbracket_2 = \emptyset$. **Airtight.**
- **Theorem 1 (`PROOF.md:109–122`):**
  - Immediate from Lemma 1 evaluated at $\hat{h}_0 \in E_1$: $\mathcal{M}_1, w_0/\hat{h}_0$ and $\mathcal{M}_2, w_0/\hat{h}_0$ satisfy identical $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ formulas, while $\mathcal{M}_1, w_0/\hat{h}_0 \not\models \Box p$ (witnessed by $\hat{h}_1 \in E_0$) and $\mathcal{M}_2, w_0/\hat{h}_0 \models \Box p$, and likewise $\mathcal{M}_1, w_0/\hat{h}_0 \not\models [i\text{ cstit}]p$ (witnessed by the flipped $\hat{h}' \in \mathit{Choice}_i^{w_0}(\hat{h}_0) \cap E_0$) whereas $\mathcal{M}_2, w_0/\hat{h}_0 \models [i\text{ cstit}]p$.
  - Extra free propositional parameters $q_1, \ldots, q_m$ are universally quantified in $\models_{\text{BT}+\text{AC}} \Box p \leftrightarrow \delta(p, q_1, \ldots, q_m)$, so evaluating $V_1(q_r) = V_2(q_r) = \emptyset$ validly refutes them as well. **Airtight.**

---

## 4. Blocking Defects & Non-Blocking Nits

### Blocking Defects
None.

### Non-Blocking Nits
- **N1 (Variant note "finite frame", `PROOF.md:75`):** Setting $H := \{0,1\}^2$ makes $\mathit{Hist}$ (4 histories) and the root slice finite, not the full frame $\langle W, <, \mathit{Choice} \rangle$, since $W = \{w_0\} \cup (H \times \mathbb{Z}_{\ge 1})$ remains countably infinite. To obtain a finite frame ($|W| = 5$), also replace $\mathbb{Z}_{\ge 1}$ with $\{1\}$ (giving a valid, non-serial BT+AC frame). *(Does not affect the main construction or proof.)*
- **N2 (S5-modality remark qualification, `PROOF.md:124`, `TARGET.md:23`):** The alternative S5 modality $\Box'$ induced by $\{E_1, E_0\}$ is an *abstract* S5 modality—it violates Xu's inclusion axiom $(\Box \to i)$ ($\mathcal{M}_1, w_0/\hat{h}_0 \models \Box' p$ while $\not\models [i\text{ cstit}]p$) and $[0\text{ dstit}]'$ disagrees with $[0\text{ dstit}]$ outside $\{\emptyset, E_0, E_1, \mathit{Hist}\}$ (e.g., on $S = C_{0,0} \cup E_1 = \{(0,0),(0,1),(1,1)\}$ for $n = 2$, $[0\text{ dstit}](S) = C_{0,0}$ whereas $[0\text{ dstit}]'(S) = \{(0,1)\}$). The remark is strictly true as written (it states "among S5 modalities" and restricts to $\{\emptyset, E_0, E_1, \mathit{Hist}\}$), though mentioning the $(\Box \to i)$ failure prevents misreading $\Box'$ as a BT+AC historic necessity operator.
- **N3 (Publication date & notation, `TARGET.md:8, 12`, `PROOF.md:3`):** Crossref lists `published-online: 2008-02-12` and `published-print: 2008-08` for *JPL* **37**(4):387–406; `TARGET.md:8` says `Feb 2008` without specifying online vs. print (August 2008). The exact TeX source line citation is `STIT-lite.tex:1114–1115`.
- **N4 (`verify.py` `(GPerm_1)` coverage, `PROOF.md:132`, `verify.py:198–200`):** `verify.py:198–200` checks only the single instance $(l, m, n) = (0, 1, 1)$ of $(\text{GPerm}_1)$ ($\langle 0 \rangle \langle 1 \rangle \varphi \to \langle 1 \rangle \langle 0 \rangle \varphi$) rather than all $2^3 = 8$ triples $(l, m, n) \in \{0,1\}^3$ of `STIT-lite.tex:701–703`, and encodes only the root-moment slice $H_{w_0}$ (sufficient because modalities do not shift moments). Our clean-room script verified all $128$ instances on $\mathcal{F}_2$ and all $6{,}912$ instances of $(\text{GPerm}_2)$ on $\mathcal{F}_3$, plus the truncated BT tree axioms.
- **N5 (Single-agent choice count & dedicated non-claims subsection, `PROOF.md:77–78`):** Case 2 ($|\mathsf{AGT}| = 1$) uses a singleton partition $|\mathit{Choice}_0^{w_0}| = 1$ (valid under `STIT-lite.tex:360`, and accurately scoped in `PROOF.md:20` to $|\mathsf{AGT}| \ge 2$; if $|\mathit{Choice}_0^{w_0}| = 2$ is also desired for $n = 1$, $H = \{0,1\}^2$ with $\mathit{Choice}_0^{w_0} = \{\{00,01\},\{10,11\}\}$ and $E_1 = \{00,10\}$ works immediately). Also, `PROOF.md` does not include a dedicated non-claims subsection (see Section 6 below).

---

## 5. Independent Verification & Verbatim Command Output

### 5.1 Repository Verification Script
- **Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/balbiani-herzig-troquard-0704.3238-dstit-box/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  ALL_CHECKS_PASSED AST_NODES=2748 AGENTS_TESTED=1,2,3,4 FORMULAS_N2_PQ=182 FORMULAS_N3_PQ=254 FORMULAS_N2_P3=1805
  ```
  *(Matches `TARGET.md:25` verbatim. Also independently confirmed the exact duplicate-free formula counts: $2 + 10 + 170 = 182$ for $n=2$ on $\{p,q\}$ depth $\le 2$; $2 + 12 + 240 = 254$ for $n=3$ on $\{p,q\}$ depth $\le 2$; $1 + 4 + 36 + 1764 = 1805$ for $n=2$ on $\{p\}$ depth $\le 3$.)*

### 5.2 Clean-Room Adversarial Checks
- **Script:** `/Users/kolin/.gemini/antigravity/brain/5ef51ae5-65b2-486f-acb9-1ef2605aa7d3/scratch/clean_audit_dstit.py` (zero code reuse; checks truncated BT structure axioms, maximal chains, and NCUH for $n = 1, 2, 3$ with $T = 3$; equivalence relations and General Permutation Property from `STIT-lite.tex:818–824` for $n = 2, 3$; all $16 \times 8 = 128$ instances of $(\text{GPerm}_1)$ on $\mathcal{F}_2$ and all $256 \times 27 = 6{,}912$ instances of $(\text{GPerm}_2)$ on $\mathcal{F}_3$; closure of $\{\emptyset, E_0, E_1, H\}$ under $\Box'$ and non-agreement on $C_{0,0} \cup E_1$; 2-choice single-agent variant; and 1,200 random formulas of depth up to 10 over $\{p, q_1, q_2\}$ across $n = 1, 2, 3, 4$).
- **Command:**
  ```bash
  .venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/5ef51ae5-65b2-486f-acb9-1ef2605aa7d3/scratch/clean_audit_dstit.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  CLEAN_ROOM_DSTIT=PASS BT=[(7, 2), (13, 4), (25, 8)] GPERM_N2=128 GPERM_N3=6912 RAND_DEEP=1200
  ```

---

## 6. Non-Claims & Scope Disclosures

1. **Explicit definability only (not existential/second-order or Tseitin equisatisfiability):** Theorem 1 rules out $\models_{\text{BT}+\text{AC}} \Box p \leftrightarrow \delta(p, q_1, \ldots, q_m)$ (free parameters, universally quantified). It does *not* claim existential/projective undefinability $\exists q_1 \cdots q_m\,\delta(p, \vec{q})$ (indeed $\exists q\,[0\text{ dstit}](p \land q)$ separates $\mathcal{M}_1$ and $\mathcal{M}_2$ at $w_0/\hat{h}_0$) or absence of validity-preserving/equisatisfiable syntactic translations between $\mathcal{L}_{\mathsf{DSTIT}}$ and $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$.
2. **Atemporal individual $\mathcal{L}_{\mathsf{DSTIT}}^{\mathsf{AGT}}$ only:** Extensions with temporal operators (e.g., $X, F, G$) or group-agency operators $[G\text{ dstit}]$ ($|G| \ge 2$; note $[\{0,1\}\text{ dstit}]p$ separates $\mathcal{M}_1$ and $\mathcal{M}_2$) are outside the language of `arXiv:0704.3238v1` and not addressed.
3. **Full implicit (Beth) definability, axiomatization, and complexity of $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$:** The remark at `PROOF.md:124` concerns only an abstract S5 modality $\Box'$ on $\{\emptyset, E_0, E_1, \mathit{Hist}\}$ in $\mathcal{M}_1$ (violating $\Box' \to [i\text{ cstit}]$); no full Beth-definability theorem, axiomatization of the $\Box$-free fragment $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$, or satisfiability complexity bound for $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ is claimed.
4. **Empty agent set / empty atom set:** $\mathsf{AGT} = \emptyset$ and $\mathsf{ATM} = \emptyset$ are excluded.
5. **Paywalled *JPL* 2008 full text & external novelty:** This audit verified `arXiv:0704.3238v1` verbatim and did not inspect the paywalled *JPL* 2008 PDF or `notes/novelty-g2-watch-4.md`; external literature novelty verification rests with Gate 2.
