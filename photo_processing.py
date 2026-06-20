import numpy as np
import png
import os


class Image:

    def __init__(self, x_pixels=0, y_pixels=0, num_channels=0, filename=""):

        self.input_path = ""        # image is in same folder
        self.output_path = "output/"

        if not os.path.exists(self.output_path):
            os.makedirs(self.output_path)


        if x_pixels and y_pixels and num_channels:

            self.x_pixels = x_pixels
            self.y_pixels = y_pixels
            self.num_channels = num_channels

            self.array = np.zeros(
                (y_pixels, x_pixels, num_channels)
            )


        elif filename:

            self.array = self.read_image(filename)

            self.y_pixels, self.x_pixels, self.num_channels = self.array.shape


        else:
            raise ValueError("Give filename or image size")



    def read_image(self, filename, gamma=2.2):

        # read png image
        reader = png.Reader(self.input_path + filename)

        width, height, pixels, info = reader.read()


        image = np.array(list(pixels))


        # check RGB or RGBA
        if info.get("alpha", False):

            channels = 4

        else:

            channels = 3



        image = image.reshape(height, width, channels)


        # remove transparency channel
        if channels == 4:

            image = image[:, :, :3]


        # convert 0-255 to 0-1
        image = image / 255.0


        # gamma correction
        image = image ** gamma


        return image




    def write_image(self, output_filename, gamma=2.2):

        image = np.clip(self.array, 0, 1)


        # remove gamma
        image = image ** (1/gamma)


        # convert to 0-255
        image = (image * 255).astype(np.uint8)


        height, width, channels = image.shape


        image = image.reshape(
            height,
            width * 3
        )


        writer = png.Writer(
            width,
            height,
            greyscale=False
        )


        with open(self.output_path + output_filename, "wb") as f:

            writer.write(
                f,
                image
            )




if __name__ == "__main__":


    im = Image(filename="nphoto.png")


    im.write_image("output.png")


    print("Image processed successfully")