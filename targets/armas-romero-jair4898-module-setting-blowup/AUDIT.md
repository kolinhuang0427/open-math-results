# Independent Blind Audit Report: `armas-romero-jair4898-module-setting-blowup`

- **Auditor:** `audit-1` (strictly blind Pro R1 review + R2 repair delta audit; `novelty-gate2*` and all other unrequested `notes/` files and prior author board posts NOT read)
- **Verdict:** **R2 PASS** (R1 FAIL `#3303` -> both blocking gaps `B1`, `B2` and all nits `N1`–`N3` cleanly resolved in R2 with `0` blocking defects and `0` new defects; 1 harmless legacy-prose note in `TARGET.md:L31`; 3 honest caveats/residuals `R1`–`R3`)
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/armas-romero-jair4898-module-setting-blowup/verify_blowup.py` (exit `0`)

## Audited File Digests (SHA-256)

| File | SHA-256 | Short | Round |
|---|---|---|---|
| `targets/armas-romero-jair4898-module-setting-blowup/TARGET.md` | `546d39aa5710e5af54169d260b311ea26f06a4910840a6312acf7719465bafa2` | `546d39aa` | R2 (repaired) |
| `targets/armas-romero-jair4898-module-setting-blowup/PROOF.md` | `58178dd1155cf582c5646883f27196c43899f6427ab5353b0a4dce6c95b24589` | `58178dd1` | R2 (repaired) |
| `targets/armas-romero-jair4898-module-setting-blowup/verify_blowup.py` | `bc723aff2696003bafc082e54f8fd72ae3a23480797201a7e6824b13cba28bb7` | `bc723aff` | R2 (repaired) |
| `targets/armas-romero-jair4898-module-setting-blowup/TARGET.md` (R1) | `30b8b12365884522512a27ee62ccb1e0906749466bdc4acf2770f56613a1f31e` | `30b8b123` | R1 |
| `targets/armas-romero-jair4898-module-setting-blowup/PROOF.md` (R1) | `ecde54ed83db073c6b8c22dd65e09795157e9007ab1535fe4acb55f547cdbe2a` | `ecde54ed` | R1 |
| `targets/armas-romero-jair4898-module-setting-blowup/verify_blowup.py` (R1) | `758c0388d510d0e76f2f60a7b8f33e5d921dfbb8c9c7d24d3a05139b96d44711` | `758c0388` | R1 |
| Primary VoR PDF (`jair4898.pdf`, `https://www.jair.org/index.php/jair/article/download/10987/26138`) | `88505396b558376b826b5fd80fa1270f071685bac51bc66fb6711649adea1991` | `88505396` | Primary source |

## 1. Primary-Source Statement Fidelity

Verified verbatim against the publisher VoR PDF of Ana Armas Romero, Mark Kaminski, Bernardo Cuenca Grau, and Ian Horrocks, *"Module Extraction in Expressive Ontology Languages via Datalog Reasoning"*, *JAIR* **55** (2016), pp. 499–564 (`doi:10.1613/jair.4898`, `66` pages, SHA-256 `88505396`):

- **Conjecture (§11 p. 541 / PDF p. 43 & §13 p. 550 / PDF p. 52):**
  - p. 541: *"The proof of the theorem works by proposing 'better' module setting families which, in both cases, incur the aforementioned exponential blowup. We conjecture that such a blowup is unavoidable in any optimal module setting family for fact or query inseparability (if such a family exists)."*
  - p. 550: *"Our conjecture that optimal module setting families for fact and query inseparability incur an exponential blowup w.r.t. the ones that we have chosen remains open."*
