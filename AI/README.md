# AI Cheat Sheet

![](./images/JurassicParkHumor.JPG)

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

Neuron representation: `output = activation_fn(w1 * ip1 + w2 * ip2 + ... + wn * ipn + bias)`

Matrix math for one layer: 

`v_output = activation(W * v_input + v_bias)`

`W` is a matrix in which each row represents the weights applied to inputs coming into a particular neuron in the current layer.

`v_input` is a vector in which each entry represents an input's value (i.e. the strength of the output of a neuron in the previous layer).

`v_bias` is a vector of bias values, one entry for each neuron in the current layer.

![One layer as matrix math: the weight matrix times the input vector, plus the bias vector, then the activation function](images/LayerMatrix.png)

### How Learning Happens

Training a neural network involves three key concepts:
* Forward propagation — data flows from input to output, producing a prediction
* Loss function — measures how wrong the prediction is compared to the true answer (e.g., mean squared error, cross-entropy)
* Backpropagation — the error is propagated backward through the network to compute how much each weight contributed to the mistake
    * Gradient descent — an optimization algorithm that nudges weights in the direction that reduces the loss; the learning rate controls how big each nudge is

**Intuiting gradient descent**: Imagine a small submarine trying to find the deepest point in a body of water. The submarine has limited visibility distance. It descends to the lake/sea floor, then observes the slope of the floor at that point. From there, it attempts to follow the slope deeper. However, it could run into local minima, the deepest point in one part of the body of water, but not the deepest point overall.

IMAGE_REQUEST: show a bowl-shaped curve, a plot of some function in the form y = f(x). The lowest spot on the bowl will be in the center. On one side of the bowl, draw a line segment indicating the slope at that point.

With backpropagation, we compare desired output of a layer to actual output, then apply an adjustment to that layer's weights. Adjustment is propagated backwards from higher layers to lower.

#### Intuition

Want to minimize cost function. To find the total cost, add up squares of differences between outputs and what was expected. 

For each individual output neuron, want to nudge towards target value. Can only do this by adjusting the neuron's weights. 

Negative gradient of cost function: a vector containing the nudges from all examples added together. Can also use a minibatch, a randomly chosen subset of examples.

Question: how sensitive is Cost function `C` to changes in `w[L]`? What is `dC/dW[L]`? Think of it as "sensitivity of cost function with respect to W".

Mathematical notation:

`a[L]`: activation at layer L (each entry in vector represents output of a neuron)   
`a[L-1]`: activation at layer L-1 (also a vector, of course)   
`y`: desired output   
`w[L]`: matrix of weights for neurons in layer L

Cost function
`C = (a[L] - y)^2`: C is a vector

`a[L] = sigmoid(z[L])`   
`z[L] = W[L] * a[L-1] + b[L]`   
`a[L] = sigmoid(W[L] * a[L-1] + b[L])`   

**Derivatives**

Nudging `W[L]` causes nudge to `z[L]`, which causes nudge to `a[L]`, which nudges `C`.

`dC/dW[L] = dz[L]/dW[L] * da[L]/dz[L] * dC/da[L]` (use of the chain rule)      

IMAGE_REQUEST: make an image of the formula directly above

*Explanation: `C` relies on `a[L]`, which relies on `z[L]`, which relies on `W[L]`. First we get `dC/da[L]`, then we multiply by `da[L]/dz[L]` to cancel out `da[L]` part, then we multiply by `dz[L]/dw[L]` to cancel `dz[L]` part.*

| Part | Equal To                        | Reference                     |
|------|---------------------------------|-------------------------------|
| `dC/da[L]` | `= 2 * (a[L] - y)`              | `C = (a[L] - y)^2`            | 
| `da[L]/dz[L]` | `= sigmoid(z[L]) * (1 - sigmoid(z[L]))` | `sigmoid(z[L])`                 |    
| `dz[L]/dw[L]` | `= a[L-1]`                      | `z[L] = w[L] * a[L-1] + b[L]` |   

Note: derivative of `sigmoid(z[L])` is `sigmoid(z[L]) * (1 - sigmoid(z[L]))`, which can be rewritten to `a[L] * (1 - a[L])`

```
dC/dW[L] = 2 * (a[L] - y) * a[L] * (1 - a[L]) * a[L-1] 
```

CLAUDE: is the above actually right?

*Deeper Explanation*:

See [this document](./docs/ChainRule.md)

#### Dealing With the Bias

*The bias* works the same way. Since `z[L] = w[L] * a[L-1] + b[L]`, nudging `b[L]` moves `z[L]` by the same amount, so `dz[L]/db[L] = 1` and `dC0/db[L] = da[L]/dz[L] * dC0/da[L]`.

#### Backpropagation

Intuition: blame flows backwards. The inputs to a neuron with the highest weights have the most impacts. Adjustment.

*Going further back is the "back" in backpropagation.* To adjust an earlier layer's weights, you need to know how the cost depends on `a[L-1]`. It's the same chain, ending at a different link: `dC0/da[L-1] = dz[L]/da[L-1] * da[L]/dz[L] * dC0/da[L]`, where `dz[L]/da[L-1] = w[L]`. Then `a[L-1]` depends on `w[L-1]` in the same way that `a[L]` depends on `w[L]`, so you keep extending the chain one layer at a time. Each layer reuses the product already worked out for the layer after it, which is why the error is computed from the output backward.

*Adding up the examples.* `dC0/dw[L]` is for one training example. The real gradient entry for `w[L]` is the average of that value over all the examples (or over a minibatch). Doing this for every weight and bias gives the gradient vector, and the negative gradient is the set of nudges described above.

### Key Terminology

**Epoch** — one complete pass through the entire training dataset   
**Batch** — a subset of training examples processed together before updating weights   
**Overfitting** — when a model memorizes training data but fails on new data   
**Regularization** — techniques (like dropout or weight decay) that prevent overfitting   
**Hyperparameters** — settings you choose before training (learning rate, number of layers, batch size), as opposed to weights, which the network learns   
**Gradient** — the direction and magnitude of change in the loss with respect to a weight   



