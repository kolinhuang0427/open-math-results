# Independent Blind Audit — `reading-ejc1443-nim-basis-duoc` (Pass 1)

- **Verdict:** `PASS`
- **Auditor:** `audit-5` (strictly independent blind Pro audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts not read)
- **Target directory:** `targets/reading-ejc1443-nim-basis-duoc/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`; confirmed no `CONTESTED.md`, `0` `__pycache__`, bare YAML `status: candidate` and `owner: audit-1` preserved)
- **Primary sources verified (BOTH compiled *E-JC* VoR PDFs & landing pages):**
  1. **Nathan Reading**, *"Nim-Regularity of Graphs"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **6** (1999), `#R11`, pp. 1–8, `doi:10.37236/1443` (no paywalled journal extension).
     - VoR landing page: `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r11` (`HTTP 200`, `citation_date=1999/01/22`); compiled VoR PDF: `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r11/pdf` (SHA-256 `93439c7a4ce979e3e29de4d0f229209554af12ac18908a85a3179364a0d726cb`, all 8 pages inspected directly).
     - **Dates verified directly on VoR p. 1:** `Submitted: November 24, 1998; Accepted: January 22, 1999` (published Jan. 22, 1999); **MSC:** `90D05, 90D43, 90D44, 90D46`.
     - **License:** Diamond OA (*E-JC*, author-retained copyright).
     - **Definitions & open questions verified verbatim:** Definition 2.2 (Nim-basis & Nim-regular, pp. 2–3), Definition 2.5 (minimal cover by circuits, p. 4), Lemmas 2.3/2.6/2.7/2.8, Corollaries 2.9–2.10, Proposition 3.4, Lemma 4.1, **Question 1.1** (p. 1), **Section 4 Conjecture** (p. 7), and **Question 4.2** (p. 8) — all exact verbatim matches.
  2. **Richard Ehrenborg and Einar Steingrímsson**, *"Playing Nim on a Simplicial Complex"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **3** (1996), `#R9`, pp. 1–33, `doi:10.37236/1233`.
     - VoR landing page: `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v3i1r9` (`HTTP 200`, `citation_date=1996/03/06`); compiled VoR PDF: `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v3i1r9/pdf` (SHA-256 `93287b86ddccb1b8cd5a687dda3504ef68834b248b21135654f4d71ae304ad9a`, pp. 1–3, 10–13, 30–33 inspected directly).
     - **Dates verified on VoR p. 1:** `Received December 12, 1995 — Accepted March 6, 1996` (published Mar. 6, 1996).
     - **Definitions & Question 9.5 verified verbatim:** Definition 1.1 (p. 2), Theorem 4.4 (pp. 10–11), Corollary 4.5 (p. 12), and **Question 9.5** (p. 31) — exact verbatim match.
  - **Hypothesis check:** For every integer $d \ge 2$, $\Delta_d$ is a finite, connected, pure $d$-dimensional simplicial complex on $2d + 2$ vertices containing all singletons $\{v\} \in \Delta_d$, literally satisfying every hypothesis of Ehrenborg–Steingrímsson Question 9.5 and Reading Question 1.1, Section 4 Conjecture, and Question 4.2.

---

## Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

