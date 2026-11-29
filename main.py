from machine import Pin
import time

red = Pin(13, Pin.OUT)
yellow = Pin(12, Pin.OUT)
green = Pin(11, Pin.OUT)


def blink(timer):
    red.toggle()
    yellow.toggle()
    green.toggle()

def trafficLight():
    green.on()
    yellow.off()
    red.off()
    time.sleep(0.5)
    green.off()
    yellow.on()
    red.off()
    time.sleep(0.5)
    green.off()
    yellow.off()
    red.on()
    time.sleep(0.5)


while True:
    trafficLight()