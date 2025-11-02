import pygame
import serial

# Bluetooth serial port (check your COM/tty port)
bt = serial.Serial('COM5', 9600)  # Windows example, Linux might be '/dev/rfcomm0'

pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("3D Cube Control")
clock = pygame.time.Clock()

# Cube properties
cube_pos = [300, 200]
cube_size = 50
speed_factor = 1.5

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Read Bluetooth data
    if bt.in_waiting:
        data = bt.readline().decode().strip()
        try:
            x_str, y_str, btn_str = data.split(',')
            x_move = int(x_str) * speed_factor / 100
            y_move = int(y_str) * speed_factor / 100
            button = int(btn_str)

            # Update cube position
            cube_pos[0] += x_move
            cube_pos[1] += y_move

            # Button action example: print or jump
            if button == 0:  # pressed
                print("Button pressed!")
        except:
            pass

    # Draw everything
    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (0, 255, 0), (*cube_pos, cube_size, cube_size))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
