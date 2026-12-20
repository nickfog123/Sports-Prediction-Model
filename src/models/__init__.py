"""
Statistical models for the components of player performance.

The forecast decomposes a player's statistic into parts that can be
modelled and validated separately::

    points ~ minutes x (possessions per minute) x usage x efficiency

minutes, substitutions, fouls
    How long the player is on court.
pace
    How many possessions occur while they are on court.
usage
    What share of those possessions end with them.
shooting
    How efficiently they score on those possessions.
baseline
    Simple reference forecasts every other model must beat.

Interface convention (deliberately minimal): each model is a pair of plain
functions, ``fit_*(training_data, ...) -> params`` and
``predict_*(params, inputs, ...) -> prediction``, where ``params`` is a
dict of fitted values. Choose richer structures only when a model needs
them.

Status: planned (Phases 9-10). Signatures and objectives only.
"""
