from PIL import Image


class ReadTXT():
    def __init__(self, filename):
        self.filename = filename
        self._palette, self._pixel_data, self._width, self._height = ReadTXT._parser(self.filename)

    def getPalette(self):
        return self._palette

    def getPixelArray(self):
        return self._pixel_data

    def getSize(self):
        return self._width, self._height

    def imageShow(self):
        ReadTXT._drawer(self._palette, self._pixel_data, self._width, self._height)

    #create a palette and  array of pixeles colors and also gives a width and a height of the image
    def _parser(filename):
        with open (filename, 'r') as f:
            f.read(1)
            width = int(f.read(8)[::-1], 2)
            f.read(3)
            height = int(f.read(8)[::-1], 2)
            #print("IMG" + ':' + str(width) + str(height))
        #finish the size reading
        #begin to construct the palette
            palette = []
            for _ in  range (256): # 256 triples of colors, each defined by 24 bytes
                f.read(3)
                r = int(f.read(8)[::-1], 2)
                f.read(3)
                g = int(f.read(8)[::-1], 2)
                f.read(3)
                b = int(f.read(8)[::-1], 2)
                palette.append((r, g, b))
            print(palette)
        #now we are assingning to each pixel in ascending order his index of color which will be compared then with the pallete
            pixel_data = [] #contain number of the colour for each pixel
            j = 0
            for _ in range(width*height):
                f.read(3)
                pixel_color = int(f.read(8)[::-1], 2)
                j +=1
                pixel_data.append(pixel_color)
            #print(pixel_data)

        return palette, pixel_data, width, height


    #draws an image(give the palette and an array of pixeles colors to the Image )
    def _drawer(palette, pixel_data, width, height):
        image = Image.new('P', (width, height))
        flat_palette = []

        for color in palette:
            flat_palette.extend(color)

        image.putpalette(flat_palette, 'RGB')
        image.putdata(pixel_data)
        image.save("im.png")
        image.show()
