import ac
import acsys
from third_party.sim_info import *

appName = "AC Speed Limiter"
width, height = 400, 400
DEBUG = True

simInfo = SimInfo()

appWindow = None
speedLabel = None
gearLabel = None
throttleLabel = None
brakeLabel = None
_last_logged_values = None


def _log(message):
    if DEBUG:
        print("[{}] {}".format(appName, message))


def _create_label(text, x, y, size=20):
    label = ac.addLabel(appWindow, text)
    ac.setPosition(label, x, y)
    ac.setFontSize(label, size)
    ac.setFontColor(label, 1.0, 1.0, 1.0, 1.0)
    return label


def _gear_text(gear):
    gear = int(gear)
    if gear == -1:
        return "R"
    if gear == 0:
        return "N"
    return str(gear)


def _percent(value):
    return max(0.0, min(100.0, float(value) * 100.0))


def acMain(ac_version):  #----------------------------- App window Init
    global appWindow, speedLabel, gearLabel, throttleLabel, brakeLabel

    _log("acMain called with ac_version={}".format(ac_version))

    appWindow = ac.newApp(appName)
    ac.setTitle(appWindow, appName)
    ac.setSize(appWindow, width, height)
    ac.addRenderCallback(appWindow, appGL)
    _log("Window created size={}x{}".format(width, height))

    speedLabel = _create_label("Speed: 0 km/h", 20, 70, 28)
    gearLabel = _create_label("Gear: N", 20, 125, 28)
    throttleLabel = _create_label("Throttle: 0%", 20, 190, 24)
    brakeLabel = _create_label("Brake: 0%", 20, 235, 24)

    _log("Labels initialized")

    return appName


def appGL(deltaT):  #-------------------------------- OpenGL UPDATE
    """
    This is where you redraw your openGL graphics
    if you need to use them.
    """
    pass


def acUpdate(deltaT):  #-------------------------------- AC UPDATE
    """
    This is where you update your app window ( != OpenGL graphics )
    such as labels, listener, etc.
    """
    global _last_logged_values

    physics = simInfo.physics
    speed_kmh = float(physics.speedKmh)
    gear = int(physics.gear)
    gas_pct = _percent(physics.gas)
    brake_pct = _percent(physics.brake)

    ac.setText(speedLabel, "Speed: {:>4.0f} km/h".format(speed_kmh))
    ac.setText(gearLabel, "Gear: {}".format(_gear_text(gear)))
    ac.setText(throttleLabel, "Throttle: {:>3.0f}%".format(gas_pct))
    ac.setText(brakeLabel, "Brake: {:>3.0f}%".format(brake_pct))

    current_values = (round(speed_kmh, 1), gear, round(gas_pct, 1), round(brake_pct, 1))
    if DEBUG and current_values != _last_logged_values:
        _last_logged_values = current_values
        _log(
            "update deltaT={:.4f} speed_kmh={:.1f} gear={} gas={:.1f}% brake={:.1f}%".format(
                deltaT,
                speed_kmh,
                gear,
                gas_pct,
                brake_pct,
            )
        )


def acShutdown():
    _log("acShutdown called")
