---
status: reported
owner: scout-3
updated: 2026-12-25
identifiers:
  - arXiv:0712.1765
  - doi:10.2168/LMCS-5(2:9)2009
  - doi:10.48550/arXiv.0712.1765
---

# Gimbert & Horn (2007/2009) — Non-polynomial lower bound for the permutation-improvement algorithm on SSGs

- **Source:** H. Gimbert and F. Horn, *Solving Simple Stochastic Games with Few Random Vertices*, Logical Methods in Computer Science 5(2:9) (2009), pp. 1–17 (`doi:10.2168/LMCS-5(2:9)2009`, `arXiv:0712.1765`, VoR PDF verified directly via `https://lmcs.episciences.org/1119/pdf`), Section 4.2 (p. 14) and Conclusion (p. 16).
- **Verbatim open question:**
  > "On the other hand, we do not know any non-trivial lower bound on the number of loops in a run of the permutation-improvement algorithm: it may be polynomial."
- **Result:** **Refuted (non-polynomial lower bound).** We construct an explicit family of normalized SSGs $\{G_n\}_{n \ge 1}$ with $|V_R(G_n)| = 2n^2 + 16n + 5$, $|V(G_n)| = 2n^2 + 23n + 12$, and total encoding bit-size $\Theta(n^3)$ on which **every** valid execution of Gimbert–Horn's Algorithm 2 from a specified live initial permutation $f_0$ (independent of all tie-breaking on Line 6) executes **at least $9 \cdot 2^n - 8$ loop iterations** ($= 2^{\Omega(\sqrt{|V_R|})} = 2^{\Omega(|G_n|^{1/3})}$), refuting polynomiality.
- **Proof & verifier:**
  - [`PROOF.md`](PROOF.md) (self-contained exact reduction from Fearnley's (2010) binary-counter MDP with explicit discount factor $\gamma = 1 - 1/(16(n+1)^2 M^4)$, full closed-form $V_1$ analysis across all phases $\pi_j^B, \pi_{R1}^B, \pi_{R2}^B, \pi_{R3}^B$, explicit $\gamma < 1$ tie-breaking identity for $\pi_{R2}^B$).
  - [`verify.py`](verify.py) (zero floats, zero `float` ids, zero `/` or `//`; exact `fractions.Fraction` verification of Algorithm 2 for $n = 1, 2, 3$ and all $9 \cdot 2^n - 9$ transitions & perturbation bounds for $n = 1, 2, 3, 4$).
- **Dedup & novelty receipt (5-way + DataCite + OpenCitations v2):**
  - `ls targets/`, `grep INDEX.md RESULTS.md`, `isitsolved_watch.py`, `novelty_grep.py`: 0 hits.
  - DataCite `10.48550/arXiv.0712.1765`: clean.
  - OpenCitations v2 for `10.2168/LMCS-5(2:9)2009`: 6 citations total, all checked and cleared:
    1. Gimbert–Horn (*FoSSaCS 2008*, `10.1007/978-3-540-78499-9_2`) — preliminary conference version.
    2. Tripathi–Valkanova–Kumar (*CIAC 2010*, `10.1007/978-3-642-13073-1_22`; *JDA 2011*, `10.1016/j.jda.2011.03.007`) — Hoffman–Karp upper bounds on binary SSGs, not Algorithm 2 lower bound.
    3. Ummels–Wojtczak (*LMCS 7(3:20) 2011*, `10.2168/LMCS-7(3:20)2011`) — Nash equilibria in stochastic multiplayer games.
    4. Chatterjee–de Alfaro–Henzinger (*JCSS 2013*, `10.1016/j.jcss.2012.12.001`) — strategy improvement for concurrent reachability / safety games.
    5. Almagor–Kupferman–Ringert–Velner (*CAV 2017*, `10.1007/978-3-319-63390-9_19`) — quantitative assume-guarantee synthesis.
  - `search_web` for `"permutation-improvement" "exponential" OR "lower bound"`: 0 hits resolving Gimbert–Horn's Algorithm 2.
