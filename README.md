**Handwritten Digit Classifier**

Project Level: Beginner
Description: This is a small neural network that is trained to recognize handwritten digits from 0-9. It is trained on the MNIST dataset downloaded from Kaggle, which consists of 70,000 handwritten digits in 28x28 images.

**Features**

- Train a neural network on 70,000 MNIST handwritten digits
- Saves the trained model to `number_classifier.keras` so it doesn't need retraining
- Allows the user to upload their own images and see the model predict them 

**Requirements/Libraries and Frameworks Used**

- Python 3.9
- TensorFlow
- NumPy
- OpenCV
- Matplotlib

To install: 
```bash
pip install tensorflow numpy opencv-python matplotlib
```


**How To Use**

1. Draw some digits on Microsoft paint or any other tool. Make sure the images are 28x28 pixels.
2. Put your test images in the `digits/` folder, named `num1.png`, `num2.png`, and so on. 
3. Run the program using:

   ```bash
   python main.py
   ```

5. The initial run downloads MNIST and trains the model. It then prints the test accuracy and predicts each image in `digits/`, one window per image.

**Project Structure**

```
├── main.py                  # where the model is trained and evaluated
├── number_classifier.keras  # saved trained model
└── digits/                  # where the custom images are saved
```

**Current Status and Issues**

The model is stil in its basic starting state. The main problem is that the accuracy on messier drawn digits is pretty low.

**License**

MIT
