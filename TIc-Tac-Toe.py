import pygame
import sys

WIDTH, HEIGHT = 700, 700
BOARD_DIMENSION = 3

GRID_START_X = 130
GRID_START_Y = 130
GRID_SIZE = WIDTH - (GRID_START_X + GRID_START_Y)
CELL_SIZE = GRID_SIZE // BOARD_DIMENSION

BG_COLOR = (230, 230, 230)
LINE_COLOR = (20, 189, 172)
PLAYER_COLOR = (84, 84, 84)

pygame.init()
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('TicTacToe')
font = pygame.font.SysFont('Comic Sans MS', 40)

def create_board():
    board = []
    for i in range(BOARD_DIMENSION):
        row = []
        for j in range(BOARD_DIMENSION):
            row.append('-')
        board.append(row)
    return board

board = create_board()
scores = {'X': 0, 'O': 0, 'Tie': 0}
current_player = 'X'

def draw_board():
    window.fill(BG_COLOR)
    
    for i in range(1, BOARD_DIMENSION):
        # Οριζόντιες
        pygame.draw.line(window, LINE_COLOR, 
                         (GRID_START_X, GRID_START_Y + i * CELL_SIZE), 
                         (GRID_START_X + GRID_SIZE, GRID_START_Y + i * CELL_SIZE), 13)
        # Κάθετες
        pygame.draw.line(window, LINE_COLOR, 
                         (GRID_START_X + i * CELL_SIZE, GRID_START_Y), 
                         (GRID_START_X + i * CELL_SIZE, GRID_START_Y + GRID_SIZE), 13)

    for row in range(BOARD_DIMENSION):
        for col in range(BOARD_DIMENSION):
            center_x = GRID_START_X + (col * CELL_SIZE) + (CELL_SIZE // 2)
            center_y = GRID_START_Y + (row * CELL_SIZE) + (CELL_SIZE // 2)
            
            if board[row][col] == 'X':
                offset = CELL_SIZE // 3
                pygame.draw.line(window, PLAYER_COLOR, (center_x - offset, center_y - offset), (center_x + offset, center_y + offset), 13)
                pygame.draw.line(window, PLAYER_COLOR, (center_x + offset, center_y - offset), (center_x - offset, center_y + offset), 13)
            elif board[row][col] == 'O':
                pygame.draw.circle(window, PLAYER_COLOR, (center_x, center_y), CELL_SIZE // 3, 10)

    score_text = f"X: {scores['X']}   Tie: {scores['Tie']}   O: {scores['O']}"
    text_surf = font.render(score_text, True, (0, 0, 0))
    window.blit(text_surf, (WIDTH // 2 - text_surf.get_width() // 2, 30))

def check_win(player):
    for row in range(BOARD_DIMENSION):
        if all(board[row][col] == player for col in range(BOARD_DIMENSION)):
            return True
            
    for col in range(BOARD_DIMENSION):
        if all(board[row][col] == player for row in range(BOARD_DIMENSION)):
            return True
            
    if all(board[i][i] == player for i in range(BOARD_DIMENSION)):
        return True
        
    if all(board[i][BOARD_DIMENSION - 1 - i] == player for i in range(BOARD_DIMENSION)):
        return True
        
    return False

def check_tie():
    for row in board:
        if '-' in row:
            return False
    return True

def reset_game():
    global board, current_player
    draw_board()
    pygame.display.flip()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                waiting = False
                
    board = create_board()
    current_player = 'X'

while True:
    draw_board()
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouseX, mouseY = event.pos
            
            if GRID_START_X <= mouseX < GRID_START_X + GRID_SIZE and GRID_START_Y <= mouseY < GRID_START_Y + GRID_SIZE:
                
                col = (mouseX - GRID_START_X) // CELL_SIZE
                row = (mouseY - GRID_START_Y) // CELL_SIZE
                
                if board[row][col] == '-':
                    board[row][col] = current_player
                    
                    if check_win(current_player):
                        scores[current_player] += 1
                        reset_game()
                    elif check_tie():
                        scores['Tie'] += 1
                        reset_game()
                    else:
                        if current_player == 'X':
                            current_player = 'O'
                        else:
                            current_player = 'X'
