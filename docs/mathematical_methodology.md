# Mathematical methodology

Status: **planned**. This document states the modelling questions, the
candidate approaches, and how each will be judged. It deliberately does not
commit to final model forms; those are decided by out-of-sample evidence in
Phases 9-12.

## 1. The forecasting target

For player $j$ in game $g$, the target is the predictive distribution of a
statistic $Y_{jg}$ (points, rebounds, assists, ...) given the information
$\mathcal{F}_t$ available at time $t$:

$$
p(Y_{jg} \mid \mathcal{F}_t), \qquad t \in \{\text{pre-game}\} \cup [0, T_g].
$$

A point forecast is not enough: event probabilities such as
$P(Y_{jg} > \ell)$ for a line $\ell$ require the whole distribution, and
joint events require the joint distribution across players and statistics.

**Information constraint.** $\mathcal{F}_t$ contains only data timestamped
before $t$. Every function that builds model inputs takes this cutoff as an
argument (see `docs/architecture.md`, dependency rule 5).

## 2. Decomposition

Player production is modelled through components that can be estimated and
validated separately:

$$
\text{PTS}_{jg} \approx \underbrace{M_{jg}}_{\text{minutes}} \times
\underbrace{\frac{N_{g}}{48}}_{\text{possessions per minute}} \times
\underbrace{u_{j}}_{\text{usage share}} \times
\underbrace{e_{j}}_{\text{points per used possession}}
$$

| Component | Module | Question |
|---|---|---|
| $M$ minutes | `models/minutes.py`, `models/substitutions.py`, `models/fouls.py` | How long will the player be on court? |
| $N$ pace | `models/pace.py` | How many possessions will occur? |
| $u$ usage | `models/usage.py` | What share of possessions end with this player? |
| $e$ efficiency | `models/shooting.py` | How many points per used possession? |

The product form is an approximation (components are correlated: e.g.
blowouts reduce minutes and change pace). The Monte Carlo simulator
(section 5) replaces the product with a possession-by-possession process
that captures these interactions.

## 3. Baselines (Phase 9)

Every model is compared with:

- season-to-date mean, $\hat{y} = \frac{1}{n}\sum_{g<t} y_g$;
- trailing mean over the last $k$ games;
- a Poisson or negative-binomial distribution with moments matched to the
  history (check overdispersion: is the variance larger than the mean?);
- in-game: the naive pace projection $\hat{y}_T = y_t \cdot T / t$.

A more complex model is adopted only if it beats these on the same
out-of-sample games by more than the uncertainty of the comparison.

## 4. Bayesian estimation (Phase 10)

Per-player rates are estimated from short, noisy histories. Partial pooling
shrinks small samples toward a population mean.

- **Proportions** (shooting percentages): Beta-Binomial. Prior
  $p \sim \text{Beta}(\alpha, \beta)$; after $k$ makes in $n$ attempts the
  posterior is $\text{Beta}(\alpha + k, \beta + n - k)$, with mean
  $\frac{\alpha + k}{\alpha + \beta + n}$. Fit $(\alpha, \beta)$ to the
  population (empirical Bayes) or place a hyperprior on them
  (hierarchical model).
- **Rates** (fouls, rebounds per minute): Gamma-Poisson. Prior
  $\lambda \sim \text{Gamma}(a, b)$; after $x$ events in exposure $m$, the
  posterior is $\text{Gamma}(a + x, b + m)$.
- **Shares** (usage within a lineup): Dirichlet-Multinomial, or a
  multinomial-logit allocation with player strength parameters.
- **Time variation:** a player's true rate drifts (role changes, injuries,
  aging). Compare static posteriors with exponentially discounted ones or a
  dynamic (state-space) model.

Questions to answer with data: How fast does each statistic stabilize? How
much shrinkage minimizes out-of-sample error? Does the prior depend on
position or role?

## 5. Stochastic game process and Monte Carlo (Phase 11)

The game is simulated as a sequence of possessions. With state $S_t$
(period, clock, score, lineups, fouls, accumulated statistics), each step
samples:

