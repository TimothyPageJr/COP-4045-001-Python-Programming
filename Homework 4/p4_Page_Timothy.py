
# Timothy Page
# Homework 4 - Problem 4

import numpy as np
import matplotlib.pyplot as plt
from image_blur import image_load, image_save, img_blur


# Part A
def img_miniature(img, blur_levels=(21, 9, 1, 9, 21)):
    """Apply different levels of blur to horizontal image slices."""

    result = img.copy()
    height = img.shape[0]
    sections = len(blur_levels)

    for i, level in enumerate(blur_levels):
        start = i * height // sections
        end = (i + 1) * height // sections

        if level > 1:
            weights = np.ones((level, level))
            blurred = img_blur(img, weights)
            result[start:end] = blurred[start:end]

    return result


# Part B
def main():
    """Load, modify, save, and display the photograph."""

    filename = "Grand_Teton-800-480.jpg"

    img = image_load(filename)

    miniature = img_miniature(img)

    image_save("miniature_effect.png", miniature)

    print("Original image:", filename)
    print("Modified image: miniature_effect.png")
    print("Miniature effect completed successfully.")

    # Display both photographs side by side
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))

    axes[0].imshow(img)
    axes[0].set_title("Original Image")
    axes[0].axis("off")

    axes[1].imshow(miniature)
    axes[1].set_title("Miniature Effect")
    axes[1].axis("off")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
