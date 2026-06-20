from photo_processing import Image
import numpy as np

def adjust_brightness(image, factor):
    y_pixels, x_pixels, num_channels = image.array.shape

    new_im = Image(x_pixels=x_pixels, y_pixels=y_pixels, num_channels=num_channels)

    for y in range(y_pixels):
        for x in range(x_pixels):
            for c in range(num_channels):
                value = image.array[y, x, c] * factor

                # keep values between 0 and 255
                new_im.array[y, x, c] = min(255, value)

    return new_im

def adjust_contract(image,factor,mid=0.5):
    y_pixels, x_pixels, num_channels = image.array.shape
    new_im = Image(x_pixels=x_pixels, y_pixels=y_pixels, num_channels=num_channels)
    for y in range(y_pixels):
        for x in range(x_pixels):
            for c in range(num_channels):
                value = (image.array[y, x, c]-mid)* factor +mid

                # keep values between 0 and 255
                new_im.array[y, x, c] = min(255, value)

    return new_im

def blur(image, kernel_size):
    y_pixels, x_pixels, num_channels = image.array.shape

    new_im = Image(
        x_pixels=x_pixels,
        y_pixels=y_pixels,
        num_channels=num_channels
    )

    neighbor_range = kernel_size // 2

    for y in range(y_pixels):
        for x in range(x_pixels):
            for c in range(num_channels):

                total = 0
                count = 0

                for x_i in range(x - neighbor_range, x + neighbor_range + 1):
                    for y_i in range(y - neighbor_range, y + neighbor_range + 1):

                        if 0 <= x_i < x_pixels and 0 <= y_i < y_pixels:
                            total += image.array[y_i, x_i, c]
                            count += 1

                new_im.array[y, x, c] = total / count

    return new_im


def apply_kernel(image, kernel):
    y_pixels, x_pixels, num_channels = image.array.shape

    new_im = Image(
        x_pixels=x_pixels,
        y_pixels=y_pixels,
        num_channels=num_channels
    )

    kernel_size = kernel.shape[0]
    neighbor_range = kernel_size // 2

    for y in range(y_pixels):
        for x in range(x_pixels):
            for c in range(num_channels):

                total = 0

                for x_i in range(
                    max(0, x-neighbor_range),
                    min(x_pixels, x+neighbor_range+1)
                ):

                    for y_i in range(
                        max(0, y-neighbor_range),
                        min(y_pixels, y+neighbor_range+1)
                    ):

                        x_k = x_i - x + neighbor_range
                        y_k = y_i - y + neighbor_range

                        kernel_val = kernel[y_k, x_k]

                        total += image.array[y_i, x_i, c] * kernel_val

                new_im.array[y, x, c] = min(255, max(0, total))

    return new_im


def combine_image(image1, image2):
    y_pixels, x_pixels, num_channels = image1.array.shape

    new_im = Image(
        x_pixels=x_pixels,
        y_pixels=y_pixels,
        num_channels=num_channels
    )
    for y in range(y_pixels):
        for x in range(x_pixels):
            for c in range(num_channels):
                new_im.array[y, x, c] = (image1.array[y, x, c]**2 + image2.array[y, x, c]**2)**0.5
    return new_im



if __name__ == "__main__":

    im = Image(filename="nphoto.png")

    # Bright image
    #brightened_im = adjust_brightness(im, 1.7)
    #brightened_im.write_image("brightened.png")


    # Dark image
    #darkened_im = adjust_brightness(im, 1.3)
    #darkened_im.write_image("darkened2.png")

    #high_contrast = adjust_contract(im,2, 0.5)
    #high_contrast.write_image("contrast2.png")
    #low_contrast = adjust_contract(im, 0.5, 0.5)
    #low_contrast.write_image("contrast3.png")

    #blurred = blur(im, 5)
    #blurred.write_image("blur1.png")

    sobel_x_kernel = np.array([
        [1, 2, 1],
        [0, 0, 0],
        [-1, -2, -1]
    ])

    sobel_y_kernel = np.array([
        [1, 0, -1],
        [2, 0, -2],
        [1, 0, -1]
    ])

    sobel_x = apply_kernel(im, sobel_x_kernel)
    #sobel_x.write_image("sobel_x.png")

    sobel_y = apply_kernel(im, sobel_y_kernel)
    #sobel_y.write_image("sobel_y.png")

    sobel_xy = combine_image(sobel_x, sobel_y)
    sobel_xy.write_image("sobel_xy.png")

    
    print("Image processed successfully")