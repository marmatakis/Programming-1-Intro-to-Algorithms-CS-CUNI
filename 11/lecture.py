
# return the index of the first odd number in the given list
def first_odd(a):
    for i, x in enumerate(a, start=1):
        if x % 2 == 1:
            return i
    return -1

# print(list(enumerate('xyz')))

# return the sum of the vectors a and b
def vec_sum(a,b):
    assert len(a) == len(b)
    return [x+y for x,y in zip(a,b)]

print(vec_sum([1,2,3], [3,4,5]))

def matrix_sum(m, n):
    assert len(m) == len(n)
    return [vec_sum(a,b) for a,b in zip(m,n)]

ops = {'+': lambda n,x: n+x, '-': lambda n,x: n-x, '*': lambda n,x: n*x}


class EvalError(Exception):
    pass

# Evaluate an arithmetic expression such as 2+3 - 4
# operators: +, -, *, all numbers are int
def eval(s):
    w = s.split()
    n = int(s[0])
    for i in range(1, len(w), 2):
        op = w[i]
        x = int(w[i+1])
        if op not in ops:
            raise EvalError(op, 72, 77)
        f = ops[op]
        n = f(n, x)
    return n

print(eval('2 - 3 + 4 * 5'))

def repl():
    while True:
        s = input('>')
        try:
            print(eval(s))
        except KeyError as e:
            print(e)
            print('unknown operation')
        except ValueError:
            print('bad value')
        except EvalError as e:
            print(e)
            
# repl()

dirs = [(1,0), (1,1), (0,1), (-1,1)]

# Game of Gomoku
class Game:
    def __init__(self):
        self.turn = 1
        self.winner = -1
        self.board = [[0]*15 for i in range(15)]
    
    def check_all(self):
         for x in range(15):
            for y in range(15):
                for dx, dy in dirs:
                    if self.check(x, y, dx, dy):
                        return
    
    def move(self, x, y):
        if x > 15 or y > 15 or self.board[x][y] != 0:
            return False
        self.board[x][y] = self.turn
        self.check_all()
        self.turn = 3 - self.turn
        return True
    
    # Check for 5 in a row, start at (x,y)
    # moving in direction dx, dy
    def check(self, x, y, dx, dy):
        if not(0 <=x + 4 *dx < 15 and 0<= y+4*dy < 15):
            return
        for i in range(5):
            if self.board[x + i * dx][y + i*dy] != self.turn:
                return True
        
    
    # def __repr__(self) -> str:
    #     for item in self.board:
    #         print("".join(item))
    
        