
import numpy as np
import copy
import math

# DO NOT CHANGE SEED
np.random.seed(42)

# DO NOT CHANGE LAYER CLASS
class Layer(object):

    def set_input_shape(self, shape):
        self.input_shape = shape

    def layer_name(self):
        return self.__class__.__name__

    def parameters(self):
        return 0

    def forward_pass(self, X, training):
        raise NotImplementedError()

    def backward_pass(self, accum_grad):
        raise NotImplementedError()

    def output_shape(self):
        raise NotImplementedError()

# Your task is to implement the Dense class based on the above structure
class Dense(Layer):
    def __init__(self, n_units, input_shape=None):
        self.layer_input = None
        self.input_shape = input_shape
        self.n_units = n_units
        self.trainable = True
        self.W = None
        self.w0 = None

    def initialize(self, optimizer):
        # Initialize weights W, biases w0, and optimizers
        self.w0=[0 for _ in range(self.n_units)]
        limit=1/self.input_shape[0]**.5
        self.W=np.random.uniform(-limit,limit,(self.input_shape[0],self.n_units))
        self.optW0=copy.copy(optimizer)
        self.optW=copy.copy(optimizer)
        pass

    def parameters(self):
        # Return total number of parameters
        summed=len(self.W)*len(self.W[0])+len(self.w0)
        return summed

    def forward_pass(self, X, training=True):
        # Compute and return the forward pass
        self.x=X
        result=np.dot(X,self.W)+self.w0
        return result

    def backward_pass(self, accum_grad):
        # Compute gradients, update weights if trainable, return grad w.r.t. input
        gradient=np.dot(accum_grad,np.transpose(self.W))
        if self.trainable:
            w=np.dot(np.transpose(self.x),accum_grad)
            w0=np.sum(accum_grad, axis=0)
            self.w0=self.optW0.update(self.w0,w0)
            self.W=self.optW.update(self.W,w)
        return gradient

    def output_shape(self):
        # Return output shape tuple
        return (self.n_units,)