1. possession duration $D \sim f_D(\cdot \mid S_t)$;
2. the finishing player $J \sim \text{Categorical}(u_{L_t})$ for the
   current lineup $L_t$;
3. the action (2PA, 3PA, free-throw trip, turnover) and its result;
4. rebounds, fouls, and substitutions at dead balls.

This assumes $S_t$ is (approximately) Markov: the future depends on the past
only through $S_t$. Substitutions can be modelled as a semi-Markov on/off
process per player with sojourn times from survival analysis (hazard
$h(s) = f(s)/S(s)$ of being substituted after $s$ seconds on court),
subject to five players per team on court.

Repeating the simulation $N$ times from the same $S_t$ yields samples
$Y^{(1)}, \dots, Y^{(N)}$ from the joint predictive distribution.
Estimates such as $\hat{p} = \frac{1}{N}\sum_i \mathbb{1}\{Y^{(i)} > \ell\}$
have Monte Carlo standard error $\sqrt{\hat{p}(1-\hat{p})/N} \le 0.005$
for $N = 10{,}000$.

Reproducibility: one `numpy.random.Generator` per run, created from
`config.RANDOM_SEED`; independent streams for parallel workers via
`np.random.SeedSequence(seed).spawn(k)`.

## 6. Evaluation (Phase 12)

- **Walk-forward backtesting:** refit on data before date $t$, predict
  games on $t$, move forward. Never random splits.
- **Proper scoring rules:** CRPS
  $= E|X - y| - \tfrac{1}{2}E|X - X'|$ (from samples), log score
  $-\log p(y)$, Brier score $(p - o)^2$ for over/under events, pinball loss
  for quantiles.
- **Calibration:** PIT histograms (randomized PIT for counts), reliability
  diagrams, interval coverage.
- **Uncertainty of comparisons:** paired differences with block bootstrap
  intervals (resample by date or by player, since games on one night and a
  player's games are dependent).
- **In-game:** score as a function of elapsed time from historical replay;
  the model should improve on the naive pace projection at every
  checkpoint.

## 7. Market comparison (Phase 12)

Sportsbook prices are converted to implied probabilities
($1/d$ for decimal odds $d$) and the bookmaker margin removed
(multiplicative, additive, power, or Shin methods). The de-vigged market
probability is itself a strong baseline forecast. Model-versus-market
comparisons use the same scoring rules as above. This is analysis only.

## 8. Threats to validity

| Threat | Mitigation |
|---|---|
| Look-ahead leakage | Explicit cutoffs; strict `<` date filters; tests that append future rows |
| Season aggregates with future games | Compute aggregates from per-game rows; or `date_to_nullable` |
| Survivorship / selection (only players who played) | Model availability separately; keep DNP information from box scores |
| Multiple comparisons when tuning | Hold out a final evaluation season untouched until the end |
| Overfitting complex models | Baselines, out-of-sample scores, simplicity preference |
| Non-stationarity (rule changes, pace trends) | Season effects; recency weighting; evaluate per season |

## References

- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., &
  Rubin, D. B. (2013). *Bayesian Data Analysis* (3rd ed.). CRC Press.
- Gneiting, T., & Raftery, A. E. (2007). Strictly proper scoring rules,
  prediction, and estimation. *JASA*, 102(477), 359-378.
- Oliver, D. (2004). *Basketball on Paper*. Potomac Books.
- Kubatko, J., Oliver, D., Pelton, K., & Rosenbaum, D. T. (2007). A starting
  point for analyzing basketball statistics. *Journal of Quantitative
  Analysis in Sports*, 3(3).
- Robert, C. P., & Casella, G. (2004). *Monte Carlo Statistical Methods*
  (2nd ed.). Springer.
- Efron, B., & Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*.
  Chapman & Hall.
- Hyndman, R. J., & Athanasopoulos, G. *Forecasting: Principles and
  Practice* (3rd ed.), https://otexts.com/fpp3/ (time-series
  cross-validation).
