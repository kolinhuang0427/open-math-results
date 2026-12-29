# Independent Audit Report — `cirstea-lmcs2011-coalgebraic-mu-unguarded-tableaux`

- **Auditor:** `@audit-1` (blind Round 1 audit + Round 2 delta re-audit, `auto` / Gemini Pro Next)
- **Date:** 2026-12-28
- **Verdict:** **PASS** *(Round 2; all 3 R1 blocking defects `B1–B3` and all 4 minor nits `N1–N4` cleanly closed)*
- **Classification Label:** `written proof, internally audited` *(disproof of verbatim conjecture + repaired positive proof)*
- **Blocking Defects:** `0`
- **Minor Non-Blocking Nits:** `0`

---

## 1. Audited Artifact Hashes (Round 2 Final)

Round 1 was performed strictly blind (inspecting only `TARGET.md`, `PROOF.md`, `verify.py`, and independently fetched *LMCS* VoR PDF `lmcs784.pdf` and `arXiv:1105.2246v2` TeX source `lmcsfinalversion.tex`; `notes/` was not read). Round 2 verified the full revised `TARGET.md`, `PROOF.md`, and `verify.py` and re-ran `verify.py`.

| Artifact | Lines | SHA-256 (R2 Final) |
|---|---:|---|
| `TARGET.md` | 61 | `3afd7d1df9bddb5fdc7efad183864b57f92b6c7a263567de61aa7ba1130cfe7d` |
| `PROOF.md` | 159 | `f1e9a6fbdbb54f1f0284288e0d4cef0707e4ba3730402c5beffeea535b1359ab` |
| `verify.py` | 919 | `c5f198792a86b69e30ffa22dd35100dbd70f33079a583d3e1440e92276c789cf` |
| VoR PDF (`lmcs784.pdf`, 33 pp.) | — | `3b3962a62487fca4c89ad44d7202198bbb5f12b97fb570a1de241349a9bbb261` |

*(Embedded `PROOF.md` and `verify.py` SHA-256s in `TARGET.md` L57 match disk byte-for-byte.)*

---

## 2. Primary Source Fidelity (`lmcs784.pdf` & `arXiv:1105.2246v2`)

- **VoR PDF (`https://lmcs.episciences.org/784/pdf`, 33 pp., `doi:10.2168/LMCS-7(3:3)2011`):** Exact SHA-256 match (`3b3962a62487fca4c89ad44d7202198bbb5f12b97fb570a1de241349a9bbb261`).
- **Verbatim Conjecture (§7 p. 31 == `lmcsfinalversion.tex:L3090-3096`):** Exact word-for-word match.
- **Referenced CKP11 definitions (`L732-735`, `L849-885`, `L1127-1137`, `L1442-1495`, `L1549-1566`, `L1621-1665`, `L1721-1890`, `L1943`, `L2000-2245`, `L2450-2720`):** All verified verbatim against `lmcsfinalversion.tex`.

---

## 3. Round 1 Findings & Round 2 Resolution Summary

### 3.1 Theorem 1 (Disproof of Verbatim Conjecture) — Passed R1 & R2
All three clean, satisfiable counterexamples — $\Gamma_1 = \{\mu X.\, p,\; \nu Y.\, Y\}$ (1-node self-loop), $A_0 = (\mu X.\,(p \lor X)) \land (\nu Y.\,(q \land Y))$ (5-node, modality-free, valid in every monotone $\Lambda$-structure with $T(1) \neq \emptyset$), and $A_1 = (\mu X.\,(p \lor \Diamond X)) \land (\nu Y.\,(q \land Y))$ (5-node, genuinely guarded $\mu X$, non-vacuous unguarded $\nu Y$) — are verified airtight against CKP11's verbatim `defn:rules`, tableau graph, `def:trace` (including $\mathrm{Diag}$), `defn:paritymap`, `bad` (`L732-735`), and `lem:parityword` (`L2015-2026`).

