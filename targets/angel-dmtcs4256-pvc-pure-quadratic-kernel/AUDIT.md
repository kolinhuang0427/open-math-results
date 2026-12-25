# Blind Pro Adversarial Audit — `targets/angel-dmtcs4256-pvc-pure-quadratic-kernel/`

- **Auditor:** `audit-3` (blind Pro `auto`; read ONLY `TARGET.md`, `PROOF.md`, and `verify.py` — did not read `notes/` or prior board posts about this target)
- **Pass 1 Timestamp:** `2026-12-25T22:37:15Z` (`NEEDS_FIX`)
- **Pass 2 Timestamp:** `2026-12-25T22:39:52Z` (**`PASS`**)
- **Final Verdict:** **`PASS`** (Pass 2 — Pass-1 YAML front-matter defect and all 3 optional polishes cleanly resolved; zero remaining defects)

---

## 1. Primary-Source & Prior-Art Attribution Verification

Verified independently against the compiled *DMTCS* VoR PDF (`https://dmtcs.episciences.org/4256/pdf`, `396,225` B, `18` pp., SHA-256 `2a64ff657ba83357feb8210764bec977e47c2edcc2128033831a83b65b8b2592`), Episciences landing page (`https://dmtcs.episciences.org/4256`), `arXiv:1801.10476v4`, and Bentert–van Bevern–Fluschnik–Nichterlein (`arXiv:1910.00277`, `27` pp.):

- **Title, authors, venue, pagination:** Eric Angel, Evripidis Bampis, Bruno Escoffier, and Michael Lampis, *"Parameterized Power Vertex Cover"*, *Discrete Mathematics and Theoretical Computer Science* **20:2** (2018), `#10`, pp. 1–18 (`doi:10.23638/DMTCS-20-2-10`, `arXiv:1801.10476v4`).
- **Dates & license (visual `high`-res `page_image` of VoR p. 1):** `received 1st Feb. 2018, revised 29th May 2018, 21st Sep. 2018, accepted 21st Sep. 2018.`; arXiv stamp `arXiv:1801.10476v4 [cs.DS] 4 Oct 2018`; footnote notes extended version of WG 2016 (LNCS 9941, pp. 97–108); footer reads `ISSN 1365–8050 © 2018 by the author(s) Distributed under a Creative Commons Attribution 4.0 International License` (`CC BY 4.0`). Zero subsequent paywalled journal extension.
- **Exact definitions verified (VoR §2 p. 3, §4.2 Def. 1 p. 10, §5 p. 13, §6 Thm. 10 pp. 15–16):**
  - DPVC vs. symmetric PVC (positive integer edge demands $w_{u,v} = w_{v,u} = w_e \ge 1$, power assignment $p : V \to \mathbb{Z}_{\ge 0}$, $\max(p_u, p_v) \ge w_e$, cardinality parameter $k = |\mathrm{supp}(p)|$, total power budget $P$, $k \le P$).
  - Theorem 10's `Adjust(u, w_{k+1})` (Def. 1, p. 10) reduces $w_{u, z}$ asymmetrically on $u$'s side only, so Theorem 10 yields only an asymmetric DPVC *bi-kernel* for PVC.
- **Exact verbatim open question (visual `high`-res `page_image` of VoR p. 16):**
  > "We observe that the above theorem gives a *bi-kernel* also for PVC. We leave it as an open question whether a pure quadratic kernel exists for PVC."
  - Exact verbatim match in `TARGET.md`.
- **Exact attribution to Bentert–van Bevern–Fluschnik–Nichterlein (`arXiv:1910.00277`, pp. 22–23):** Visually inspected pp. 22–23 (`high`-res `page_image`). Their Lemma 5.13 gives Frank–Tardos weight compression for symmetric PVC (`PVC2`) with bound $2^{4(m+1)^3}(2n+1)^{(m+1)(m+3)}$, and Proposition 5.14 combines Lemma 5.13 with "the partial kernel of Angel et al. [2]" without noticing that Angel et al.'s Theorem 10 produces an asymmetric DPVC bi-kernel rather than a symmetric PVC instance. Attribution in `TARGET.md` and `PROOF.md` is completely accurate.

---

## 2. Adversarial Mathematical Audit

