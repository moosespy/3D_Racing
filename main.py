import pygame as py
import sys
import math
import random
py.init()

#Menu state: 1, 2, 3 to choose session; 4, 5, 6 to choose tracks
#Playing state: wasd, arrow keys to move; c, n for setup; t, y, u, g, h, j for camera
#Setup 1/2: q, w, e, r, a, s, d, f, y, u, i, o, h, j, k, l

width = 1300
height = 500
p_screen_width = 500
screen = py.display.set_mode((width, height))
p1_screen = py.Surface((p_screen_width, height)).convert()
p2_screen = py.Surface((p_screen_width, height)).convert()

fov = math.radians(60)
num_rays = 120
delta_angle = fov/num_rays
scale = (p_screen_width) / num_rays
tile = 64
vsmem = 24
raycast_depth = width

clock = py.time.Clock()
small_font = py.font.SysFont(None, 20)
med_font = py.font.SysFont(None, 30)
font = py.font.SysFont(None, 35)
big_font = py.font.SysFont(None, 40)

wall = [255, 30, 0]
wall_2 = [0, 30, 255]
ground = [128, 128, 128]
finish = [255, 255, 255]
day_sky = [118, 214, 255]
night_sky = [25, 25, 112]
black = [0, 0, 0]
white = [255, 255, 255]
glass = [50, 77, 126]
tire = [20, 20, 20]
light = [255, 255, 180]
gravel = [210, 195, 165]
p1_color = [255, 128, 0]
p1_dark = [128, 64, 0]
p2_color = [0, 128, 255]
p2_dark = [0, 64, 128]
opp_color = [128, 255, 128]
opp_dark = [64, 128, 64]
red = [255, 0, 0]
sky = day_sky
box = glass
box_top = tire

def draw_light(inner, outer):
    surf = py.Surface((50, 50), py.SRCALPHA)
    py.draw.circle(surf, inner, (25, 25), 25)
    py.draw.circle(surf, outer, (25, 25), 25, width=2)
    return surf

start_light = draw_light(red, black)

