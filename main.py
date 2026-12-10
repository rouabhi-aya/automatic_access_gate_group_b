"""
Live execution script for AutomaticAccessGate on Raspberry Pi.
"""
import time
from automatic_access_gate import AutomaticAccessGate
from automatic_access_gate_error import AutomaticAccessGateError


def main():
    print("=== AutomaticAccessGate (Real Hardware Mode) ===")
    print("Press Ctrl+C to stop.\n")

    gate = AutomaticAccessGate()

    try:
        while True:
            try:
                print("0 degrees")
                gate.set_gate_angle(0.0)
                print(f"Open: {gate.gate_open} | Angle: {gate.gate_angle}")
                time.sleep(2)

                print("90 degrees")
                gate.set_gate_angle(90.0)
                print(f"Open: {gate.gate_open} | Angle: {gate.gate_angle}")
                time.sleep(2)

                print("180 degrees")
                gate.set_gate_angle(180.0)
                print(f"Open: {gate.gate_open} | Angle: {gate.gate_angle}")
                time.sleep(2)

            except AutomaticAccessGateError as e:
                print(f"[FAULT] {e}")
            time.sleep(0.3)
    except KeyboardInterrupt:
        print("\nShutting down AutomaticAccessGate...")
    finally:
        gate.cleanup()


if __name__ == "__main__":
    main()