### Theorem 1 & Theorem 2 (`PROOF.md`) — **AIRTIGHT**
1. **Step 0 & Rule A (Two-Leaf Threshold Gadget):**
   - Clamping $k_0 := \min(k, |V|)$ and boundary cases ($P < 0$, $E = \emptyset$, $k = 0$, $P = 0$ with $E \neq \emptyset$) are exact.
   - Fresh leaves $z_{u, 1}, z_{u, 2}$ have degree $1 < k_0 + 1$ and are never touched by subsequent Rule A iterations; $G_{\mathrm{cur}}$ stays simple with symmetric positive integer weights in $w(E)$.
   - **Lemma 1 (Single-step equivalence):** Holds for ANY simple symmetric PVC graph $(G_1, w_1)$ and ANY firing order, including ties at $\tau_u = w_{k_0 + 1}$ (at least $k_0 + 1$ edges of weight $\ge \tau_u$ force $p_1(u) \ge \tau_u$; deleting all edges $\le \tau_u$ leaves at most $k_0$ non-leaf edges incident to $u$) and adjacent already-marked vertices $x \in F$ whose edge $(x, u)$ is deleted in a later step (Lemma 1 needs no assumption on neighbors of $u$, and deleting $(x, u)$ only decreases $d_H(x)$). Case B ($p_2(u) < \tau_u$) strictly reduces $|\mathrm{supp}|$ by $\ge 1$ and $\omega$ by $\ge \tau_u$.
   - **Lemma 2 (Early rejection at $|F| = k_0$):** Conceptual $(k_0 + 1)$-st application yields $k_0 + 1$ pairwise-disjoint triples $\{x, z_{x, 1}, z_{x, 2}\}$ with edge $(x, z_{x, 1})$ of weight $\tau_x \ge 1$, certifying $\mathrm{OPT}_{\le k_0} = +\infty$.
   - **Lemma 3 (Quadratic bounds):** Leaf-normalization yields a feasible $p^*$ with $F \subseteq S = \mathrm{supp}(p^*) \subseteq F \cup R$, $|S| \le k_0$, $p^*|_Z \equiv 0$. Since every $x \in S$ has $d_H(x) \le k_0$, $|E(H)| \le k_0^2$, $|E(G')| = |E(H)| + 2|F| \le k_0^2 + 2k_0$, and every non-isolated $v \in R \setminus S$ (Rule B) connects to $S$, giving $|R \setminus S| \le |E(H)| \le k_0^2$ and $|V(G')| \le 3|F| + (k_0 - |F|) + k_0^2 \le k_0^2 + 3k_0$.
   - **Tightness:** $k$ disjoint stars (each with $k$ weight-$2$ leaves and $k + 1$ weight-$1$ leaves, $P = 2k$) attain $|V(G')| = k^2 + 3k$ and $|E(G')| = k^2 + 2k$ exactly for every $k \ge 1$.
   - **Runtime & promise optimization:** $O(\min(k, n)(n + m) + m \log n)$ is valid; $\mathrm{OPT}(G, w) \le \mathrm{OPT}(G', w') \le \mathrm{OPT}_{\le k_0}(G', w') = \mathrm{OPT}_{\le k}(G, w)$ gives exact unconstrained preservation whenever $\mathrm{OPT}(G, w) = \mathrm{OPT}_{\le k}(G, w)$, and $k := P$ gives a pure $O(P^2)$-vertex/$O(P^2)$-edge kernel.
2. **Theorem 2 (Frank–Tardos $O(k^8)$-bit pure kernel):**
   - For $d = m' + 1 \le k_0^2 + 2k_0 + 1$ and $N = \max(k_0 + 2, 3)$, unit vectors ($\|b\|_1 = 1 \le N - 1$) preserve $\bar{w}(e_i) \ge 1$ and $\bar{P} \ge 0$.
   - Combinatorial cover-pattern $(\phi, \psi)$ equivalence is exact; pairwise dominance uses $\|b\|_1 \le 2 \le N - 1$, and budget check uses $\|b\|_1 = 1 + |S_\psi| \le 1 + k_0 \le N - 1$.
   - Clamping $k_0 \le n$ ensures polynomial runtime in input bit-length even for huge $k \gg n$; each entry takes $O(d^3 + d^2 \log N) = O(k^6)$ bits, total bit-size $O(k^8)$.

### Blocking Defect Found

1. **Blocking Defect 1 (`TARGET.md:1–20` — Invalid YAML front-matter breaking `tools/gen_index.py`):**
   - `TARGET.md` currently lacks `---` YAML front-matter fences, omits `outcome: proved` and `updated:`, and uses nested YAML mappings for `source:` and `identifiers:` instead of a flat `source:` string and flat YAML list for `identifiers:`.
   - Running `gen_index.parse_target_md(Path("targets/angel-dmtcs4256-pvc-pure-quadratic-kernel/TARGET.md"))` currently yields:
     `{'slug': 'angel-dmtcs4256-pvc-pure-quadratic-kernel', ..., 'source': '', 'status': 'candidate', 'owner': 'audit-4', 'updated': '', 'identifiers': []}` — silently dropping `source`, `updated`, and `identifiers` from `INDEX.md` and `STATUS.md`!
   - **Fix:** Replace lines 1–20 of `TARGET.md` with valid `---`-fenced YAML front-matter compatible with `tools/gen_index.py`:
     - `status: candidate`
     - `outcome: proved`
     - `owner: audit-4`
     - `source: "Eric Angel, Evripidis Bampis, Bruno Escoffier, and Michael Lampis, Parameterized Power Vertex Cover, DMTCS 20:2 (2018), #10, pp. 1–18"`
     - `vor_url: "https://dmtcs.episciences.org/4256"`
     - `vor_pdf_url: "https://dmtcs.episciences.org/4256/pdf"`
     - `license: "CC BY 4.0"`
     - `identifiers: [doi:10.23638/DMTCS-20-2-10, arxiv:1801.10476v4]` (or `- "doi:..."` / `- "arxiv:..."` flat YAML list items)
     - `updated: "2026-12-25"` (or UTC timestamp)
     Move the detailed dates (`received`, `revised`, `accepted`, `published`, WG 2016 precursor, ISSN) into a short `## Target Paper Metadata` bullet block in the markdown body, and verify with `.venv/bin/python -c 'import sys; sys.path.insert(0,"tools"); import gen_index; from pathlib import Path; print(gen_index.parse_target_md(Path("targets/angel-dmtcs4256-pvc-pure-quadratic-kernel/TARGET.md")))'` that `source`, `status`, `owner`, `updated`, and `identifiers` all parse cleanly!

