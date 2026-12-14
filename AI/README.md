# AI Cheat Sheet

![](./images/JurassicParkHumor.JPG)    
`Also: "eaten by dinosaurs"`

# Fundamentals

## ANN

An artificial neural network (ANN) is a computational model loosely inspired by how biological brains process information. It learns patterns from data by adjusting internal parameters through repeated exposure to examples.

![A neural network takes input data, such as pixel values, and produces a prediction](images/ANNOverview.png)    
`An image created by Claude. It wrote a Python program to draw this.`

### The Basic Structure

![A neural network with an input layer, two hidden layers and an output layer](images/ANNLayers.png)

A neural network is made of neurons (also called nodes or units) organized into layers:
* Input layer — receives the raw data (e.g., pixel values of an image)
* Hidden layers — intermediate layers that transform the data; "deep" learning just means having many of these
* Output layer — produces the final prediction (e.g., "cat" or "dog")

Each neuron in one layer connects to neurons in the next layer via weights, which are numerical values representing the strength of each connection. Each neuron also has a bias, a constant added to shift the output.

![A single neuron: inputs multiplied by weights, summed with the bias, then passed through an activation function](images/SingleNeuron.png)

### How a Neuron Computes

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

### How Learning Happens

Training a neural network involves three key concepts:
* Forward propagation — data flows from input to output, producing a prediction
* Loss function — measures how wrong the prediction is compared to the true answer (e.g., mean squared error, cross-entropy)
* Backpropagation — the error is propagated backward through the network to compute how much each weight contributed to the mistake
    * Gradient descent — an optimization algorithm that nudges weights in the direction that reduces the loss; the learning rate controls how big each nudge is

**Intuiting gradient descent**: Imagine a small submarine trying to find the deepest point in a body of water. The submarine has limited visibility distance. It descends to the lake/sea floor, then observes the slope of the floor at that point. From there, it attempts to follow the slope deeper. However, it could run into local minima, the deepest point in one part of the body of water, but not the deepest point overall.

![A bowl-shaped cost curve with its minimum in the center, and a line showing the slope at a point on the left side](images/GradientDescentBowl.png)

With backpropagation, we compare desired output of a layer to actual output, then apply an adjustment to that layer's weights. Adjustment is propagated backwards from higher layers to lower.

#### Intuition

There is a cost function that we want to minimize as learning happens. To find the total cost, add up squares of differences between outputs and what was expected. 

For each individual output neuron, we want to nudge its output towards target value. Can only do this by adjusting the neuron's weights (on inputs). 

Over training, we want to generate a begative gradient of cost function: a vector containing the nudges from all examples added together. Can also use a minibatch, a randomly chosen subset of examples.

#### Mathematics

Question: how sensitive is Cost function `C` to changes in `w[L]`? What is `dC/dW[L]`? Think of it as "sensitivity of cost function with respect to W".

Mathematical notation:

`a[L]`: activation at layer L (each entry in vector represents output of a neuron)   
`a[L-1]`: activation at layer L-1 (also a vector, of course)   
`y`: desired output   
`w[L]`: matrix of weights for neurons in layer L

Cost function
`C = (a[L] - y)^2`: C is a vector

Activation
`a[L] = sigmoid(z[L])`   
`z[L] = W[L] * a[L-1] + b[L]`   
`a[L] = sigmoid(W[L] * a[L-1] + b[L])`   

**Derivatives**

Nudging `W[L]` causes nudge to `z[L]`, which causes nudge to `a[L]`, which nudges `C`.

`dC/dW[L] = dz[L]/dW[L] * da[L]/dz[L] * dC/da[L]` (use of the chain rule)      

![dC/dW[L] = dz[L]/dW[L] times da[L]/dz[L] times dC/da[L], with the parts that cancel shown in matching colors](images/ChainRuleFormula.png)

*Explanation: `C` relies on `a[L]`, which relies on `z[L]`, which relies on `W[L]`. First we get `dC/da[L]`, then we multiply by `da[L]/dz[L]` to cancel out `da[L]` part, then we multiply by `dz[L]/dw[L]` to cancel `dz[L]` part.*

| Part | Equal To                        | Reference                     |
|------|---------------------------------|-------------------------------|
| `dC/da[L]` | `= 2 * (a[L] - y)`              | `C = (a[L] - y)^2`            | 
| `da[L]/dz[L]` | `= a[L] * (1 - a[L])` | `sigmoid(z[L])`                 |    
| `dz[L]/dw[L]` | `= a[L-1]`                      | `z[L] = w[L] * a[L-1] + b[L]` |   

