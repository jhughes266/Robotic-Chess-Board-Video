from machine import Pin, PWM
from time import sleep

mode = 'led'
if mode == 'motor':
    
    led = Pin("LED", Pin.OUT)
    in1 = Pin(1, Pin.OUT)
    in2 = Pin(2, Pin.OUT)
    pwm = PWM(Pin(3))
    pwm.freq(1000)

    dirSpeedList = [[0,100], [1,50], [1,100], [0,60]]

    for element in dirSpeedList:
        dir = element[0]
        speed = element[1]
        if dir == 0:
            in1.value(1)
            in2.value(0)
        
        
        elif dir == 1:
            in1.value(0)
            in2.value(1)
    
        pwm.duty_u16(int(65535 * (speed/100)))
        sleep(3)
    
    
        
    in1.value(0)
    in2.value(0)
elif mode == "led":
    in1 = Pin(1, Pin.IN)
    while True:
        if in1.value() == 0:
            print("\rInfrared light IS NOT hitting the phototransistor!", end="")
        else:
            print("\rInfrared light IS hitting the phototransistor!", end="")
        sleep(0.1)