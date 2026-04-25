# Write your code here :-)
import os
import board
import adafruit_led_animation.color as ada_color

def init_user_animation(pixels):
    user_color = os.getenv("color")
    user_animation = os.getenv("animation")

    try:
        user_speed = float(os.getenv("speed"))
    except ValueError as e:
        raise ValueError("Speed setting in settings.toml is not a number.")

    if user_animation == "rainbow":
        from adafruit_led_animation.animation.rainbow import Rainbow
        return Rainbow(pixels, speed=user_speed)

    if user_color == "rainbow":
        if user_animation == "solid":
            from adafruit_led_animation.animation.rainbow import Rainbow
            return Rainbow(pixels, speed=user_speed)
        if user_animation == "chase":
            from adafruit_led_animation.animation.rainbowchase import RainbowChase
            return RainbowChase(pixels, speed=user_speed)
        if user_animation == "comet":
            from adafruit_led_animation.animation.rainbowcomet import RainbowComet
            return RainbowComet(pixels, speed=user_speed, ring=True)
        if user_animation == "sparkle":
            from adafruit_led_animation.animation.rainbowsparkle import RainbowSparkle
            return RainbowSparkle(pixels, user_speed, num_sparkles = 3, step = 2)
        raise ValueError("Invalid animation settings.toml")

    colors = {
        "red": ada_color.RED,
        "yellow": ada_color.YELLOW,
        "orange": ada_color.ORANGE,
        "green": ada_color.GREEN,
        "teal": ada_color.TEAL,
        "cyan": ada_color.CYAN,
        "blue": ada_color.BLUE,
        "purple": ada_color.PURPLE,
        "magenta": ada_color.MAGENTA,
        "white": ada_color.WHITE,
        "gold": ada_color.GOLD,
        "pink": ada_color.PINK,
        "aqua": ada_color.AQUA,
        "jade": ada_color.JADE,
        "amber": ada_color.AMBER,
        "old lace": ada_color.OLD_LACE
    }

    color = colors.get(user_color)

    if not color:
        raise ValueError("Invalid color in settings.toml")

    if user_animation == "solid":
        from adafruit_led_animation.animation.solid import Solid
        return Solid(pixels, color)
    if user_animation == "chase":
        from adafruit_led_animation.animation.chase import Chase
        return Chase(pixels, speed=user_speed, color=color)
    if user_animation == "comet":
        from adafruit_led_animation.animation.comet import Comet
        return Comet(pixels, speed=user_speed, color=color, tail_length=9, ring=True)
    if user_animation == "sparkle":
        from adafruit_led_animation.animation.sparkle import Sparkle
        return Sparkle(pixels, speed=user_speed, color=color, num_sparkles = 2)

    raise ValueError("Invalid animation in settings.toml")


