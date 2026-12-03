import pygame as pg
import random as rd
pg.init()  # initialising pygame

# constants
SCREEN_SIZE = (750, 600)
FPS = 120
BG = 'grey'
CELL_SIZE = 30
GRID_COLOR = '#4B3F55'  # light shade

rows = SCREEN_SIZE[1] / CELL_SIZE

columns = SCREEN_SIZE[0] / CELL_SIZE


screen = pg.display.set_mode(SCREEN_SIZE)
clock = pg.time.Clock()
level = {
    "platforms": [
        {
            "is_air": False,
            "x": 3,
            "y": 5,
            "width": 5,
            "height": 2
        },
        {
            "is_air": True,
            "gap": 3
        },
        {
            "is_air": False,
            "x": 11,
            "y": 4,
            "width": 4,
            "height": 1
        },
        {
            "is_air": True,
            "gap": 4
        },
        {
            "is_air": False,
            "x": 19,
            "y": 5,
            "width": 3,
            "height": 2
        },
        {
            "is_air": True,
            "gap": 4
        },
        {
            "is_air": False,
            "x": 26,
            "y": 4,
            "width": 4,
            "height": 1
        },
        {
            "is_air": True,
            "gap": 4
        },
        {
            "is_air": False,
            "x": 35,
            "y": 5,
            "width": 3,
            "height": 2
        },
        {
            "is_air": True,
            "gap": 3
        },
        {
            "is_air": False,
            "x": 42,
            "y": 4,
            "width": 4,
            "height": 1
        },
        {
            "is_air": True,
            "gap": 4
        },
        {
            "is_air": False,
            "x": 50,
            "y": 5,
            "width": 3,
            "height": 2
        },
        {
            "is_air": True,
            "gap": 4
        },
        {
            "is_air": False,
            "x": 58,
            "y": 4,
            "width": 4,
            "height": 1
        },
        {
            "is_air": True,
            "gap": 4
        },
        {
            "is_air": False,
            "x": 67,
            "y": 5,
            "width": 3,
            "height": 2
        }
    ]
}

def lazy_platfomer_genrator():
    '''add a constrainted randomised platform to the dict using lazy generation with the help of yield'''
    pass


def draw_grid():
    
    for x in range(0, SCREEN_SIZE[0], CELL_SIZE):
        for y in range(0, SCREEN_SIZE[1], CELL_SIZE):
            # draw outline of each cell
            pg.draw.rect(screen, GRID_COLOR, (x, y, CELL_SIZE, CELL_SIZE), 1)
            
    pg.draw.rect(screen, "yellow", (0,0, SCREEN_SIZE[0], SCREEN_SIZE[1]), 1)


def renderer():
    for x in range(0, SCREEN_SIZE[0], CELL_SIZE):
        pg.draw.rect(screen, "blue", (x,SCREEN_SIZE[1]-(CELL_SIZE*3), CELL_SIZE, CELL_SIZE*3)) # temp water rendering

    for platform in level['platforms']:
        if not platform['is_air']:
            x = platform['x'] * CELL_SIZE
            y = (rows - platform['y']) * CELL_SIZE
            w = platform['width'] * CELL_SIZE
            h = platform['height'] * CELL_SIZE
            pg.draw.rect(screen, "orange", (x, y, w, h))
            
            pg.draw.rect(screen, "orange", (x, y, w, h))
            
            
running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    screen.fill(BG)
    #draw_grid()
    renderer()
    
            


    pg.display.flip()
    
    for platform in level['platforms']:
        if not platform['is_air']:
            platform['x'] -= 0.09
            
    clock.tick(FPS)

pg.quit()