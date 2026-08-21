import tkinter as tk
import time
import math
from math import *


k = 0.001
pressure_temp_k = 0.00001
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
pressure_labels = []
for i in range(100):
    x = i % 10
    y = i // 10
    r.append(canvas.create_rectangle(3+40*x, 3+40*y, 37+40*x, 37+40*y, fill="red"))
    
    pressure_labels.append(canvas.create_text(20+40*x, 20+40*y, text="L",font=("Times", 10, "bold"),fill="cyan"))
    
    
def rgb(r, g, b):
    return "#{:02x}{:02x}{:02x}".format(max(0, min(255, round(r))), round(g), round(b))

temp = []
pressure = []
for i in range(100):
    x = i % 10
    y = i // 10
    temp.append(15*cos((y-4.5)/5*pi/2))
    pressure.append(280)

t = 0
while True:
    pressure_new = []
    temp_new = []
    total_temp = 0
    total_pressure = 0
    
    for i in range(100):
        total_temp = total_temp + temp[i]
        
    print(total_temp)
    
    noon = t * 10/T_day % 10
    
    for i in range(100):
        x = i % 10
        y = i // 10
        #temperature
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
        
        #pressure
        if x == 9:
            pressure1 = pressure[i - 9]
        else:
            pressure1 = pressure[i + 1]
        
        if x == 0:
            pressure3 = pressure[i + 9]
        else:
            pressure3 = pressure[i - 1]
        
        if y == 0:
            pressure2 = pressure[i + 90]
        else:
            pressure2 = pressure[i - 10]
        
        if y == 9:
            pressure4 = pressure[i - 90]
        else:
            pressure4 = pressure[i + 10]
        
        solar_intensity = cos((y - 4.5)/5 * (pi)/2) * cos((x-noon)/2.5 * pi/2)
        if solar_intensity < 0:
            solar_intensity = night_intensity * temp[i]
        
        pressure_new.append(pressure[i] + (pressure1 * temp1 + pressure2 * temp2 + pressure3 * temp3 + pressure4 * temp4 - 4 * pressure[i] * temp[i]) * pressure_temp_k)
        
        temp_new.append(temp[i] + (temp1 + temp2 + temp3 + temp4 - 4 * temp[i]) * k + solar_intensity * k_solar)
        
    temp = temp_new
    pressure = pressure_new
    for i in range(100):
        x = i % 10
        y = i // 10
        color = rgb(temp[i]*20,0,0)
        canvas.itemconfigure(r[i], fill=color)
        canvas.itemconfigure(pressure_labels[i], text=round(pressure[i]))
    root.update()
    time.sleep(0.01)
    t += 0.01
    