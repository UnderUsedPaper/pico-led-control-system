from machine import Pin
import time

red = Pin(13, Pin.OUT)
yellow = Pin(12, Pin.OUT)
green = Pin(11, Pin.OUT)

button = Pin(15, Pin.IN, Pin.PULL_UP)

pattern = 1
mode = 2

def reset():
    green.off()
    yellow.off()
    red.off()

def trafficLight():
    global pattern
    if pattern>3:
        pattern=1
    if pattern==1:
        green.on()
        yellow.off()
        red.off()
    elif pattern==2:
        green.off()
        yellow.on()
        red.off()
    elif pattern==3:
        green.off()
        yellow.off()
        red.on()
    time.sleep(0.5)

def blinking():
    global pattern
    if pattern>2:
        pattern = 1
    if pattern==1:
        green.on()
        yellow.on()
        red.on()
    elif pattern==2:
        reset()
    time.sleep(0.5)

def alternating():
    global pattern
    if pattern>2:
        pattern = 1
    if pattern==1:
        green.on()
        yellow.off()
        red.on()
    elif pattern==2:
        green.off()
        yellow.on()
        red.off()
    time.sleep(0.5)


last_button = 1

while True:
    if mode == 0:
        trafficLight()
    elif mode == 1:
        blinking()
    elif mode == 2:
        alternating()

    current_button = button.value()

    # Detect a new press: previously released, now pressed
    if last_button == 1 and current_button == 0:
        time.sleep_ms(30)  # debounce

        if button.value() == 0:
            mode = (mode + 1) % 3
            pattern = 1
            reset()

            # Wait for the button to be released
            while button.value() == 0:
                time.sleep_ms(10)

    last_button = button.value()

    pattern += 1