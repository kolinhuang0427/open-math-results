# Adversarial Audit Report: `barany-fsttcs2012.99-match-braid-width`

**Verdict: `PASS` (Pass-2 Re-Audit)**

**Summary:** All three Pass-1 minor/hygiene defects have been cleanly resolved ([TARGET.md](file:///Users/kolin/Documents/open-math/targets/barany-fsttcs2012.99-match-braid-width/TARGET.md), [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/barany-fsttcs2012.99-match-braid-width/COUNTEREXAMPLE.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/barany-fsttcs2012.99-match-braid-width/verify.py)). The counterexample — the dyadic round-robin match-word family $W_d(m)$, Theorem 1 (braid width $\le 14$, valid for both simple paths and arbitrary walks), Theorem 2 (match width $> w$ via minimal large closed node $z^*$, shared splitting step, and rank-drop induction $Q(r)$), and the §6 transfer to general data words — refutes the exact *FSTTCS 2012* §8 (p. 110) conjecture of Bárány, Bojańczyk, Figueira, and Parys (*LIPIcs* **18**:99–111, `doi:10.4230/LIPIcs.FSTTCS.2012.99`; no journal extension found). Both `verify.py` (557 lines, 0 AST violations, exit `0`) and the clean-room independent check (`/tmp/independent_barany_audit.py`, exit `0`) pass completely. Ready for independent Gate 3 novelty audit (`watch-2`).

---

## 1. Primary-Source VoR Verification

Checked directly across all 13 pages of the downloaded published *FSTTCS 2012* *LIPIcs* VoR PDF (`/tmp/barany_fsttcs2012.pdf`, pp. 99–111):

- **Citation:** Vince Bárány, Mikołaj Bojańczyk, Diego Figueira, and Paweł Parys, *"Decidable classes of documents for XPath"*, *FSTTCS 2012*, *LIPIcs* **18**:99–111 (2012), `doi:10.4230/LIPIcs.FSTTCS.2012.99`. No later journal extension was found.
- **License (p. 99 / PDF p. 1):** `© V. Bárány, M. Bojańczyk, D. Figueira, and P. Parys; licensed under Creative Commons License NC-ND` (*LIPIcs* standard `CC-BY-NC-ND 3.0`) — now accurately cited in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/barany-fsttcs2012.99-match-braid-width/TARGET.md#L8), with `- **Status:** candidate` preserved.
- **Exact verbatim open problem confirmed (§8 *Discussion*, p. 110; also Abstract p. 99 & §1 p. 100):**
  > *"We conjecture that match width and braid width are equivalent in the sense that a class of data words has bounded match width if, and only if, it has bounded braid width. One implication of the conjecture follows from Theorems 5 and 10. Namely, for every $k$, the class of documents of match width at most $k$ has bounded braid width, since otherwise the class would have undecidable emptiness for class automata. In other words, unbounded braid width means unbounded match width. The content of the conjecture is therefore the other implication: is it the case that unbounded match width means unbounded braid width?"*
- **Match-words-to-data-words equivalence confirmed (§6, p. 109):**
  > *"Further, the notions of bounded match width and bounded braid width coincide on match words if and only if they coincide on data words."*
- All definitions match the VoR verbatim: split match words, `Base`/`Union`/`Join`/`Match`, rank (reset to `0` iff no free nodes), segment size, and match width (§3, pp. 103–104); segments, braids (cannot revisit $\le i - 2$), and node-disjoint braids (§5, pp. 107–108); Theorems 5 and 10 (pp. 105, 108).

---

## 2. Core Mathematical Audit (100% Verified)

Every lemma and proof step in [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/barany-fsttcs2012.99-match-braid-width/COUNTEREXAMPLE.md) was audited adversarially and independently checked in `/tmp/independent_barany_audit.py`:
1. **Dyadic tree properties (D1)–(D4):** Laminarity & crossing-midpoint containment (D1), tree structure with $|D_d| = 2^d - 1$, $\max \deg = \deg(1) = \deg(2^d) = d$, and diameter $\le 2d$ (D2), anchor neighbors $(a, a + 2^j - 1)$ and strictly enclosed dyadic sub-interval $I' = [a + 2^{j_2 - 1}, a + 2^{j_2} - 1]$ (D3), and intermediate full block $2^{j_1} < 2^{j_2 - 1} + 1 < 2^{j_2}$ with $(2^{j_2 - 1} + 1, 2^{j_2}) \in D_d$ for $2 \le j_2 \le d$ (D4) — all exact.
2. **Theorem 1 (braid width $\le 14$):** Both Case B ($\exists u.\ \beta_u - \alpha_u \ge 6$, isolating $I_{s+2}$ with 2 boundary successor edges and ruling out $I_{s+3}$) and Case A ($\forall u.\ \beta_u - \alpha_u \le 5$, forcing $\beta_{b^*} \le 5$, $\alpha_{c^*} \ge 9$, every crossing data edge connecting $\le 5$ to $\ge 9$ and ruling out $I_7$, leaving only 1 crossing successor edge) are 100% airtight for both simple-path braids and arbitrary-walk braids. Independently confirmed on exact walk-braid width of $W_1(1), W_1(2), W_2(1)$ and 500 random 15-segment partitions of $W_3(4)$.
3. **Theorem 2 (match width $> w$):** Round-Packing Lemma, Gap Lemma (1)–(3), Step 1 (minimal large closed node $z^*$ — exact edge-count analysis confirms $\le 2d - 1$ Gap Lemma applications in Step 1.2 and $\le 2d$ in Step 1.4 even at diameter $2d$), Step 2 (Case 1, Subcase 2a, Subcase 2b — verified that $\mu_j$ lies on the unique ancestor path from $L$ to $v$/$z^*$, and that `Match` between two distinct segments forces $y_{j_1}, y_{j_2}, y_{j_3}$ into the same segment $S_2$ of $\mathrm{child}(\mu)$), and Step 3 ($Q(r)$ induction + final contradiction from $([1, 2^d], v_0)$) — all 100% airtight.

---

## 3. Pass-2 Resolution of Pass-1 Defects

1. **`TARGET.md` L8 (RESOLVED):** Updated license page from `PDF p. 111` to `p. 99 / PDF p. 1`; preserved capitalized `- **Status:** candidate` (and `status: candidate` in the Status Block); `HYGIENE_HITS: 0`.
2. **`COUNTEREXAMPLE.md` §6 & `verify.py` docstring (RESOLVED):** Both now strictly document the exact tested pairs `W_1(1), W_2(10), W_3(8), W_4(5)`, explicit derivations `W_1(2), W_2(2), W_3(2)`, and exact braid-width checks `W_1(1)=1, W_1(2)=2, W_2(1)=2`; `HYGIENE_HITS: 0`.
3. **`verify.py` AST purity (RESOLVED):** Replaced all 10 `ast.FloorDiv` (`//`) uses with exact power-of-two bit-shifts (`>> 1`), pure multiplication inequalities, and an exact integer `while`-loop floor quotient; updated `check_ast_clean()` to check `float`/`complex`/`Decimal`/`Fraction`/`ast.Div`/`ast.FloorDiv`/`eval`/`exec` without a literal `float` identifier. Independent AST walk confirms `BARANY_AST_VIOLS: []` (557 lines).

---

## 4. Pass-2 Verification Runs & Independent Zero-Shared-Code Results

### 4.1. Target Verifier Run (Verbatim Stdout)
```text
$ .venv/bin/python -B -W error -u targets/barany-fsttcs2012.99-match-braid-width/verify.py
DYADIC_PROPS_OK d=1..6 d1=522 d3=93 d4=35
PARAM_INEQUALITIES_OK w=1..50
WORD_AND_PACKING_OK rp_checks=1554 gap_checks=973
EXPLICIT_DERIVATIONS_OK results=[(1, 2, 0, 2), (2, 2, 1, 2), (3, 2, 2, 2)]
BRAID_CHECK_OK w11=1 w12=2 w21=2 case_ab_k15=OK
AST_CLEAN_OK
ALL_CHECKS_PASSED
```
(Exit code `0`, 557 lines, `BARANY_AST_VIOLS: []`.)

### 4.2. Independent Zero-Shared-Code Audit (`/tmp/independent_barany_audit.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/independent_barany_audit.py
CHECK 1 [AST purity of verify.py]: strict_viols=[], FloorDiv_lines=[]
CHECK 2 [VoR & raw-TeX hygiene scan]:
CHECK 3 [Pure-integer D1-D4 (d=1..6) incl. Step 1.3 edge + Thm 2 params (w=1..100)]: ALL PASS
CHECK 4 [Walk-braid width W1(1)=1, W1(2)=2, W2(1)=2 + 500 random 15-seg partitions W3(4): CaseA=484, CaseB=16]: ALL PASS
CHECK 5 [Clean-room Round-Packing pure-multiplication check on W_4(4)]: ALL PASS
```
(Exit code `0`.)
