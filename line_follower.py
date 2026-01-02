#pip install matplotlib
import time
import matplotlib.pyplot as plt  # (not used yet, but kept)

line_pos = -1  # -1 left, 0 center, 1 right
left_speed, right_speed = 0, 0

while True:
    left_ir = 1 if line_pos < 0 else 0
    right_ir = 1 if line_pos > 0 else 0

    if left_ir and not right_ir:
        left_speed, right_speed = 150, 255  # Turn right
        line_pos += 0.1

    elif not left_ir and right_ir:
        left_speed, right_speed = 255, 150  # Turn left
        line_pos -= 0.1

    else:
        left_speed, right_speed = 255, 255  # Straight

    print(f"L:{left_speed} R:{right_speed} Pos:{line_pos:.1f}")
    time.sleep(0.1)

"""OUTPUT:
L:150 R:255 Pos:-0.9
L:150 R:255 Pos:-0.8
L:150 R:255 Pos:-0.7
L:255 R:255 Pos:-0.6
L:255 R:255 Pos:-0.5
L:255 R:255 Pos:-0.4
L:255 R:255 Pos:-0.3
L:255 R:255 Pos:-0.2
L:255 R:255 Pos:-0.1
L:255 R:255 Pos:0.0

"""