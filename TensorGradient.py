import tensorflow as tf

x = tf.Variable(3.0)

with tf.GradientTape() as tape:
    y = x**2 + 2*x +1

grad = tape.gradient(y,x)

print("Function : y = x^2 + 2x +1 at x=3 ")
print("Gradient dy/dx = ",grad.numpy())