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

How a classifier's output becomes a set of probabilities, and the cost function that goes with it.

### Softmax

To cover: turning the output layer's raw values into probabilities that are all positive and add up to 1 (the "cat 0.92 / dog 0.08" output from Part One), and why it uses exponentials.

### Cross-Entropy Loss

To cover: the cost function for classification, `C = -sum(y * log(a[L]))`, and why it works better than squared error for that job: it punishes confident wrong answers heavily.

### Why `delta[L]` Becomes `a[L] - y`

To cover: deriving `delta[L]` for softmax with cross-entropy, using the same chain rule steps as Part One. The `σ'` term cancels out, leaving just `a[L] - y`, so the output layer no longer slows learning down.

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
