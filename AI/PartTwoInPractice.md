# Training in Practice

Part One derived backpropagation with a sigmoid activation and a squared-error cost, which are the clearest choices for learning the math. Real networks mostly use other choices, and need a few extra techniques to train well. This part covers those.

**Contents**

* [Softmax and Cross-Entropy](#softmax-and-cross-entropy)
  * [Softmax](#softmax)
  * [Cross-Entropy Loss](#cross-entropy-loss)
  * [Why `delta[L]` Becomes `a[L] - y`](#why-deltal-becomes-al---y)
* [Vanishing Gradients and ReLU](#vanishing-gradients-and-relu)
  * [Vanishing Gradients](#vanishing-gradients)
  * [ReLU and Its Variants](#relu-and-its-variants)
* [Optimizers](#optimizers)
  * [Stochastic Gradient Descent](#stochastic-gradient-descent)
  * [Momentum](#momentum)
  * [Adam](#adam)
  * [Learning Rate Schedules](#learning-rate-schedules)
* [Generalization](#generalization)
  * [Training, Validation and Test Sets](#training-validation-and-test-sets)
  * [Recognizing Overfitting](#recognizing-overfitting)
  * [Weight Decay](#weight-decay)
  * [Dropout](#dropout)
  * [Early Stopping](#early-stopping)
* [Weight Initialization](#weight-initialization)
* [Batch Normalization](#batch-normalization)

## Softmax and Cross-Entropy

A classifier has one output neuron per class: one for "cat", one for "dog", one for "bird", and so on. We want those outputs to be *probabilities*: how confident the network is that the input belongs to each class. Softmax turns the output layer's raw values into probabilities, and cross-entropy is the cost function designed to go with it. Used together, they also make the output layer's gradient very simple.

![The output layer produces logits 2.0, 1.0 and 0.1 for cat, dog and bird; softmax turns them into probabilities 0.66, 0.24 and 0.10; cross-entropy compares them with the one-hot target 1, 0, 0 to give C = -log(0.66) = 0.42; the gradient delta[L] = a[L] - y = [-0.34, 0.24, 0.10] is sent back to the output layer](images/SoftmaxOverview.png)

### Softmax

Softmax replaces the sigmoid (the activation function from Part One) in the output layer. It takes the vector `z[L]` (the raw values are often called **logits**) and turns it into a vector `a[L]` whose entries are all positive and add up to 1:

```
a[L][i] = exp(z[L][i]) / sum over j of exp(z[L][j])
```

Notice how all part of `z[L]` are involved in computing each element of `a[L]`. All elements of `a[L]` will add up to 1.

![Softmax: a_i^[L] equals e to the z_i^[L], divided by the sum from j = 1 to n of e to the z_j^[L], where n is the number of output neurons](images/SoftmaxFormula.png)

In words: raise `e` to the power of each value, then divide each result by the total so they add up to 1.

```
z[L]          = [2.0,  1.0,  0.1]           // cat, dog, bird
exp(z[L])     = [7.39, 2.72, 1.11]          // total = 11.21
a[L]          = [0.66, 0.24, 0.10]          // each divided by 11.21; adds up to 1
```

The network says "cat" with 66% confidence.

**Why exponentials?**

* **Always positive.** `exp` of any number is positive, so negative logits are fine. Simply dividing each `z` by the sum of the `z`s would break as soon as one was negative.
* **Order is preserved.** The largest logit always gets the largest probability.
* **Bigger gaps are amplified.** A logit that is 1 larger gets `e` ≈ 2.7 times the probability. This lets the network become very confident when the evidence is strong. That's where the name comes from: it is a "soft" version of picking the maximum.
* **Only the differences matter.** Adding the same number to every logit doesn't change the result, because `exp(z + c) = exp(z) * exp(c)` and the `exp(c)` cancels out in the division.
* **The derivative is simple** (see below).

**Softmax is different from sigmoid in one important way.** Sigmoid works on each neuron separately: `a[L][i]` depends only on `z[L][i]`. In softmax, every output depends on *every* logit, because they all share the same denominator. Raising the "cat" logit lowers the "dog" and "bird" probabilities. The outputs compete with each other.

#### Code Implementation

In code, subtract the maximum first. `exp(1000)` overflows a float. Because only differences matter, you can subtract the largest logit from all of them before exponentiating, which gives the same answer without overflow:

```python
def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()
```

_(With only two classes, softmax reduces to the sigmoid. Sigmoid is a two-class softmax in disguise.)_

### Cross-Entropy Loss

For classification, `y` is **one-hot**: 1 for the correct class and 0 for every other class. The cross-entropy cost is:

```
C = -sum(y * log(a[L]))         // log is the natural log; * is entry by entry
```

CLAUDE: make a markdown table showing each y part, each a[L] part, and each log(a[L]) part. The bottom row will show the sum. Use numbers from the cat, dog, bird example above.

Because `y` is zero everywhere except the correct class, the sum collapses to one term:

```
C = -log(a[L][correct])         // "how much probability did you give the right answer?"
```

So the cost only looks at the probability the network gave to the correct class. The probabilities of the wrong classes still matter indirectly: softmax outputs must add up to 1, so any probability given to a wrong class is taken away from the correct one.

**Why not squared error?** Compare the two costs as the probability given to the correct class goes down:

| Probability of correct class | Cross-entropy `-log(p)` | Squared error on that output `(1 - p)^2` |
|---|---|---|
| 0.9  | 0.11 | 0.01 |
| 0.7  | 0.36 | 0.09 |
| 0.5  | 0.69 | 0.25 |
| 0.1  | 2.30 | 0.81 |
| 0.01 | 4.61 | 0.98 |

Squared error can never exceed 1 per output, so being *confidently wrong* costs hardly more than being somewhat wrong. Cross-entropy grows without limit as `p` approaches 0, so it punishes confident wrong answers heavily. That is the behavior we want from a classifier.

The bigger reason has to do with gradients. With sigmoid and squared error, a confidently wrong output neuron learns *slowly* (see the next section). Cross-entropy fixes that.

_(The name comes from information theory. Cross-entropy measures how badly the predicted distribution `a[L]` matches the true distribution `y`. You don't need that background to use it.)_

### Why `delta[L]` Becomes `a[L] - y`

In Part One, the output layer's `delta` with sigmoid and squared error was:

```
delta[L] = 2 * (a[L] - y) ⊙ a[L] ⊙ (1 - a[L])         // = 2 * (a[L] - y) ⊙ σ'(z[L])
```

With softmax and cross-entropy, it becomes:

```
delta[L] = a[L] - y
```

No `σ'` term and no factor of 2: the gradient is simply "what you predicted minus what was right."

**The derivation** follows the same chain rule as Part One, `delta[L] = dC/dz[L]`. The only new thing is that each output `a[i]` depends on every logit `z[j]`, so we sum over all the paths from `z[j]` to the cost, the same way that backpropagation sums over paths. (Below, all values are in layer L, so the `[L]` is dropped.)

1. **Cost with respect to the outputs:** `C = -sum(y * log(a))`, so `dC/da[i] = -y[i] / a[i]`.
2. **Outputs with respect to the logits** (the softmax derivative):
   ```
   da[i]/dz[j] = a[i] * (1 - a[i])     if i == j     // same form as the sigmoid's derivative
   da[i]/dz[j] = -a[i] * a[j]          if i != j     // raising z[j] lowers every other output
   ```
   Both cases together: `da[i]/dz[j] = a[i] * ([i == j] - a[j])`, where `[i == j]` is 1 when `i` equals `j` and 0 otherwise.
3. **Chain them together, summing over every output `i`:**
   ```
   dC/dz[j] = sum over i of  dC/da[i] * da[i]/dz[j]
            = sum over i of  (-y[i] / a[i]) * a[i] * ([i == j] - a[j])
            = sum over i of  -y[i] * ([i == j] - a[j])          // the a[i] cancels
            = -y[j] + a[j] * sum(y)
            = a[j] - y[j]                                       // because y adds up to 1
   ```

The `a[i]` from the softmax derivative cancels against the `1 / a[i]` from the log. That cancellation is why these two functions are always used together.

Using the example from above, where the correct answer is "cat":

```
a[L]      = [0.66, 0.24, 0.10]
y         = [1,    0,    0   ]
delta[L]  = [-0.34, 0.24, 0.10]       // raise the cat logit; lower dog and bird
```

**Why this matters.** Suppose an output neuron should output 1 but outputs 0.01. Compare the two versions of `delta` for that neuron:

```
sigmoid + squared error:   2 * (0.01 - 1) * 0.01 * (1 - 0.01)  ≈  -0.02
softmax + cross-entropy:   0.01 - 1                            =  -0.99
```

With sigmoid, the neuron is saturated: the curve is nearly flat at 0.01, so `σ'` is close to 0. That shrinks the gradient almost to nothing, *exactly when the network is most wrong*. With cross-entropy, the gradient is proportional to how wrong the output is, so big mistakes produce big corrections. This is also the first case of the problem covered in the next section: multiplying by small `σ'` values slows learning down.

Everything else in backpropagation stays the same. `delta[L]` feeds into `dC/dW[L] = delta[L] * a[L-1]ᵀ` and `delta[L-1] = (W[L]ᵀ * delta[L]) ⊙ σ'(z[L-1])` exactly as in Part One.

**In practice:** frameworks combine the two into one function that takes the raw logits, because computing softmax and then `log` separately can produce `log(0)`. In PyTorch, `nn.CrossEntropyLoss` expects logits, *not* softmax outputs, so don't put a softmax layer in front of it.

## Vanishing Gradients and ReLU

Why deep networks using the sigmoid learn slowly, and the activation function that fixed it.

### Vanishing Gradients

To cover: in Part One's `delta[l-1] = (W[l]ᵀ * delta[l]) ⊙ σ'(z[l-1])`, every layer multiplies by `σ'`, which is at most 0.25. Over many layers the blame shrinks toward zero, so the early layers barely learn. Also mention the opposite problem, exploding gradients.

### ReLU and Its Variants

To cover: `ReLU(z) = max(0, z)` has a slope of exactly 1 for positive inputs, so the blame passes back without shrinking. Also its weak spot ("dead" neurons that output 0 forever), and the variants that address it (Leaky ReLU, GELU).

## Optimizers

Ways of using the gradient that work better than plain gradient descent.

### Stochastic Gradient Descent

To cover: updating after each minibatch instead of after the whole training set, why the noise this adds is acceptable or even helpful, and how to choose a batch size.

### Momentum

To cover: keeping a running average of recent gradients, so updates build up speed in consistent directions and smooth out zig-zagging. The submarine analogy from Part One extends naturally to a rolling ball.

### Adam

To cover: the most widely used optimizer. It combines momentum with a separate, automatically adjusted step size for each weight. Its default settings work reasonably well for most problems.

### Learning Rate Schedules

To cover: changing the learning rate during training, such as a short warm-up at the start and a gradual decrease (decay) afterwards.

## Generalization

Making sure the network works on data it hasn't seen, instead of memorizing its training data.

### Training, Validation and Test Sets

To cover: splitting the data three ways, what each part is used for, and why the test set must only be used once, at the end.

### Recognizing Overfitting

To cover: reading training and validation loss curves. When training loss keeps falling but validation loss starts rising, the network is memorizing.

### Weight Decay

To cover: adding a penalty for large weights to the cost (L2 regularization), which keeps the network's function simpler and smoother.

### Dropout

To cover: randomly switching off a fraction of neurons during each training step, so the network can't rely on any single neuron. It's turned off when the network is used for real.

### Early Stopping

To cover: stopping training when validation loss stops improving, and keeping the best version of the weights seen so far.

## Weight Initialization

To cover: why weights can't all start at the same value (every neuron in a layer would learn the same thing), why their starting size matters for vanishing and exploding gradients, and the standard schemes (Xavier/Glorot for sigmoid and tanh, He for ReLU).

## Batch Normalization

To cover: rescaling each layer's values to a consistent range during training, which makes deep networks train faster and less sensitive to initialization and learning rate. Also mention layer normalization, its relative used in Transformers.
