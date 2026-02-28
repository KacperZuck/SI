from connect4 import Connect4
import copy


class MinMaxAgent:
    def __init__(self, token: str, d: int =4):
        self.my_token = token
        self.d = d

    def decide(self, conect4: Connect4):
        value = -float('inf');  #best value
        best_m = None
        for n_column in conect4.possible_drops():
            new_conect4 = copy.deepcopy(conect4)
            new_conect4.drop_token(n_column)
           # conect4.drop_token( n_column )
            v_local = self.minmax(new_conect4, self.d - 1, False)
            if v_local > value:
                value = v_local
                best_m = n_column   # best move
        return best_m

    def minmax(self, conect4: Connect4, d: int, is_max: bool):
        if conect4.game_over:
            if conect4.wins == self.my_token:
                return 10000000
            elif conect4.wins is None:
                return 0
            else:
                return -10000000

        if d == 0:
            return 0 # self.heuristic(conect4)

        if is_max:
            value = -float('inf')  # best value
            for n_column in conect4.possible_drops():
                new_connect4 = copy.deepcopy(conect4)
                new_connect4.drop_token(n_column)
                value = max( value, self.minmax(new_connect4, d-1, not is_max) )
            return value
        else:
            value = float('inf') # best value
            for n_column in conect4.possible_drops():
                new_connect4 = copy.deepcopy(conect4)
                new_connect4.drop_token(n_column)
                value = min(value, self.minmax(new_connect4, d-1, not is_max))
            return value

    def heuristic(self, conect4: Connect4):
        sum = 0
        weights = [0, 10, 100, 1000]
        for depth in conect4.iter_fours():
            my_t = depth.count(self.my_token)
            epmty_t = depth.count('_')
            enemy_t = 4 - epmty_t - my_t


            if enemy_t == 0:
                sum += weights[my_t]
            elif my_t == 0:
                sum -= weights[enemy_t]

            if my_t > 0 and enemy_t > 0:
                if my_t > enemy_t:
                    sum += weights[my_t - enemy_t]
                elif enemy_t > my_t:
                    sum -= weights[enemy_t - my_t]
                continue

        return sum

