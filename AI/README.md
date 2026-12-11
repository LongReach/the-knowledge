# AI Cheat Sheet

# Fundamentals

## ANN

An artificial neural network (ANN) is a computational model loosely inspired by how biological brains process information. It learns patterns from data by adjusting internal parameters through repeated exposure to examples.

#### The Basic Structure

A neural network is made of neurons (also called nodes or units) organized into layers:
* Input layer — receives the raw data (e.g., pixel values of an image)
* Hidden layers — intermediate layers that transform the data; "deep" learning just means having many of these
* Output layer — produces the final prediction (e.g., "cat" or "dog")

Each neuron in one layer connects to neurons in the next layer via weights, which are numerical values representing the strength of each connection. Each neuron also has a bias, a constant added to shift the output.

#### How a Neuron Computes

For each neuron, the process is:
* Multiply each input by its corresponding weight
* Sum the results and add the bias
* Pass that sum through an activation function (like ReLU, sigmoid, or tanh) which introduces non-linearity, allowing the network to learn complex patterns

#### How Learning Happens

Training a neural network involves three key concepts:
* Forward propagation — data flows from input to output, producing a prediction
* Loss function — measures how wrong the prediction is compared to the true answer (e.g., mean squared error, cross-entropy)
* Backpropagation — the error is propagated backward through the network to compute how much each weight contributed to the mistake
    * Gradient descent — an optimization algorithm that nudges weights in the direction that reduces the loss; the learning rate controls how big each nudge is

##### Intuition

Want to minimize cost function. To find the total cost, add up squares of differences between outputs and what was expected. 

For each individual output, want to nudge towards target value. Can only do this by adjusting weights on output neuron. 

Negative gradient of cost function: a vector containing the nudges from all examples added together. Can also use a minibatch, a randomly chosen subset of examples.

With only one neuron per layer

`a[L]`: activation at layer L (output of neuron)
`a[L-1]`: activation at layer L-1
`y`: desired output

Cost function for example 0
`C0 = (a[L] - y)^2`

`a[L] = sigmoid(z[L])`
`z[L] = w[L] * a[L-1] + b[L]`
`a[L] = sigmoid(w[L] * a[L-1] + b[L])`

**Derivatives**

Question: how sensitive is Cost function `C0` to changes in `w[L]`? What is `dC0/dW[L]`? Think of it as "sensitivity of cost function with respect to W".

Nudging `w[L]` causes nudge to `z[L]`, which causes nudge to `a[L]`, which nudges `C0`.

`dC0/dW[L] = dz[L]/dw[L] * da[L]/dz[L] * dC0/da[L]`    

| Part | Equal To | Reference |
|------|----------|-----------|
| `dC0/da[L]` |  `= 2 * (a[L] - y)` | `C0 = (a[L] - y)^2` | 
| `da[L]/dz[L]` | `= deritative of sigmoid(z[L])` | |    
| `dz[L]/dw[L]` | `= a[L-1]` | `z[L] = w[L] * a[L-1] + b[L]` |   

More stuff later...

## Key Terminology

Epoch — one complete pass through the entire training dataset
Batch — a subset of training examples processed together before updating weights
Overfitting — when a model memorizes training data but fails on new data
Regularization — techniques (like dropout or weight decay) that prevent overfitting
Hyperparameters — settings you choose before training (learning rate, number of layers, batch size), as opposed to weights, which the network learns
Gradient — the direction and magnitude of change in the loss with respect to a weight


Ibuprofen, 4 per day