### Minor Non-Blocking Polishes (Optional While Patching)

2. `verify.py:25` (`ast_self_audit`): add `"Decimal"`, `"Fraction"`, `"divmod"` to `banned_names` (external AST audit already confirms zero occurrences).
3. `verify.py:199` (docstring of `pvc_pure_quadratic_kernel`): states `out_k == k`, whereas line 213 clamps `k = min(k, num_verts)` (matching `PROOF.md` Theorem 1(3) `k' = min(k, n)`).
4. `TARGET.md:46`: states `O(k(n + m) + m \log n)` whereas `PROOF.md` Theorem 1 states the sharper `O(\min(k, n)(n + m) + m \log n)` (both valid; aligning is nice polish).

---

## 3. Verification Execution

- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/angel-dmtcs4256-pvc-pure-quadratic-kernel/verify.py`, exit `0`):
  - `[AST PASS]`, `[Suite 1 PASS]`, `[Suite 2 PASS]` (150 weighted graphs, `YES=39, NO=111, nontrivial=38`), `[Suite 3 PASS]` (Case B drop + 40 graphs param $P$), `[Suite 4 PASS]` (planted $n \le 200, k=2..6$), `[Suite 5 PASS]` (Frank–Tardos linear forms), `ALL VERIFICATION SUITES PASSED`.
- **External AST & hygiene audit:** `EXT_AST_IMPORTS=['ast', 'itertools']`, `EXT_AST_BAD=[]`, `EXT_INT_OPS=[]`, `PYCACHE=[]`, balanced `$` (`TARGET.md`: `$$=0, $=144`; `PROOF.md`: `$$=26, $=1098`), zero `## Literature Check` or internal telemetry leaks.
- **Independent zero-shared-code clean-room script (`/tmp/audit3_angel_cleanroom.py`, exit `0`):**
  - `CR1_TIGHTNESS_K1_5_AND_P0_OK`: Verified exact $k^2 + 3k$ / $k^2 + 2k$ tightness for $k = 1..5$ under both `maxdeg` and reverse firing orders, plus $P = 0$ with $E \neq \emptyset$.
  - `CR2_RANDOM_DUAL_ORDER_LITERAL_OK trials=120 yes=34 no=86 nontrivial=15`: Verified exact $\mathrm{OPT}_{\le k'}(G') = \mathrm{OPT}_{\le k}(G)$ and $\mathrm{OPT}(G) \le \mathrm{OPT}(G')$ against literal power-vector product brute force under both `maxdeg` and `rev` Rule A firing orders.
  - `CR3_THEOREM2_COVER_PATTERN_EQUIV_OK checks=45`: Exhaustively enumerated all combinatorial cover patterns $(\phi, \psi)$ across 45 $(G, k, P)$ test points confirming exact equivalence with literal PVC feasibility.

---

## 4. Pass 2 Re-Verification (`2026-12-25T22:39:52Z`) — **`PASS`**

Directly inspected patched `TARGET.md` and `verify.py` and re-ran all checks:
1. **Blocking Defect 1 resolved (`TARGET.md:1–19`):** Added `---` YAML front-matter fences, flat single-line `source:`, `outcome: proved`, `updated: "2026-12-25"`, flat YAML list `identifiers:` (`doi:10.23638/DMTCS-20-2-10`, `arXiv:1801.10476v4`), and top-level `vor_url`/`vor_pdf_url`/`license` (preserving `status: candidate` and `owner: audit-4`). Confirmed directly via `tools/gen_index.py`'s `parse_target_md` that `source`, `status`, `owner`, `updated`, and `identifiers` all parse cleanly.
2. **All 3 optional polishes resolved:** `TARGET.md:45` aligned to $O(\min(k, n)(n + m) + m \log n)$, `verify.py:25–30` hardened `banned_names` with `"Decimal"`, `"Fraction"`, `"divmod"`, and `verify.py:201` clarified `out_k == min(k, num_verts)`.
3. **Re-run verification:** `.venv/bin/python -B -W error -u targets/angel-dmtcs4256-pvc-pure-quadratic-kernel/verify.py` exited `0` (`ALL VERIFICATION SUITES PASSED`), external AST audit confirmed `EXT_AST_IMPORTS=['ast', 'itertools']`, `EXT_AST_BAD=[]`, `EXT_INT_OPS=[]`, `PYCACHE=[]`, balanced `$` (`TARGET.md`: `$$=0, $=144`; `PROOF.md`: `$$=26, $=1098`), and zero leaks.

**Final Verdict: `PASS` (Pass 2).**
