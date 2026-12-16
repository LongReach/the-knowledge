# Computer Vision and Convolutional Neural Networks

[Return to parent document](./README.md)

## Tasks in Computer Vision

* Classification (e.g. detect cat in photo)
* Classification + localization (e.g. detect cat in photo and establish its coordinates)
* Object detection (e.g. recognize both cat and dog in photo)
* Instance segmentation (e.g. find all cars in photo and highlight each with a different color)

CLAUDE: what else should be in list above?

## Why CNNs are Needed

Imagine a typical image: 1265 x 949 = 1200485 pixels, 3 channels. It's impossible to have a fully-connected ANN process all this data. Too many neurons are needed. 

In a CNN, a sliding window of neurons moves across a larger grid of pixels and learns image features.

CLAUDE: this section could be expanded into a better explanation, but I'd still like to keep it succinct and math-free. 

## Operations in Analyzing Image

* convolution
* activation
* pooling: max, average

CLAUDE: please add explanations. Are any operations missing?

### Convolution Operation

Imagine 3 x 3 window sliding across input image. Left cells contain -1, right cells contain 1 (for example -- could be other values). Window is called kernel.
Result for a single position (with x,y being where center of kernel is on input image): 
* pix[x-1][y-1] * -1 + pix[x-1][y] * -1 + pix[x-1][y+1] * -1 + pix[x+1][y-1] * 1 + pix[x+1][y] * 1 + pix[x+1][y+1]
Stride: number of pixels kernel moves in one step
* stride is hyperparameter
Padding: extra pixels (zero value added around borders of input image)
Output activation map: result of operation

Training
* kernel's weights are learned through training, much as with weights in fully connected NN layer
* number of kernels are determined by number of channels in incoming layer, number of channels desired in outgoing layer

CLAUDE: the text above is from my old notes, but it's not that helpful. The concepts can be explained

### Pooling layer

Another sliding window with stride, but different math:
* max: choose max pixel within window
* average: average of all pixels

## Preprocessing and Training

MNIST Dataset: database of handwritten digits, 0 -  9. 60k training images, 10k test images. Greyscale.

Image normalization (preprocessing step)
* want pixels to have mean of 0, standard deviation of 1
* calculate mean, stddev for of each channel for all images in dataset
* normalize each pixel with mean, stddev
* helps network learn fast, have better gradient

Dropout
* handy technique to prevent overfitting to training set
* deactivate some number of neurons at random -- reduces overdependence on any neurons in particular

