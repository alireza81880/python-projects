import serial
import matplotlib.pyplot as plt
import time

ser=serial.Serial('COM7',9600)
time.sleep(2)

data=[]

try:
    print("read data")
    while True:
        line=ser.readline().decode('utf-8').strip()
        if line.isdigit():
            number=int(line)
            data.append(number)
            print("add driaft shide:{number}")

            if len(data)>=10:
                plt.plot(data,marker='o',linestyle='-',color='b')
                plt.title("random")
                plt.draw()
                plt.pause(0.001)
                data=[]
except KeyboardInterrupt:
    print("\n stop app")
finally:
    ser.close()              