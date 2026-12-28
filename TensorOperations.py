import tensorflow as tf

#define matrices

A = tf.constant([[1,2],[3,4]],dtype=tf.float32)
B = tf.constant([[5,6],[7,8]],dtype=tf.float32)

matmul = tf.matmul(A,B)   # matrix multiplication
transpose = tf.transpose(A)   #transpose

print("Matrix A : \n", A.numpy())
print("Matrix B : \n", B.numpy())
print("A x B : \n",matmul.numpy())
print("Tranpose of A : \n", transpose.numpy())