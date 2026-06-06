import ac
import acsys
from third_party.sim_info import *

appName = "AC Speed Limiter"
width, height = 400, 400
DEBUG = True
SPEED_LIMIT_KMH = 150.0

simInfo = SimInfo()

appWindow = None
speedLabel = None
gearLabel = None
throttleLabel = None
brakeLabel = None
limiterLabel = None
limiterButton = None
limiterStatusLabel = None
speedLimitEnabled = False
limiterActive = False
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


def _limiter_button_text():
    return "Limiter: {}".format("ON" if speedLimitEnabled else "OFF")


def _update_limiter_ui():
    ac.setText(limiterButton, _limiter_button_text())
    ac.setText(
        limiterStatusLabel,
        "Limit: {:0.0f} km/h | {}".format(
            SPEED_LIMIT_KMH,
            "ACTIVE" if limiterActive else "idle",
        ),
    )


def onLimiterToggle(*args):
    global speedLimitEnabled

    speedLimitEnabled = not speedLimitEnabled
    _log("Limiter toggled -> {}".format("enabled" if speedLimitEnabled else "disabled"))
    _update_limiter_ui()


def _evaluate_limiter(speed_kmh, gas_pct):
    """
    Standard Assetto Corsa Python apps can read telemetry and draw UI.
    They do not expose a supported throttle-write API in the base app layer.
    We still evaluate limiter state here so the app can report when a cut
    would be active, and it is ready to be wired to an external control bridge
    if you want true throttle intervention later.
    """
    return speedLimitEnabled and speed_kmh >= SPEED_LIMIT_KMH and gas_pct > 0.0


def acMain(ac_version):  #----------------------------- App window Init
    global appWindow, speedLabel, gearLabel, throttleLabel, brakeLabel
    global limiterLabel, limiterButton, limiterStatusLabel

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
    limiterLabel = _create_label("Speed limiter", 20, 285, 22)
    limiterButton = ac.addButton(appWindow, _limiter_button_text())
    ac.setPosition(limiterButton, 20, 315)
    ac.setSize(limiterButton, 140, 30)
    ac.addOnClickedListener(limiterButton, onLimiterToggle)
    limiterStatusLabel = _create_label("Limit: 150 km/h | idle", 170, 320, 18)
    _update_limiter_ui()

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
    global _last_logged_values, limiterActive

    physics = simInfo.physics
    speed_kmh = float(physics.speedKmh)
    gear = int(physics.gear)
    gas_pct = _percent(physics.gas)
    brake_pct = _percent(physics.brake)
    limiterActive = _evaluate_limiter(speed_kmh, gas_pct)

    ac.setText(speedLabel, "Speed: {:>4.0f} km/h".format(speed_kmh))
    ac.setText(gearLabel, "Gear: {}".format(_gear_text(gear)))
    ac.setText(throttleLabel, "Throttle: {:>3.0f}%".format(gas_pct))
    ac.setText(brakeLabel, "Brake: {:>3.0f}%".format(brake_pct))
    _update_limiter_ui()

    current_values = (
        round(speed_kmh, 1),
        gear,
        round(gas_pct, 1),
        round(brake_pct, 1),
        limiterActive,
    )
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
        if limiterActive:
            _log(
                "Limiter active at speed={:.1f} km/h (threshold={:.1f} km/h); throttle cut requested".format(
                    speed_kmh,
                    SPEED_LIMIT_KMH,
                )
            )


def acShutdown():
    _log("acShutdown called")
