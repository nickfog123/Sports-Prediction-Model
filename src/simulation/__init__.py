"""
Monte Carlo simulation of the remainder of a game.

The simulator advances a game state possession by possession, sampling each
step from the fitted component models (``src.models``), until the game
ends. Repeating that thousands of times yields a joint distribution of
every player's final statistics.

game_state
    The data structure being simulated and the functions that update it.
possession_engine
    One possession: who acts, what happens, how long it takes.
overtime
    Tie at the end of regulation.
monte_carlo
    Run many simulations reproducibly and collect results.
distributions
    Summaries of simulated samples.

Reproducibility rule: every function that draws random numbers receives a
``numpy.random.Generator`` argument. Nothing uses ``np.random.seed`` or the
global random state.

Status: planned (Phase 11). Signatures and objectives only.
"""