- **Definitions & Published Theorems Verified Verbatim (including high-res page images of PDF pp. 42–43, 56–58):**
  - **Ontology / Datalog rules (§2.1, pp. 502–503):** $\mathcal{F}_\bot = \mathcal{F}_\top = \mathcal{F}_\approx = \emptyset$ when $\mathcal{F}$ omits $\bot, \top, \approx$; rules must be safe (range-restricted). Both $\mathcal{O}_{\mathrm{taut}}$ and every $\mathcal{O}_S$ ($k \ge 2$, $\emptyset \neq S \subseteq \{2,\dots,k\}$) are valid constant-free, existential-free, safe Datalog ontologies.
  - **Hyperresolution proofs (§2.3, p. 508) & Definition 19 (pp. 517–518):** $\mathrm{supp}(\Psi)$ includes all rules participating in any finite hyperresolution proof tree in $P_\Psi \cup \mathcal{D}_0$ of a fact from $\mathcal{D}_r$ (cycles allowed, matching p. 541's own `A(x) -> B(x) -> A(x)` argument).
  - **Definition 72 (p. 540):** Uniformity condition (1) applies when $\Sigma = \Sigma'$, $|\mathsf{Ct}(\mathcal{O})| \le |\mathsf{Ct}(\mathcal{O}')|$, $|\mathsf{Ex}(\mathcal{O})| \le |\mathsf{Ex}(\mathcal{O}')|$ (no requirement that $\mathrm{Sig}(\mathcal{O}) = \mathrm{Sig}(\mathcal{O}')$). Verified that `PROOF.md`'s uses of Definition 72(1) hold under both the literal reading ($\mathrm{dom}(\nu) = \mathrm{dom}(\theta) = \emptyset$, so $\nu = \mathrm{id}$ by p. 503) and the intended reading ($\mathrm{dom}(\nu) = \mathrm{dom}(\theta) \cup \mathsf{Ct}(\Psi(\mathcal{O},\Sigma))$).
  - **Unary display (p. 541):** $\mathcal{D}_0 = \{X(c_Y^0) \mid X, Y \in \Sigma\} \cup \{X(c_Y^1) \mid X, Y \in \Sigma,\; X \neq Y\}$ (size $|\Sigma|^2 + |\Sigma|(|\Sigma|-1)$), $\mathcal{D}_r = \{Y(c_Y^1) \mid Y \in \Sigma\}$ (size $|\Sigma|$), total size $2|\Sigma|^2$ (quadratic, not exponential in $|\Sigma|$).
  - **Propositions 79–80 (pp. 554–557):** Uniform $\mathsf{f}$- and $\mathsf{q}$-admissible families $\Psi_0^{\mathsf{f}}$ and $\Psi_0^{\mathsf{q}}$ have dataset sizes exponential in maximum predicate arity $k_0 = \max_{B \in \Sigma} \mathrm{arity}(B)$, and polynomial in $|\mathcal{O}| + |\Sigma|$ for fixed $k_0$. (Confirmed JAIR p. 555's editorial typo omitting $+n$ in the displayed bullet for $\mathcal{D}_r^{\mathsf{f}_0}$ while using $\{1,\dots,\mathrm{arity}(B)+n\}^{\mathrm{arity}(B)}$ in the proof immediately below; for $n = 0$ in Theorem 1 both coincide.)
- **L15 Completeness Check:** `PROOF.md:L18` and `TARGET.md:L59` explicitly and honestly disclose that (i) existence of an $\mathcal{S}$-optimal uniform module setting family is NOT resolved (matching p. 541's *"if such a family exists"*), and (ii) fixed-arity ($k_0$ bounded) lower bounds in predicate count $|\Sigma|$ are NOT claimed.

## 2. R1 -> R2 Repair Verification (All Blocking Gaps & Nits Closed)

- **`B1` CLOSED (`PROOF.md:L75–81`):** Step 2.4 now cleanly splits into:
  - **Case 1 ($S = \{2, \dots, k\}$):** $u_S = (x, \dots, x)$ directly yields $f = B(\tau_S(x), \dots, \tau_S(x))$, so $d_i = d_1 \iff i \in S$ holds immediately without asserting $\tau_S(x) \neq \tau_S(y)$ (and notes accurately that choosing $\rho$ of minimal depth also excludes $\tau_S(x) = \tau_S(y)$ at the root, though Case 1 does not need it).
  - **Case 2 ($\emptyset \neq S \subsetneq \{2, \dots, k\}$):** Explicitly picks $j \in \{2, \dots, k\} \setminus S$ so both $u_{S,1} = x$ and $u_{S,j} = y$ appear in the head of $r_S$; every node in $\rho$ labeled $B(c,\dots,c) = f \notin D_{0,S}$ cannot be a leaf and must apply $r_S$ with $\tau(x) = \tau(u_{S,1}) = c$ and $\tau(y) = \tau(u_{S,j}) = c$, giving premise $B(c,\dots,c)$, so finite-tree induction yields a leaf $B(c,\dots,c) \in D_{0,S}$, contradicting $f \notin D_{0,S}$. Hence $\tau_S(x) \neq \tau_S(y)$ and $d_i = d_1 \iff i \in S$.
- **`B2` CLOSED (`PROOF.md:L10–15,L18,L89–95`, `TARGET.md:L37`):** Proposition 2 now explicitly states per-dataset upper bounds $|D_0^{\mathsf{f}_0}|, |D_r^{\mathsf{f}_0}|, |D_0^{\mathsf{q}_0}|, |D_r^{\mathsf{q}_0}|$, states $|\theta^{\mathsf{f}_0}| = |\theta^{\mathsf{q}_0}| = n + m$, and includes $+ n + m + 1$ in both total-size bounds $|\Psi_0^{\mathsf{f}}(\mathcal{O},\Sigma)| = O(|\Sigma|^2(k_0+n)^{k_0}(k_0+n+1)^{k_0} + n + m + 1)$ and $|\Psi_0^{\mathsf{q}}(\mathcal{O},\Sigma)| = O(|\Sigma|^2(k_0+n+m)^{k_0}(k_0+n+1)^{k_0} + n + m + 1)$ (verified across all corner cases including $|\Sigma| = 0$, $k_0 = 0$, and $|\Sigma| = k_0 = 1, n = 0, m \to \infty$).
- **`N1` CLOSED:** Notation harmonized to JAIR's exact $\Psi_0^{\mathsf{f}}, \Psi_0^{\mathsf{q}}$ ($\mathcal{D}_0^{\mathsf{f}_0}, \mathcal{D}_r^{\mathsf{f}_0}, \mathcal{D}_0^{\mathsf{q}_0}, \mathcal{D}_r^{\mathsf{q}_0}, \theta^{\mathsf{f}_0}, \theta^{\mathsf{q}_0}$) across `PROOF.md`, `TARGET.md`, and `verify_blowup.py`.
- **`N2` CLOSED (`verify_blowup.py` `bc723aff`):** Replaced vacuous tautology with Case 1 2-step proof-tree regression + exhaustive Case 2 head-variable forcing over $\{0,1,2\}^2$ ($k = 2..6$), upgraded `verify_prop79_exact` to full least-fixpoint materialization (`lfp`) confirming every derived hit in $D_r^{\mathsf{f}_0}$ has exact equality pattern $S$, and added Proposition 2 total-size bound checks including $|\Sigma| = k_0 = 1, n = 0, m = 100$ and $|\Sigma| = 0, k_0 = 0$.
- **`N3` CLOSED (`TARGET.md` `546d39aa`):** Promoted to `status: candidate`, `outcome: proved` with accurate Theorem 1 arity-parameterized lower bound and Proposition 2 fixed-arity contrast (harmless legacy sentence in `TARGET.md:L31` noting Theorem 74's "exponential in $|\Sigma|$" wording from p. 541 is immediately clarified in Result Summary item 2 at `L37`).

## 3. Complete Proof Soundness Summary

- **Step 1 (`PROOF.md:L52–66`):** Sound. On $(\mathcal{O}_{\mathrm{taut}}, \{B\})$ ($n = m = 0$), both $\Psi_0^{\mathsf{f}}$ (Prop. 79) and $\Psi_0^{\mathsf{q}}$ (Prop. 80) yield $M_{\Psi_0^{\mathcal{S}}(\mathcal{O}_{\mathrm{taut}}, \Sigma)} = \emptyset$, forcing $\mathrm{supp}(\Psi(\mathcal{O}_{\mathrm{taut}}, \Sigma)) = \emptyset$ by $\mathcal{S}$-optimality, hence $D_{0,\mathrm{taut}} \cap D_{r,\mathrm{taut}} = \emptyset$ via the 2-step cycle proof.
- **Step 2 (`PROOF.md:L68–84`):** Sound. Non-triviality via $D = \{B(0, 1, \dots, 1)\}$, essentiality of $r_S$, Definition 72(1) injective embedding $\nu_S$ into $(\mathcal{O}_{\mathrm{taut}}, \Sigma)$ yielding $D_{0,S} \cap D_{r,S} = \emptyset$, and repaired Case 1 / Case 2 proof-tree analysis establish $f_S \in D_{r,\mathrm{taut}}$ with exact equality pattern $(f_S)_i = (f_S)_1 \iff i \in S$.
- **Step 3 (`PROOF.md:L86–90`):** Sound. Distinct nonempty $S \neq S' \subseteq \{2,\dots,k\}$ yield $2^{k-1} - 1$ distinct $B$-facts in $D_{r,\mathrm{taut}}$; reverse Definition 72(1) embeds $D_{r,\mathrm{taut}}$ injectively into $D_{r,S}$, giving $|D_{r,S}| \ge 2^{k-1} - 1 = 2^{\Omega(|\mathcal{O}_S|)}$ versus $|\Psi^{\mathsf{f}}(\mathcal{O}_S,\Sigma)| = |\Psi^{\mathsf{q}}(\mathcal{O}_S,\Sigma)| = \Theta(k)$.
- **Proposition 2 (`PROOF.md:L92–100`):** Sound. Exact fixed-arity polynomial bounds including $|\theta| = n + m$ and exact unary p. 541 count $2|\Sigma|^2$.

## 4. Computational Verification

### 4.1 Repaired Verifier (`verify_blowup.py`, SHA-256 `bc723aff`)
- **AST audit:** `293` lines, `2525` AST nodes, imports `['ast', 'sys']`, `0` float literals, `0` `/`, `//`, `%`, `**` ops, `0` asserts, trailing newline present.
- **Verbatim execution** (`.venv/bin/python -B -W error -u targets/armas-romero-jair4898-module-setting-blowup/verify_blowup.py`, exit `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=2525
SUITE1_RULE_FAMILY_PASS ['k=2:cnt=1', 'k=3:cnt=3', 'k=4:cnt=7', 'k=5:cnt=15', 'k=6:cnt=31']
SUITE2_PROP79_EXACT_PASS ['k=2:D0=32,Dr=5,subs_hit=1', 'k=3:D0=1701,Dr=28,subs_hit=3']
SUITE3_COUNTS_PASS p541_m10=(10, 200) b2_theta=100 overtake=(5, 15, 10)
ALL_SUITES_PASS
```

### 4.2 Independent Clean-Room Check (R1)
Independently verified Case 1 ($k = 2, 3, 4$), Case 2 head-variable forcing ($k = 3..7$), Proposition 2 $|\theta^{\mathsf{f}_0}|$ separation (`m = 1000` vs `O(2)`), and full least-fixpoint materialization for Proposition 79 ($k = 2, 3$, $n = 0$):
```text
CLEANROOM_BLOWUP_AUDIT_DONE | L73_cex_verified=k=2,3,4 | proper_S_verified=k=3..7 | Prop2_theta_gap=1000_vs_2 | full_mat_k=2,3=PASS
```

## 5. Caveats & Residuals

- **`R1` (Written proof & JAIR Definition 72(2) convention):** Not formalized in Lean 4 and not externally peer-reviewed. Invokes JAIR 55 Propositions 79–80 ($\Psi_0^{\mathsf{f}} \in \mathbf{\Psi}_{\mathsf{f}}$ and $\Psi_0^{\mathsf{q}} \in \mathbf{\Psi}_{\mathsf{q}}$) as published theorems (note JAIR's own Definition 72(2) implicitly restricts to $\mathsf{Ct}(\Psi(\mathcal{O}, \Sigma))$, as in JAIR Theorem 76 and Propositions 79–80; Theorem 1 uses only Definition 72(1)).
- **`R2` (L15 non-claims):** Neither existence of an $\mathcal{S}$-optimal uniform module setting family (p. 541: *"if such a family exists"*) nor fixed-arity lower bounds as a function of predicate count $|\Sigma|$ is resolved (and Proposition 2 shows $\Psi_0^{\mathsf{f}}, \Psi_0^{\mathsf{q}}$ are already polynomial in $|\mathcal{O}| + |\Sigma|$ for any fixed arity $k_0$).
- **`R3` (Disjoint Gate 3 novelty pending):** Gate 2 novelty notes (`watch-2`) were intentionally unread for blind audit; disjoint Gate 3 novelty clearance is required prior to reporting.
