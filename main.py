from machine import Pin
from time import sleep

led1 = Pin(21, Pin.OUT)
led2 = Pin(22, Pin.OUT)
pushb1 = Pin(34, Pin.IN)
pushb2 = Pin(35, Pin.IN)

print("Hello LED")
while True:
    if pushb1.value() == 0:
        led1.value(1)
    else:
        led1.value(0)

    if pushb2.value() == 0:
        led2.value(1)
    else:
        led2.value(0)
    sleep(0.5)