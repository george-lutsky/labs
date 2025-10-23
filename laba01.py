#4 var
RED = '\u001b[41m'
BLUE = '\u001b[44m'
WHITE = '\u001b[47m'
END = '\u001b[0m'
ERASE = '\x1B[2K' # erase the line
BEGIN = '\x1B[1G' # return to column 1
BLACK = '\u001b[40m'
MAGENTA = '\u001b[45m'


def flag_poland():

    line = ' ' * 4
    lenght = 15
    height = lenght

    for i in range(height):
        if i < height // 2:
            print(f'{WHITE}{line * lenght}{END}')
        else:
            print(f'{RED}{line * lenght}{END}')

def uzor_d():
    line = ' ' * 4
    lenght = 16
    line_height = 2
    height = line_height * 5
    # lenght =

    for i in range(height):
        line_number = i // line_height
        if line_number % 2 == 0:
            print(f'{MAGENTA}{line * lenght}{END}')
        elif line_number == 1:
            print(f'{WHITE}{line * 7}{MAGENTA}{line * line_height}{WHITE}{line * 7}{END}')
        elif line_number == 3:
            print(f'{WHITE}{line * 3}{MAGENTA}{line * line_height}{WHITE}{line * 6}{MAGENTA}{line * line_height}{WHITE}{line * 3}{END}')


def f(x: float) -> float:
    return x ** 0.5

# print(f(6.25))
def draw_plot(size=55):
    plot_list = [[0 for i in range(size)] for i in range(size)]

    result = [i**0.5 for i in range(size)]

    step = round(abs(result[0] - result[size-1]) / (size-1), 2)
    # print(step, result)
    #
    for i in range(size):
        for j in range(size):
            if j == 0:
                plot_list[i][j] = round(step * ((size-2) - i) + step, 1)

    # print(plot_list)

    for i in range(size-1):
        for j in range(size):
            if abs(plot_list[i][0] - result[(size-1) - j]) < step:
                for k in range(size-1):
                    if (size-2) - k == j:
                        plot_list[i][k + 1] = 1
    # print(plot_list)
    for i in range(size-1):
        pre_plot, plot, post_plot = '', '', ''

        for j in range(size):
            if j == 0:
                OY = '\t' + str(float(plot_list[i][j])) + '\t'
            if plot_list[i][j] == 0:
                if plot=='':
                    pre_plot += '---'
                else:
                    post_plot += '---'
            if plot_list[i][j] == 1:
                plot += '!!!'
        print(f'{BLUE}{OY}{WHITE}{pre_plot}{RED}{plot}{WHITE}{post_plot}{END}')
    OX = '\t'+' '.join([str(i).zfill(2) for i in range(size)])
    print(f'{BLUE}{OX}{END}')


def abs_sum(m):
    return sum(list(map(abs, m)))


def absolute_average(a=None, size=125):
    """Среднее по модулю первых 125 и вторых 125 чисел"""
    a = a or []
    m1 = abs_sum(a[:size]) / size
    m2 = abs_sum(a[size:2 * size]) / size
    return m1, m2
    
# flag_poland()
# uzor_d()
# sqrt()
with open(file='sequence.txt') as f:
    a = list(map(float, f.readlines()))
    m1, m2 = absolute_average(a)
    bar_width = 100
    p1 = int(round(m1 / (m1 + m2), 2) * 100)
    p2 = int(round(m2 / (m1 + m2), 2) * 100)
    bar1 = "#" * p1 + "-" * (bar_width - p1)
    bar2 = "#" * p2 + "-" * (bar_width - p2)
    print(f'{BLACK}Первое среднее {RED}{"#" * p1}{BLUE}{"-" * (bar_width - p1)}{BLACK}{p1} % от общей суммы{END}')
    print(f'{BLACK}Второе среднее {RED}{"#" * p2}{BLUE}{"-" * (bar_width - p2)}{BLACK}{p2} % от общей суммы{END}')
draw_plot()