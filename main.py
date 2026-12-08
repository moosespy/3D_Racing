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
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1],
    [1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1],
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

p1_x, p1_y = (random.randint(1, len(map[0]) - 1) + 0.5) * tile, (random.randint(1, len(map) - 1) + 0.5) * tile
p1_x, p1_y = 2.5 * tile, 8.5 * tile
p1_angle = 0.0 * math.pi/180
p1_speed = 1
p1_accel = 0.75
p1_vel_x = 0
p1_vel_y = 0
p1_turn = 0.04
p2_x, p2_y = (random.randint(1, len(map[0]) - 1) + 0.5) * tile, (random.randint(1, len(map) - 1) + 0.5) * tile
p2_x, p2_y = 1.5 * tile, 1.5 * tile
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
        floor_start = None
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
            if map[row][col] != 3 and floor_start is not None:
                if floor_y < floor_start:
                    if floor_y < last_floor_y:
                        py.draw.rect(screen, (int(max(gravel[0] - (cdepth/color_adjust), 0)), int(max(gravel[1] - (cdepth/color_adjust), 0)), int(max(gravel[2] - (cdepth/color_adjust), 0))), (ray * scale, floor_y, scale + 1, floor_start - floor_y))
                    floor_start = None
            if map[row][col] == 1:
                py.draw.rect(screen, (int(max(wall[0] - (cdepth/color_adjust), 0)), int(max(wall[1] - (cdepth/color_adjust), 0)), int(max(wall[2] - (cdepth/color_adjust), 0))), (ray * scale, (height - proj_height) // 2, scale + 1, proj_height))
                break
            elif map[row][col] == 2:
                py.draw.rect(screen, (int(max(hay[0] - (cdepth/color_adjust), 0)), int(max(hay[1] - (cdepth/color_adjust), 0)), int(max(hay[2] - (cdepth/color_adjust), 0))), (ray * scale, (height - proj_height) // 2, scale + 1, proj_height))
                break
            elif map[row][col] == 3:
                if floor_start is None:
                    floor_start = last_floor_y
            if floor_y < last_floor_y:
                last_floor_y = floor_y
        wall_distances.append(wall_distance)
    return wall_distances    

run = True
while run:
    for event in py.event.get():
        if event.type == py.QUIT:
            run = False
    keys = py.key.get_pressed()

    if gamestate_1 == 'playing':
        dx = math.cos(p1_angle) * 1 * p1_speed
        dy = math.sin(p1_angle) * 1 * p1_speed
        right_x = -dy
        right_y = dx
        chunk = map[int(p1_y//tile)][int(p1_x//tile)]
        grip = 0.5 if chunk == 3 else 1.0
        if keys[py.K_w]:
            p1_vel_x += dx * p1_accel * grip
            p1_vel_y += dy * p1_accel * grip
        elif keys[py.K_s]:
            p1_vel_x -= dx * p1_accel * grip * 0.1
            p1_vel_y -= dy * p1_accel * grip * 0.1
        current_speed = math.hypot(p1_vel_x, p1_vel_y)
        if current_speed > 0.2:
            dot = p1_vel_x * dx + p1_vel_y * dy
            direction = 1 if dot >= 0 else -1
            if keys[py.K_a]:
                p1_angle -= p1_turn * direction
            elif keys[py.K_d]:
                p1_angle += p1_turn * direction
        forward_speed = p1_vel_x * dx + p1_vel_y * dy
        lateral_speed = p1_vel_x * right_x + p1_vel_y * right_y
        forward_speed *= 0.98
        lateral_speed *= 0.85 if chunk == 0 else 0.94
        p1_vel_x = (dx * forward_speed) + (right_x * lateral_speed)
        p1_vel_y = (dy * forward_speed) + (right_y * lateral_speed)
        next_chunk_x = map[int(p1_y//tile)][int((p1_x+p1_vel_x+dx)//tile)]
        next_chunk_y = map[int((p1_y+p1_vel_y+dy)//tile)][int(p1_x//tile)]
        if next_chunk_x not in (1, 2):
            p1_x += p1_vel_x
        else:
            p1_vel_x *= -0.4
        if next_chunk_y not in (1, 2):
            p1_y += p1_vel_y
        else:
            p1_vel_y *= -0.4

    if gamestate_2 == 'playing':
        dx = math.cos(p2_angle) * 1 * p1_speed
        dy = math.sin(p2_angle) * 1 * p1_speed
        chunk = map[int(p2_y//tile)][int(p2_x//tile)]
        next_chunk_x = map[int(p2_y//tile)][int((p2_x+p2_vel_x+dx)//tile)]
        next_chunk_y = map[int((p2_y+p2_vel_y+dy)//tile)][int(p2_x//tile)]
        if keys[py.K_LEFT]:
            if chunk not in (1, 2):
                p2_angle -= p2_turn
        elif keys[py.K_RIGHT]:
            if chunk not in (1, 2):
                p2_angle += p2_turn
        if keys[py.K_UP]:
            if next_chunk_x == 3:
                p2_vel_x += dx/2 * p2_accel
            else:
                p2_vel_x += dx * p2_accel
            if next_chunk_y == 3:
                p2_vel_y += dy/2 * p2_accel
            else:
                p2_vel_y += dy * p2_accel
        elif keys[py.K_DOWN]:
            p2_vel_x -= dx/10
            p2_vel_y -= dy/10
        if next_chunk_x not in (1, 2):
            p2_x += p2_vel_x
        else:
            p2_vel_x = 0
        if next_chunk_y not in (1, 2):
            p2_y += p2_vel_y
        else:
            p2_vel_y = 0
        p2_vel_x *= 0.95
        p2_vel_y *= 0.95
    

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