import tensorflow as tf
from tensorflow.keras import layers
from tensorflow.keras.applications import EfficientNetB0

def build_food_model(num_classes, img_size=(224, 224)):
    """
    EfficientNetB0 built WITHOUT pretrained weights
    (fixes grayscale mismatch issue permanently)
    """

    input_shape = (img_size[0], img_size[1], 3)

    data_aug = tf.keras.Sequential([
        layers.RandomFlip("horizontal"),
        layers.RandomRotation(0.2),
        layers.RandomZoom(0.2),
        layers.RandomContrast(0.2),
    ])

    base = EfficientNetB0(
        include_top=False,
        weights=None,           # 🔥 no mismatch, fully trainable
        input_shape=input_shape,
        pooling="avg"
    )

    base.trainable = True

    inputs = tf.keras.Input(shape=input_shape)
    x = data_aug(inputs)
    x = tf.keras.applications.efficientnet.preprocess_input(x)
    x = base(x, training=True)
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(256, activation="relu")(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dropout(0.3)(x)
    outputs = layers.Dense(num_classes, activation="softmax")(x)

    model = tf.keras.Model(inputs, outputs)
    return model, base
