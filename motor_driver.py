from dataclasses import dataclass

@dataclass
class MotorDriver:
    max_duty: float = 100.0
    duty: float = 0.0
    direction: int = 0
    enabled: bool = False

    def enable(self) -> None:
        self.enabled = True

    def disable(self) -> None:
        self.enabled = False
        self.duty = 0.0
        self.direction = 0

    def set_speed(self, duty: float, direction: int = 1) -> None:
        if direction not in (-1, 0, 1):
            raise ValueError("direction must be -1, 0, or 1")
        if not self.enabled:
            raise RuntimeError("Motor driver is disabled")
        clamped = max(0.0, min(float(duty), self.max_duty))
        self.duty = 0.0 if direction == 0 else clamped
        self.direction = 0 if self.duty == 0.0 else direction

    def stop(self) -> None:
        self.duty = 0.0
        self.direction = 0
