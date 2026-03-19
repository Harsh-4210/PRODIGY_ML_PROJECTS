import tensorflow as tf
import os

def load_datasets(data_dir, img_size=(224, 224), batch_size=32, validation_split=0.2):
    """
    Loads dataset and forces all images to RGB.
    Works with Food-11 structure where classes are inside /training.
    """

    if not os.path.exists(data_dir):
        raise FileNotFoundError(f"Dataset not found at: {data_dir}")

    print(f"\n📂 Loading training dataset from: {data_dir}")

    raw_train_ds = tf.keras.preprocessing.image_dataset_from_directory(
        data_dir,
        validation_split=validation_split,
        subset="training",
        seed=42,
        image_size=img_size,
        batch_size=batch_size,
        label_mode='categorical',
        color_mode='rgb'
    )

    raw_val_ds = tf.keras.preprocessing.image_dataset_from_directory(
        data_dir,
        validation_split=validation_split,
        subset="validation",
        seed=42,
        image_size=img_size,
        batch_size=batch_size,
        label_mode='categorical',
        color_mode='rgb'
    )

    # Extract class names before prefetch
    class_names = raw_train_ds.class_names
    print("📌 Classes found:", class_names)

    AUTOTUNE = tf.data.AUTOTUNE
    train_ds = raw_train_ds.cache().prefetch(AUTOTUNE)
    val_ds = raw_val_ds.cache().prefetch(AUTOTUNE)

    print("✅ Dataset loaded successfully!\n")
    return train_ds, val_ds, class_names