1. **Section 1 (Facts 1, 2, 3):**
   - Self-contained proofs of disjointness reduction (Reading Lemma 2.3), uniqueness & circuit containment (Corollaries 2.9–2.10), induced-subcomplex heredity (Lemma 2.7), and non-Nim-regularity of the $3$-vertex shriek and $4$-vertex minor $M_1$ (facets $\{b,d,e\}, \{c,d\}, \{c,e\}$, Reading's p. 7 minor #1) are all verified airtight.
2. **Section 2 — Theorem 1 (Infinite family $\Delta_d$, every $d \ge 2$):**
   - **Parts (1)–(3):** Downward closure, dimension $d$, circuit list $\mathcal{C}(\Delta_d) = \{X, Y\} \cup \{C : |C| = d + 2,\; 2 \le |C \cap X| \le d\}$, and $\mathrm{DUOC}(\Delta_d) = \{\emptyset\} \cup \mathcal{C}(\Delta_d) \cup \{V\}$ (since $|V| = 2d + 2 < (d+1) + (d+2) < 2(d+2)$) are exact.
   - **Part (4):** $\mathcal{B}_d = \{\emptyset\} \cup \mathcal{C}(\Delta_d)$ satisfies (A) trivially and (B) because $\mathcal{C}(\Delta_d)$ is an inclusion-antichain of non-faces. For (C) on disjoint $(F, S)$ of types $(f_1, f_2), (s_1, s_2)$, every case and subcase was audited line by line:
     - Cases 1, 2, 3 cover $|F| + |S| \le d + 1$, $(f_1 + s_1, f_2 + s_2) \in \{(d+1, 0), (0, d+1)\}$, and $|S| \ge d + 3$ (with $|G| = |F| + |S| - (d+2) \le d < d+1$).
     - Case 4 ($|F| + |S| \ge d + 2$ and $|S| \le d + 2$, forcing $f_1 + s_1 \ge 1$ and $f_2 + s_2 \ge 1$):
       - *Subcase 4a* ($s_1 + f_1 = d+1, s_2 = 0$, and symmetric): exact.
       - *Subcase 4b* ($s_1 + f_1 = 1$, and symmetric): forces $s_2 + f_2 = d + 1$; $s_1 = 0$ falls directly into the symmetric branch of Subcase 4a, while $s_1 = 1, f_1 = 0$ forces $f_2 \le d$ (as $F \in \Delta_d$), so $(h_1, h_2) = (1, 0)$ and $(k_1, k_2) = (0, f_2)$ gives valid $G$ of type $(1, f_2)$ ($|G| \le d+1$ and $1 \notin \{0, d+1\}$ since $d \ge 2$) and $R$ of type $(0, d+1) \in T(\mathcal{B}_d)$. Exact and completely exhaustive!
       - *Subcase 4c* ($s_1 = d+1$, and symmetric): forces $f_1 = 0, s_2 \in \{0, 1\}$, and $f_2 \le d$; all three branches ($s_2 = 0$; $s_2 = 1, f_2 \le d-1$; $s_2 = 1, f_2 = d$) verified exact.
       - *Subcase 4d* ($s_1 + f_1 \ge 2, s_2 + f_2 \ge 2, s_1 \le d, s_2 \le d$): all nine lower-vs.-upper inequalities for $r_1 = \max(2, s_1, d+2-s_2-f_2) \le \min(d, s_1+f_1, d+2-s_2)$ verified exact.
     - By Fact 2, $\mathcal{B}_d$ is the unique Nim-basis of $\Delta_d$, and $\mathcal{B}_d = \mathrm{DUOC}(\Delta_d) \setminus \{V\} \neq \mathrm{DUOC}(\Delta_d)$.
   - **Part (5):** Any $d$-subset $F$ of type $(1, d-1)$ is a nonempty face of $\Delta_d$ minimally covered by $\{X, Y\}$, with $D \setminus F$ of type $(d, 2) \in \mathcal{C}(\Delta_d) \subseteq \mathrm{DUOC}(\Delta_d)$, directly answering Question 4.2 in the negative.
3. **Section 3 — Theorem 2 (Exact vertex-count minimality $n = 6$):**
   - Contrapositive of Reading Lemmas 4.1 & 2.6 yields a nonempty face $F$ and minimal circuit cover $\{D_1, \dots, D_m\}$ with $D = \biguplus D_i \subseteq V$ ($|V| \le 5$) and $D \setminus F \in \mathrm{DUOC}(\Delta)$.
   - Every singleton in $D$ is a proper subset of a circuit and hence a face (even without assuming singletons outside $D$), forcing $|D_i| \ge 2$, $m \ge 2$, $|F| \ge 2$, $|D \setminus F| \ge 2$, hence $m = 2$ and $(|D_1|, |D_2|) \in \{(2, 2), (2, 3)\}$.
   - Induced subcomplex heredity + Fact 3 ensures the $1$-skeleton on $D$ is shriekless, so non-adjacency $\sim$ is an equivalence relation on $D$ (Proposition 3.4).
   - Case I ($(2, 2)$) contradicts transitivity of $\sim$; Subcase IIa ($(2, 3)$, $|D \setminus F| = 2$) forces an induced $M_1$ minor on $\{b, c, d, e\}$; Subcase IIb ($(2, 3)$, $|D \setminus F| = 3$) forces either an induced $M_1$ minor on $\{a, b, d, e\}$ (if $\{a, d, e\} \in \Delta$) or a direct Condition (C) contradiction at $(F' = \{d, e\}, S' = \{a, b, c\})$ (if $\{a, d, e\} \notin \Delta$, verified across all 4 subsets $K \subseteq \{d, e\}$). Completely airtight!

---

## Packaging & Hygiene Audit

- Bare YAML `status: candidate` and `owner: audit-1` preserved intact; `source`, `doi`, `vor_url`, `license`, `identifiers` (`10.37236/1443`, `10.37236/1233`) all verified against both compiled VoR PDFs and *E-JC* landing pages.
- Hygiene scan: `0` leaks in `COUNTEREXAMPLE.md` and `verify.py`; only preserved YAML header `owner: audit-1` in `TARGET.md`.
- Relative links only, no `CONTESTED.md`, `0` `__pycache__`, complete and honest `## Scope and Non-Claims` in both `TARGET.md` and `COUNTEREXAMPLE.md`.
- `verify.py` passes hardened `ast_self_audit()` (`allowed_imports = {"ast", "itertools", "pathlib"}`) and our independent external AST audit (`EXTERNAL_AST_HITS=0 []`).

---

## Verification Evidence

### 1. Target `verify.py` Execution (Verbatim)
Command:
```bash
/usr/bin/time -p .venv/bin/python -B -W error -u targets/reading-ejc1443-nim-basis-duoc/verify.py
```
Exit code: `0` (`0.22s`, `0` `__pycache__`).
```text
SUITE1_OK delta2_faces=40 circuits=11 basis=12 duocs=13 all_2560_pairs_verified=True
SUITE2_OK literal_simplicial_nim_4096_positions_exact_match=True P_count=144
SUITE3_OK delta3_bitmask_verified=True constructive_proof_d2_to_15_pairs=78155
SUITE4_OK shriek_and_M1_non_NR=True n_le_5_checked=1654 NR_all_DUOC=171
AST_SELF_AUDIT=PASS
ALL_CHECKS_PASSED
real 0.22
user 0.21
sys 0.00
```

### 2. Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit_reading.py`)
Independently implements literal `frozenset`-based Definition 2.2 checks, literal Simplicial Nim DP on all $4^6 = 4{,}096$ vectors in $\{0,1,2,3\}^6$ for $\Delta_2$ (confirming `|P| = 144`, `V = (1,1,1,1,1,1)` and `(2,2,2,2,2,2)` not $\mathcal{P}$-positions), full frozenset verification of $\Delta_3$, all $16$ triangle completions of Theorem 2 Subcase IIb Branch 2, all $126$ simplicial complexes (including those with shrieks) on $1 \le n \le 4$ vertices (`40` Nim-regular, `0` counterexamples), plus external AST and hygiene scans.

Verbatim output (`exit 0`, `0.16s`, `0` `__pycache__`):
```text
EXTERNAL_AST_HITS=0 []
HYGIENE TARGET.md: [(4, 'internal', 'audit-1')]
HYGIENE COUNTEREXAMPLE.md: []
HYGIENE verify.py: []
CLEANROOM_DELTA2_AND_NIM_4096_OK |B2|=12 |D2|=13 |P|=144
CLEANROOM_DELTA3_AND_CASE_IIB_ALL_16_OK
CLEANROOM_ALL_COMPLEXES_N_LE_4_OK total=126 nr=40 (0 CEs)
CLEANROOM_ALL_OK elapsed=0.15s
real 0.16
user 0.15
sys 0.00
```

---

## Gate 3 Handoff Notes

Routed to `watch-4` (independent Gate 3 novelty audit; `watch-2` excluded) and `coordinator`:
- **Do NOT call OpenAlex** (`OA` is `429` until `~04:40Z`; stop immediately on any HTTP `429` without retrying).
- Check both `10.37236/1443` (Reading 1999 Q1.1 / §4 Conjecture / Q4.2) and `10.37236/1233` (Ehrenborg–Steingrímsson 1996 Q9.5) seeds, `S2 1233` citers, `2501.12045` near-miss, `CR`/`OCv2`/`arXiv`/`search_web`/`mathdiscoveries.org/sitemap.xml`; note Nelson Penn 2021 UKY MS thesis (`doi:10.13023/etd.2021.117`) abstract already verified SG-only without bypassing UKY `403`.
