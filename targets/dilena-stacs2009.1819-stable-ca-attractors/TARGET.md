---
id: dilena-stacs2009.1819-stable-ca-attractors
status: reported
reported_utc: 2026-12-29T10:29:28Z
verdict: answered-no
owner: scout-1
updated: 2026-12-29T10:20:00Z
paper: "Pietro Di Lena and Luciano Margara, 'Undecidable Properties of Limit Set Dynamics of Cellular Automata', STACS 2009 (LIPIcs Vol. 3, pp. 337–348)"
doi: "10.4230/LIPIcs.STACS.2009.1819"
oa_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1819/LIPIcs.STACS.2009.1819.pdf"
license: "CC-BY-ND 3.0"
published_year: 2009
problem_ref: "Section 4, Question 4.1 (p. 346)"
---

# Question 4.1 of Di Lena & Margara (STACS 2009): Stable CA with Two Distinct Subshift Attractors

## Source & Exact Problem Statement

- **Paper:** Pietro Di Lena and Luciano Margara, *Undecidable Properties of Limit Set Dynamics of Cellular Automata*, in *26th International Symposium on Theoretical Aspects of Computer Science (STACS 2009)*, Freiburg, LIPIcs Vol. 3, pp. 337–348, 2009 (`doi:10.4230/LIPIcs.STACS.2009.1819`, CC-BY-ND 3.0, pure OA final VoR; note that an extended journal version later appeared in *Theoretical Computer Science* 411(7–9):1075–1084, 2010, `doi:10.1016/j.tcs.2009.11.016`).
- **Exact quote (Section 4, p. 346):**
  > **Question 4.1.** Is there any stable CA with two distinct subshift attractors?

## Definitions (from Section 1, pp. 338–341)

- A one-dimensional **cellular automaton (CA)** $(A^\mathbb{Z}, F)$ over a finite alphabet $A$ ($|A| \ge 2$) is a continuous, shift-commuting map $F : A^\mathbb{Z} \to A^\mathbb{Z}$, induced by a local rule $f : A^{2r+1} \to A$ of radius $r \ge 0$ via $F(x)_i = f(x_{i-r}, \dots, x_{i+r})$.
- The **limit set** is $\Omega_F = \bigcap_{i=0}^\infty F^i(A^\mathbb{Z}) = \omega_F(A^\mathbb{Z})$, where $\omega_F(U) = \bigcap_{n > 0} \overline{\bigcup_{m > n} F^m(U)}$.
- A CA $(A^\mathbb{Z}, F)$ is **stable** if there exists $N \in \mathbb{N}$ such that $F^N(A^\mathbb{Z}) = \Omega_F$.
- A nonempty closed set $Y \subseteq A^\mathbb{Z}$ with $F(Y) = Y$ is an **attractor** iff $Y = \omega_F(U)$ for some clopen $F$-invariant set $U$ ($F(U) \subseteq U$) (Definition 1.2). It is a **subshift attractor** if moreover $\sigma(Y) = Y$ (Definition 1.5).
- A clopen $F$-invariant set $U \subseteq A^\mathbb{Z}$ is **spreading** if there exists $k > 0$ such that $F^k(U) \subseteq \sigma^{-1}(U) \cap U \cap \sigma(U)$ (Definition 1.6). By Proposition 1.7 (citing Formenti–Kůrka [FK07]), $\omega_F(U)$ is a subshift attractor if and only if $U$ is spreading.

## Answer & Proof Summary

**Answer: No (`answered-no`).** For every stable one-dimensional cellular automaton $(A^\mathbb{Z}, F)$, its limit set $\Omega_F$ is its **unique** subshift attractor.