Note: derivative of `sigmoid(z[L])` is `sigmoid(z[L]) * (1 - sigmoid(z[L]))`, which can be rewritten to `a[L] * (1 - a[L])`

```
dC/dW[L] = 2 * (a[L] - y) * a[L] * (1 - a[L]) * a[L-1] 
```

*Is this right?* Yes, when each layer has just one neuron, so every symbol is a single number. With whole layers, the symbols are vectors and matrices, and two things change.

First, the cost is a single number, not a vector (the note under "Cost function" above says vector). It's the squared differences added up over all the output neurons: `C = sum((a[L] - y)^2)`. Each output neuron `j` contributes its own term, `(a[L][j] - y[j])^2`.

Second, the parts combine in two different ways:

```
delta    = 2 * (a[L] - y) * a[L] * (1 - a[L])   // element by element: a vector, one entry per neuron in layer L
dC/dW[L] = delta * a[L-1]^T                      // outer product: a matrix, the same shape as W[L]
```

So `dC/dW[L]` is a matrix, and it has to be: it holds one nudge for every weight. The entry in row `j`, column `k` says how sensitive the cost is to the weight going from neuron `k` in layer L-1 into neuron `j` in layer L:

`dC/dW[L][j][k] = delta[j] * a[L-1][k]`

That's your formula with subscripts added. Along a row, `delta[j]` stays the same: it's about neuron `j`, combining how wrong its output is with how responsive its sigmoid is. Down a column, `a[L-1][k]` stays the same: it's how active input neuron `k` was. Multiplying a column vector by a row vector (an outer product) fills in exactly this grid:

![The weight gradient is the outer product of delta (one entry per neuron in layer L) and the transposed activations of layer L-1, giving a matrix the same shape as W](images/WeightGradient.png)

`delta` is worth giving a name because it gets reused. It's `dC/dz[L]`, and both the bias gradient (below) and the step back to layer L-1 start from it.

*Deeper Explanation*:

See [this document](./docs/ChainRule.md)

#### Dealing With the Bias

*The bias* works the same way. Since `z[L] = w[L] * a[L-1] + b[L]`, nudging `b[L]` moves `z[L]` by the same amount, so `dz[L]/db[L] = 1` and `dC/db[L] = da[L]/dz[L] * dC/da[L]`.

| Part | Equal To | Reference |
|------|----------|-----------|
| `dC/da[L]` | `= 2 * (a[L] - y)` | `C = (a[L] - y)^2` |
| `da[L]/dz[L]` | `= a[L] * (1 - a[L])` | `a[L] = sigmoid(z[L])` |
| `dz[L]/db[L]` | `= 1` | `z[L] = w[L] * a[L-1] + b[L]` |

```
dC/db[L] = 2 * (a[L] - y) * a[L] * (1 - a[L])
```

That's exactly `delta` from above, so the bias gradient is a vector with one entry per neuron in layer L, the same shape as `b[L]`.

#### Backpropagation

Intuition: in training, we can only adjust weights and biases, nothing else. For each neuron whose activation value (output) we want to shift, we should adjust its weights in proportion to activation values of neurons in previous layer, i.e. the input values. 

*Going further back is the "back" in backpropagation.* To adjust an earlier layer's weights, you need to know how the cost depends on `a[L-1]`. It's the same chain, ending at a different link: `dC/da[L-1] = dz[L]/da[L-1] * da[L]/dz[L] * dC/da[L]`, where `dz[L]/da[L-1] = w[L]`. Then `a[L-1]` depends on `w[L-1]` in the same way that `a[L]` depends on `w[L]`, so you keep extending the chain one layer at a time. Each layer reuses the product already worked out for the layer after it, which is why the error is computed from the output backward.

*Adding up the examples.* `dC/dw[L]` is for one training example. The real gradient entry for `w[L]` is the average of that value over all the examples (or over a minibatch). Doing this for every weight and bias gives the gradient vector, and the negative gradient is the set of nudges described above.

### Key Terminology

**Epoch** — one complete pass through the entire training dataset   
**Batch** — a subset of training examples processed together before updating weights   
**Overfitting** — when a model memorizes training data but fails on new data   
**Regularization** — techniques (like dropout or weight decay) that prevent overfitting   
**Hyperparameters** — settings you choose before training (learning rate, number of layers, batch size), as opposed to weights, which the network learns   
**Gradient** — the direction and magnitude of change in the loss with respect to a weight   



