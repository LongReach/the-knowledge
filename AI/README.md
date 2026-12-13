# AI Cheat Sheet

# Fundamentals

## ANN

An artificial neural network (ANN) is a computational model loosely inspired by how biological brains process information. It learns patterns from data by adjusting internal parameters through repeated exposure to examples.

IMAGE_REQUEST: want an image illustrating an ANN

### The Basic Structure

IMAGE_REQUEST: an image showing an ANN with input layer, hidden layers, and output layer

A neural network is made of neurons (also called nodes or units) organized into layers:
* Input layer — receives the raw data (e.g., pixel values of an image)
* Hidden layers — intermediate layers that transform the data; "deep" learning just means having many of these
* Output layer — produces the final prediction (e.g., "cat" or "dog")

Each neuron in one layer connects to neurons in the next layer via weights, which are numerical values representing the strength of each connection. Each neuron also has a bias, a constant added to shift the output.

IMAGE_REQUEST: shows single neuron, with incoming inputs and weights, as well as the bias input

### How a Neuron Computes

For each neuron, the process is:
* Multiply each input by its corresponding weight
* Sum the results and add the bias
* Pass that sum through an activation function (like ReLU, sigmoid, or tanh) which introduces non-linearity, allowing the network to learn complex patterns

IMAGE_REQUEST: want images illustrating the activation functions above. Can be separate images.

Neuron representation: `output = activation_fn(w1 * ip1 + w2 * ip2 + ... + wn * ipn + bias)`

Matrix math for one layer: 

`v_output = activation(W * v_input + v_bias)`

`W` is a matrix in which each row represents the weights applied to inputs coming into a particular neuron in the current layer.

`v_input` is a vector in which each entry represents an input's value (i.e. the strength of the output of a neuron in the previous layer).

`v_bias` is a vector of bias values, one entry for each neuron in the current layer.

IMAGE_REQUEST: illustration of matrix multiplication and addition of bias vector

### How Learning Happens

Training a neural network involves three key concepts:
* Forward propagation — data flows from input to output, producing a prediction
* Loss function — measures how wrong the prediction is compared to the true answer (e.g., mean squared error, cross-entropy)
* Backpropagation — the error is propagated backward through the network to compute how much each weight contributed to the mistake
    * Gradient descent — an optimization algorithm that nudges weights in the direction that reduces the loss; the learning rate controls how big each nudge is

**Intuiting gradient descent**: Imagine a small submarine trying to find the deepest point in a body of water. The submarine has limited visibility distance. It descends to the lake/sea floor, then observes the slope of the floor at that point. From there, it attempts to follow the slope deeper. However, it could run into local minima, the deepest point in one part of the body of water, but not the deepest point overall.

With backpropagation, we compare desired output of a layer to actual output, then apply an adjustment to that layer's weights. Adjustment is propagated backwords from higher layers to lower.

#### Intuition

Want to minimize cost function. To find the total cost, add up squares of differences between outputs and what was expected. 

For each individual output, want to nudge towards target value. Can only do this by adjusting weights on output neuron. 

Negative gradient of cost function: a vector containing the nudges from all examples added together. Can also use a minibatch, a randomly chosen subset of examples.

With only one neuron per layer

`a[L]`: activation at layer L (each entry in vector represents output of a neuron)
`a[L-1]`: activation at layer L-1 (also a vector, of course)
`y`: desired output

Cost function for example 0
`C0 = (a[L] - y)^2`: C0 is a scalar

`a[L] = sigmoid(z[L])`
`z[L] = W[L] * a[L-1] + b[L]`
`a[L] = sigmoid(W[L] * a[L-1] + b[L])`

`w[L]`: matrix of weights for neurons in layer L

**Derivatives**

Question: how sensitive is Cost function `C0` to changes in `w[L]`? What is `dC0/dW[L]`? Think of it as "sensitivity of cost function with respect to W".

Nudging `W[L]` causes nudge to `z[L]`, which causes nudge to `a[L]`, which nudges `C0`.

`dC0/dW[L] = dz[L]/dW[L] * da[L]/dz[L] * dC0/da[L]`    

| Part | Equal To | Reference |
|------|----------|-----------|
| `dC0/da[L]` |  `= 2 * (a[L] - y)` | `C0 = (a[L] - y)^2` | 
| `da[L]/dz[L]` | `= deritative of sigmoid(z[L])` | |    
| `dz[L]/dw[L]` | `= a[L-1]` | `z[L] = w[L] * a[L-1] + b[L]` |   

CLAUDE: I think some chain rule stuff is going on here? I don't quite remember. Please explain, at a level that someone with only basic calculus knowledge will understand.

### Key Terminology

Epoch — one complete pass through the entire training dataset
Batch — a subset of training examples processed together before updating weights
Overfitting — when a model memorizes training data but fails on new data
Regularization — techniques (like dropout or weight decay) that prevent overfitting
Hyperparameters — settings you choose before training (learning rate, number of layers, batch size), as opposed to weights, which the network learns
Gradient — the direction and magnitude of change in the loss with respect to a weight



