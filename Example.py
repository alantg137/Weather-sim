import tkinter as tk
import time
import math
from math import *


k = 0.001
T_day = 10
k_solar = 0.039
night_intensity = -0.044

# Create the main application window
root = tk.Tk()
root.title("Simple Drawing Window")

# Create a canvas widget inside the window
canvas = tk.Canvas(root, width=400, height=400, bg="white")
canvas.pack()

r = []
for i in range(100):
    x = i % 10
    y = i // 10
    r.append(canvas.create_rectangle(3+40*x, 3+40*y, 37+40*x, 37+40*y, fill="red"))

def rgb(r, g, b):
    return "#{:02x}{:02x}{:02x}".format(max(0, min(255, round(r))), round(g), round(b))

temp = []
for i in range(100):
    x = i % 10
    y = i // 10
    temp.append(15*cos((y-4.5)/5*pi/2))

t = 0
while True:
    temp_new = []
    total = 0
    
    for i in range(100):
        total = total + temp[i]
        
    print(total)
    
    noon = t * 10/T_day % 10
    
    for i in range(100):
        x = i % 10
        y = i // 10
        if x == 9:
            temp1 = temp[i - 9]
        else:
            temp1 = temp[i + 1]
        
        if x == 0:
            temp3 = temp[i + 9]
        else:
            temp3 = temp[i - 1]
        
        if y == 0:
            temp2 = temp[i + 90]
        else:
            temp2 = temp[i - 10]
        
        if y == 9:
            temp4 = temp[i - 90]
        else:
            temp4 = temp[i + 10]
        
        solar_intensity = cos((y - 4.5)/5 * (pi)/2) * cos((x-noon)/2.5 * pi/2)
        if solar_intensity < 0:
            solar_intensity = night_intensity * temp[i]
        
        temp_new.append(temp[i] + (temp1 + temp2 + temp3 + temp4 - 4 * temp[i]) * k + solar_intensity * k_solar)
        
    temp = temp_new
    for i in range(100):
        x = i % 10
        y = i // 10
        color = rgb(temp[i]*20,0,0)
        canvas.itemconfigure(r[i], fill=color)
    root.update()
    time.sleep(0.01)
    t += 0.01
    