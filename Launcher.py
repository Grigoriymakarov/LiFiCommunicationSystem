from ReadTXT import ReadTXT
from PortListener import PortListener
from Constants import Constants

constants = Constants()

if __name__  == "__main__":
    portListener = PortListener(constants.portname, constants.fileWriteName, constants.bitrate)
    portListener.listenWrite()

    readTXT = ReadTXT(f"/Users/makarov74/PycharmProjects/probi/{constants.fileWriteName}")
    print(readTXT.getSize())
    print(readTXT.getPalette())
    print(readTXT.getPixelArray())
    readTXT.imageShow()