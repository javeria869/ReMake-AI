
import numpy as np
import tensorflow as tf

from src.config import IMG_HEIGHT, IMG_WIDTH


def preprocess_image(image):

    # Convert PIL image to RGB
    image = image.convert("RGB")

    # Convert to NumPy array
    image_array = np.asarray(image)

    # Convert to TensorFlow tensor
    image_tensor = tf.convert_to_tensor(
        image_array,
        dtype=tf.float32
    )

    # Resize to training dimensions
    image_tensor = tf.image.resize(
        image_tensor,
        [IMG_HEIGHT, IMG_WIDTH],
        method="bilinear"
    )

    # Add batch dimension
    image_tensor = tf.expand_dims(
        image_tensor,
        axis=0
    )

    # Do NOT normalize here.
    # The trained model already contains
    # Rescaling(1./127.5, offset=-1).

    return image_tensor
