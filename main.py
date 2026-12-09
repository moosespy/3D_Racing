import pygame as py
import sys
import math
import random
py.init()

width = 1000
height = 500
screen = py.display.set_mode((width, height))

fov = math.pi / 3
num_rays = 150
delta_angle = fov/num_rays
scale = width // num_rays
tile = 64
vsmem = 4
p1_screen = py.Surface((width/2, height))
p2_screen = py.Surface((width/2, height))

clock = py.time.Clock()

wall = [255, 30, 0]
ground = [128, 128, 128]
sky = [118, 214, 255]
black = [0, 0, 0]
gravel = [210, 195, 165]

map = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 3, 3, 3, 0, 0, 0, 3, 3, 3, 1],
    [1, 3, 3, 3, 0, 0, 0, 0, 3, 3, 1],
    [1, 3, 3, 3, 1, 1, 1, 0, 0, 3, 1],
    [1, 3, 3, 0, 1, 1, 1, 0, 0, 3, 1],
    [1, 3, 3, 0, 1, 1, 1, 0, 0, 3, 1],
    [1, 3, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 1],
    [1, 1, 0, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

p1_x, p1_y = 2.5 * tile, 6.5 * tile
p1_angle = -90.0 * math.pi/180
p1_speed = 1
p1_turn = 0.04
p1_accel = 0.75
p1_vel_x = 0
p1_vel_y = 0
p2_x, p2_y = 8.5 * tile, 3.5 * tile
p2_angle = 90.0 * math.pi/180
p2_speed = 1
p2_turn = 0.04
p2_accel = 0.75
p2_vel_x = 0
p2_vel_y = 0

gamestate_1 = 'playing'
gamestate_2 = 'playing'

def raycast(screen, p_angle, p_x, p_y):
    wall_distances = []
    start_angle = p_angle - fov / 2
    for ray in range(num_rays):
        angle = start_angle + ray * delta_angle
        sin_a = math.sin(angle)
        cos_a = math.cos(angle)
        wall_distance = float('inf')
        last_floor_y = height
        for depth in range(1, round(width), vsmem):
            target_x = p_x + depth * cos_a
            target_y = p_y + depth * sin_a
            col = int(target_x // tile)
            row = int(target_y // tile)
            wall_distance = depth * math.cos(p_angle - angle)
            cdepth = depth * math.cos(p_angle - angle)
            color_adjust = 3
            proj_height = min(height, (tile * height) / (cdepth + 0.0001))
            floor_y = int((height + proj_height) // 2)
            if map[row][col] == 1:
                py.draw.rect(screen, (int(max(wall[0] - (cdepth/color_adjust), 0)), int(max(wall[1] - (cdepth/color_adjust), 0)), int(max(wall[2] - (cdepth/color_adjust), 0))), (ray * scale, (height - proj_height) // 2, scale + 1, proj_height))
                break
            elif map[row][col] == 2:
                py.draw.rect(screen, (int(max(hay[0] - (cdepth/color_adjust), 0)), int(max(hay[1] - (cdepth/color_adjust), 0)), int(max(hay[2] - (cdepth/color_adjust), 0))), (ray * scale, (height - proj_height) // 2, scale + 1, proj_height))
                break
            elif map[row][col] == 3:
                if floor_y < last_floor_y:
                    py.draw.rect(screen, (int(max(gravel[0] - (cdepth/color_adjust), 0)), int(max(gravel[1] - (cdepth/color_adjust), 0)), int(max(gravel[2] - (cdepth/color_adjust), 0))), (ray * scale, floor_y, scale + 1, last_floor_y - floor_y))
            if floor_y < last_floor_y:
                last_floor_y = floor_y
        wall_distances.append(wall_distance)
    return wall_distances    

def move_player(angle, speed, x, y, accel, vel_x, vel_y, turn, up, down, right, left):
    dx = math.cos(angle) * speed
    dy = math.sin(angle) * speed
    right_x = -dy
    right_y = dx
    chunk = map[int(y//tile)][int(x//tile)]
    grip = 0.5 if chunk == 3 else 1.0
    if keys[up]:
        vel_x += dx * accel * grip
        vel_y += dy * accel * grip
    elif keys[down]:
        vel_x -= dx * accel * grip * 0.1
        vel_y -= dy * accel * grip * 0.1
    current_speed = math.hypot(vel_x, vel_y)
    if current_speed > 0.2:
        dot = vel_x * dx + vel_y * dy
        direction = 1 if dot >= 0 else -1
        if keys[left]:
            angle -= turn * direction
        elif keys[right]:
            angle += turn * direction
    forward_speed = vel_x * dx + vel_y * dy
    lateral_speed = vel_x * right_x + vel_y * right_y
    forward_speed *= 0.98
    lateral_speed *= 0.85 if chunk == 0 else 0.94
    vel_x = (dx * forward_speed) + (right_x * lateral_speed)
    vel_y = (dy * forward_speed) + (right_y * lateral_speed)
    next_chunk_x = map[int(y//tile)][int((x+vel_x+dx)//tile)]
    next_chunk_y = map[int((y+vel_y+dy)//tile)][int(x//tile)]
    if next_chunk_x not in (1, 2):
        x += vel_x
    else:
        vel_x *= -0.4
    if next_chunk_y not in (1, 2):
        y += vel_y
    else:
        vel_y *= -0.4
    return x, y, angle, vel_x, vel_y
run = True
while run:
    for event in py.event.get():
        if event.type == py.QUIT:
            run = False
    keys = py.key.get_pressed()

    if gamestate_1 == 'playing':
        p1_x, p1_y, p1_angle, p1_vel_x, p1_vel_y = move_player(p1_angle, p1_speed, p1_x, p1_y, p1_accel, p1_vel_x, p1_vel_y, p1_turn, py.K_w, py.K_s, py.K_d, py.K_a)
    if gamestate_2 == 'playing':
        p2_x, p2_y, p2_angle, p2_vel_x, p2_vel_y = move_player(p2_angle, p2_speed, p2_x, p2_y, p2_accel, p2_vel_x, p2_vel_y, p2_turn, py.K_UP, py.K_DOWN, py.K_RIGHT, py.K_LEFT)

    py.draw.rect(p1_screen, ground, (0, height // 2, width // 2, height // 2))
    py.draw.rect(p2_screen, ground, (0, height // 2, width // 2, height // 2))
    py.draw.rect(p1_screen, sky, (0, 0, width//2, height//2))
    py.draw.rect(p2_screen, sky, (0, 0, width//2, height//2))
    wall_distances_1 = raycast(p1_screen, p1_angle, p1_x, p1_y)
    wall_distances_2 = raycast(p2_screen, p2_angle, p2_x, p2_y)

    screen.blit(p1_screen, (0, 0))
    screen.blit(p2_screen, (width//2, 0))
    py.draw.line(screen, black, (width//2, 0), (width//2, height), width=2)

    dt = min(clock.tick(60) / 1000, 0.05)
    py.display.update()

py.quit()
sys.exit()