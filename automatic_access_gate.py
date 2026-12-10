import math

try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO
from automatic_access_gate_error import AutomaticAccessGateError


class AutomaticAccessGate:
    def __init__(self):
        GPIO.setmode(GPIO.BOARD)

        GPIO.setmode(GPIO.BOARD)

        # PIR sensor
        GPIO.setup(13, GPIO.IN)

        # Servo motor
        GPIO.setup(12, GPIO.OUT)
        self.servo = GPIO.PWM(12, 50)
        self.servo.start(5.0)

        self.gate_angle = 0.0
        self.gate_open = False

        # Pushbutton (manual override)
        GPIO.setup(16, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

    def is_person_detected(self) -> bool:
        value = GPIO.input(13)

        if value not in (GPIO.HIGH, GPIO.LOW):
            raise AutomaticAccessGateError("Invalid PIR sensor reading")

        return value == GPIO.HIGH

    def set_gate_angle(self, angle: float) -> None:
        if isinstance(angle, bool):
            raise AutomaticAccessGateError("Invalid angle")

        if not isinstance(angle, (int, float)):
            raise AutomaticAccessGateError("Invalid angle")

        if not math.isfinite(angle):
            raise AutomaticAccessGateError("Invalid angle")

        if angle < 0.0 or angle > 180.0:
            raise AutomaticAccessGateError("Invalid angle")

        angle = float(angle)

        duty_cycle = 5.0 + (angle / 180.0) * 5.0

        self.servo.ChangeDutyCycle(duty_cycle)

        self.gate_angle = angle
        self.gate_open = angle > 0.0

    def update_gate(self) -> None:
        if self.is_person_detected():
            self.set_gate_angle(90.0)
        else:
            self.set_gate_angle(0.0)

    def close_gate_override(self) -> None:
        if GPIO.input(16) == GPIO.HIGH:
            self.set_gate_angle(0.0)

    def cleanup(self) -> None:
        self.servo.stop()
        GPIO.cleanup()

