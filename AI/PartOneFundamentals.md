# Fundamentals of ANNs

[Return to parent document](./README.md)

_(Author's note: I wrote this in "dialog" with Claude. That is, I'd ask it to explain basic concepts related to the operation and training of simple neural networks, and it would give me lengthy answers that I wouldn't find all that intuitive, though they were detailed enough. So, I broke my exploration down into small, bite-sized chunks and had Claude explain whatever wasn't obvious enough to me. As I proceeded, I also asked it to generate diagrams for me, which it did a very impressive job at. As with most members of Homo Sapiens, I need images and metaphors to help me visualize abstract concepts. All of this was a slow, painstaking process (for me, that is), but it's resulted in a document that makes good sense to my particular brain. The math is no longer so intimidating._

_As you might guess, seeing Claude handle a combination of linear algebra and calculus with no apparent difficulty and no noteworthy mistakes that I detected, leaves me worried about the impact of this technology on the STEM job market.)_

**Contents**

* [The Basic Structure](#the-basic-structure)
* [How a Neuron Computes](#how-a-neuron-computes)
* [How Learning Happens](#how-learning-happens)
  * [Intuition](#intuition)
  * [Mathematics](#mathematics)
  * [Dealing With the Bias](#dealing-with-the-bias)
  * [Backpropagation](#backpropagation)
* [Key Terminology](#key-terminology)

An artificial neural network (ANN) is a computational model loosely inspired by how biological brains process information. It learns patterns from data by adjusting internal parameters through repeated exposure to examples.

![A neural network takes input data, such as pixel values, and produces a prediction](images/ANNOverview.png)    
`An image created by Claude. It wrote a Python program to draw this.`

## The Basic Structure

![A neural network with an input layer, two hidden layers and an output layer](images/ANNLayers.png)

A neural network is made of neurons (also called nodes or units) organized into layers:
* Input layer — receives the raw data (e.g., pixel values of an image)
* Hidden layers — intermediate layers that transform the data; "deep" learning just means having many of these
* Output layer — produces the final prediction (e.g., "cat" or "dog")

Each neuron in one layer connects to neurons in the next layer via weights, which are numerical values representing the strength of each connection. Each neuron also has a bias, a constant added to shift the output.

![A single neuron: inputs multiplied by weights, summed with the bias, then passed through an activation function](images/SingleNeuron.png)

## How a Neuron Computes

For each neuron, the process is:
* Multiply each input by its corresponding weight
* Sum the results and add the bias
* Pass that sum through an activation function (like ReLU, sigmoid, or tanh) which introduces non-linearity, allowing the network to learn complex patterns

<img src="images/ActivationReLU.png" alt="ReLU activation function" width="32%"> <img src="images/ActivationSigmoid.png" alt="Sigmoid activation function" width="32%"> <img src="images/ActivationTanh.png" alt="Tanh activation function" width="32%">

Neuron representation: `output = activation_fn(w1 * x1 + w2 * x2 + ... + wn * xn + bias)`

Matrix math for one layer: 

`output = activation(W * input + bias)`

`W` is a matrix in which each row represents the weights applied to inputs coming into a particular neuron in the current layer.

`input` is a vector in which each entry represents an input's value (i.e. the strength of the output of a neuron in the previous layer).

`bias` is a vector of bias values, one entry for each neuron in the current layer.

![One layer as matrix math: the weight matrix times the input vector, plus the bias vector, then the activation function](images/LayerMatrix.png)

## How Learning Happens

Training a neural network involves four key concepts:
* Forward propagation — data flows from input to output, producing a prediction
* Loss function — measures how wrong the prediction is compared to the true answer (e.g., mean squared error, cross-entropy)
* Backpropagation — the error is propagated backward through the network to compute how much each weight and bias contributed to the mistake. This is called the gradient.
* Gradient descent — the computed gradient is used to update the weights and biases

**Intuiting gradient descent**: Imagine a small submarine trying to find the deepest point in a body of water. The submarine has limited visibility distance. It descends to the lake/sea floor, then observes the slope of the floor at that point. From there, it attempts to follow the slope deeper. However, it could run into local minima, the deepest point in one part of the body of water, but not the deepest point overall.

![A bowl-shaped cost curve with its minimum in the center, and a line showing the slope at a point on the left side](images/GradientDescentBowl.png)

With backpropagation, we compare desired output of the final layer to actual output, which tells us how to adjust that layer's weights and biases. The blame for the error is then propagated backwards from higher layers to lower, giving the adjustments for each earlier layer. The adjustments are applied once every layer's have been worked out.

### Intuition

There is a cost function that we want to minimize as learning happens. To find the total cost, add up squares of differences between outputs and what was expected. That's the cost. At least, it's one method of computing the cost. There are others that are used in industry.

For each individual output neuron, we want to nudge its output towards target value. Can only do this by adjusting the neuron's weights (on inputs) and bias. 

Over training, we want to generate a negative gradient of cost function: a vector containing the nudges from all examples averaged together. Can also use a minibatch, a randomly chosen subset of examples.

![A network's three output neurons produce a[L] = 0.8, 0.3, 0.1; next to them are the expected outputs y = 1.0, 0.0, 0.0 and the squared differences 0.04, 0.09, 0.01, which sum to the cost C = 0.14](images/CostExample.png)

```
a[L]           = [0.8, 0.3, 0.1]
y              = [1.0, 0.0, 0.0]
(a[L] - y)^2   = [0.04, 0.09, 0.01]    // a vector: each output neuron's squared error
C              = 0.04 + 0.09 + 0.01 = 0.14    // the cost: one number
```

### Mathematics

Question: how sensitive is Cost function `C` to changes in `W[L]`? What is `dC/dW[L]`? Think of it as "sensitivity of cost function with respect to W".

_Note: from here on, this document will generally assume use of the squared-errors cost function and the sigmoid activation function. Deployed machine-learning systems tend to use other functions. However, these two are helpful for learning purposes._

Mathematical notation:

`a[L]`: activation at layer L (each entry in vector represents output of a neuron)   
`a[L-1]`: activation at layer L-1 (also a vector, of course)   
`y`: desired output   
`W[L]`: matrix of weights for neurons in layer L. Each row is for a particular neuron.

Cost function
`C = sum((a[L] - y)^2)`: C is a scalar

Activation
`a[L] = sigmoid(z[L])`   
`z[L] = W[L] * a[L-1] + b[L]`   
`a[L] = sigmoid(W[L] * a[L-1] + b[L])`   

Nudging `W[L]` causes nudge to `z[L]`, which causes nudge to `a[L]`, which nudges `C`. We want to move `C` towards 0.

**Calculating Derivatives**

To find out by how **MUCH** to nudge `W[L]`, we need `dC/dW[L]`. To find `dC/dW[L]`, we should use the chain rule from calculus.

> In brief:
> `if f(x) = h(g(x)) then f'(x) = h'(g(x)) * g'(x)`

Chain rule applied:    
`dC/dW[L] = dz[L]/dW[L] * da[L]/dz[L] * dC/da[L]` 

![dC/dW[L] = dz[L]/dW[L] times da[L]/dz[L] times dC/da[L], with the parts that cancel shown in matching colors](images/ChainRuleFormula.png)

> Deeper Explanation:
> See [this document](./docs/ChainRule.md)

Table of parts:

| Part | Equal To                        | Reference                     |
|------|---------------------------------|-------------------------------|
| `dC/da[L]` | `= 2 * (a[L] - y)`              | `C = sum((a[L] - y)^2)`       | 
| `da[L]/dz[L]` | `= a[L] * (1 - a[L])` | `a[L] = sigmoid(z[L])`        |    
| `dz[L]/dW[L]` | `= a[L-1]`                      | `z[L] = W[L] * a[L-1] + b[L]` |   

_Note 1: It's not necessarily obvious, but the derivative of `C = (a1 - y1)^2 + (a2 - y2)^2 + (a3 - y3)^2` (if 3 neurons) over `a[L]` results in a vector where derivatives are taken separately for `a1`, `a2`, and `a3`. Thus, the `sum()` disappears._

_Note 2: derivative of `sigmoid(z[L])` is `sigmoid(z[L]) * (1 - sigmoid(z[L]))`, which can be rewritten to `a[L] * (1 - a[L])`_

The parts combine like so: 

```
delta    = 2 * (a[L] - y) * a[L] * (1 - a[L])    // a vector that's built element-by-element
dC/dW[L] = delta * a[L-1]^T                      // outer product: a matrix, the same shape as W[L]
```
> Outer product:
> Every entry of vector `v1` times every entry of vector `v2`, resulting in an m x n matrix, where `v1` has `m` entries and `v2` has `n`

`dC/dW[L]` comes out as a matrix; it holds one nudge for every weight. The entry in row `j`, column `k` says how sensitive the cost is to the weight going from neuron `k` in layer L-1 into neuron `j` in layer L:

![The weight gradient is the outer product of delta (one entry per neuron in layer L) and the transposed activations of layer L-1, giving a matrix the same shape as W](images/WeightGradient.png)

### Dealing With the Bias

*The bias* works the same way. Since `z[L] = W[L] * a[L-1] + b[L]`, nudging `b[L]` moves `z[L]` by the same amount, so `dz[L]/db[L] = 1` and `dC/db[L] = da[L]/dz[L] * dC/da[L]`.

| Part | Equal To | Reference                     |
|------|----------|-------------------------------|
| `dC/da[L]` | `= 2 * (a[L] - y)` | `C = sum((a[L] - y)^2)`       |
| `da[L]/dz[L]` | `= a[L] * (1 - a[L])` | `a[L] = sigmoid(z[L])`        |
| `dz[L]/db[L]` | `= 1` | `z[L] = W[L] * a[L-1] + b[L]` |

```
dC/db[L] = 2 * (a[L] - y) * a[L] * (1 - a[L])
```

This is the same as `delta` from above, so the bias gradient is a vector with one entry per neuron in layer L, the same shape as `b[L]`.

### Backpropagation

Intuition: 

In training, we can only adjust weights and biases, nothing else. If we start at a final output neuron, the amount of "blame" that we assign it for the cost is proportional to how strongly the neuron's actual output varied from the expected output. The blame that each input gets is proportional to the strength of the signal flowing in (i.e. output of a preceding neuron). Therefore, the weight adjustment for each of the neuron's inputs is proportional to both the neuron's blame and the output of the connected neuron in the earlier layer.

For an analogy about how this works in a full neural network, imagine a corporate project that fails. The person in charge compares the result with what was wanted and decides how much each direct report should have done differently. Each of those people then passes blame on to their own team, in proportion to how much they relied on each member. Nobody tells the junior staff what the right answer was. They only learn how the people they report to wanted things to be different.

![Blame flows backward: the boss gives most of the blame to PM 1, some to PM 2 and very little to PM 3; each manager divides their share among the staff they rely on, and each staff member's blame is the sum of the shares they receive](images/BlameAnalogy.png)    
_(To see my exchange with Claude that led to this diagram, visit [this page](./docs/ClaudeSample.md))_

**The problem with earlier layers.** For the final layer, the calculation started from `dC/da[L] = 2 * (a[L] - y)`: how much the cost changes when each output changes. For layer L-1 we want the same thing, `dC/da[L-1]`: "how much does the cost care about this hidden neuron's output?" But hidden neurons have no target `y`. Nobody says what neuron 2 of a hidden layer *should* output.

**The answer: hidden neurons are blamed through their connections.** A hidden neuron affects the cost only through the neurons it feeds into, and each of those already has a `delta` saying how sensitive the cost is to that neuron, i.e. its blame. So hidden neuron `k`'s share of the blame is the sum, over every neuron `j` it feeds into, of (the connecting weight) × (that neuron's `delta`):

```
dC/da[L-1][k] = W[L][1][k] * delta[L][1] + W[L][2][k] * delta[L][2] + ... + W[L][n][k] * delta[L][n]
```

_(Note: neuron `k` is in layer `L-1`, while neuron `j` is in layer `L`. A neuron's delta gives us the amount of blame assigned to that neuron.)_

* **Why the weight?** If the connection is strong, changing neuron `k`'s output moves neuron `j` a lot, so `k` shares more of `j`'s problem. If the weight is 0, `k` has no say in `j` and gets none of its blame.
* **Why the sum?** Neuron `k` feeds into *every* neuron in layer L, so it affects the cost along several paths. When something affects a result along several paths, the chain rule adds the paths together.

In matrix form, the whole sum, for every neuron in layer L-1 at once, is `W[L]ᵀ * delta[L]`. The transpose is there because column `k` of `W[L]` holds the weights going *out* of neuron `k`.

![Hidden neuron 2 in layer L-1 receives blame from each neuron in layer L, weighted by the connecting weight: dC/da2 = W12 delta1 + W22 delta2 + W32 delta3](images/BackpropBlame.png)

**Then layer L-1 works just like the final layer.** `dC/da[L-1]` takes the place of `2 * (a[L] - y)`, and everything after that is the same as before. Below, `⊙` means multiplying entry by entry (what the `delta` formula above writes as `*`), so that it can't be confused with the matrix multiplication in `W[L]ᵀ * delta[L]`:

```
delta[L-1]  = (W[L]ᵀ * delta[L]) ⊙ a[L-1] ⊙ (1 - a[L-1])     // compare: delta[L] = 2 * (a[L] - y) ⊙ a[L] ⊙ (1 - a[L])
dC/dW[L-1]  = delta[L-1] * a[L-2]ᵀ                           // outer product, the same pattern as dC/dW[L]
dC/db[L-1]  = delta[L-1]
```

For layer L-2, use `W[L-1]ᵀ * delta[L-1]` in the same way, and so on back to the first hidden layer. Each layer passes its `delta` back to the layer before it, which is where the name "backpropagation" comes from.

![Backpropagation: a forward pass computes every z and a, then a backward pass builds each layer's delta from the delta of the layer after it, and each delta gives that layer's weight and bias gradients](images/BackpropFlow.png)

**Why work backward?** With one neuron per layer, so that everything is a number, the chain for a weight two layers from the end is:

```
dC/dW[L-1] = a[L-2] * σ'(z[L-1]) * W[L] * σ'(z[L]) * 2 * (a[L] - y)
                                          \______ delta[L] _______/
                                   \_________ dC/da[L-1] _________/
```

It's just a longer chain. Its right-hand end is `delta[L]` from the final layer's calculation, and `W[L] * delta[L]` is `dC/da[L-1]`, the hidden neuron's share of the blame. Every weight in layer L-1 shares that end of the chain, and every weight in earlier layers shares an even longer piece of it. Backpropagation works out each shared piece **once**, starting at the output, and reuses it on the way back. Otherwise the same products would be recomputed for each of the network's weights, which can number in the millions.

_(Note: the steps below don't assume the use of a sigmoid activation function; it could be another. However, they do assume the use of squared-error cost.)_

**The algorithm, for one training example:**
1. **Forward pass:** run the input through the network, saving every `z` and `a`.
2. **Output layer:** `delta[L] = 2 * (a[L] - y) ⊙ σ'(z[L])`.
3. **For each layer `l`, from L back to 2:**
   * weight gradient: `dC/dW[l] = delta[l] * a[l-1]ᵀ`
   * bias gradient: `dC/db[l] = delta[l]`
   * pass the blame back: `delta[l-1] = (W[l]ᵀ * delta[l]) ⊙ σ'(z[l-1])`
4. **For layer 1:**
   * weight gradient: `dC/dW[1] = delta[1] * a[0]ᵀ` (`a[0]` is the input)
   * bias gradient: `dC/db[1] = delta[1]`
5. **Update** every weight and bias with gradient descent: `W[l] = W[l] - learning_rate * dC/dW[l]`, and the same for `b[l]`.

With the sigmoid, `σ'(z[l]) = a[l] ⊙ (1 - a[l])`.

*Adding up the examples.* `dC/dW[L]` is for one training example. The real gradient entry for `W[L]` is the average of that value over all the examples (or over a minibatch). Doing this for every weight and bias gives the gradient vector, and the negative gradient is the set of nudges described above.

## Key Terminology

**Epoch** — one complete pass through the entire training dataset   
**Batch** — a subset of training examples processed together before updating weights   
**Overfitting** — when a model memorizes training data but fails on new data   
**Regularization** — techniques (like dropout or weight decay) that reduce overfitting   
**Hyperparameters** — settings you choose before training (learning rate, number of layers, batch size), as opposed to weights, which the network learns   
**Gradient** — the direction and magnitude of change in the loss with respect to the weights and biases

