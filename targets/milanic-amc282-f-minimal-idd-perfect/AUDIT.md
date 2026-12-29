# Independent Blind Audit Report (R2) — `milanic-amc282-f-minimal-idd-perfect`

- **Auditor:** `audit-2` (R1 FAIL $\to$ R2 PASS; `notes/` unread)
- **Verdict:** **PASS** (R2 re-audit confirms both R1 blocking defects `B1` and `B2` are resolved)
- **Verification label:** `written proof, internally audited` (corroborated by zero-search verifier `verify.py` on all `122` base graphs and independent exhaustive verification of all `2,260` connected proper induced subgraphs of $F_{2,2,2}$)
- **Blocking issues:** `0`
- **Non-blocking notes:** `2` (`N1–N2`)
- **Gate 3 advisory:** Prior Gate 2 watcher is `watch-1`; assign Gate 3 novelty check to a disjoint watcher (`watch-2`, `watch-3`, or `watch-4`).

---

## 1. Audited Artifact Checksums (SHA-256, R2)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `bf5d4f82580dbdd46ee4ec0f3af473418bef650a5c2bbb14ad36f41a9f784fbe` |
| `PROOF.md` (R2 updated) | `3e02ea7c393054b26b96d1a200a903b2df953c692e04da409f256b8544901b40` |
| `verify.py` | `13c6954b39931dffa03a5b221805fd229ceaf23497bfdaac32b3cf1fe43288ae` |
| Primary VoR PDF (`https://amc-journal.eu/index.php/amc/article/download/282/188`, 9 pp., 307,786 B) | `f69bfb3235d3fdda7184f3406a47ca28876443e56f4cc9a07270677e86bb4e38` |

---

## 2. R2 Resolution of R1 Blocking Defects

- **B1 (`PROOF.md:90`) — RESOLVED:** Replaced the false claim that *"Every cycle of $F$ contains two vertices of $T$ and all of the corresponding $Q_p$"* with the sound unicyclicity proof: for any $w \in T$, $F - w$ is unicyclic with unique cycle $C_p = e_p \cup Q_p$ (plus two pendant paths $Q_q$, $q \neq p$), so if $t = 0$ and $|S| \le 2$, picking $w \in T \setminus S$ gives $H \subseteq F - w$ with $C_p \not\subseteq H$, proving $H$ is acyclic (a forest, hence chordal and IDD-perfect by Theorem 9).
- **B2 (`PROOF.md:79–82`) — RESOLVED:** Explicitly partitioned the analysis of $C_p \not\subseteq H$ (with $S \neq \emptyset$; plus $S = \emptyset \implies H$ is a subpath of a single $Q_q$) by $|e_p \cap S| \in \{2, 1, 0\}$. In particular, when $|e_p \cap S| = 1$ (say endpoint $u \in S$, as for $Q_1, Q_2$ in Case D), $u$ is the unique vertex of $V(H) \setminus Q_p$ adjacent to $Q_p$, so connectedness forces $H[Q_p \cap V(H)]$ to be a single pendant path of length $\ell \in \{0, 1, \dots, 3k_p - 2\}$ attached to $u$ whether $Q_p \subseteq V(H)$ or $Q_p \not\subseteq V(H)$.

---

## 3. Primary Source Fidelity & Complete Mathematical Verification

Verified verbatim against all 9 pages (including Figure 1, p. 94) of the *AMC* Version of Record PDF (`amc282.pdf`, Vol. **6**(1) (2013), pp. 89–97, `doi:10.26493/1855-3974.282.71c`):

- **Problem 1 (§4, p. 96):** Verbatim match; definitions of $\gamma, \gamma^i$, IDD-perfect graphs, minimal forbidden induced subgraphs, $F_{k_1,k_2,k_3}$ ($k_1, k_2, k_3 > 1$), Theorem 9, and Theorem 10 all match verbatim.
- **Reduction to connected proper induced subgraphs:** $\rho \le \gamma^i \le \gamma$, component additivity of $\gamma$ and $\gamma^i$, and heredity of IDD-perfectness are airtight.
- **Lemma 1 (3-vertex pendant-path removal) & Lemma 2 (3-subdivision preserves $\rho = \gamma$):** All inequalities and neighborhood-disjointness checks are airtight.
- **Intact-cycle contraction & Case A/B/C/D exhaustion (`6 + 54 + 56 + 6 = 122` base graphs):** Airtight after R2 fixes `B1` and `B2`; exact vertex-numbering match between `PROOF.md` and `verify.py`.
- **Verification execution (`verify.py`, R2 re-run):**
  - Command: `.venv/bin/python -B -W error -u targets/milanic-amc282-f-minimal-idd-perfect/verify.py` (exit `0`):
    ```text
    AST_OK imports=['ast', 'sys'] binops=['Add'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1
    CERTS_122_OK A=6 B=54 C=56 D=6 total=122
    LEMMAS_1_2_OK pendant_ext=4 subdiv3_ext=4
    F222_THM10_OK n=15 gamma=5 pack_witness=4 no_dom4=True
    ALL_CHECKS_PASSED
    ```
  - Clean-room checks (R1, table & `verify.py` unchanged in R2): parsed all `122` rows directly from `PROOF.md`, confirmed exact match with `verify.py` `CERTS`, independently verified all `122` $(D, I)$ certificates from scratch, and exhaustively checked all `2,260` connected proper induced subgraphs of $F_{2,2,2}$ ($n = 15$), every single one satisfying exact $\rho(H) = \gamma(H)$ while $F_{2,2,2}$ has $\rho = 4 < 5 = \gamma$.

---

## 4. Non-Blocking Notes (`N1–N2`)

- **N1 (`verify.py:10` docstring):** Docstring writes `(n=15: |D|=5, |I|=4, gamma=5, gamma^i=4)`, whereas `verify_f222_theorem10()` computationally checks $|D|=5$, a $2$-packing of size $4$ ($\gamma^i \ge \rho \ge 4$), and `no_dom4=True` ($\gamma = 5$); stdout (`pack_witness=4 no_dom4=True`) is accurate.
- **N2 (`PROOF.md:90` parenthetical gloss):** The parenthetical *"excluding only the central triangle $T = \{x, y, z\}$"* is true for *induced* cycles of $F$ (the only induced cycles of $F$ are $C_1, C_2, C_3, T$), whereas among all non-induced cycles of $F$ there are also cycles containing all three vertices of $T$ together with one or more $Q_p$'s. The actual proof immediately before and after ($F - w$ is unicyclic with unique cycle $C_p$, and $H \subseteq F - w$ with $C_p \not\subseteq H$ implies $H$ is acyclic) is completely unaffected and airtight.
