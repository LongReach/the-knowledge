# Deeper Explanation of Chain Rule, As Used for Backpropogation

## Formulae

`C = (a[L] - y)^2`: C is a scalar

`a[L] = sigmoid(z[L])`   
`z[L] = W[L] * a[L-1] + b[L]`   
`a[L] = sigmoid(W[L] * a[L-1] + b[L])`   

`dC/dW[L] = dz[L]/dW[L] * da[L]/dz[L] * dC/da[L]` (use of the chain rule)      


**Derivatives**:

| Part | Equal To                        | Reference                     |
|------|---------------------------------|-------------------------------|
| `dC/da[L]` | `= 2 * (a[L] - y)`              | `C = (a[L] - y)^2`            | 
| `da[L]/dz[L]` | `= sigmoid(z[L]) * (1 - sigmoid(z[L]))` | `sigmoid(z[L])`                 |    
| `dz[L]/dw[L]` | `= a[L-1]`                      | `z[L] = w[L] * a[L-1] + b[L]` |   

## Explanation

This involves use of the chain rule from calculus.

*On use of derivatives:* Getting the value of `dy/dx` tells us by how much `y` moves for some change to `x`. So, if `dy/dx` is 3, `y` changes by 3 for every change of 1 to `x`. 

*Why there's a chain:* The weight doesn't affect the cost directly. It works through a chain of steps:

`w[L]` → `z[L]` → `a[L]` → `C`

Each step has its own derivative, and the ratios multiply. If you nudge `w[L]` by a tiny amount:
1. `z[L]` moves by `dz[L]/dw[L]` times as much.
2. That change in `z[L]` moves `a[L]` by `da[L]/dz[L]` times as much.
3. That change in `a[L]` moves `C` by `dC/da[L]` times as much.

So, end to end, the cost moves by the product of the three ratios. That's the whole chain rule: when one thing affects another through steps in between, multiply the derivatives of the steps. It's the same as converting units: (inches per foot) × (feet per yard) = inches per yard. Notice how `dz[L]` and `da[L]` "cancel" diagonally in the formula above, like the units do.

*Where each piece in the table comes from:*
* `dC/da[L] = 2 * (a[L] - y)`: the power rule, since the derivative of `u^2` is `2u`. It's large when the output is far from the target and zero when it's spot on.
* `da[L]/dz[L]`: the derivative of the sigmoid, which works out to `sigmoid(z[L]) * (1 - sigmoid(z[L]))`, which is the same as `a[L] * (1 - a[L])`. It's largest (0.25) at `z = 0` and near zero when the sigmoid is flat at either end.
* `dz[L]/dw[L] = a[L-1]`: `z[L]` is a straight line in `w[L]` with slope `a[L-1]`. So a weight's influence is proportional to how active the neuron feeding it is. A weight attached to a neuron that outputs 0 has no effect on the cost, so it gets no adjustment.

*A worked example.* Take `w[L] = 0.5`, `a[L-1] = 1.0`, `b[L] = 0` and target `y = 1`:

_(Note: this example concerns a neuron with a single input.)_

| Step | Value |
|------|-------|
| `z[L] = 0.5 * 1.0 + 0` | `0.5` |
| `a[L] = sigmoid(0.5)` | `0.622` |
| `C = (0.622 - 1)^2` | `0.143` |
| `dC/da[L] = 2 * (0.622 - 1)` | `-0.755` |
| `da[L]/dz[L] = 0.622 * (1 - 0.622)` | `0.235` |
| `dz[L]/dw[L] = a[L-1]` | `1.0` |
| `dC/dw[L]` = product of the three above | `-0.177` |

The result is negative, so increasing `w[L]` lowers the cost: raising it by 0.01 lowers `C` by about 0.0018. Gradient descent moves each weight against its derivative: `w_new = w - learning_rate * dC/dw`. With a learning rate of 0.1, `w[L]` goes from 0.5 to 0.518 and the cost drops from 0.143 to 0.139.

