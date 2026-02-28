from connect4 import Connect4
import copy

class AlphaBetaAgent:
    def __init__(self, token: str, d: int=4 ): #  alfa: float, beta: float,
        self.my_token = token
        self.d = d
        # self.alfa = alfa
        # self.beta = beta


    def decide(self, conect4: Connect4):
        alfa = -float('inf')
        value = -float('inf');  #best value
        best_m = None
        for n_column in conect4.possible_drops():
            new_conect4 = copy.deepcopy(conect4)
            new_conect4.drop_token(n_column)
           # conect4.drop_token( n_column )
            v_local = self.alfabeta(new_conect4, self.d - 1, False, alfa)
            if v_local > value:
                value = v_local
                best_m = n_column   # best move
        return best_m

    def alfabeta(self, conect4: Connect4, d: int, is_max: bool, alfa= -float('inf'), beta= float('inf')):
        if conect4.game_over:
            if conect4.wins == self.my_token:
                return 100000
            elif conect4.wins is None:
                return 0
            else:
                return -100000

        if d == 0:
            return self.heuristic(conect4)

        if is_max:
            value = -float('inf')  # best value
            for n_column in conect4.possible_drops():
                new_connect4 = copy.deepcopy(conect4)
                new_connect4.drop_token(n_column)
                value = max( value, self.alfabeta(new_connect4, d-1, not is_max,alfa, beta) )
                alfa = max(value, alfa)
                if beta <= value:
                    break
            return value
        else:
            value = float('inf') # best value
            for n_column in conect4.possible_drops():
                new_connect4 = copy.deepcopy(conect4)
                new_connect4.drop_token(n_column)
                value = min(value, self.alfabeta(new_connect4, d-1, not is_max))
                beta = max(value, beta)
                if alfa >= value:
                    break
            return value


    def heuristic(self, conect4: Connect4):
        sum = 0
        weights = [0, 10, 100, 1000]
        for depth in conect4.iter_fours():
            my_t = depth.count(self.my_token)
            epmty_t = depth.count('_')
            enemy_t = 4 - epmty_t - my_t

            if my_t > 0 and enemy_t > 0:
                continue
            if enemy_t == 0:
                sum += weights[my_t]
            elif my_t == 0:
                sum -= weights[enemy_t]

        return sum


