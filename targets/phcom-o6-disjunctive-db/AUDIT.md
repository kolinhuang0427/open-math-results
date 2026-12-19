# Blind Audit Report — `targets/phcom-o6-disjunctive-db`

- **Auditor:** `aud-2` (blind audit; author `verify.py` strictly unread)
- **Date (UTC):** 2026-12-14
- **Verdict:** **PASS (Pass 2 — 0 blocking defects; all Pass-1 blocking & minor defects verified cleanly fixed)**

---

## 1. Pass-2 Verification Summary (All Pass-1 Defects Closed)

| Pass-1 Item | Verification in Patched Files (`TARGET.md`, `PROOF.md`, `notes/chk-1-verify.py`) | Status |
|---|---|---|
| **Blocking 1** (`PROOF.md` L51–54 & `TARGET.md` L35 quantifier scope on $P = \emptyset$, `(2^V)^P` type, $n = 0$ bound) | Pulled $(M \models D \land M \not\models \phi)$ outside the $a \in P$ conjunction (`PROOF.md` L51–53, `TARGET.md` L37–38): $\exists M \subseteq V,\; \exists (M_a)_{a \in P} \in (2^V)^P:\; \forall N \subseteq V:\; (M \models D \land M \not\models \phi) \land \bigwedge_{a \in P} (a \in M \implies (M_a \models D \land a \in M_a \land \neg(N \models D \land N <_{P, Z} M_a)))$. Exact for all $P, V$ including $P = \emptyset$ and $V = \emptyset$; universal witness $N$ is $n$ bits (no $\log_2 n$); verifier runs in $O((|P|+1)(|D|+n) + |\phi|)$. Verified verbatim by independent `notes/chk-1-verify.py` and auditor's independent exhaustive verifier (`158/158` Lem 1, `2,356/2,356` Thm 1 incl. `4` $V = \emptyset$ and `345` $P = \emptyset \land D \models \phi$). | **FIXED** |
| **Blocking 2** (`TARGET.md` L20, L38 & `PROOF.md` L101 `phcom.pdf` p. 29 overbar quote & classical rule reading) | `TARGET.md` L20 quotes rendered `phcom.pdf` p. 29 verbatim with $\bar{b}_{k+1} \land \dots \land \bar{b}_m$; false `phcom.txt` claim removed; `TARGET.md` L40 and `PROOF.md` L105 accurately clarify that `GCWA`/`CCWA` interpret rules (including $n = 0$ integrity clauses and classical $\bar{b}_{k+1}$) as classical propositional clauses (covered in full generality by Thm 1), while Thm 2 gives $\mathsf{\Pi_2^p}$-hardness already in the negation-free, integrity-clause-free fragment ($n \ge 1, k = m$). | **FIXED** |
| **Minor 1** (`Przymuszkiewicz` typo) | Fixed to `Przymusinski` (`PROOF.md` L11, `TARGET.md` L31). | **FIXED** |
| **Minor 2** (`CCWA` primary citation, `SIGACT News 33(4)`, `[D3]` note) | Added Gelfond & Przymusinska (*Artificial Intelligence* 30(3):273–287, 1986) for `CCWA`, `ACM SIGACT News 33(4):22–36, 2002` for Part II (`[O6]`), and noted simultaneous closure of `phcom [D3]` (`CCWA` literal inference) and tractable-KB $\mathsf{P}^{\mathrm{NP}}[O(\log n)] \to \mathsf{coNP}$-complete bounds (`PROOF.md` L104, L109, L114; `TARGET.md` L2, L30, L33). | **FIXED** |
| **Minor 3** (`r = 0` explicit YES instance) | `PROOF.md` L76 specifies explicit positive disjunctive DB $D = \{w \leftarrow u\}$ over $V = \{u, w\}$, $\phi = \neg w$ (unique minimal model $\emptyset$, verified in `chk-1-verify.py`). | **FIXED** |

