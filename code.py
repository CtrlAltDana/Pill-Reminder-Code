import board
from digitalio import DigitalInOut, Direction, Pull
import neopixel
from init import init_user_animation
from audiopwmio import PWMAudioOut as AudioOut
from audiocore import WaveFile
import time
import alarm
import os



# Set up NepPixels
pixels = neopixel.NeoPixel(board.NEOPIXEL, 10, auto_write=False)

# Init user settings
try:
    animation = init_user_animation(pixels)
    try:
        sleep_hours = float(os.getenv("sleep_duration"))
    except ValueError:
        raise ValueError("sleep_duration setting in settings.toml is not a number")

    play_sound = os.getenv("play_sound")
    if play_sound.lower() == "true":
        play_sound = True
    elif play_sound.lower() == "false":
        play_sound = False
    else:
        raise ValueError('play_sound in settings.toml must be set to either "True" or "False" (including quotation marks)')
    if play_sound:
        wave = WaveFile(open(os.getenv("audio_file"), "rb"))

    try:
        delay = float(os.getenv("delay"))
    except ValueError:
        raise ValueError("delay in settings.toml is not a number.")
except Exception as e:
    print("Error reading user settings: ", e)
    from adafruit_led_animation.animation.blink import Blink
    animation = Blink(pixels, speed=0.5, color=(255, 0, 0))
    while True:
        animation.animate()

if play_sound:
    # Enable the speaker
    speaker_enable = DigitalInOut(board.SPEAKER_ENABLE)
    speaker_enable.direction = Direction.OUTPUT
    speaker_enable.value = True
audio = AudioOut(board.SPEAKER)

# Set up buttons
btn_a = DigitalInOut(board.BUTTON_A)
btn_a.direction = Direction.INPUT
btn_a.pull = Pull.DOWN
btn_b = DigitalInOut(board.BUTTON_B)
btn_b.direction = Direction.INPUT
btn_b.pull = Pull.DOWN

def adjust_brightness(pixels, intensity):
    from adafruit_led_animation.color import calculate_intensity
    for i in range(len(pixels)):
        #print(calculate_intensity(pixels[i], intensity))
        pixels[i] = calculate_intensity(pixels[i], intensity)
        #pixels[i] = (pixels[i][0] * intensity, pixels[i][1] * intensity, pixels[i][2] * intensity)

while not btn_a.value and not btn_b.value:
    animation.animate(show=False)
    pixels.show()

animation.speed = animation.speed / 4
if play_sound:
    audio.play(wave)

start_time = time.monotonic()

while audio.playing or (time.monotonic() - start_time) < delay + 2:
    if time.monotonic() - start_time > delay:
        adjust_brightness(pixels, .8)
        pixels.show()
    else:
        animation.animate(show=False)
        pixels.show()
    time.sleep(.03)



sleep_seconds = sleep_hours * 3600
print(f"Sleeping for {sleep_seconds} seconds.")
time_alarm = alarm.time.TimeAlarm(monotonic_time=time.monotonic() + sleep_seconds)
alarm.exit_and_deep_sleep_until_alarms(time_alarm)




