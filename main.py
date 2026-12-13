import pygame as py
import sys
import math
import random
py.init()

width = 1000
height = 500
screen = py.display.set_mode((width, height))
p1_screen = py.Surface((width/2, height))
p2_screen = py.Surface((width/2, height))

fov = math.pi / 3
num_rays = 120
delta_angle = fov/num_rays
scale = width // num_rays
tile = 64
vsmem = 10

clock = py.time.Clock()
small_font = py.font.SysFont(None, 20)
med_font = py.font.SysFont(None, 30)
font = py.font.SysFont(None, 35)

wall = [255, 30, 0]
wall_2 = [0, 30, 255]
ground = [128, 128, 128]
finish = [255, 255, 255]
day_sky = [118, 214, 255]
night_sky = [25, 25, 112]
black = [0, 0, 0]
gravel = [210, 195, 165]
p1_color = [255, 128, 0]
p2_color = [0, 128, 255]
sky = day_sky

map1 = [
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1 ],
    [ 1, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 2 ],
    [ 2, 0, 0, 0, 0, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 0, 0, 0, 0, 1 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 0, 0, 0, 0, 2 ],
    [ 2, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 1 ],
    [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ]
]
map2 = [
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 3, 3, 3, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2 ],
    [ 2, 1, 2, 1, 3, 3, 3, 3, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 2, 1 ],
    [ 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2 ],
    [ 2, 1, 2, 3, 3, 3, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1 ],
    [ 1, 2, 1, 3, 3, 0, 0, 0, 0, 0, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 1, 2, 3, 3, 0, 0, 0, 0, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 2, 1, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 1, 2, 1, 3, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 2, 1, 2, 1, 2, 0, 0, 0, 0, 0, 0, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 0, 0, 0, 0, 0, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 2, 1, 2, 1, 2, 1, 2, 3, 0, 0, 0, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 1, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 1 ],
    [ 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 1, 2 ],
    [ 2, 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1 ],
    [ 1, 2, 3, 3, 0, 0, 0, 0, 0, 0, 0, 3, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2 ],
    [ 2, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 3, 3, 0, 0, 0, 0, 0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0, 3, 3, 3, 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 3, 3, 2, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 3, 3, 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 3, 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 2, 1, 2 ],
    [ 2, 3, 3, 0, 0, 0, 3, 3, 2, 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2, 1 ],
    [ 1, 3, 3, 0, 0, 0, 3, 3, 1, 2, 3, 0, 0, 0, 0, 0, 0, 3, 3, 0, 0, 0, 0, 3, 3, 2, 1, 2, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 3, 2, 1, 3, 0, 0, 0, 0, 0, 3, 1, 3, 3, 0, 0, 0, 3, 3, 3, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 3, 1, 3, 3, 0, 0, 0, 0, 3, 3, 2, 3, 3, 0, 0, 0, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 2, 1, 2, 1, 2, 0, 0, 0, 0, 0, 3, 3, 1, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 0, 3, 3, 0, 0, 0, 0, 3, 3, 3, 1, 3, 3, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 3, 3, 2, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 3, 3, 1, 2 ],
    [ 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 1 ],
    [ 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2 ],
    [ 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 2, 1 ],
    [ 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ]
]
map3 = [
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 2, 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 3, 0, 0, 0, 3, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 2, 1 ],
    [ 1, 2, 1, 2, 1, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1, 2, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2 ],
    [ 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2, 1, 0, 0, 0, 0, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1 ],
    [ 1, 2, 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 0, 0, 0, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 3, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 3, 2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 0, 0, 0, 3, 3, 1 ],
    [ 1, 2, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 0, 0, 0, 0, 0, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 0, 0, 0, 3, 3, 2 ],
    [ 2, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 0, 0, 0, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 0, 0, 0, 3, 3, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 3, 3, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 3, 3, 0, 0, 0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 3, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 1, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2, 1, 2 ],
    [ 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1 ],
    [ 1, 2, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ]
]
maps = []
maps.append(map1)
maps.append(map2)
maps.append(map3)
map = maps[0]
p1_speed_aero = 1
p1_turn_aero = 0.04
p1_brakes = 0.3
p1_tires = 0.85
p1_accel = 0.5
p1_vel_x = 0
p1_vel_y = 0
p1_damage = 0
p1_best_lap = 'n'
p1_on_finish = False
p2_speed_aero = 1
p2_turn_aero = 0.04
p2_brakes = 0.3
p2_tires = 0.85
p2_accel = 0.5
p2_vel_x = 0
p2_vel_y = 0
p2_damage = 0
p2_best_lap = 'n'
p2_on_finish = False

