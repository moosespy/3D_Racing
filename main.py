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

map = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1],
    [1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1],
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
p1_x, p1_y = 1.5 * tile, 1.5 * tile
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
                        py.draw.rect(screen, (int(max(web[0] - (cdepth/color_adjust), 0)), int(max(web[1] - (cdepth/color_adjust), 0)), int(max(web[2] - (cdepth/color_adjust), 0))), (ray * scale, floor_y, scale + 1, floor_start - floor_y))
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
        if keys[py.K_a]:
            if map[int(p1_y//tile)][int(p1_x//tile)] not in (1, 2):
                p1_angle -= p1_turn
        elif keys[py.K_d]:
            if map[int(p1_y//tile)][int(p1_x//tile)] not in (1, 2):
                p1_angle += p1_turn
        if keys[py.K_w]:
            if map[int(p1_y//tile)][int((p1_x+p1_vel_x+dx)//tile)] == 3:
                p1_vel_x += dx/2 * p1_accel
            else:
                p1_vel_x += dx * p1_accel
            if map[int((p1_y+p1_vel_y+dy)//tile)][int(p1_x//tile)] == 3:
                p1_vel_y += dy/2 * p1_accel
            else:
                p1_vel_y += dy * p1_accel
        elif keys[py.K_s]:
            p1_vel_x -= dx/10
            p1_vel_y -= dy/10
        if map[int(p1_y//tile)][int((p1_x+p1_vel_x+dx)//tile)] not in (1, 2):
            p1_x += p1_vel_x
        else:
            p1_vel_x = 0
        if map[int((p1_y+p1_vel_y+dy)//tile)][int(p1_x//tile)] not in (1, 2):
            p1_y += p1_vel_y
        else:
            p1_vel_y = 0
        p1_vel_x *= 0.95
        p1_vel_y *= 0.95
    if gamestate_2 == 'playing':
        dx = math.cos(p2_angle) * 3 * p2_speed
        dy = math.sin(p2_angle) * 3 * p2_speed
        if keys[py.K_LEFT]:
            if map[int(p2_y//tile)][int(p2_x//tile)] not in (1, 2):
                p2_angle -= p2_turn
        elif keys[py.K_RIGHT]:
            if map[int(p2_y//tile)][int(p2_x//tile)] not in (1, 2):
                p2_angle += p2_turn
        if keys[py.K_UP]:
            if map[int(p2_y//tile)][int((p2_x+dx)//tile)] not in (1, 2):
                if map[int(p2_y//tile)][int((p2_x+dx)//tile)] == 3:
                    p2_x += dx/2
                else:
                    p2_x += dx
            if map[int((p2_y+dy)//tile)][int(p2_x//tile)] not in (1, 2):
                if map[int((p2_y+dy)//tile)][int(p2_x//tile)] == 3:
                    p2_y += dy/2
                else:
                    p2_y += dy
        elif keys[py.K_DOWN]:
            if map[int(p2_y//tile)][int((p2_x-dx)//tile)] not in (1, 2):
                if map[int(p2_y//tile)][int((p2_x-dx)//tile)] == 3:
                    p2_x -= dx/2
                else:
                    p2_x -= dx
            if map[int((p2_y-dy)//tile)][int(p2_x//tile)] not in (1, 2):
                if map[int((p2_y-dy)//tile)][int(p2_x//tile)] == 3:
                    p2_y -= dy/2
                else:
                    p2_y -= dy
    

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