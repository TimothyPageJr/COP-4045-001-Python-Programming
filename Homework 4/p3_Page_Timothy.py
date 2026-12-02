
# Timothy Page
# Homework 4 - Problem 3

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


def image_load(filename):
    """Load an image into a NumPy array."""
    return plt.imread(filename)


# Part A
def convert_bw(img):
    """Convert a color image into a grayscale RGB image."""
    average = np.mean(img, axis=2, keepdims=True)
    grayscale = np.broadcast_to(average, img.shape)

    return grayscale.astype(np.uint8)


# Part B
def image_gen(filename, steps=30):
    """Generate frames transitioning between color and grayscale."""
    original = image_load(filename)
    grayscale = convert_bw(original)

    values = np.hstack([
        np.linspace(0.0, 1.0, steps),
        np.linspace(1.0, 0.0, steps)
    ])

    images = [
        (original * (1.0 - s) + grayscale * s).astype(np.uint8)
        for s in values
    ]

    while True:
        for img in images:
            yield img


# Part C
def main():
    """Display the grayscale transition animation."""
    filename = "florida-keys-800-480.jpg"

    fig = plt.figure()

    im = plt.imshow(
        image_load(filename),
        interpolation="none",
        animated=False
    )

    imggen = image_gen(filename, steps=30)

    def updatefig(*args):
        im.set_array(next(imggen))
        return (im,)

    ani = animation.FuncAnimation(
        fig,
        updatefig,
        interval=60,
        blit=True,
        cache_frame_data=False
    )

    plt.title("Color to Black and White")
    plt.axis("off")
    plt.show()


if __name__ == "__main__":
    main()
