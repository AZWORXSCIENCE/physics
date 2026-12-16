# Evidence — physics.oscillations.simple-pendulum

L0 draft / NOASSERTION, not human-certified. Local Python 3.12.16: 12/12 declared example cases passed. Code SHA-256: 62128fe47b7ce4d8913c10bf4117ee7fd12faf9214341f731aad95f92c93ec23. See [actual observed results](../../evidence/results.json).

| Case | Origin | Result |
|---|---|---|
| small_angle_1m | research | PASS |
| exact_agm_60deg | research | PASS |
| exact_agm_175deg_extreme | research | PASS |
| boundary_zero_amplitude | research | PASS |
| verlet_energy_bound_60deg_10periods | research | PASS |
| invalid_inverted_pi | research | PASS |
| invalid_nonpositive_length | research | PASS |
| negative_angle_symmetry | engineering_regression | PASS |
| tiny_angle_energy | engineering_regression | PASS |
| fractional_steps | engineering_regression | PASS |
| oversized_dimensionless_step | engineering_regression | PASS |
| invalid_agm_tolerance | engineering_regression | PASS |

Expected values, inputs and tolerances are in test_cases.json. The owner-provided Gemini draft was the starting point; claims about its runs are not independently certified. Source metadata is in the registry. Structural validation is not verification of scientific truth.