def draw_player_f(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.rect(surf, tire, (6, h - 14, 10, 14), border_radius=2)
    py.draw.rect(surf, tire, (w - 16, h - 14, 10, 14), border_radius=2)
    py.draw.rect(surf, body, (8, h - 24, w - 16, 16), border_radius=4)
    py.draw.polygon(surf, dark, [(14, h - 24), (w - 14, h - 24), (w - 18, h - 38), (18, h - 38)])
    py.draw.polygon(surf, window, [(16, h - 25), (w - 16, h - 25), (w - 19, h - 36), (19, h - 36)])
    py.draw.rect(surf, light, (10, h - 20, 8, 5))
    py.draw.rect(surf, light, (w - 18, h - 20, 8, 5))
    return surf
def draw_player_fl(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.ellipse(surf, tire, (10, h - 14, 12, 14))
    py.draw.ellipse(surf, tire, (w - 22, h - 16, 10, 12))
    py.draw.polygon(surf, body, [(8, h - 10), (w - 10, h - 14), (w - 8, h - 24), (12, h - 22)])
    py.draw.polygon(surf, dark, [(16, h - 22), (w - 16, h - 24), (w - 22, h - 36), (22, h - 36)])
    py.draw.polygon(surf, window, [(18, h - 23), (w - 26, h - 24), (w - 28, h - 34), (23, h - 34)])
    py.draw.rect(surf, light, (10, h - 19, 7, 5))
    return surf
def draw_player_l(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.rect(surf, body, (4, h - 22, w - 8, 14), border_radius=4)
    py.draw.polygon(surf, dark, [(14, h - 22), (w - 12, h - 22), (w - 20, h - 35), (22, h - 35)])
    py.draw.polygon(surf, window, [(18, h - 23), (w - 16, h - 23), (w - 22, h - 33), (24, h - 33)])
    py.draw.circle(surf, tire, (16, h - 8), 8)
    py.draw.circle(surf, tire, (w - 16, h - 8), 8)
    return surf
def draw_player_bl(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.ellipse(surf, tire, (10, h - 14, 12, 14))
    py.draw.ellipse(surf, tire, (w - 22, h - 16, 10, 12))
    py.draw.polygon(surf, body, [(8, h - 10), (w - 10, h - 14), (w - 8, h - 24), (12, h - 22)])
    py.draw.polygon(surf, dark, [(16, h - 22), (w - 16, h - 24), (w - 22, h - 36), (22, h - 36)])
    py.draw.rect(surf, light, (10, h - 19, 8, 5))  
    return surf
def draw_player_b(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.rect(surf, tire, (6, h - 14, 10, 14), border_radius=2)
    py.draw.rect(surf, tire, (w - 16, h - 14, 10, 14), border_radius=2)
    py.draw.rect(surf, body, (8, h - 24, w - 16, 16), border_radius=4)
    py.draw.polygon(surf, dark, [(14, h - 24), (w - 14, h - 24), (w - 18, h - 38), (18, h - 38)])
    py.draw.polygon(surf, window, [(17, h - 26), (w - 17, h - 26), (w - 20, h - 36), (20, h - 36)])
    py.draw.rect(surf, light, (10, h - 20, 10, 5))
    py.draw.rect(surf, light, (w - 20, h - 20, 10, 5))  
    return surf
player_f = draw_player_f(tire, p1_color, p1_dark, glass, light)
player_fl = draw_player_fl(tire, p1_color, p1_dark, glass, light)
player_l = draw_player_l(tire, p1_color, p1_dark, glass, light)
player_bl = draw_player_bl(tire, p1_color, p1_dark, glass, light)
player_b = draw_player_b(tire, p1_color, p1_dark, glass, light)
player_br = py.transform.flip(player_bl, True, False)
player_r = py.transform.flip(player_l, True, False)
player_fr = py.transform.flip(player_fl, True, False)
player_f2 = draw_player_f(tire, p2_color, p2_dark, glass, light)
player_fl2 = draw_player_fl(tire, p2_color, p2_dark, glass, light)
player_l2 = draw_player_l(tire, p2_color, p2_dark, glass, light)
player_bl2 = draw_player_bl(tire, p2_color, p2_dark, glass, light)
player_b2 = draw_player_b(tire, p2_color, p2_dark, glass, light)
player_br2 = py.transform.flip(player_bl2, True, False)
player_r2 = py.transform.flip(player_l2, True, False)
player_fr2 = py.transform.flip(player_fl2, True, False)
opp_f = draw_player_f(tire, opp_color, opp_dark, glass, light)
opp_fl = draw_player_fl(tire, opp_color, opp_dark, glass, light)
opp_l = draw_player_l(tire, opp_color, opp_dark, glass, light)
opp_bl = draw_player_bl(tire, opp_color, opp_dark, glass, light)
opp_b = draw_player_b(tire, opp_color, opp_dark, glass, light)
opp_br = py.transform.flip(opp_bl, True, False)
opp_r = py.transform.flip(opp_l, True, False)
opp_fr = py.transform.flip(opp_fl, True, False)

grid1 = [
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,'c',0, 0, 0, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,'c',0, 0, 3, 1 ],
    [ 1, 0, 0, 0,'b',3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 2 ],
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
    [ 1, 0, 0, 0, 0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 0,'d',0, 0, 2 ],
    [ 2, 0, 0, 0,'a',3, 3, 3, 3, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 1 ],
    [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0,'e',0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ]
]
grid2 = [
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 3, 3, 3, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2 ],
    [ 2, 1, 2, 1, 3, 3, 3, 3, 0, 0, 0, 4, 0, 0, 0,'l',0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,'a',0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 2, 1 ],
    [ 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,'a',0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2 ],
    [ 2, 1, 2, 3, 3, 3, 0, 0, 0 ,0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,'b',0, 0, 0, 0, 0, 3, 3, 3, 1 ],
    [ 1, 2, 1, 3, 3, 0, 0,'k',0, 0, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 1, 2, 3, 3, 0, 0, 0, 0, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 2, 1, 3, 3, 0, 0, 0, 0 ,0, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 1, 2, 1, 3, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 2, 1, 2, 1, 2, 0, 0, 0, 0, 0, 0, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 0, 0, 0, 0, 0, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 2, 1, 2, 1, 2, 1, 2, 3, 0, 0, 0, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 1, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 1 ],
    [ 1, 2, 3, 3, 3, 0, 0, 0, 0,'j',0, 0, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 0, 0, 0,'c',0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 1, 2 ],
    [ 2, 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1 ],
    [ 1, 2, 3, 3, 0, 0, 0, 0, 0, 0, 0, 3, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2 ],
    [ 2, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 3, 3, 0, 0, 0, 0, 0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0, 3, 3, 3, 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 3, 3, 2, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 3, 3, 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 3, 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 2, 1, 2 ],
    [ 2, 3, 3, 0, 0,'i',3, 3, 2, 1, 3, 3, 0, 0, 0, 0, 0, 0,'g',0, 0, 0, 0, 3, 3, 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2, 1 ],
    [ 1, 3, 3, 0, 0, 0, 3, 3, 1, 2, 3, 0, 0, 0, 0, 0, 0, 3, 3, 0, 0, 0, 0, 3, 3, 2, 1, 2, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 3, 2, 1, 3, 0, 0, 0, 0, 0, 3, 1, 3, 3, 0, 0, 0, 3, 3, 3, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0,'d',0, 0, 0, 3, 3, 3, 2, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 3, 1, 3, 3, 0, 0, 0, 0, 3, 3, 2, 3, 3, 0, 0, 0, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 2, 1, 2, 1, 2, 0, 0, 0, 0, 0, 3, 3, 1, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 0, 3, 3, 0, 0, 0, 0, 3, 3, 3, 1, 3, 3, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 3, 3, 2, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0, 0, 0,'h',0, 0, 0, 0, 3, 3, 3, 2, 3, 3, 0, 0, 0,'f',0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 3, 3, 1, 2 ],
    [ 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 1 ],
    [ 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0,'e',0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2 ],
    [ 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 2, 1 ],
    [ 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ]
]
grid3 = [
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,'g',0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 0,'f',0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 3, 0, 0, 0, 3, 3, 2, 1, 2, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 2, 1 ],
    [ 1, 2, 1, 2, 1, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1, 2, 1, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2 ],
    [ 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2, 1, 2, 0, 0, 0, 3, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 0, 0, 0,'h',0, 0, 0, 3, 3, 3, 1 ],
    [ 1, 2, 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2, 1, 0, 0, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 1, 2, 3, 3, 3, 0, 0, 0, 0,'c',0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 2, 3, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0,'e',0, 0, 0, 0, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 0, 0, 0, 3, 3, 1 ],
    [ 1, 2, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 0, 0, 0, 0, 0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 0, 0, 0, 3, 3, 2 ],
    [ 2, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 0, 0, 0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 0,'i',0, 3, 3, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0, 0, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 3, 3, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 3, 3, 0, 0,'b',0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 3, 3, 0, 0, 0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 3, 3, 3, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 3, 2, 3, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 3, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 1, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1, 2, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4,'k',0, 0, 0, 0, 0, 3, 3, 3, 1, 2, 1, 2 ],
    [ 2, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1 ],
    [ 1, 2, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0,'a',0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,'l',0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 3, 3, 3, 3, 3, 3, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1 ],
    [ 1, 2, 1, 2, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1, 2, 3, 3, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ]
]
grids = []
grids.append(grid1)
grids.append(grid2)
grids.append(grid3)
grid_cs = []
found = []
for r_idx, row in enumerate(grid1):
    for c_idx, val in enumerate(row):
        if isinstance(val, str) and 'a' <= val <= 'z' and len(val) == 1:
            found.append((val, [c_idx+0.5, r_idx+0.5]))
grid1_c = [coords for val, coords in sorted(found)]

found = []
for r_idx, row in enumerate(grid2):
    for c_idx, val in enumerate(row):
        if isinstance(val, str) and 'a' <= val <= 'z' and len(val) == 1:
            found.append((val, [c_idx+0.5, r_idx+0.5]))
grid2_c = [coords for val, coords in sorted(found)]

found = []
for r_idx, row in enumerate(grid3):
    for c_idx, val in enumerate(row):
        if isinstance(val, str) and 'a' <= val <= 'z' and len(val) == 1:
            found.append((val, [c_idx+0.5, r_idx+0.5]))
grid3_c = [coords for val, coords in sorted(found)]

grid_cs.append(grid1_c)
grid_cs.append(grid2_c)
grid_cs.append(grid3_c)

grid = grids[0]
grid_c = grid_cs[0]

p1_aero_set = 3
p1_speed_aero = 1
p1_turn_aero = 0.04
p1_brakes = 3
p1_tires = 2
p1_accel = 2
p1_x = 0.0
p1_y = 0.0
p1_z = 0.0
p1_speed = 0.0
p1_angle = 0.0
p1_vel_x = 0
p1_vel_y = 0
p1_damage = 0
p1_best_lap = 'n'
p1_laps = 0
p1_on_finish = False
p1_last_text = ""
last_d1 = -1
dsq1 = False
react1 = ""

p2_aero_set = 8
p2_speed_aero = 1
p2_turn_aero = 0.04
p2_brakes = 3
p2_tires = 2
p2_accel = 2
p2_x = 0.0
p2_y = 0.0
p2_z = 0.0
p2_speed = 0.0
p2_angle = 0.0
p2_vel_x = 0
p2_vel_y = 0
p2_damage = 0
p2_best_lap = 'n'
p2_laps = 0
p2_on_finish = False
p2_last_text = ""
last_d2 = -1
dsq2 = False
react2 = ""

gamestate_1 = 'session'
gamestate_2 = 'session'
sess = 'practice'

p1_checkpoints = [0]
p2_checkpoints = [0]
p1_checkpoint_time = 0
p2_checkpoint_time = 0
camera1 = 'exact'
camera2 = 'exact'

rd_setting = 9
lb_length = 10

objects = [
    {
        'x': p1_x,
        'y': p1_y,
        'z': p1_z,
        'angle': p1_angle,
        'job': 'P1',
        'sprites': [player_f, player_fr, player_r, player_br, player_b, player_bl, player_l, player_fl]
    },
    {
        'x': p2_x,
        'y': p2_y,
        'z': p2_z,
        'angle': p2_angle,
        'job': 'P2',
        'sprites': [player_f2, player_fr2, player_r2, player_br2, player_b2, player_bl2, player_l2, player_fl2]
    },
    {
        'job': 'Opp1',

        'x': p1_x,
        'y': p2_y,
        'z': p1_z,
        'vel_x': 0,
        'vel_y': 0,
        'angle': p2_angle,

        'accel': 0.5,
        'brakes': 0.25,
        'tires': 0.85,
        'speed': 1,
        'turn': 0.04,
        
        'min_b_speed': 2.0,
        'cp_angle': 35,
        'n_cp_angle': 50,
        'cp_b_dist': 4.5,

        'damage': 0.0,
        'etime': 0.0,    #elapsed
        'stime': 0.0,   #start
        'bestlap': 'n',
        'laps': 0,
        'checkpoints': 0,
        'checkpoint_time': 0,
        'on_finish': False,
        'opp_text': font.render("Opp1: No time set", True, white),
        'sprites': [opp_f, opp_fr, opp_r, opp_br, opp_b, opp_bl, opp_l, opp_fl]
    },
    {
        'job': 'Opp2',

        'x': p1_x,
        'y': p2_y,
        'z': p1_z,
        'vel_x': 0,
        'vel_y': 0,
        'angle': p2_angle,

        'accel': 0.5,
        'brakes': 0.25,
        'tires': 0.85,
        'speed': 1,
        'turn': 0.04,
        
        'min_b_speed': 2.0,
        'cp_angle': 35,
        'n_cp_angle': 40,
        'cp_b_dist': 4.5,

        'damage': 0.0,
        'etime': 0.0,    #elapsed
        'stime': 0.0,   #start
        'bestlap': 'n',
        'laps': 0,
        'checkpoints': 0,
        'checkpoint_time': 0,
        'on_finish': False,
        'opp_text': font.render("Opp2: No time set", True, white),
        'sprites': [opp_f, opp_fr, opp_r, opp_br, opp_b, opp_bl, opp_l, opp_fl]
    },
    {
        'job': 'Opp3',

        'x': p1_x,
        'y': p2_y,
        'z': p1_z,
        'vel_x': 0,
        'vel_y': 0,
        'angle': p2_angle,

        'accel': 0.5,
        'brakes': 0.25,
        'tires': 0.85,
        'speed': 1,
        'turn': 0.04,
        
        'min_b_speed': 2.0,
        'cp_angle': 35,
        'n_cp_angle': 60,
        'cp_b_dist': 4.5,

        'damage': 0.0,
        'etime': 0.0,    #elapsed
        'stime': 0.0,   #start
        'bestlap': 'n',
        'laps': 0,
        'checkpoint_time': 0,
        'checkpoints': 0,
        'on_finish': False,
        'opp_text': font.render("Opp3: No time set", True, white),
        'sprites': [opp_f, opp_fr, opp_r, opp_br, opp_b, opp_bl, opp_l, opp_fl]
    },
    {
        'job': 'Opp4',

        'x': p1_x,
        'y': p2_y,
        'z': p1_z,
        'vel_x': 0,
        'vel_y': 0,
        'angle': p2_angle,

        'accel': 0.5,
        'brakes': 0.25,
        'tires': 0.85,
        'speed': 1,
        'turn': 0.04,
        
        'min_b_speed': 4.0,
        'cp_angle': 35,
        'n_cp_angle': 40,
        'cp_b_dist': 4.5,

        'damage': 0.0,
        'etime': 0.0,    #elapsed
        'stime': 0.0,   #start
        'bestlap': 'n',
        'laps': 0,
        'checkpoints': 0,
        'on_finish': False,
        'checkpoint_time': 0,
        'opp_text': font.render("Opp4: No time set", True, white),
        'sprites': [opp_f, opp_fr, opp_r, opp_br, opp_b, opp_bl, opp_l, opp_fl]
    },
    {
        'job': 'Opp5',

        'x': p1_x,
        'y': p2_y,
        'z': p1_z,
        'vel_x': 0,
        'vel_y': 0,
        'angle': p2_angle,

        'accel': 0.5,
        'brakes': 0.25,
        'tires': 0.85,
        'speed': 1,
        'turn': 0.04,
        
        'min_b_speed': 4.0,
        'cp_angle': 35,
        'n_cp_angle': 60,
        'cp_b_dist': 4.5,

        'damage': 0.0,
        'etime': 0.0,    #elapsed
        'stime': 0.0,   #start
        'bestlap': 'n',
        'laps': 0,
        'checkpoints': 0,
        'on_finish': False,
        'checkpoint_time': 0,
        'opp_text': font.render("Opp5: No time set", True, white),
        'sprites': [opp_f, opp_fr, opp_r, opp_br, opp_b, opp_bl, opp_l, opp_fl]
    },
    {
        'job': 'Opp6',

        'x': p1_x,
        'y': p2_y,
        'z': p1_z,
        'vel_x': 0,
        'vel_y': 0,
        'angle': p2_angle,

        'accel': 0.5,
        'brakes': 0.25,
        'tires': 0.85,
        'speed': 1,
        'turn': 0.04,
        
        'min_b_speed': 2.0,
        'cp_angle': 35,
        'n_cp_angle': 45,
        'cp_b_dist': 3.5,

        'damage': 0.0,
        'etime': 0.0,    #elapsed
        'stime': 0.0,   #start
        'bestlap': 'n',
        'checkpoint_time': 0,
        'laps': 0,
        'checkpoints': 0,
        'on_finish': False,
        'opp_text': font.render("Opp6: No time set", True, white),
        'sprites': [opp_f, opp_fr, opp_r, opp_br, opp_b, opp_bl, opp_l, opp_fl]
    },
    {
        'job': 'Opp7',

        'x': p1_x,
        'y': p2_y,
        'z': p1_z,
        'vel_x': 0,
        'vel_y': 0,
        'angle': p2_angle,

        'accel': 0.5,
        'brakes': 0.25,
        'tires': 0.85,
        'speed': 1,
        'turn': 0.04,
        
        'min_b_speed': 1.0,
        'cp_angle': 45,
        'n_cp_angle': 60,
        'cp_b_dist': 2.5,

        'damage': 0.0,
        'etime': 0.0,    #elapsed
        'stime': 0.0,   #start
        'bestlap': 'n',
        'laps': 0,
        'checkpoints': 0,
        'on_finish': False,
        'checkpoint_time': 0,
        'opp_text': font.render("Opp7: No time set", True, white),
        'sprites': [opp_f, opp_fr, opp_r, opp_br, opp_b, opp_bl, opp_l, opp_fl]
    },
    {
        'job': 'Opp8',

        'x': p1_x,
        'y': p2_y,
        'z': p1_z,
        'vel_x': 0,
        'vel_y': 0,
        'angle': p2_angle,

        'accel': 0.5,
        'brakes': 0.25,
        'tires': 0.85,
        'speed': 1,
        'turn': 0.04,
        
        'min_b_speed': 4.0,
        'cp_angle': 35,
        'n_cp_angle': 70,
        'cp_b_dist': 4.5,

        'damage': 0.0,
        'etime': 0.0,    #elapsed
        'stime': 0.0,   #start
        'bestlap': 'n',
        'laps': 0,
        'checkpoints': 0,
        'checkpoint_time': 0,
        'on_finish': False,
        'opp_text': font.render("Opp8: No time set", True, white),
        'sprites': [opp_f, opp_fr, opp_r, opp_br, opp_b, opp_bl, opp_l, opp_fl]
    },
]
floor_types = {
    3:(gravel, gravel, 0.0),
    4:(finish, finish, 0.0),
    5:(box, box_top, 0.3),
    6:(box, box_top, 0.6),
    7:(box, box_top, 0.9),
    8:(box, box_top, 1.2),
}
def raycast(screen, p_angle, p_x, p_y):
    wall_distances = []
    start_angle = p_angle - fov / 2
    draw_queue = []
    
    grid_h = len(grid)
    grid_w = len(grid[0])
    max_depth = int(raycast_depth)
    inv_tile = 1.0 / tile

    for ray in range(num_rays):
        angle = start_angle + ray * delta_angle
        sin_a = math.sin(angle)
        cos_a = math.cos(angle)
        wall_distance = float('inf')
        cos_diff = math.cos(p_angle - angle)
        last_floor_y = height
        last_col, last_row = -1, -1
        rs = ray * scale
        for depth in range(1, max_depth, vsmem):
            col = int((p_x + depth * cos_a) * inv_tile)
            row = int((p_y + depth * sin_a) * inv_tile)
            if not (0 <= row < grid_h and 0 <= col < grid_w):
                break
            cell = grid[row][col]
            if last_col != col or last_row != row:
                side_color = True
            else:
                side_color = False
            cdepth = depth * cos_diff
            color_adjust = 3
            proj_height = (tile * height) / (cdepth + 0.0001)
            #z_offset = proj_height * p_z
            floor_y = int((height + proj_height) // 2)
            if cell in floor_types:
                f_color, f_color2, f_height = floor_types[cell]
                surface_y = int(floor_y - (proj_height * f_height))
                if side_color:
                    color = (
                        int(max(f_color[0] - (cdepth/color_adjust), 0)), 
                        int(max(f_color[1] - (cdepth/color_adjust), 0)), 
                        int(max(f_color[2] - (cdepth/color_adjust), 0))
                    )
                else:
                    color = (
                        int(max(f_color2[0] - (cdepth/color_adjust), 0)), 
                        int(max(f_color2[1] - (cdepth/color_adjust), 0)), 
                        int(max(f_color2[2] - (cdepth/color_adjust), 0))
                    )
                rect = (
                    rs,
                    surface_y, 
                    scale + 1, 
                    last_floor_y - surface_y
                )
                if surface_y < last_floor_y:
                    draw_queue.append((color, rect))
            else: 
                surface_y = floor_y
            if cell == 1:
                wall_distance = cdepth
                color = (
                    int(max(wall[0] - (cdepth/color_adjust), 0)), 
                    int(max(wall[1] - (cdepth/color_adjust), 0)), 
                    int(max(wall[2] - (cdepth/color_adjust), 0))
                )
                rect = (
                    rs, 
                    int((height - proj_height) // 2), 
                    scale + 1, 
                    proj_height
                )
                draw_queue.append((color, rect))
                break
            elif cell == 2:
                wall_distance = cdepth
                color = (
                    int(max(glass[0] - (cdepth/color_adjust), 0)), 
                    int(max(glass[1] - (cdepth/color_adjust), 0)), 
                    int(max(glass[2] - (cdepth/color_adjust), 0))
                )
                rect = (
                    rs, 
                    int((height - proj_height) // 2), 
                    scale + 1, 
                    proj_height
                )
                draw_queue.append((color, rect))
                break  
            if surface_y < last_floor_y:
                last_floor_y = surface_y    
        for color, rect in reversed(draw_queue):
            screen.fill(color, rect)
        draw_queue.clear()
        wall_distances.append(wall_distance)
    return wall_distances
def render_objects(screen, p_x, p_y, p_z, p_angle, px2, py2, color, objects, camera, wall_distances):
    scr_w = screen.get_width()
    visible_objects = []
    num_w_dists = len(wall_distances)
    for o in objects:
        dx = o['x'] - p_x
        dy = o['y'] - p_y
        dist = math.hypot(dx, dy)
        visible_objects.append((dist, o, dx, dy))
    proj_coeff = tile * height
    visible_objects.sort(key=lambda item: item[0], reverse=True)
    for dist, o, dx, dy in visible_objects:
        if dist < 1:
            continue
        angle_to_object = math.atan2(dy, dx)
        angle_diff = (angle_to_object - p_angle + math.pi) % (2 * math.pi) - math.pi
        
        if abs(angle_diff) > (fov / 2) + 0.3:
            continue

        screen_x = (0.5 + math.tan(angle_diff) / (2*math.tan(fov/2))) * scr_w
        screen_x = ((angle_diff + (fov / 2)) / fov) * scr_w
        perp_dist = dist * math.cos(angle_diff)
        proj_height = proj_coeff / (perp_dist + 0.0001)
        z_offset = proj_height * (p_z - o['z'])
        sprite_h = int(proj_height * 0.5)
        sprite_w = int(sprite_h * (o['sprites'][0].get_width() / o['sprites'][0].get_height()))
        
        if sprite_w <= 0 or sprite_h <= 0:
            continue
        num_angles = len(o['sprites'])
        view_angle = math.atan2(-dy, -dx)
        rel_angle = (view_angle - o['angle']) % (2 * math.pi)
        slice_size = (2 * math.pi) / num_angles
        sprite_idx = int((rel_angle + slice_size / 2) % (2 * math.pi) / slice_size)
        chosen_sprite = o['sprites'][sprite_idx]
        if camera == 'behind':
            chosen_sprite = o['sprites'][4]
        elif camera == 'front':
            chosen_sprite = o['sprites'][0]
        scaled_sprite = py.transform.scale(chosen_sprite, (sprite_w, sprite_h))
        floor_y = height//2 + proj_height / 2
        draw_x = int(screen_x - sprite_w / 2)
        draw_y = int(floor_y - sprite_h + z_offset)

        left_draw_x = max(0, draw_x)
        right_draw_x = min(scr_w, draw_x + sprite_w - 1)
        if left_draw_x >= scr_w or right_draw_x < 0:
            continue

        left_ray = int(num_rays * left_draw_x / scr_w)
        right_ray = int(num_rays * right_draw_x / scr_w)
        mid_ray = ((left_ray + right_ray) // 2)

        left_vis = (0 <= left_ray < num_w_dists and perp_dist < wall_distances[left_ray])
        mid_vis = (0 <= mid_ray < num_w_dists and perp_dist < wall_distances[mid_ray])
        right_vis = (0 <= right_ray < num_w_dists and perp_dist < wall_distances[right_ray])
        
        if left_vis and right_vis and mid_vis:
            screen.blit(scaled_sprite, (draw_x, draw_y))
        elif left_vis or right_vis or mid_vis:
            for stripe in range(sprite_w):
                px = draw_x + stripe
                if 0 <= px < scr_w:
                    ray_idx = int(num_rays * px / scr_w)
                    if 0 <= ray_idx < len(wall_distances) and perp_dist < wall_distances[ray_idx]:
                        screen.blit(scaled_sprite, (px, draw_y), (stripe, 0, 1, sprite_h))
def move_player(angle, speed, x, y, accel_set, vel_x, vel_y, turn, brakes, tires, damage, start_time, time, best_lap, on_finish, up, down, right, left, checkpoints, checkpoint_time, laps, dsq, react):
    global sess
    global racestart
    dx = math.cos(angle) * speed
    dy = math.sin(angle) * speed
    right_x = -dy
    right_y = dx
    chunk = grid[int(y//tile)][int(x//tile)]
    forward_speed = vel_x * dx + vel_y * dy
    accel = 0.25 + ((accel_set/2 - 0.5) * 0.25)
    dist_x = ((grid_c[checkpoints[0]][0]+0.5)*tile - x)
    dist_y = ((grid_c[checkpoints[0]][1]+0.5)*tile - y)
    if (abs(dist_x) < 2.5 * tile and abs(dist_y) < 2.5 * tile):
        checkpoints.insert(0, (checkpoints[0] + 1) % len(grid_c))
        checkpoint_time = py.time.get_ticks()
    if chunk == 4:
        if not on_finish and len(grid_c) - 1 in checkpoints and checkpoints.count(0) >= 1:
            if best_lap == 'n' or time < best_lap:
                best_lap = time
            laps += 1
            checkpoints = [0]
            start_time = py.time.get_ticks()
            on_finish = True
    else:
        on_finish = False
    grip = 0.5 if chunk == 3 else 1.0
    if keys[up]:
        if sess in ('race_start',):
            dsq = True
        elif react == "":
            react = py.time.get_ticks() - racestart
        vel_x += dx * accel * grip
        vel_y += dy * accel * grip
    elif keys[down]:
        if forward_speed > 0.1:
            vel_x -= dx * accel * grip * brakes/10
            vel_y -= dy * accel * grip * brakes/10
        else:
            vel_x -= dx * accel * grip * 0.2
            vel_y -= dy * accel * grip * 0.2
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
    forward_speed *= min(0.99, (0.98+((0.65+tires/10)*0.032)) - ((accel_set//2 - 0.5) * 0.032))
    lateral_friction = (0.65+tires/10) if chunk == 0 else (0.65+tires/10)*1.15
    if keys[down] and forward_speed > 2.0:
        lateral_friction += brakes/10 * 0.15
    lateral_speed *= min(0.99, lateral_friction + damage/1000)
    vel_x = (dx * forward_speed) + (right_x * lateral_speed)
    vel_y = (dy * forward_speed) + (right_y * lateral_speed)
    next_chunk_x = grid[int(y//tile)][int((x+vel_x+dx)//tile)]
    next_chunk_y = grid[int((y+vel_y+dy)//tile)][int(x//tile)]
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
    return x, y, angle, vel_x, vel_y, damage, start_time, best_lap, on_finish, dx, dy, checkpoints, checkpoint_time, laps, dsq, react
def camera(p_x, p_y, p_z, dx, dy, camera, p_angle, cam_1, cam_2, cam_3):
    if keys[cam_1]:
        camera = 'exact'
    elif keys[cam_2]:
        camera = 'behind'
    elif keys[cam_3]:
        camera = 'front'
    camera_x = p_x
    camera_y = p_y
    camera_z = p_z
    camera_angle = p_angle
    if camera == 'exact':
        pass
    elif camera == 'behind':
        camera_z = p_z + 0.15
        camera_x = p_x - 100 * dx
        camera_y = p_y - 100 * dy
        for i in range(92):
            row = int(camera_y // tile)
            col = int(camera_x // tile)
            if not (0 <= row < len(grid) and 0 <= col < len(grid[0])):
                continue
            camera_cell = grid[row][col]
            camera_x = p_x - (100 - i) * dx
            camera_y = p_y - (100 - i) * dy
            cell_h = floor_types[camera_cell][2] if camera_cell in floor_types else 0.0
            if camera_cell not in (1, 2) and cell_h <= camera_z:
                break
    elif camera == 'front':
        camera_z = p_z + 0.15
        camera_x = p_x + 100 * dx
        camera_y = p_y + 100 * dy
        camera_angle = p_angle + 180 * math.pi/180
        for i in range(92):
            row = int(camera_y // tile)
            col = int(camera_x // tile)
            if not (0 <= row < len(grid) and 0 <= col < len(grid[0])):
                continue
            camera_cell = grid[row][col]
            camera_x = p_x + (100 - i) * dx
            camera_y = p_y + (100 - i) * dy
            cell_h = floor_types[camera_cell][2] if camera_cell in floor_types else 0.0
            if camera_cell not in (1, 2) and cell_h <= camera_z:
                break
    return camera, camera_x, camera_y, camera_z, camera_angle

def reset_game():
    global gamestate_1, gamestate_2, p1_best_lap, p2_best_lap, p1_laps, p2_laps, p1_damage, p2_damage, p1_checkpoints, p2_checkpoints, p1_vel_x, p1_vel_y, p2_vel_x, p2_vel_y, best_lap1, best_lap2, dsq1, dsq2, react1, react2, objects
    gamestate_1, gamestate_2 = 'session', 'session'
    p1_best_lap, p2_best_lap = 'n', 'n'
    p1_laps, p2_laps = 0, 0
    p1_damage, p2_damage = 0, 0
    p1_vel_x, p1_vel_y, p2_vel_x, p2_vel_y = 0, 0, 0, 0
    dsq1, dsq2 = False, False
    react1, react2 = "", ""
    finish_order = []
    dnf_order = []
    p1_checkpoints, p2_checkpoints = [0], [0]
    best_lap1 = font.render("P1: No time set", True, white)
    best_lap2 = font.render("P2: No time set", True, white)
    for o in objects:
        if 'Opp' in o['job']:
            o['bestlap'] = 'n'
            o['checkpoints'] = 0
            o['on_finish'] = False
            o['damage'] = 0
            o['etime'] = 0
            o['stime'] = 0
            o['laps'] = 0
            o['reaction'] = random.randint(0, 500)
            o['vel_x'], o['vel_y'] = 0, 0
            o['opp_text'] = font.render(f"{o['job']}: No time set", True, white)

best_lap1 = font.render("P1: No time set", True, white)
best_lap2 = font.render("P2: No time set", True, white)
damage_text1_1 = med_font.render("100 damage: undrivable car.", True, black)
damage_text2_1 = med_font.render("100 damage: undrivable car.", True, black)
controls_text1 = med_font.render("Move: wasd | Setup: c | Camera: 1, 2, 3", True, black)
controls_text2 = med_font.render("Move: arrows | Setup: n | Camera: 8, 9, 0", True, black)
controls_text3 = med_font.render("Pause Game / Menu: space", True, white)
menu_text = font.render("Choose a track: 4, 5, 6", True, black)
settings_text = font.render("Press 'm' to go to the main menu.", True, black)
settings_text1 = med_font.render("To edit visual quality settings, press 1-7.", True, black)
settings_text2 = med_font.render("To edit screen depth, press 8-0.", True, black)
settings_text3 = med_font.render("To edit p1 color, press 'c'", True, black)
settings_text4 = med_font.render("To edit p2 color, press 'n'", True, black)
settings_text5 = font.render("Press 'space' to exit settings", True, black)
ses_text = font.render("Pick session (practice/qualifying/race).", True, black)
ses_text1 = font.render("Practice: 1", True, black)
ses_text2 = font.render("Qualifying: 2", True, black)
ses_text3 = font.render("Race: 3", True, black)
finish_text = font.render("Results:", True, white)
finish_text_1 = font.render("To continue: 'Enter'", True, white)

setup_text1 = font.render("Press 'v' to exit car setup.", True, black)
setup_text1_1 = font.render("Press 'q' to enter aero settings.", True, black)
setup_text1_2 = font.render("Press 'w' to enter brake settings.", True, black)
setup_text1_3 = font.render("Press 'e' to enter tire settings.", True, black)
setup_text1_4 = font.render("Press 'r' to enter gear settings.", True, black)
setup_text2 = font.render("Press 'b' to exit car setup.", True, black)
setup_text2_1 = font.render("Press 'y' to enter aero settings.", True, black)
setup_text2_2 = font.render("Press 'u' to enter brake settings.", True, black)
setup_text2_3 = font.render("Press 'i' to enter tire settings.", True, black)
setup_text2_4 = font.render("Press 'o' to enter gear settings.", True, black)

aero_text1 = font.render("Press 'a' to exit aero settings.", True, black)
aero_text1_1 = med_font.render("Higher numbers: higher drag & downforce.", True, black)
aero_text1_2 = font.render("Aero Settings: 1, 2, 3, 4, 5", True, black)
brakes_text1 = font.render("Press 's' to exit brake settings.", True, black)
brakes_text1_1 = med_font.render("Higher numbers: harder braking, higher oversteer.", True, black)
brakes_text1_2 = font.render("Brake Settings: 1, 2, 3, 4, 5", True, black)
tires_text1 = font.render("Press 'd' to exit tire settings.", True, black)
tires_text1_1 = med_font.render("Higher numbers: less grippy, higher drifting.", True, black)
tires_text1_2 = font.render("Tire Settings: 1, 2, 3", True, black)
gears_text1 = font.render("Press 'f' to exit gear settings.", True, black)
gears_text1_1 = med_font.render("Higher numbers: Slow accel, high top speed.", True, black)
gears_text1_2 = font.render("Gear settings: 1, 2, 3", True, black)

aero_text2 = font.render("Press 'h' to exit aero settings.", True, black)
aero_text2_1 = med_font.render("Higher numbers: higher drag & downforce.", True, black)
aero_text2_2 = font.render("Aero Settings: 6, 7, 8, 9, 0", True, black)
brakes_text2 = font.render("Press 'j' to exit brake settings.", True, black)
brakes_text2_1 = med_font.render("Higher numbers: harder braking, higher oversteer.", True, black)
brakes_text2_2 = font.render("Brakes Settings: 6, 7, 8, 9, 0", True, black)
tires_text2 = font.render("Press 'k' to exit tire settings.", True, black)
tires_text2_1 = med_font.render("Higher numbers: less grippy, higher drifting.", True, black)
tires_text2_2 = font.render("Tire Settings: 6, 7, 8", True, black)
gears_text2 = font.render("Press 'l' to exit gear settings.", True, black)
gears_text2_1 = med_font.render("Higher numbers: Slow accel, high top speed.", True, black)
gears_text2_2 = font.render("Gear settings: 6, 7, 8", True, black)

racestart = 0
last_secs = -1
sess_text1 = font.render("0.00", True, white)

lastr1 = p1_color[0]
lastg1 = p1_color[1]
lastb1 = p1_color[2]
lastr2 = p2_color[0]
lastg2 = p2_color[1]
lastb2 = p2_color[2]

sess_time = float('inf')
elapsed_time1 = 0
elapsed_time2 = 0
counter = 0
run = True
while run:
    for event in py.event.get():
        if event.type == py.QUIT:
            run = False
        if event.type == py.KEYDOWN:
            if event.key == py.K_p:
                if sky == day_sky:
                    sky = night_sky
                else:
                    sky = day_sky
            if event.key == py.K_SPACE:
                if gamestate_1 == 'playing' or gamestate_2 == 'playing':
                    menu_time = py.time.get_ticks()
                    menu_length = 0
                    gamestate_1, gamestate_2 = 'game_settings', 'game_settings'
                elif gamestate_1 == 'game_settings':
                    start_time1 += menu_length
                    start_time2 += menu_length
                    if sess == 'quali':
                        sess_start_time += menu_length
                    for o in objects:
                        if 'Opp' in o['job']:
                            o['stime'] += menu_length
                    gamestate_1, gamestate_2 = 'playing', 'playing'
    counter += 1
    keys = py.key.get_pressed()

    p1_speed = p1_speed_aero
    p1_turn = p1_turn_aero
    p2_speed = p2_speed_aero
    p2_turn = p2_turn_aero
    py.draw.rect(p1_screen, ground, (0, height // 2, width // 2, height // 2))
    py.draw.rect(p2_screen, ground, (0, height // 2, width // 2, height // 2))
    py.draw.rect(p1_screen, sky, (0, 0, width//2, height//2))
    py.draw.rect(p2_screen, sky, (0, 0, width//2, height//2))
    if gamestate_1 != 'menu' and gamestate_1 != 'session':
        wall_distances_1 = raycast(p1_screen, camera1_angle, camera1_x, camera1_y)
        wall_distances_2 = raycast(p2_screen, camera2_angle, camera2_x, camera2_y)
        render_objects(p1_screen, camera1_x, camera1_y, camera1_z, camera1_angle, p2_x, p2_y, p2_color, objects, camera1, wall_distances_1)
        render_objects(p2_screen, camera2_x, camera2_y, camera2_z, camera2_angle, p1_x, p1_y, p1_color, objects, camera2, wall_distances_2)
    if gamestate_1 == 'session':
        if keys[py.K_1]:
            gamestate_1 = 'menu'
            gamestate_2 = 'menu'
            sess = 'practice'
            sess_length = float('inf')
            sess_text = big_font.render("Practice", True, white)
        elif keys[py.K_2]:
            gamestate_1 = 'menu'
            gamestate_2 = 'menu'
            sess = 'quali'
            sess_length = 180000
            finish_order = []
            sess_text = big_font.render("Qualifying:", True, white)
        elif keys[py.K_3]:
            gamestate_1 = 'menu'
            gamestate_2 = 'menu'
            sess = 'race_start'
            sess_length = 5
            finish_order = []
            dnf_order = []
            lights = 0
            light_wait = random.randint(750, 3000)
            sess_text = big_font.render("Race", True, white)
        p1_screen.blit(ses_text, (10, 10))
        p1_screen.blit(ses_text1, (10, 40))
        p1_screen.blit(ses_text2, (10, 70))
        p1_screen.blit(ses_text3, (10, 100))
    if gamestate_1 == 'menu':
        if keys[py.K_4]:
            grid = grids[0]
            grid_c = grid_cs[0]
            gamestate_1 = 'playing'
            gamestate_2 = 'playing'
            start_x, start_y, start_angle = 8.5 * tile, 21.5 * tile, 180.0 * math.pi/180
            p1_x, p1_y = 8.5 * tile, 20.5 * tile
            p2_x, p2_y = 8.5 * tile, 22.5 * tile
            p1_angle = start_angle
            p2_angle = start_angle
            for o in objects:
                if 'Opp' in o['job']:
                    o['x'], o['y'] = 9.5 * tile, 20.5 * tile
                    o['angle'] = p1_angle
        elif keys[py.K_5]:
            grid = grids[1]
            grid_c = grid_cs[1]
            gamestate_1 = 'playing'
            gamestate_2 = 'playing'
            start_x, start_y, start_angle = 13.5 * tile, 4.5 * tile, 0.0 * math.pi/180
            p1_x, p1_y = 13.5 * tile, 3.5 * tile
            p2_x, p2_y = 12.5 * tile, 5.5 * tile
            p1_angle = 0.0 * math.pi/180
            p2_angle = 0.0 * math.pi/180
            for o in objects:
                if 'Opp' in o['job']:
                    o['x'], o['y'] = 13.5 * tile, 4.5 * tile
                    o['angle'] = p1_angle
        elif keys[py.K_6]:
            grid = grids[2]
            grid_c = grid_cs[2]
            gamestate_1 = 'playing'
            gamestate_2 = 'playing'
            start_x, start_y, start_angle = 49.5 * tile, 27.5 * tile, 180.0 * math.pi/180
            p1_x, p1_y = 49.5 * tile, 26.5 * tile
            p2_x, p2_y = 49.5 * tile, 28.5 * tile
            p1_angle = 180.0 * math.pi/180
            p2_angle = 180.0 * math.pi/180
            for o in objects:
                if 'Opp' in o['job']:
                    o['x'], o['y'] = 49.5 * tile, 27.5 * tile
                    o['angle'] = p1_angle
        start_time1 = py.time.get_ticks()
        start_time2 = py.time.get_ticks()
        sess_start_time = py.time.get_ticks()
        for o in objects:
            if 'Opp' in o['job']:
                o['stime'] = py.time.get_ticks()
                o['var_cx'] = random.uniform(-0.1, 0.1)
                o['var_cy'] = random.uniform(-0.1, 0.1)
                o['reaction'] = random.randint(0, 500)

        p1_screen.blit(menu_text, (10, 10))
    elif gamestate_1 == 'game_settings':
        last_secs = -1
        settings_text1_1 = med_font.render(f"Current visual quality setting: {(vsmem + 6)/10}", True, black)
        settings_text2_1 = med_font.render(f"Current screen depth: {rd_setting}", True, black)
        menu_length = py.time.get_ticks() - menu_time
        if keys[py.K_1]:
            vsmem = 4
        elif keys[py.K_2]:
            vsmem = 14
        elif keys[py.K_3]:
            vsmem = 24
        elif keys[py.K_4]:
            vsmem = 34
        elif keys[py.K_5]:
            vsmem = 44
        elif keys[py.K_6]:
            vsmem = 54
        elif keys[py.K_7]:
            vsmem = 64
        elif keys[py.K_8]:
            raycast_depth = float(width) / 1.5
            rd_setting = 8
        elif keys[py.K_9]:
            raycast_depth = float(width)
            rd_setting = 9
        elif keys[py.K_0]:
            raycast_depth = float(width) * 1.5
            rd_setting = 0
        elif keys[py.K_m]:
            reset_game()
        elif keys[py.K_c]:
            gamestate_1 = 'gs1'
        elif keys[py.K_n]:
            gamestate_1 = 'gs2'
        p1_screen.blit(settings_text, (10, 10))
        p1_screen.blit(settings_text1, (10, 40))
        p1_screen.blit(settings_text1_1, (10, 60))
        p1_screen.blit(settings_text2, (10, 80))
        p1_screen.blit(settings_text2_1, (10, 100))
        p1_screen.blit(settings_text3, (10, 120))
        p1_screen.blit(settings_text4, (10, 140))
        p1_screen.blit(settings_text5, (10, 170))
    elif gamestate_1 == 'gs1':
        gs1_text1 = font.render("Press 1-3 to edit p1 red", True, black)
        gs1_text2 = font.render("Press 4-6 to edit p1 green", True, black)
        gs1_text3 = font.render("Press 7-9 to edit p1 blue", True, black)
        gs1_text4 = font.render("Press 'x' to go back to game settings.", True, black)
        if keys[py.K_1]:
            p1_color[0] = 0
            p1_dark[0] = 0
        elif keys[py.K_2]:
            p1_color[0] = 128
            p1_dark[0] = 64
        elif keys[py.K_3]:
            p1_color[0] = 255
            p1_dark[0] = 128
        elif keys[py.K_4]:
            p1_color[1] = 0
            p1_dark[1] = 0
        elif keys[py.K_5]:
            p1_color[1] = 128
            p1_dark[1] = 64
        elif keys[py.K_6]:
            p1_color[1] = 255
            p1_dark[1] = 128
        elif keys[py.K_7]:
            p1_color[2] = 0
            p1_dark[2] = 0
        elif keys[py.K_8]:
            p1_color[2] = 128
            p1_dark[2] = 64
        elif keys[py.K_9]:
            p1_color[2] = 255
            p1_dark[2] = 128
        elif keys[py.K_x]:
            gamestate_1 = 'game_settings'
        if p1_color[0] != lastr1 or p1_color[1] != lastg1 or p1_color[2] != lastb1:
            [lastr1, lastg1, lastb1] = p1_color
            player_f = draw_player_f(tire, p1_color, p1_dark, glass, light)
            player_fl = draw_player_fl(tire, p1_color, p1_dark, glass, light)
            player_l = draw_player_l(tire, p1_color, p1_dark, glass, light)
            player_bl = draw_player_bl(tire, p1_color, p1_dark, glass, light)
            player_b = draw_player_b(tire, p1_color, p1_dark, glass, light)
            player_br = py.transform.flip(player_bl, True, False)
            player_r = py.transform.flip(player_l, True, False)
            player_fr = py.transform.flip(player_fl, True, False)
            objects[0]['sprites'] = [player_f, player_fr, player_r, player_br, player_b, player_bl, player_l, player_fl]

        p1_screen.blit(gs1_text1, (10, 10))
        p1_screen.blit(gs1_text2, (10, 40))
        p1_screen.blit(gs1_text3, (10, 70))
        p1_screen.blit(gs1_text4, (10, 100))
    elif gamestate_1 == 'gs2':
        gs2_text1 = font.render("Press 1-3 to edit p2 red", True, black)
        gs2_text2 = font.render("Press 4-6 to edit p2 green", True, black)
        gs2_text3 = font.render("Press 7-9 to edit p2 blue", True, black)
        gs2_text4 = font.render("Press 'b' to go back to game settings.", True, black)
        if keys[py.K_1]:
            p2_color[0] = 0
            p2_dark[0] = 0
        elif keys[py.K_2]:
            p2_color[0] = 128
            p2_dark[0] = 64
        elif keys[py.K_3]:
            p2_color[0] = 255
            p2_dark[0] = 128
        elif keys[py.K_4]:
            p2_color[1] = 0
            p2_dark[1] = 0
        elif keys[py.K_5]:
            p2_color[1] = 128
            p2_dark[1] = 64
        elif keys[py.K_6]:
            p2_color[1] = 255
            p2_dark[1] = 128
        elif keys[py.K_7]:
            p2_color[2] = 0
            p2_dark[2] = 0
        elif keys[py.K_8]:
            p2_color[2] = 128
            p2_dark[2] = 64
        elif keys[py.K_9]:
            p2_color[2] = 255
            p2_dark[2] = 128
        elif keys[py.K_b]:
            gamestate_1 = 'game_settings'
        if p2_color[0] != lastr2 or p2_color[1] != lastg2 or p2_color[2] != lastb2:
            [lastr2, lastg2, lastb2] = p2_color
            player_f2 = draw_player_f(tire, p2_color, p2_dark, glass, light)
            player_fl2 = draw_player_fl(tire, p2_color, p2_dark, glass, light)
            player_l2 = draw_player_l(tire, p2_color, p2_dark, glass, light)
            player_bl2 = draw_player_bl(tire, p2_color, p2_dark, glass, light)
            player_b2 = draw_player_b(tire, p2_color, p2_dark, glass, light)
            player_br2 = py.transform.flip(player_bl2, True, False)
            player_r2 = py.transform.flip(player_l2, True, False)
            player_fr2 = py.transform.flip(player_fl2, True, False)
            objects[1]['sprites'] = [player_f2, player_fr2, player_r2, player_br2, player_b2, player_bl2, player_l2, player_fl2]
        p1_screen.blit(gs2_text1, (10, 10))
        p1_screen.blit(gs2_text2, (10, 40))
        p1_screen.blit(gs2_text3, (10, 70))
        p1_screen.blit(gs2_text4, (10, 100))
    if gamestate_1 == 'playing':
        if dsq1 == False:
            if p1_damage < 100:
                if sess != 'race_start':
                    elapsed_time1 = py.time.get_ticks() - start_time1
                    minutes1 = elapsed_time1 // 60000
                    seconds1 = (elapsed_time1 % 60000) / 1000
                else:
                    minutes1, seconds1 = 0, 0
                if sess == 'race' and p1_laps > sess_length:
                    time_text1 = font.render("You finished the race!", True, black)
                else:
                    time_text1 = font.render(f"Time:{minutes1:2}:{seconds1:2}", True, black)
                    p1_x, p1_y, p1_angle, p1_vel_x, p1_vel_y, p1_damage, start_time1, p1_best_lap, p1_on_finish, p1_dx, p1_dy, p1_checkpoints, p1_checkpoint_time, p1_laps, dsq1, react1 = move_player(p1_angle, p1_speed, p1_x, p1_y, p1_accel, p1_vel_x, p1_vel_y, p1_turn, p1_brakes, p1_tires, p1_damage, start_time1, elapsed_time1, p1_best_lap, p1_on_finish, py.K_w, py.K_s, py.K_d, py.K_a, p1_checkpoints, p1_checkpoint_time, p1_laps, dsq1, react1)
                camera1, camera1_x, camera1_y, camera1_z, camera1_angle = camera(p1_x, p1_y, p1_z, p1_dx, p1_dy, camera1, p1_angle, py.K_1, py.K_2, py.K_3)
                if keys[py.K_c]:
                    gamestate_1 = 'setup'
                if last_d1 != p1_damage:
                    last_d1 = p1_damage
                    damage_text1 = font.render(f"Damage: {round(p1_damage, 2)}", True, black)
            else:
                time_text1 = font.render(f"You crashed", True, black)
                damage_text1 = font.render("Car too damaged to continue.", True, black)
                if sess == 'practice':
                    damage_text1_1 = med_font.render("Press 'q' to restart with 0 damage.", True, black)
                    if keys[py.K_q]:
                        p1_damage = 0
                        p1_vel_x, p1_vel_y = 0, 0
                        p1_x, p1_y, p1_angle = start_x, start_y, start_angle
                        damage_text1_1 = med_font.render("100 damage: undrivable car.", True, black)
                else:
                    damage_text1_1 = med_font.render("Restart the program to try again.", True, black)
        else:
            time_text1 = font.render(f"You have been disqualified", True, black)
        p1_screen.blit(time_text1, (10, 10))
        p1_screen.blit(damage_text1, (10, height - 95))
        p1_screen.blit(damage_text1_1, (10, height - 70))
        p1_screen.blit(controls_text1, (50, height - 40))
    elif gamestate_1 == 'setup':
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
        p1_screen.blit(setup_text1, (10, 10))
        p1_screen.blit(setup_text1_1, (10, 40))
        p1_screen.blit(setup_text1_2, (10, 70))
        p1_screen.blit(setup_text1_3, (10, 100))
        p1_screen.blit(setup_text1_4, (10, 130))
    elif gamestate_1 == 'aero':
        aero_text1_3 = font.render(f"Current setting: {p1_aero_set}", True, black)
        if keys[py.K_1]:
            p1_turn_aero = 0.03
            p1_speed_aero = 1.0005
            p1_aero_set = 1
        elif keys[py.K_2]:
            p1_turn_aero = 0.035
            p1_speed_aero = 1.0002
            p1_aero_set = 2
        elif keys[py.K_3]:
            p1_turn_aero = 0.04
            p1_speed_aero = 1
            p1_aero_set = 3
        elif keys[py.K_4]:
            p1_turn_aero = 0.045
            p1_speed_aero = 0.9998
            p1_aero_set = 4
        elif keys[py.K_5]:
            p1_turn_aero = 0.05
            p1_speed_aero = 0.9995
            p1_aero_set = 5
        elif keys[py.K_a]:
            gamestate_1 = 'setup'
        p1_screen.blit(aero_text1, (10, 10))
        p1_screen.blit(aero_text1_1, (10, 42))
        p1_screen.blit(aero_text1_2, (10, 70))
        p1_screen.blit(aero_text1_3, (10, 100))
    elif gamestate_1 == 'brakes':
        brakes_text1_3 = font.render(f"Current setting: {p1_brakes}", True, black)    
        if keys[py.K_1]:
            p1_brakes = 1
        elif keys[py.K_2]:
            p1_brakes = 2
        elif keys[py.K_3]:
            p1_brakes = 3
        elif keys[py.K_4]:
            p1_brakes = 4
        elif keys[py.K_5]:
            p1_brakes = 5
        elif keys[py.K_s]:
            gamestate_1 = 'setup'
        p1_screen.blit(brakes_text1, (10, 10))
        p1_screen.blit(brakes_text1_1, (10, 42))
        p1_screen.blit(brakes_text1_2, (10, 70))
        p1_screen.blit(brakes_text1_3, (10, 100))
    elif gamestate_1 == 'tires':
        tires_text1_3 = font.render(f"Current setting: {p1_tires}", True, black)    
        if keys[py.K_1]:
            p1_tires = 1
        elif keys[py.K_2]:
            p1_tires = 2
        elif keys[py.K_3]:
            p1_tires = 3
        elif keys[py.K_d]:
            gamestate_1 = 'setup'
        p1_screen.blit(tires_text1, (10, 10))
        p1_screen.blit(tires_text1_1, (10, 42))
        p1_screen.blit(tires_text1_2, (10, 70))
        p1_screen.blit(tires_text1_3, (10, 100))
    elif gamestate_1 == 'gears':
        gears_text1_3 = font.render(f"Current setting: {p1_accel}", True, black)    
        if keys[py.K_1]:
            p1_accel = 1.0
        elif keys[py.K_2]:
            p1_accel = 2.0
        elif keys[py.K_3]:
            p1_accel = 3.0
        elif keys[py.K_f]:
            gamestate_1 = 'setup'
        p1_screen.blit(gears_text1, (10, 10))
        p1_screen.blit(gears_text1_1, (10, 42))
        p1_screen.blit(gears_text1_2, (10, 70))
        p1_screen.blit(gears_text1_3, (10, 100))
    if gamestate_2 == 'playing':
        if dsq2 == False:
            if p2_damage < 100:
                if sess != 'race_start':
                    elapsed_time2 = py.time.get_ticks() - start_time2
                    minutes2 = elapsed_time2 // 60000
                    seconds2 = (elapsed_time2 % 60000) / 1000
                else:
                    minutes2, seconds2 = 0, 0
                if sess == 'race' and p2_laps > sess_length:
                    time_text2 = font.render(f"You finished the race!", True, black)
                else:
                    time_text2 = font.render(f"Time:{minutes2:2}:{seconds2:2}", True, black)
                    p2_x, p2_y, p2_angle, p2_vel_x, p2_vel_y, p2_damage, start_time2, p2_best_lap, p2_on_finish, p2_dx, p2_dy, p2_checkpoints, p2_checkpoint_time, p2_laps, dsq2, react2 = move_player(p2_angle, p2_speed, p2_x, p2_y, p2_accel, p2_vel_x, p2_vel_y, p2_turn, p2_brakes, p2_tires, p2_damage, start_time2, elapsed_time2, p2_best_lap, p2_on_finish, py.K_UP, py.K_DOWN, py.K_RIGHT, py.K_LEFT, p2_checkpoints, p2_checkpoint_time, p2_laps, dsq2, react2)
                camera2, camera2_x, camera2_y, camera2_z, camera2_angle = camera(p2_x, p2_y, p2_z, p2_dx, p2_dy, camera2, p2_angle, py.K_8, py.K_9, py.K_0)
                if last_d2 != p2_damage:
                    last_d2 = p2_damage
                    damage_text2 = font.render(f"Damage: {round(p2_damage, 2)}", True, black)
                if keys[py.K_n]:
                    gamestate_2 = 'setup'
            else:
                time_text2 = font.render(f"You crashed", True, black)
                damage_text2 = font.render("Car too damaged to continue.", True, black)
                if sess == 'practice':
                    damage_text2_1 = med_font.render("Press 'p' to restart with 0 damage.", True, black)
                    if keys[py.K_p]:
                        p2_damage = 0
                        p2_vel_x, p2_vel_y = 0, 0
                        p2_x, p2_y, p2_angle = start_x, start_y, start_angle
                        damage_text2_1 = med_font.render("100 damage: undrivable car.", True, black)
                else:
                    damage_text2_1 = med_font.render("Restart the program to try again.", True, black)

        else:
            time_text2 = font.render(f"You have been disqualified", True, black)
        p2_screen.blit(time_text2, (10, 10))
        p2_screen.blit(damage_text2, (10, height - 95))
        p2_screen.blit(damage_text2_1, (10, height - 70))
        p2_screen.blit(controls_text2, (50, height - 40))
    elif gamestate_2 == 'setup':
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
        p2_screen.blit(setup_text2, (10, 10))
        p2_screen.blit(setup_text2_1, (10, 40))
        p2_screen.blit(setup_text2_2, (10, 70))
        p2_screen.blit(setup_text2_3, (10, 100))
        p2_screen.blit(setup_text2_4, (10, 130))
    elif gamestate_2 == 'aero':
        aero_text2_3 = font.render(f"Current setting: {p2_aero_set}", True, black)
        if keys[py.K_6]:
            p2_turn_aero = 0.03
            p2_speed_aero = 1.0005
            p2_aero_set = 6
        elif keys[py.K_7]:
            p2_turn_aero = 0.035
            p2_speed_aero = 1.0002
            p2_aero_set = 7
        elif keys[py.K_8]:
            p2_turn_aero = 0.04
            p2_speed_aero = 1
            p2_aero_set = 8
        elif keys[py.K_9]:
            p2_turn_aero = 0.045
            p2_speed_aero = 0.9998
            p2_aero_set = 9
        elif keys[py.K_0]:
            p2_turn_aero = 0.05
            p2_speed_aero = 0.9995
            p2_aero_set = 0
        elif keys[py.K_h]:
            gamestate_2 = 'setup'
        p2_screen.blit(aero_text2, (10, 10))
        p2_screen.blit(aero_text2_1, (10, 42))
        p2_screen.blit(aero_text2_2, (10, 70))
        p2_screen.blit(aero_text2_3, (10, 100))
    elif gamestate_2 == 'brakes':
        brakes_text2_3 = font.render(f"Current setting: {p2_brakes+5 % 10}", True, black)    
        if keys[py.K_6]:
            p2_brakes = 1
        elif keys[py.K_7]:
            p2_brakes = 2
        elif keys[py.K_8]:
            p2_brakes = 3
        elif keys[py.K_9]:
            p2_brakes = 4
        elif keys[py.K_0]:
            p2_brakes = 5
        elif keys[py.K_j]:
            gamestate_2 = 'setup'
        p2_screen.blit(brakes_text2, (10, 10))
        p2_screen.blit(brakes_text2_1, (10, 42))
        p2_screen.blit(brakes_text2_2, (10, 70))
        p2_screen.blit(brakes_text2_3, (10, 100))
    elif gamestate_2 == 'tires':
        tires_text2_3 = font.render(f"Current setting: {p2_tires+5 % 10}", True, black)    
        if keys[py.K_6]:
            p2_tires = 1
        elif keys[py.K_7]:
            p2_tires = 2
        elif keys[py.K_8]:
            p2_tires = 3
        elif keys[py.K_k]:
            gamestate_2 = 'setup'
        p2_screen.blit(tires_text2, (10, 10))
        p2_screen.blit(tires_text2_1, (10, 42))
        p2_screen.blit(tires_text2_2, (10, 70))
        p2_screen.blit(tires_text2_3, (10, 100))
    elif gamestate_2 == 'gears':
        gears_text2_3 = font.render(f"Current setting: {p2_accel+5 % 10}", True, black)    
        if keys[py.K_6]:
            p2_accel = 1.0
        elif keys[py.K_7]:
            p2_accel = 2.0
        elif keys[py.K_8]:
            p2_accel = 3.0
        elif keys[py.K_l]:
            gamestate_2 = 'setup'
        p2_screen.blit(gears_text2, (10, 10))
        p2_screen.blit(gears_text2_1, (10, 42))
        p2_screen.blit(gears_text2_2, (10, 70))
        p2_screen.blit(gears_text2_3, (10, 100))

    for o in objects:
        if o['job'] == 'P1':
            o['angle'] = p1_angle
            o['x'] = p1_x
            o['y'] = p1_y
            o['z'] = p1_z
        elif o['job'] == 'P2':
            o['angle'] = p2_angle
            o['x'] = p2_x
            o['y'] = p2_y
            o['z'] = p2_z
        elif 'Opp' in o['job'] and gamestate_1 not in ('session', 'game_settings', 'menu', 'gs1', 'gs2') and sess not in ('race_start',) and o['damage'] < 100:
            if (py.time.get_ticks() - racestart) > o['reaction'] and not(o['laps'] > sess_length and sess == 'race'):
                chunk = grid[int(o['y']//tile)][int(o['x']//tile)]
                current_speed = math.hypot(o['vel_x'], o['vel_y'])
                o['etime'] = py.time.get_ticks() - o['stime']
                cp_x = (grid_c[o['checkpoints']][0] + o['var_cx']) * tile
                cp_y = (grid_c[o['checkpoints']][1] + o['var_cy']) * tile
                dist_x = (cp_x - o['x'])
                dist_y = (cp_y - o['y'])
                des_angle = math.atan2(dist_y, dist_x)
                sight = max(tile * 1.5, current_speed * 5)
                left_x = int((o['x'] + math.cos(o['angle'] - 0.25) * sight) // tile)
                left_y = int((o['y'] + math.sin(o['angle'] - 0.25) * sight) // tile)
                right_x = int((o['x'] + math.cos(o['angle'] + 0.25) * sight) // tile)
                right_y = int((o['y'] + math.sin(o['angle'] + 0.25) * sight) // tile)
                if 0 <= left_y < len(grid) and 0 <= left_x < len(grid[0]) and grid[left_y][left_x] in (1, 2):
                    des_angle += 0.2
                elif 0 <= right_y < len(grid) and 0 <= right_x < len(grid[0]) and grid[right_y][right_x] in (1, 2):
                    des_angle -= 0.2
                diff = (des_angle - o['angle'] + math.pi) % (2 * math.pi) - math.pi
                if diff > 0:
                    o['angle'] += min(o['turn'], abs(diff))
                else:
                    o['angle'] -= min(o['turn'], abs(diff))
                
                next_cp = (o['checkpoints'] + 1) % len(grid_c)
                next_cp_x = ((grid_c[next_cp][0]) * tile)
                next_cp_y = ((grid_c[next_cp][1]) * tile)
                next_angle = math.atan2(next_cp_y - cp_y, next_cp_x - cp_x)
                upcoming_turn = abs((next_angle - des_angle + math.pi) % (2 * math.pi) - math.pi)
                dx = math.cos(o['angle']) * o['speed']
                dy = math.sin(o['angle']) * o['speed']
                grip = 0.5 if chunk == 3 else 1.0
                accel = 0.25 + o['accel'] * 0.25

                if current_speed > o['min_b_speed'] and (abs(diff) > math.radians(o['cp_angle']) or (upcoming_turn > math.radians(o['n_cp_angle']) and math.hypot(dist_x, dist_y) < o['cp_b_dist'] * tile)):
                    brake_force = min(current_speed, (1.5 * accel) * o['brakes'] * grip)
                    o['vel_x'] -= (o['vel_x'] / current_speed) * brake_force
                    o['vel_y'] -= (o['vel_y'] / current_speed) * brake_force
                else:
                    o['vel_x'] += dx * accel * grip
                    o['vel_y'] += dy * accel * grip
        
                forward_speed = o['vel_x'] * dx + o['vel_y'] * dy
                lateral_speed = o['vel_x'] * -1 * dy + o['vel_y'] * dx
                lateral_friction = (0.65+o['tires']/10) if chunk == 0 else (0.65+o['tires']/10)*1.15
                forward_speed *= min(0.99, 0.98 + (o['tires'] - o['accel']) * 0.032)
                lateral_speed *= min(0.99, lateral_friction + o['damage']/1000)
                o['vel_x'] = (dx * forward_speed) + (-dy * lateral_speed)
                o['vel_y'] = (dy * forward_speed) + (dx * lateral_speed)
                tile_x = int(o['x']//tile)
                tile_y = int(o['y']//tile)
                next_tile_x = int((o['x']+o['vel_x']+dx)//tile)
                next_tile_y = int((o['y']+o['vel_y']+dy)//tile)
                if 0 <= tile_y < len(grid) and 0 <= next_tile_x < len(grid[0]):
                    next_chunk_x = grid[tile_y][next_tile_x]
                else:
                    next_chunk_x = 1
                if 0 <= next_tile_y < len(grid) and 0 <= tile_x < len(grid[0]):
                    next_chunk_y = grid[next_tile_y][tile_x]
                else:
                    next_chunk_y = 1
                if next_chunk_x not in (1, 2):
                    o['x'] += o['vel_x']
                else:
                    o['vel_x'] *= -0.4
                    o['damage'] += current_speed
                if next_chunk_y not in (1, 2):
                    o['y'] += o['vel_y']
                else:
                    o['vel_y'] *= -0.4
                    o['damage'] += current_speed   
                if abs(o['x'] - cp_x) < 1.5 * tile and abs(o['y'] - cp_y) < 1.5 * tile:
                    o['checkpoints'] = (o['checkpoints'] + 1) % len(grid_c)
                    o['var_cx'] = random.uniform(-0.1, 0.1)
                    o['var_cy'] = random.uniform(-0.1, 0.1)
                    o['checkpoint_time'] = py.time.get_ticks()
                chunk = grid[int(o['y']//tile)][int(o['x']//tile)]  
                if chunk == 4:
                    if not o['on_finish'] and o['checkpoints'] == (len(grid_c) - 1):
                        if o['bestlap'] == 'n' or o['etime'] < o['bestlap']:
                            o['bestlap'] = o['etime']
                            o['opp_text'] = font.render(f"{o['job']}: {o['bestlap']//60000}:{(o['bestlap'] % 60000)/1000}", True, white)
                        o['stime'] = py.time.get_ticks()
                        o['on_finish'] = True
                        o['laps'] += 1
                elif chunk != 4:
                    o['on_finish'] = False           

    py.draw.rect(screen, black, (500, 0, width - 2 * p_screen_width, height))
    if gamestate_1 != 'session':
        if sess == 'quali':
            if sess_time <= 0:
                sess_time = 0
                for i in range(lb_length):
                    finish_order.append(ordered_laps[i])
                gamestate_1, gamestate_2 = 'quali_end', 'quali_end'
            else:
                sess_time = sess_length - (py.time.get_ticks() - sess_start_time)

            if gamestate_1 == 'game_settings':
                sess_text1 = font.render("Game paused", True, white)
            else:
                current_secs = max(0, sess_time // 1000)
                if current_secs != last_secs:
                    last_secs = current_secs
                    sess_text1 = font.render(f"{current_secs // 60}:{current_secs % 60:02d}", True, white)
    if gamestate_1 not in ('session', 'menu', 'race_end', 'quali_end', 'game_settings', 'gs1', 'gs2'):
        if sess in ('practice', 'quali'):
            laps = {
                'p1': p1_best_lap if p1_best_lap != 'n' else float("inf"),
                'p2': p2_best_lap if p2_best_lap != 'n' else float("inf"),
            }
            p1_time_str = 'No time set' if p1_best_lap == 'n' else f"{p1_best_lap//60000}:{(p1_best_lap % 60000) / 1000}"
            new_text = f"P1: {p1_time_str}" + (" (DNF)" if p1_damage >= 100 else "")
            if p1_last_text != new_text:
                p1_last_text = new_text
                best_lap1 = font.render(new_text, True, white)
            p2_time_str = 'No time set' if p2_best_lap == 'n' else f"{p2_best_lap//60000}:{(p2_best_lap % 60000) / 1000}"
            new_text = f"P2: {p2_time_str}" + (" (DNF)" if p2_damage >= 100 else "")
            if p2_last_text != new_text:
                p2_last_text = new_text
                best_lap2 = font.render(new_text, True, white)
            for o in objects:
                if 'Opp' in o['job']:
                    laps[o['job']] = o['bestlap'] if o['bestlap'] != 'n' else float("inf")
                    new_text = f"{o['job']}: " + (f"No time set" if o['bestlap'] == 'n' else f"{o['bestlap']//60000}:{(o['bestlap'] % 60000)/1000}") + (" (DNF)" if o['damage'] >= 100 else "")
                    if o.get('last_text') != new_text:
                        o['last_text'] = new_text
                        o['opp_text'] = font.render(new_text, True, white)
            ordered_laps = sorted(laps, key=laps.get)
            lap_surfaces = {
                'p1': best_lap1,
                'p2': best_lap2,
            }
            for i, obj in enumerate(objects[2:], start=1):
                lap_surfaces[f'Opp{i}'] = obj['opp_text']
            for index, car in enumerate(ordered_laps):
                y_pos = 90 + (index * 30)
                screen.blit(lap_surfaces[car], (p_screen_width + 10, y_pos))
        elif sess == 'race_start':
            start_time1 = py.time.get_ticks()
            start_time2 = py.time.get_ticks()
            if lights < 5 and (py.time.get_ticks() - sess_start_time) >= 1000:
                lights += 1
                sess_start_time = py.time.get_ticks()
            for i in range(lights):
                p1_screen.blit(start_light, (60 + i * 75, 50))
                p2_screen.blit(start_light, (60 + i * 75, 50))
            if lights == 5 and (py.time.get_ticks() - sess_start_time) >= light_wait:
                sess = 'race'
                racestart = py.time.get_ticks()
                
        elif sess == 'race':
            laps = {
                'p1': p1_laps,
                'p2': p2_laps
            }
            checkpoints = {
                'p1': p1_checkpoints[0],
                'p2': p2_checkpoints[0]
            }
            checkpoint_times = {
                'p1': p1_checkpoint_time,
                'p2': p2_checkpoint_time,
            }
            
            new_text = f"P1: Lap {p1_laps}" + (" (DNF)" if p1_damage >= 100 else " (DSQ)" if dsq1 == True else "")
            if p1_last_text != new_text:
                p1_last_text = new_text
                best_lap1 = font.render(new_text, True, white)
            if dsq1:
                if 'p1 (DSQ)' not in dnf_order and 'p1 (DSQ)' not in finish_order:
                    dnf_order.append('p1 (DSQ)')
            elif p1_damage >= 100:
                if 'p1 (DNF)' not in dnf_order and 'p1 (DNF)' not in finish_order:
                    dnf_order.insert(0, 'p1 (DNF)')
            
            new_text = f"P2: Lap {p2_laps}" + (" (DNF)" if p2_damage >= 100 else " (DSQ)" if dsq2 == True else "")
            if p2_last_text != new_text:
                p2_last_text = new_text
                best_lap2 = font.render(new_text, True, white)
            if dsq2:
                if 'p2 (DSQ)' not in dnf_order and 'p2 (DSQ)' not in finish_order:
                    dnf_order.append('p2 (DSQ)')
            elif p2_damage >= 100:
                if 'p2 (DNF)' not in dnf_order and 'p2 (DNF)' not in finish_order:
                    dnf_order.insert(0, 'p2 (DNF)')
            
            for o in objects:
                if 'Opp' in o['job']:
                    laps[o['job']] = o['laps']
                    checkpoints[o['job']] = o['checkpoints']
                    checkpoint_times[o['job']] = o['checkpoint_time']
                    new_text = f"{o['job']}: Lap {o['laps']}" + (" (DNF)" if o['damage'] >= 100 else "")
                    if o['damage'] >= 100:
                        if f'{o['job']} (DNF)' not in dnf_order and o['job'] not in finish_order:
                            dnf_order.insert(0, f'{o['job']} (DNF)')
                    if o.get('last_text') != new_text:
                        o['last_text'] = new_text
                        o['opp_text'] = font.render(new_text, True, white)
            for racer, lap_count in laps.items():
                if lap_count > sess_length:
                    if racer not in finish_order and racer not in dnf_order:
                        finish_order.append(racer)

            ordered_laps = sorted(laps.items(), key=lambda item: (item[1], checkpoints.get(item[0], 0), -1 * checkpoint_times.get(item[0], 0)), reverse=True)
            lap_surfaces = {
                'p1': best_lap1,
                'p2': best_lap2,
            }
            for i, obj in enumerate(objects[2:], start=1):
                lap_surfaces[f'Opp{i}'] = obj['opp_text']
            for index, (car, _) in enumerate(ordered_laps):
                y_pos = 90 + (index * 30)
                screen.blit(lap_surfaces[car], (p_screen_width + 10, y_pos))
            if len(finish_order) + len(dnf_order) >= lb_length:
                finish_order.extend(dnf_order)
                reset_game()
                gamestate_1, gamestate_2 = 'race_end', 'race_end'
            react_text1 = med_font.render(f"Reaction: {react1} ms", True, black)
            react_text2 = med_font.render(f"Reaction: {react2} ms", True, black)
            p1_screen.blit(react_text1, (290, height-90))
            p2_screen.blit(react_text2, (290, height-90))
        screen.blit(controls_text3, (p_screen_width + 10, height - 40))
    if gamestate_1 != 'session':
        screen.blit(sess_text, (p_screen_width + 10, 10))
        if sess == 'quali':
            screen.blit(sess_text1, (p_screen_width + 10, 40))        
    if gamestate_1 in ('race_end', 'quali_end'):
        finish_surf = []
        for i in range(lb_length):
            finish_text1 = font.render(f"{i+1}: {finish_order[i]}", True, white)
            finish_surf.append(finish_text1)
        if keys[py.K_RETURN]:
            reset_game()
        screen.blit(finish_text, (p_screen_width + 10, 90))
        for i in range(len(finish_surf)):
            screen.blit(finish_surf[i], (p_screen_width + 10, 120 + 30 * i))
        screen.blit(finish_text_1, (p_screen_width + 10, 150 + len(finish_surf) * 30))
        
    screen.blit(p1_screen, (0, 0))
    screen.blit(p2_screen, (width - p_screen_width, 0))
    
    dt = min(clock.tick(60) / 1000, 0.05)
    py.display.update()

py.quit()
sys.exit()