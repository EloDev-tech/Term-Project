import pygame as pg
import time
import sys


player = 'x'
winner = None
draw = False
board = [[None, None, None], [None, None, None], [None, None, None]]


pg.init()
fps = 30
WIDTH = 400
HEIGHT = 500

screen = pg.display.set_mode((WIDTH, HEIGHT), 0, fps)
pg.display.set_caption("Tic Tac Toe")


try:
    x_img = pg.image.load("x.png")
    y_img = pg.image.load("o.png")
except:
    x_img = pg.Surface((100, 100))
    x_img.fill((255, 255, 255))
    pg.draw.line(x_img, (0, 0, 0), (20, 20), (80, 80), 5)
    pg.draw.line(x_img, (0, 0, 0), (80, 20), (20, 80), 5)
    
    y_img = pg.Surface((100, 100))
    y_img.fill((255, 255, 255))
    pg.draw.circle(y_img, (0, 0, 0), (50, 50), 35, 5)

x_img = pg.transform.scale(x_img, (80, 80))
y_img = pg.transform.scale(y_img, (80, 80))

def game_initiating_window():
    screen.fill((255, 255, 255)) 
    
    
    pg.draw.line(screen, (0, 0, 0), (133, 0), (133, 400), 5)
    pg.draw.line(screen, (0, 0, 0), (266, 0), (266, 400), 5)
    pg.draw.line(screen, (0, 0, 0), (0, 133), (400, 133), 5)
    pg.draw.line(screen, (0, 0, 0), (0, 266), (400, 266), 5)
    pg.draw.rect(screen, (0, 0, 0), (0, 0, 400, 400), 5)
    
    draw_status()
    pg.display.update()

def draw_status():
    global draw, winner
    pg.draw.rect(screen, (255, 255, 255), (0, 400, 400, 100))
    
    font = pg.font.Font(None, 30)
    if winner is None and not draw:
        text = font.render(f"Player {player.upper()}'s Turn", True, (0, 0, 0))
    elif draw:
        text = font.render("Game Draw! Resetting...", True, (0, 0, 0))
    else:
        text = font.render(f"Player {winner.upper()} Wins! Resetting...", True, (0, 0, 0))
        
    screen.blit(text, (30, 430))
    pg.display.update()

def check_win():
    global board, winner, draw
    
    
    for r in range(3):
        if board[r][0] == board[r][1] == board[r][2] and board[r][0] is not None:
            winner = board[r][0]
            return

   
    for c in range(3):
        if board[0][c] == board[1][c] == board[2][c] and board[0][c] is not None:
            winner = board[0][c]
            return

    
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        winner = board[0][0]
        return
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        winner = board[0][2]
        return

   
    if all(board[r][c] is not None for r in range(3) for c in range(3)) and winner is None:
        draw = True

def drawXO(row, col):
    global board, player
    board[row][col] = player
    
    xpos = col * 133 + 26
    ypos = row * 133 + 26
    
    if player == 'x':
        screen.blit(x_img, (xpos, ypos))
        player = 'o'
    else:
        screen.blit(y_img, (xpos, ypos))
        player = 'x'
    pg.display.update()

def user_click():
    x, y = pg.mouse.get_pos()
    
    if y > 400:
        return
        
    if x < 133:
        col = 0
    elif x < 266:
        col = 1
    else:
        col = 2
        
    if y < 133:
        row = 0
    elif y < 266:
        row = 1
    else:
        row = 2
        
    if board[row][col] is None and winner is None and not draw:
        drawXO(row, col)
        check_win()
        draw_status()

def reset_game():
    global board, winner, draw, player
    time.sleep(2.5)  
    player = 'x'
    winner = None
    draw = False
    board = [[None, None, None], [None, None, None], [None, None, None]]
    game_initiating_window()


game_initiating_window()


while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
        elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            user_click()
            if winner is not None or draw:
                reset_game()
                
    time.sleep(0.1)