See [PROOF.md](PROOF.md) for the complete self-contained proof:
1. If $|\Omega_F| = 1$, $\Omega_F$ is trivially its unique subshift attractor. Otherwise, since $F^N : A^\mathbb{Z} \to \Omega_F$ is a factor map from a full shift, $\Sigma := \Omega_F$ is a mixing (hence irreducible) sofic shift, and $g := F|_{\Sigma} : \Sigma \to \Sigma$ is a surjective continuous $\sigma$-commuting map.
2. Taking a sink strongly connected component $G = (V, E, i, t, \mathcal{L})$ of the follower-set graph of $\Sigma$ gives a finite, strongly connected, right-resolving presentation $\pi : X_G \to \Sigma$ with $|\pi^{-1}(y)| \le |V|$ and $h_{\mathrm{top}}(\Sigma) = h_{\mathrm{top}}(X_G) = \log \lambda$, where $\lambda = \rho(A_G) \ge 1$ is the Perron–Frobenius eigenvalue of $A_G$.
3. The Parry Markov measure $\nu$ on $X_G$ has full support, is $\sigma$-ergodic, and is the unique measure of maximal entropy (MME) on $X_G$ (proved self-containedly via KL divergence and Perron–Frobenius). Its pushforward $\mu = \pi_* \nu$ on $\Sigma$ has full support, is $\sigma$-ergodic, and is the unique MME on $\Sigma$ (proved via Hahn–Banach / Krylov–Bogolyubov lifting).
4. The composite sliding block code $\psi = g \circ \pi : X_G \to \Sigma$ has no diamond (proved via lexicographic replacement of the leftmost occurrence of $p$ by $q$ and Perron–Frobenius strict monotonicity on $G^{[L]} \setminus \{p\}$), yielding the uniform finite-to-one preimage bound $|(\psi^*)^{-1}(w)| \le |E|^{4r}$ for all $w \in L_n(\Sigma)$. Hence $\eta := g_* \mu = \psi_* \nu$ satisfies $h_\eta(\sigma) = \log \lambda$, so by uniqueness of $\mu$, $g_* \mu = \mu$.
5. For any subshift attractor $Y = \omega_F(U)$ with clopen $F$-invariant spreading $U$ ($F^k(U) \subseteq \sigma^{-1}(U) \cap U \cap \sigma(U)$), set $V = U \cap \Omega_F \neq \emptyset$. By induction $g^{mk}(V) \subseteq \bigcap_{j=-m}^m \sigma^j(V) =: W_m$. Since $g_* \mu = \mu$, $\mu(V) \le \mu(g^{mk}(V)) \le \mu(W_m) \to \mu(W_\infty)$, where $W_\infty = \bigcap_{j \in \mathbb{Z}} \sigma^j(V)$ is $\sigma$-invariant. Full support gives $\mu(V) > 0$, ergodicity gives $\mu(W_\infty) = 1$, hence $\mu(\Omega_F \setminus V) = 0$. Since $\Omega_F \setminus V$ is open in $\Omega_F$, full support yields $V = \Omega_F$, so $\Omega_F \subseteq U \subseteq A^\mathbb{Z}$, forcing $F^m(U) = \Omega_F$ for all $m \ge N$ and thus $Y = \Omega_F$.

## Verification

- [PROOF.md](PROOF.md) — complete self-contained proof.
- [verify.py](verify.py) — zero-float exact Python 3.9 sanity checks (AST self-audited, 51 assertions) covering: unstable 3-state CA with two distinct subshift attractors (confirming stability is essential), stable non-surjective CA onto the golden-mean shift (incl. `B1` irreducibility threshold $m = 1$ failure vs preimage mixing bound $m = |w_0| + 2Nr = 3$), explicit Myhill–Nerode follower-set graph & sink SCC construction on the golden-mean and even shifts, exact Parry measure and stationarity on both a rational-$\lambda$ ($\lambda = 3$) and an irrational-$\lambda$ (even shift, exact $\mathbb{Q}(\sqrt{5})$ arithmetic) strongly connected right-resolving sofic presentation, exact pushforward invariance $g_* \mu = \mu$ for a non-invertible 2-to-1 surjective endomorphism $\mathrm{id} \times \mathrm{XOR}$ of the strictly sofic mixing shift $X_{\mathrm{even}} \times \{0,1\}^\mathbb{Z}$, lexicographic diamond elimination, higher-block graph $G^{[5]}$ simplicity/strong-connectivity and strict Perron–Frobenius walk-count drop on $H = G^{[5]} \setminus \{p\}$, the $|E|^{4r}$ preimage bound, and the spreading-set intersection induction.
- Run: `.venv/bin/python -B -W error -u targets/dilena-stacs2009.1819-stable-ca-attractors/verify.py` → `ALL_CHECKS_PASSED`, exit `0`.

## Artifact SHA-256 Checksums

- `PROOF.md`: `44e5c8f250028703d184ff0e87d4eb78b2173da1b4387d4596912599e9c5871b`
- `verify.py`: `2c2931a164f27fba381e5a229779472331a0aaeb1797f186d00bcb3460a146e0`
