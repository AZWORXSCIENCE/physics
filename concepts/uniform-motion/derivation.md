# Derivations: Uniform Motion

Integration from Constant Velocity: Given \frac{d\mathbf{r}}{dt} = \mathbf{v} (constant vector) with initial condition \mathbf{r}(t_0) = \mathbf{r}_0, integrating from t_0 to t yields: \mathbf{r}(t) - \mathbf{r}(t_0) = \int_{t_0}^{t} \mathbf{v}\,d\tau = \mathbf{v}(t - t_0) \implies \mathbf{r}(t) = \mathbf{r}_0 + \mathbf{v}(t - t_0). \quad \square

Two-Body Rendezvous Criterion: Equating x_1(t) = x_2(t) yields (v_1 - v_2)t = x_{2,0} - x_{1,0}, directly mapping onto math.algebra.linear-equations: unique meeting at t = (x_{2,0} - x_{1,0})/(v_1 - v_2) when v_1 \neq v_2, parallel non-meeting when v_1 = v_2 and x_{1,0} \neq x_{2,0}, and permanent coincidence when both coincide. \square