gamestate_1 = 'menu'
gamestate_2 = 'menu'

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
                py.draw.rect(screen, (int(max(wall_2[0] - (cdepth/color_adjust), 0)), int(max(wall_2[1] - (cdepth/color_adjust), 0)), int(max(wall_2[2] - (cdepth/color_adjust), 0))), (ray * scale, (height - proj_height) // 2, scale + 1, proj_height))
                break
            elif map[row][col] == 3:
                if floor_y < last_floor_y:
                    py.draw.rect(screen, (int(max(gravel[0] - (cdepth/color_adjust), 0)), int(max(gravel[1] - (cdepth/color_adjust), 0)), int(max(gravel[2] - (cdepth/color_adjust), 0))), (ray * scale, floor_y, scale + 1, last_floor_y - floor_y))
            elif map[row][col] == 4:
                if floor_y < last_floor_y:
                    py.draw.rect(screen, (int(max(finish[0] - (cdepth/color_adjust), 0)), int(max(finish[1] - (cdepth/color_adjust), 0)), int(max(finish[2] - (cdepth/color_adjust), 0))), (ray * scale, floor_y, scale + 1, last_floor_y - floor_y))
            if floor_y < last_floor_y:
                last_floor_y = floor_y            
        wall_distances.append(wall_distance)
    return wall_distances    
def render_player(screen, px, p_y, p_angle, px2, py2, color, wall_distances):
    dx = px2 - px
    dy = py2 - p_y
    dist = math.hypot(dx, dy)
    angle = math.atan2(dy, dx)
    angle = (angle - p_angle + math.pi) % (2 * math.pi) - math.pi
    dist = dist * math.cos(angle)
    player_size = min(height, (tile * height / 2) / (dist + 0.0001))
    screen_x = (0.5 + angle / fov) * width
    screen_y = height // 2 + player_size * 0.5
    start_ray = int((screen_x - player_size / 2) // scale)
    end_ray = int((screen_x + player_size / 2) // scale)
    for ray in range(max(0, start_ray), min(num_rays, end_ray + 1)):
        if dist < wall_distances[ray]:
            norm_x = ((ray * scale) - screen_x) / (player_size / 2 + 0.0001)
            if abs(norm_x) <= 1.0:
                slice_h = player_size * math.sqrt(1 - norm_x ** 2)
                py.draw.rect(screen, color, (ray * scale, screen_y - slice_h / 2, scale + 1, slice_h))
def move_player(angle, speed, x, y, accel_set, vel_x, vel_y, turn, brakes, tires, damage, start_time, time, best_lap, on_finish, up, down, right, left):
    dx = math.cos(angle) * speed
    dy = math.sin(angle) * speed
    right_x = -dy
    right_y = dx
    chunk = map[int(y//tile)][int(x//tile)]
    forward_speed = vel_x * dx + vel_y * dy
    accel = 0.25 + (accel_set * 0.25)
    if chunk == 4:
        if not on_finish:
            if best_lap == 'n':
                best_lap = time
            elif time < best_lap:
                best_lap = time
            start_time = py.time.get_ticks()
            on_finish = True
    else:
        on_finish = False
    grip = 0.5 if chunk == 3 else 1.0
    if keys[up]:
        vel_x += dx * accel * grip
        vel_y += dy * accel * grip
    elif keys[down]:
        if forward_speed > 0.1:
            vel_x -= dx * accel * grip * brakes
            vel_y -= dy * accel * grip * brakes
        else:
            vel_x -= dx * accel * grip * 0.2
            vel_y -= dx * accel * grip * 0.2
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
    forward_speed *= (0.98+(tires*0.032)) - (accel_set * 0.032)
    lateral_friction = tires if chunk == 0 else tires*1.15
    if keys[down] and forward_speed > 2.0:
        lateral_friction += brakes * 0.15
    lateral_speed *= min(0.99, lateral_friction + damage/1000)
    vel_x = (dx * forward_speed) + (right_x * lateral_speed)
    vel_y = (dy * forward_speed) + (right_y * lateral_speed)
    next_chunk_x = map[int(y//tile)][int((x+vel_x+dx)//tile)]
    next_chunk_y = map[int((y+vel_y+dy)//tile)][int(x//tile)]
    if next_chunk_x not in (1, 2):
        x += vel_x
    else:
        vel_x *= -0.4
        damage += current_speed
    if next_chunk_y not in (1, 2):
        y += vel_y
    else:
        vel_y *= -0.4
        damage += current_speed
    return x, y, angle, vel_x, vel_y, damage, start_time, best_lap, on_finish
elapsed_time1 = 0
elapsed_time2 = 0
counter = 0
run = True
while run:
    for event in py.event.get():
        if event.type == py.QUIT:
            run = False
        if event.type == py.KEYDOWN:
            if event.key == py.K_SPACE:
                if sky == day_sky:
                    sky = night_sky
                else:
                    sky = day_sky
    counter += 1
    keys = py.key.get_pressed()

    p1_speed = p1_speed_aero
    p1_turn = p1_turn_aero
    p2_speed = p2_speed_aero
    p2_turn = p2_turn_aero
    if gamestate_1 == 'menu':
        menu_text = font.render("Choose a track: 1, 2, 3", True, black)
        if keys[py.K_1]:
            map = maps[0]
            gamestate_1 = 'playing'
            gamestate_2 = 'playing'
            p1_x, p1_y = 8.5 * tile, 20.5 * tile
            p2_x, p2_y = 8.5 * tile, 22.5 * tile
            p1_angle = 180.0 * math.pi/180
            p2_angle = 180.0 * math.pi/180
        elif keys[py.K_2]:
            map = maps[1]
            gamestate_1 = 'playing'
            gamestate_2 = 'playing'
            p1_x, p1_y = 13.5 * tile, 3.5 * tile
            p2_x, p2_y = 12.5 * tile, 5.5 * tile
            p1_angle = 0.0 * math.pi/180
            p2_angle = 0.0 * math.pi/180
        elif keys[py.K_3]:
            map = maps[2]
            gamestate_1 = 'playing'
            gamestate_2 = 'playing'
            p1_x, p1_y = 49.5 * tile, 26.5 * tile
            p2_x, p2_y = 49.5 * tile, 28.5 * tile
            p1_angle = 180.0 * math.pi/180
            p2_angle = 180.0 * math.pi/180
        start_time1 = py.time.get_ticks()
        start_time2 = py.time.get_ticks()
    if gamestate_1 == 'playing' and p1_damage < 100:
        elapsed_time1 = py.time.get_ticks() - start_time1
        minutes1 = elapsed_time1 // 60000
        seconds1 = (elapsed_time1 % 60000) / 1000
        controls_text1 = med_font.render("Movement: wasd | Car setup: c", True, black)
        p1_x, p1_y, p1_angle, p1_vel_x, p1_vel_y, p1_damage, start_time1, p1_best_lap, p1_on_finish = move_player(p1_angle, p1_speed, p1_x, p1_y, p1_accel, p1_vel_x, p1_vel_y, p1_turn, p1_brakes, p1_tires, p1_damage, start_time1, elapsed_time1, p1_best_lap, p1_on_finish, py.K_w, py.K_s, py.K_d, py.K_a)
        if keys[py.K_c]:
            gamestate_1 = 'setup'
    if gamestate_2 == 'playing' and p2_damage < 100:
        elapsed_time2 = py.time.get_ticks() - start_time2
        minutes2 = elapsed_time2 // 60000
        seconds2 = (elapsed_time2 % 60000) / 1000
        controls_text2 = med_font.render("Movement: arrow keys | Car setup: n", True, black)
        p2_x, p2_y, p2_angle, p2_vel_x, p2_vel_y, p2_damage, start_time2, p2_best_lap, p2_on_finish = move_player(p2_angle, p2_speed, p2_x, p2_y, p2_accel, p2_vel_x, p2_vel_y, p2_turn, p2_brakes, p2_tires, p2_damage, start_time2, elapsed_time2, p2_best_lap, p2_on_finish, py.K_UP, py.K_DOWN, py.K_RIGHT, py.K_LEFT)
        if keys[py.K_n]:
            gamestate_2 = 'setup'
    if gamestate_1 == 'setup':
        setup_text1 = font.render("Press 'v' to exit car setup.", True, black)
        setup_text1_1 = font.render("Press 'q' to enter aero settings.", True, black)
        setup_text1_2 = font.render("Press 'w' to enter brake settings.", True, black)
        setup_text1_3 = font.render("Press 'e' to enter tire settings.", True, black)
        setup_text1_4 = font.render("Press 'r' to enter gear settings.", True, black)
        if keys[py.K_q]:
            gamestate_1 = 'aero'
        elif keys[py.K_w]:
            gamestate_1 = 'brakes'
        elif keys[py.K_e]:
            gamestate_1 = 'tires'
        elif keys[py.K_r]:
            gamestate_1 = 'gears'
        elif keys[py.K_v]:
            gamestate_1 = 'playing'
    if gamestate_1 == 'aero':
        aero_text1 = font.render("Press 'a' to exit aero settings.", True, black)
        aero_text1_1 = med_font.render("Higher numbers: higher drag & downforce.", True, black)
        aero_text1_2 = font.render("Aero Settings: 1, 2, 3, 4, 5", True, black)
        if keys[py.K_1]:
            p1_turn_aero = 0.01
            p1_speed_aero = 1.0004
        elif keys[py.K_2]:
            p1_turn_aero = 0.025
            p1_speed_aero = 1.0002
        elif keys[py.K_3]:
            p1_turn_aero = 0.04
            p1_speed_aero = 1
        elif keys[py.K_4]:
            p1_turn_aero = 0.06
            p1_speed_aero = 0.9998
        elif keys[py.K_5]:
            p1_turn_aero = 0.08
            p1_speed_aero = 0.9996
        elif keys[py.K_a]:
            gamestate_1 = 'setup'
    elif gamestate_1 == 'brakes':
        brakes_text1 = font.render("Press 's' to exit brake settings.", True, black)
        brakes_text1_1 = med_font.render("Higher numbers: harder braking, higher oversteer.", True, black)
        brakes_text1_2 = font.render("Brake Settings: 1, 2, 3, 4, 5", True, black)
        if keys[py.K_1]:
            p1_brakes = 0.1
        elif keys[py.K_2]:
            p1_brakes = 0.2
        elif keys[py.K_3]:
            p1_brakes = 0.3
        elif keys[py.K_4]:
            p1_brakes = 0.4
        elif keys[py.K_5]:
            p1_brakes = 0.5
        elif keys[py.K_s]:
            gamestate_1 = 'setup'
    elif gamestate_1 == 'tires':
        tires_text1 = font.render("Press 'd' to exit tire settings.", True, black)
        tires_text1_1 = med_font.render("Higher numbers: less grippy, higher drifting.", True, black)
        tires_text1_2 = font.render("Tire Settings: 1, 2, 3", True, black)
        if keys[py.K_1]:
            p1_brakes = 0.75
        elif keys[py.K_2]:
            p1_brakes = 0.85
        elif keys[py.K_3]:
            p1_brakes = 0.95
        elif keys[py.K_d]:
            gamestate_1 = 'setup'
    elif gamestate_1 == 'gears':
        gears_text1 = font.render("Press 'f' to exit gear settings.", True, black)
        gears_text1_1 = med_font.render("Higher numbers: Slow accel, high top speed.", True, black)
        gears_text1_2 = font.render("Gear settings: 1, 2, 3", True, black)
        if keys[py.K_1]:
            p1_accel = 0.0
        elif keys[py.K_2]:
            p1_accel = 0.5
        elif keys[py.K_3]:
            p1_accel = 1.0
        elif keys[py.K_f]:
            gamestate_1 = 'setup'
    if gamestate_2 == 'setup':
        setup_text2 = font.render("Press 'b' to exit car setup.", True, black)
        setup_text2_1 = font.render("Press 'y' to enter aero settings.", True, black)
        setup_text2_2 = font.render("Press 'u' to enter brake settings.", True, black)
        setup_text2_3 = font.render("Press 'i' to enter tire settings.", True, black)
        setup_text2_4 = font.render("Press 'o' to enter gear settings.", True, black)
        if keys[py.K_y]:
            gamestate_2 = 'aero'
        elif keys[py.K_u]:
            gamestate_2 = 'brakes'
        elif keys[py.K_i]:
            gamestate_2 = 'tires'
        elif keys[py.K_o]:
            gamestate_2 = 'gears'
        elif keys[py.K_b]:
            gamestate_2 = 'playing'
    if gamestate_2 == 'aero':
        aero_text2 = font.render("Press 'h' to exit aero settings.", True, black)
        aero_text2_1 = med_font.render("Higher numbers: higher drag & downforce.", True, black)
        aero_text2_2 = font.render("Aero Settings: 6, 7, 8, 9, 0", True, black)
        if keys[py.K_6]:
            p2_turn_aero = 0.01
            p2_speed_aero = 1.0004
        elif keys[py.K_7]:
            p2_turn_aero = 0.025
            p2_speed_aero = 1.0002
        elif keys[py.K_8]:
            p2_turn_aero = 0.04
            p2_speed_aero = 1
        elif keys[py.K_9]:
            p2_turn_aero = 0.06
            p2_speed_aero = 0.9998
        elif keys[py.K_0]:
            p2_turn_aero = 0.08
            p2_speed_aero = 0.9996
        elif keys[py.K_h]:
            gamestate_2 = 'setup'
    elif gamestate_2 == 'brakes':
        brakes_text2 = font.render("Press 'j' to exit brake settings.", True, black)
        brakes_text2_1 = med_font.render("Higher numbers: harder braking, higher oversteer.", True, black)
        brakes_text2_2 = font.render("Brakes Settings: 6, 7, 8, 9, 0", True, black)
        if keys[py.K_6]:
            p2_brakes = 0.1
        elif keys[py.K_7]:
            p2_brakes = 0.2
        elif keys[py.K_8]:
            p2_brakes = 0.3
        elif keys[py.K_9]:
            p2_brakes = 0.4
        elif keys[py.K_0]:
            p2_brakes = 0.5
        elif keys[py.K_j]:
            gamestate_2 = 'setup'
    elif gamestate_2 == 'tires':
        tires_text2 = font.render("Press 'k' to exit tire settings.", True, black)
        tires_text2_1 = med_font.render("Higher numbers: less grippy, higher drifting.", True, black)
        tires_text2_2 = font.render("Tire Settings: 6, 7, 8", True, black)
        if keys[py.K_6]:
            p1_brakes = 0.75
        elif keys[py.K_7]:
            p1_brakes = 0.85
        elif keys[py.K_8]:
            p1_brakes = 0.95
        elif keys[py.K_d]:
            gamestate_1 = 'setup'
    elif gamestate_2 == 'gears':
        gears_text2 = font.render("Press 'l' to exit gear settings.", True, black)
        gears_text2_1 = med_font.render("Higher numbers: Slow accel, high top speed.", True, black)
        gears_text2_2 = font.render("Gear settings: 6, 7, 8", True, black)
        if keys[py.K_6]:
            p2_accel = 0.0
        elif keys[py.K_7]:
            p2_accel = 0.5
        elif keys[py.K_8]:
            p2_accel = 1.0
        elif keys[py.K_f]:
            gamestate_2 = 'setup'
    py.draw.rect(p1_screen, ground, (0, height // 2, width // 2, height // 2))
    py.draw.rect(p2_screen, ground, (0, height // 2, width // 2, height // 2))
    py.draw.rect(p1_screen, sky, (0, 0, width//2, height//2))
    py.draw.rect(p2_screen, sky, (0, 0, width//2, height//2))
    if gamestate_1 != 'menu':
        wall_distances_1 = raycast(p1_screen, p1_angle, p1_x, p1_y)
        wall_distances_2 = raycast(p2_screen, p2_angle, p2_x, p2_y)
        render_player(p1_screen, p1_x, p1_y, p1_angle, p2_x, p2_y, p2_color, wall_distances_1)
        render_player(p2_screen, p2_x, p2_y, p2_angle, p1_x, p1_y, p1_color, wall_distances_2)
    if gamestate_1 == 'menu':
        p1_screen.blit(menu_text, (10, 10))
    elif gamestate_1 == 'setup':
        p1_screen.blit(setup_text1, (10, 10))
        p1_screen.blit(setup_text1_1, (10, 40))
        p1_screen.blit(setup_text1_2, (10, 70))
        p1_screen.blit(setup_text1_3, (10, 100))
        p1_screen.blit(setup_text1_4, (10, 130))
    elif gamestate_1 == 'aero':
        p1_screen.blit(aero_text1, (10, 10))
        p1_screen.blit(aero_text1_1, (10, 42))
        p1_screen.blit(aero_text1_2, (10, 70))
    elif gamestate_1 == 'brakes':
        p1_screen.blit(brakes_text1, (10, 10))
        p1_screen.blit(brakes_text1_1, (10, 42))
        p1_screen.blit(brakes_text1_2, (10, 70))
    elif gamestate_1 == 'tires':
        p1_screen.blit(tires_text1, (10, 10))
        p1_screen.blit(tires_text1_1, (10, 42))
        p1_screen.blit(tires_text1_2, (10, 70))
    elif gamestate_1 == 'gears':
        p1_screen.blit(gears_text1, (10, 10))
        p1_screen.blit(gears_text1_1, (10, 42))
        p1_screen.blit(gears_text1_2, (10, 70))
    elif gamestate_1 == 'playing':
        time_text1 = font.render(f"Time:{minutes1:2}:{seconds1:2}", True, black)
        p1_screen.blit(time_text1, (10, 10))
        if p1_best_lap != 'n':
            best_lap1 = font.render(f"Best lap: {p1_best_lap//60000}:{(p1_best_lap % 60000) / 1000}", True, black)
        else:
            best_lap1 = font.render("No time set", True, black)
        p1_screen.blit(best_lap1, (width/2-250, 10))
        if p1_damage < 100:
            damage_text1 = font.render(f"Damage: {round(p1_damage, 2)}", True, black)
            damage_text1_1 = med_font.render(f"100 damage: undrivable car.", True, black)
        else:
            damage_text1 = font.render("Car too damaged to continue.", True, black)
            damage_text1_1 = med_font.render("Restart the game to try again.", True, black)
        p1_screen.blit(damage_text1, (10, height - 95))
        p1_screen.blit(damage_text1_1, (10, height - 70))
        p1_screen.blit(controls_text1, (85, height - 40))
    if gamestate_2 == 'setup':
        p2_screen.blit(setup_text2, (10, 10))
        p2_screen.blit(setup_text2_1, (10, 40))
        p2_screen.blit(setup_text2_2, (10, 70))
        p2_screen.blit(setup_text2_3, (10, 100))
        p2_screen.blit(setup_text2_4, (10, 130))
    elif gamestate_2 == 'aero':
        p2_screen.blit(aero_text2, (10, 10))
        p2_screen.blit(aero_text2_1, (10, 42))
        p2_screen.blit(aero_text2_2, (10, 70))
    elif gamestate_2 == 'brakes':
        p2_screen.blit(brakes_text2, (10, 10))
        p2_screen.blit(brakes_text2_1, (10, 42))
        p2_screen.blit(brakes_text2_2, (10, 70))
    elif gamestate_2 == 'tires':
        p2_screen.blit(tires_text2, (10, 10))
        p2_screen.blit(tires_text2_1, (10, 42))
        p2_screen.blit(tires_text2_2, (10, 70))
    elif gamestate_2 == 'gears':
        p2_screen.blit(gears_text2, (10, 10))
        p2_screen.blit(gears_text2_1, (10, 42))
        p2_screen.blit(gears_text2_2, (10, 70))
    elif gamestate_2 == 'playing':
        time_text2 = font.render(f"Time:{minutes2:2}:{seconds2:2}", True, black)
        p2_screen.blit(time_text2, (10, 10))
        if p2_best_lap != 'n':
            best_lap2 = font.render(f"Best lap: {p2_best_lap//60000}:{(p2_best_lap % 60000) / 1000}", True, black)
        else:
            best_lap2 = font.render("No time set", True, black)
        p2_screen.blit(best_lap2, (width/2-250, 10))
        if p2_damage < 100:
            damage_text2 = font.render(f"Damage: {round(p2_damage, 2)}", True, black)
            damage_text2_1 = med_font.render("100 damage: undrivable car.", True, black)
        else:
            damage_text2 = font.render("Car too damaged to continue.", True, black)
            damage_text2_1 = med_font.render("Restart the game to try again.", True, black)
        p2_screen.blit(damage_text2, (10, height - 95))
        p2_screen.blit(damage_text2_1, (10, height - 70))
        p2_screen.blit(controls_text2, (75, height - 40))
    screen.blit(p1_screen, (0, 0))
    screen.blit(p2_screen, (width//2, 0))
    py.draw.line(screen, black, (width//2, 0), (width//2, height), width=2)

    dt = min(clock.tick(60) / 1000, 0.05)
    py.display.update()

py.quit()
sys.exit()