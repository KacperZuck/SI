from avp import n_column
from exceptions import GameplayException
from connect4 import Connect4
from MinMaxAgent import MinMaxAgent

connect4 = Connect4()
minmax = MinMaxAgent("o")
while not connect4.game_over:
    connect4.draw()
    try:
        minmax.decide()
        #n_column = int(input(':'))
        #connect4.drop_token(n_column) # n_column
    except (ValueError, GameplayException):
        print('invalid move')

connect4.draw()
