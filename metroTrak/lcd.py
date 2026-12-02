from RGBMatrixEmulator import RGBMatrix, RGBMatrixOptions
import time
import random
from PIL import Image
from coords import getVals


#!/usr/bin/env python3
# lcd.py - example: fill a 64x64 RGB LED matrix with solid red using rpi-rgb-led-matrix



options = RGBMatrixOptions()
options.rows = 64
options.cols = 64
options.chain_length = 1
options.parallel = 1
img = Image.open("map.jpg").convert("RGB")
# options.hardware_mapping = 'adafruit-hat'  # set if you're using specific hat/mapper

matrix = RGBMatrix(options=options)

try:
    # Fill entire panel with red (255, 0, 0)
    
    #for x in range(0, 64):
    #    for y in range(0, 64):
    #        matrix.SetPixel(x, y, 255, 0, 0)

    matrix.SetImage(img)

    # Keep the color displayed until interrupted
    while True:
        #print("START OF LOOP")
        #img2 = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        #pixels = img2.load()
        #
        #for _ in range(100):
        #    x = random.randint(0, 64 - 1)
        #    y = random.randint(0, 64 - 1)
        #    pixels[x, y] = (255, 255, 255, 64)
        img2 = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        pixels1 = img.load()
        pixels2 = img2.load()
        #print("Getting vals!")
        x_vals, y_vals = getVals()
        for x, y in zip(x_vals, y_vals):
            
            if (pixels1[x, y] != (21, 21, 21)):
                #we in biz
                #print("drawing as normal")
                if 0 <= x < 64 and 0 <= y < 64:
                    pixels2[x, y] = (255, 255, 255, 180)
            else:
                print("searching around for valid spot")
                print("x,y: ",x,y)
                print(pixels1[x,y])
                #we gotta search around
                found = False
                for i in range(-1,2):
                    if found:
                        break
                    for j in range(-1,2):
                        if found:
                            break
                        if (pixels1[(x+i), (y+j)] != (21, 21, 21)):
                            #we in biz
                            if 0 <= (x+i) < 64 and 0 <= (y+j) < 64:
                                pixels2[(x+i), (y+j)] = (255, 255, 0, 180)
                                found = True
        out = Image.new("RGBA", img2.size)
        out.paste(img, (0, 0))
        out.paste(img2, (0, 0), img2)
        matrix.SetImage(out)
        time.sleep(10)
    

except KeyboardInterrupt:
    pass
finally:
    matrix.Clear()
