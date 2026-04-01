ARENA_LENGTH = 200
ARENA_WIDTH = 100
ARENA_HEIGHT = 80

CHUNK_SIZE = 10

GRIDS_AMOUNT = 10


class Math:
    def __sub__(self, other):
        return int(self) - int(other)

    def __add__(self, other):
        return int(self) + int(other)

    def __mul__(self, other):
        return int(self) * int(other)

    def __rmul__(self, other):
        return int(self) * int(other)

    def __truediv__(self, other):
        return int(self) / int(other)

    def __floordiv__(self, other):
        return int(other) / int(self)


class Calculating(Math):
    repr = '''
    Calculation {class_name}:
    {x_data_name}: %s
    {y_data_name}: %s
    {z_data_name}: %s

    Memory size: %s
    '''

    def __init__(self, data_size):
        self.data_size = data_size
        self.x_chunks = ARENA_LENGTH / data_size
        self.y_chunks = ARENA_WIDTH / data_size
        self.z_chunks = ARENA_HEIGHT / data_size

    def __repr__(self):
        return self.repr % (self.x_chunks, self.y_chunks, self.z_chunks, int(self))

    def __int__(self):
        return 1


# Calculations for amount of memory needed to run the bot
# Evenly chunk dimensions
class FieldDividing(Calculating):
    def __init__(self, chunk_size=CHUNK_SIZE):
        super().__init__(chunk_size)
        self.repr = self.repr.format(class_name='Field Division Size', x_data_name='X chunks',
                                     y_data_name='Y chunks',
                                     z_data_name='Z chunks')

    def __int__(self):
        return int(self.x_chunks * self.y_chunks * self.z_chunks)


# Calculations for amount of memory needed to run the bot
# Evenly chunk amount across the field
class FieldGrid(Calculating):
    def __init__(self, grids_amount=GRIDS_AMOUNT):
        super().__init__(grids_amount)
        self.repr = self.repr.format(class_name='Field Grid Size', x_data_name='X chunk size',
                                     y_data_name='Y chunk size',
                                     z_data_name='Z chunk size')

    def __int__(self):
        return int(self.data_size) ** 3


class CarStats(Math):
    def __init__(self, accuracy, boost_accuracy=None):
        self.accuracy = accuracy
        self.boost_accuracy = boost_accuracy
        self.rotation = 360 / accuracy
        self.speed = 1200 / accuracy
        self.boost = 100 / accuracy if boost_accuracy is None else 100 / boost_accuracy

    def __repr__(self):
        return '''
    Calculations Car Size:
    Memory size: %s
        ''' % (int(self))

    def __int__(self):
        if self.boost_accuracy is None:
            return int(self.accuracy ** 3)
        return int(self.accuracy ** 2) * int(self.boost_accuracy)


class BallStats(Math):
    def __init__(self, accuracy):
        self.accuracy = accuracy
        self.rotation = 360 / accuracy
        self.speed = 1200 / accuracy

    def __repr__(self):
        return '''
    Calculations Ball Size:
    Memory size: %s
        ''' % (int(self))

    def __int__(self):
        return int(self.accuracy ** 2)


field = FieldGrid(5)
car = CarStats(12)
car1 = CarStats(12, 3)
ball = BallStats(4)
ball1 = BallStats(2)
ball2 = BallStats(8)

print(field)
print(car)
print(ball)

print('Position car + stats car + position ball:', f'{field * car * field :,}')
print('Position car + stats car + position ball + stats ball:', f'{field * car * field * ball :,}')
print('Position car + stats car + position ball + less stats ball:', f'{field * car * field * ball1 :,}')
print('Position car + stats car + position ball + more stats ball:', f'{field * car * field * ball2 :,}')

print('Position car + stats car less boost stats + position ball + stats ball:', f'{field * car1 * field * ball :,}')
print('Position car + stats car less boost stats + position ball + less stats ball:', f'{field * car1 * field * ball1 :,}')



# Q-Learning settings
LEARNING_RATE = 0.6
DISCOUNT = 1.0 - 0.5

ARENA_OS_SIZE = [5, 5, 3]  # X Y Z
CAR_OS_SIZE = [12, 5, 3]  # Rotation Speed Boost
BALL_OS_SIZE = [8, 4]  # Rotation Speed
CAR_ACTIONS = [12] # Left Right Forward Backwards 4, LF RF FB RB 8, LFF RFF FFF 11, Jump JF JL JR JB 16

DISCRETE_OS_SIZE = ARENA_OS_SIZE + CAR_OS_SIZE + ARENA_OS_SIZE + BALL_OS_SIZE + CAR_ACTIONS
total = 1
for x in DISCRETE_OS_SIZE:
    total = total * x
print(f'RLBot memory size: {total:,}')
