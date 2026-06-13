"""import serial
import time


class PortListener():
    def __init__(self, port, dataFile, bitrate):
        self.port = port
        self.dataFile = dataFile
        self.bitrate = bitrate

    def listenWrite(self):
        ser = serial.Serial(self.port, self.bitrate)
        time.sleep(2)
        bytes_data_array = []
        last_conn_time = time.time()
        f = True

        while f:
            if ser.in_waiting > 0:
                incom_data = ser.read(1)
                bytes_data_array.append(incom_data)
                last_conn_time = time.time()
            elif time.time() - last_conn_time >10:
                f = False
                print("programm termminated")

        #print(''.join('1' if byte == b'\x01' else '0' for byte in bytes_data_array))


        for i in range(len(bytes_data_array)):
            bytes_data_array[i] = int.from_bytes(bytes_data_array[i], 'big')

        print(bytes_data_array)

        with open(self.dataFile, "w") as wf:
            for elem in bytes_data_array:
                wf.write(str(elem))

        ser.close()"""

import serial
import time


class PortListener():
    def __init__(self, port, dataFile, bitrate):
        self.port = port
        self.dataFile = dataFile
        self.bitrate = bitrate
    def listenWrite(self):
        ser = serial.Serial(self.port, self.bitrate)
        time.sleep(2)
        bytes_data_array = []
        IMG = ['01001001011', '01011001011', '01110001011']
        PROBA = ["", "", ""]  # contain the ("IMG" came) to check if it is the correct one
        Size = ["", ""]  # contains the size of an image
        k = 0  # counts the number of elem came
        last_conn_time = time.time()
        f = True
        length = 55 # lenght of a message with contains the format and the size


        while f:
            if ser.in_waiting > 0 and k < length:
                if k < 33:
                    incom_data = ser.read(1)
                    PROBA[k // 11] += '1' if incom_data == b'\x01' else '0'
                    k += 1
                elif k < 55 and PROBA != IMG:
                    print(PROBA)
                    print("Bad format")
                    f = False
                elif k < 55:
                    incom_data = ser.read(1)
                    bytes_data_array.append(incom_data)
                    Size[(k - 33) // 11] += '1' if incom_data == b'\x01' else '0'
                    k += 1
                    if k == 55:
                        Size[0], Size[1] = int(Size[0][1:-2][::-1], 2), int(Size[1][1:-2][::-1], 2)
                        length = 768 * 11 + Size[0] * Size[1] * 11 + 55  # change for an inverse order after
                        print(length - 55, Size)
                else: # moment when we already passed IMG and size of an image
                    incom_data = ser.read(1)
                    bytes_data_array.append(incom_data)
                    k += 1

                last_conn_time = time.time()
            elif time.time() - last_conn_time > 20 or k > length: # if during 10 sec nothing comes or if number of symbols came is bigger then need
                f = False
                print("terminated")



        for i in range(len(bytes_data_array)):
            bytes_data_array[i] = int.from_bytes(bytes_data_array[i], 'big')

        #print(bytes_data_array)
        #print(len(bytes_data_array))

        with open(self.dataFile, "w") as wf:
            for elem in bytes_data_array:
                wf.write(str(elem))

        ser.close()

