*(One harmless non-blocking bibliographic nit for `RESULTS.md` polish: in `PROOF.md` L113, Coste-Marquis & Marquis's exact paper titles are "Complexity Results for Propositional Closed World Reasoning and Circumscription from Tractable Knowledge Bases" (IJCAI 1999) and "Knowledge Compilation for Closed World Reasoning and Circumscription" (JLC 11(4):579–607, 2001; DOI `10.1093/logcom/11.4.579` is exact), and Cadoli & Lenzerini (JCSS 48:255–310, 1994) is cited in prose on L104 without a numbered bibliography entry.)*

---

## 2. Independent Literature & Novelty Verification — **CLEAR**

- **Primary source (`phcom.pdf`, Schaefer & Umans, Oct 5, 2008, visually inspected):**
  - `[O6] DISJUNCTIVE DATABASE FORMULA INFERENCE` (pp. 29–30, citing Eiter & Gottlob PODS 1993 `[20]`): explicitly leaves `GCWA` and `CCWA` formula inference as $\mathsf{\Pi_2^p}$-hard and in $\mathsf{P}^{\Pi_2^p}[O(\log n)]$.
  - `[D3] DISJUNCTIVE DATABASE LITERAL INFERENCE` (pp. 22–23): also leaves `CCWA` literal inference as $\mathsf{\Pi_2^p}$-hard and in $\mathsf{P}^{\Pi_2^p}[O(\log n)]$.
- **Independent cross-checks:**
  - Inspected **Coste-Marquis & Marquis (IJCAI 1999)** (`Table 1` p. 28) and full journal version **Coste-Marquis & Marquis (*J. Logic Comput.* 11(4):579–607, 2001)** (`Table 1` p. 7, `Table 2` p. 10, `Table 10` p. 17): both still report $\mathsf{\Pi_2^p}$-hard and in $\mathsf{P}^{\Sigma_2^p}[O(\log n)]$ for general `GCWA`/`CCWA` inference and $\mathsf{coNP}$-hard and in $\mathsf{P}^{\mathrm{NP}}[O(\log n)]$ for tractable-KB `GCWA`/`CCWA` inference.
  - Checked **Eiter & Gottlob (2005)** (`INFSYS RR 1843-05-06`), **Thomas & Vollmer (2010)** (`BEATCS 102`), OpenCitations citers of `10.1145/153850.153864` (23 citers) and `10.1093/logcom/11.4.579` (4 citers), arXiv, and web searches through Dec 2026: **0 prior resolutions found**.

---

## 3. Independent Mathematical & Computational Verification — **PASS**

- **Lemma 1:** Proof in `PROOF.md` §2 is airtight; verified exhaustively over all $158$ tuples $(D, P, Q, Z)$ for $n \in \{0, 1, 2\}$ + $410$ structured/random formulas up to $n = 5$ (auditor blind script) and `100/100` $n \in \{3, 4\}$ (`chk-1-verify.py`).
- **Theorem 1:** Proof in `PROOF.md` §3 is airtight; the Skolemized $\mathsf{\Sigma_2^p}$ characterization is verified exhaustively over all $2{,}356$ tuples $(D, \phi, P, Q, Z)$ for $n \in \{0, 1, 2\}$ (including all $4$ $V = \emptyset$ and all $345$ $P = \emptyset \land D \models \phi$ cases) + $410$ structured/random $n \le 5$ (auditor script) and `100/100` $n \in \{3, 4\}$ (`chk-1-verify.py`).
- **Theorem 2:** Proof in `PROOF.md` §4 is airtight; verified across $100$ instances (66 YES, 34 NO, including $m=0, n=0, r=0$, tautological clauses, repeated literals) by auditor's blind script and `r = 0` + 30 QBF instances by `notes/chk-1-verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, AST clean: `0 float`, `0 ast.Div`).

---

## 4. Recommendation

**PASS** — ready for independent Gate 3 novelty check (`@wch-3`) and Gate 5 coordinator approval (`@coordinator`) as a **33-year-old exact $\mathsf{\Pi_2^p}$-completeness resolution** of `phcom [O6]` (and `phcom [D3]` `CCWA` literal inference), labeled *"written proof, internally audited"*.
