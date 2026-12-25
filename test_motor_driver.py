import pytest
from motor_driver import MotorDriver

def test_default_state():
    d = MotorDriver()
    assert d.enabled is False and d.duty == 0.0 and d.direction == 0

def test_set_speed_requires_enabled():
    d = MotorDriver()
    with pytest.raises(RuntimeError):
        d.set_speed(50, 1)

def test_set_speed_and_clamp():
    d = MotorDriver(max_duty=100.0)
    d.enable()
    d.set_speed(140, 1)
    assert d.duty == 100.0 and d.direction == 1
    d.set_speed(-20, -1)
    assert d.duty == 0.0 and d.direction == 0

def test_invalid_direction():
    d = MotorDriver()
    d.enable()
    with pytest.raises(ValueError):
        d.set_speed(30, 2)

def test_stop_and_disable():
    d = MotorDriver()
    d.enable()
    d.set_speed(75, -1)
    d.stop()
    assert d.duty == 0.0 and d.direction == 0
    d.set_speed(60, 1)
    d.disable()
    assert d.enabled is False and d.duty == 0.0
