#imports
import os
import cv2
import numpy as np
import matplotlib.pyplot as plot
import tensorflow as tf

# #tensorflow already has a built in dataset mnist (70k handwritten digits)
mnist = tf.keras.datasets.mnist

(x_train,y_train), (x_test, y_test) = mnist.load_data()

# #normaliziation
x_train = tf.keras.utils.normalize(x_train, axis=1)
x_test = tf.keras.utils.normalize(x_test, axis=1)

#create the model - sequential is the basic model
model = tf.keras.models.Sequential()

#adding layers
model.add(tf.keras.layers.Flatten(input_shape=(28, 28)))
model.add(tf.keras.layers.Dense(128, activation='relu')) #rectify linear unit
model.add(tf.keras.layers.Dense(128, activation='relu'))

#turn the 10 confidence scores into a probability distribution adding up to 1
model.add(tf.keras.layers.Dense(10, activation='softmax'))

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

#fitting and training the model
model.fit(x_train, y_train, epochs=5)
model.save('number_classifier.keras')



#the model above only needs to be loaded in once. On future runthroughs, we just need to load it in.

model = tf.keras.models.load_model('number_classifier.keras')

loss, accuracy = model.evaluate(x_test, y_test)
print(loss)
print(accuracy)

#try looping through custom test files
image_number = 1
while os.path.isfile(f"digits/num{image_number}.png"):
    try:
        img = cv2.imread(f"digits/num{image_number}.png")[:,:,0]
        img = np.invert(np.array([img]))
        prediction = model.predict(img)
        print(f"I am predicting that this is a {np.argmax(prediction)}")
        plot.imshow(img[0], cmap=plot.cm.binary)
        plot.show()
    except:
        print("Error")
    finally:
        image_number += 1