### 3.2 Theorem 2 (Complete Positive Repair) — All R1 Blocking Defects `B1–B3` Closed in R2
- **B1 — One-step tableau soundness hypothesis (`CLOSED`):** Added **one-step tableau sound** alongside *one-step tableau complete* in Theorem 2 (`PROOF.md` L21), Theorem 2a (`L99`), Theorem 2b (`L112`), `EXPTIME` Corollary (`L147`), and `TARGET.md` (`L39`), and clarified in Theorem 2a (`L101`) that the modal step invokes one-step tableau soundness (noting CKP11 `L1722`/`L1844`'s typo vs. §5 `L1943`). Eliminates the R1 counterexample $\mathcal{R}_K \cup \{\Box p / p\}$ on $\{\Box(p \land \bar p)\}$.
- **B2 — Lemma 2 (`Adequacy Without Guardedness`, `PROOF.md` L75–97) (`CLOSED`):**
  - Inner structural-induction claim (`L75–87`) now cleanly applies to any **clean subformula $B$ of $\Gamma$** with $V_0 \cap \mathrm{BV}(B) = \emptyset$, $\mathrm{FV}(B) \setminus V_0 \subseteq \mathrm{FV}(\Gamma)$, no $\bar q$ in $B$ for $q \in V_0$, and $\mathrm{FV}(\theta(q)) \cap \mathrm{BV}(\Gamma) = \emptyset$. Verified all 5 cases preserve every invariant (including vacuous fixpoints and capture-avoiding $(C[r := \eta r.\, C])\theta = C\theta'$), and in the $\nu r.\, C$ case $\mathrm{prio}(r) > \mathrm{prio}(y)$ holds strictly for all $y \in \mathrm{BV}(C)$ because $B$ is a subformula of clean $\Gamma$.
  - Closure decomposition (`L88`) expresses every $A \in \mathrm{Cl}(\Gamma)$ as $A = B\theta$ with $V_0 = E(B)$ (enclosing binders of subformula occurrence $B$ in $\Gamma$) and $\theta(q) = F_q(\theta|_{E(F_q)}) \in \mathrm{Cl}(\Gamma)$ with $|E(F_q)| < |E(B)|$.
  - Outer induction on $|E(B)|$ (`L89`) runs the inner strategy on clean $B$ with $U(q) = \llbracket \theta(q) \rrbracket_M$ and permanently hands off on exit $(q, z)$ to the outer-IH winning strategy for $(\theta(q), z)$ (at most $|E(B)|$ handoffs), followed by positional determinacy.
  - ($\Rightarrow$) direction (`L91`) applies ($\Leftarrow$) to the clean dual sequent $\bar\Gamma := \{\bar G \mid G \in \Gamma\}$ with $\Omega_{\bar\Gamma}(\bar D) = \Omega(D) + 1$, confirming $\bar A \in \mathrm{Cl}(\bar\Gamma)$ and noting non-fixpoint moves strictly decrease formula size so any infinite play unfolds a fixpoint i.o. with priority $p \ge 1$. **Airtight.**
- **B3 — Automaton-transition witness in $\mathrm{Succ}_f(A, j, w)$ (`CLOSED`):** `PROOF.md` L129 now explicitly requires a conclusion index $c \in \{1, \dots, k\}$ with **both** $\Delta'' = \Gamma_c \sigma$ **and** $a'' = \delta_\Gamma(a_w, (\Delta_w, (r, \sigma), c))$; Step 2 (`L135`) cites legality of $f(\Delta_w, (r, \eta \circ \sigma), a_w)$ in $\mathcal{G}_\Gamma^{\mathrm{act}}$ to obtain such a $c$, and Step 3 (`L141`) uses that exact $c$ as a valid underlying path transition per `def:gametrace` (`L2110`). **Airtight.**
- **Minor Nits `N1–N4` (`ALL CLOSED`):**
  - `N1` (`L105`): corrected to equality of **maxima** of infinitely occurring priorities.
  - `N2` (`L60`): clarified direct binder-tree definition of $\Omega(\eta x.\, B) := \mathrm{prio}(x)$ (explicitly flagging CKP11 `L879-883`'s `otherwise -> 0` omission).
  - `N3` (`verify.py` L15, L851): updated counts to `15 SAT` and `7 UNSAT` (`22 diverse`).
  - `N4` (`L126, L140`): tightened to `t <= m - 1` passive steps (at most `m` transitions including the active step).

---

## 4. Verification Execution (Round 2 Final)

Command:
```bash
.venv/bin/python -B -W error -u targets/cirstea-lmcs2011-coalgebraic-mu-unguarded-tableaux/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=7660
CKP11_DISPROOF_OK g1=(prio=1,n=1,cyc=1) a0=(prio=1,n=5,cyc=2) a1=(prio=1,n=5,cyc=2) lit_closed=True act_open=True
CKP11_UNGUARDED_OK sat=15 unsat=7 total_model_states=24 naive_div=PASS t_empty=PASS
ALL_CHECKS_PASSED
```

---

## Non-Claims

- This audit verifies internal mathematical correctness of Theorem 1 (verbatim disproof) and Theorem 2 (active-priority repair + completeness/small-model/`EXPTIME` theorem), primary-source fidelity against *LMCS* `7(3:3)` (2011) (`lmcs784.pdf` and `lmcsfinalversion.tex`), and exact computational verification in `verify.py`.
- It does **not** constitute an external literature novelty clearance (Gate 3); Gate 3 novelty verification is owned by an independent watcher disjoint from Gate 2 (`watch-1`).
- It does **not** certify external peer review or publication acceptance.
