def code_is_valid(code, line):
    size = len(code)
    for i in range(len(line)):
        c = i%size
        if line[i] != '?' and code[c] != line[i]:
            return False
    return True

LETTERS = ['r', 'o', 'y', 'g', 'b', 'v']

def int_to_code(nbr):
    if nbr == 0:
        return 'r'
    
    code = ""
    while nbr > 0:
        r = nbr%7
        code = LETTERS[r-1] + code
        nbr = int((nbr-r)/7)

    return code

def find_code(line):
    i = 0
    code = 'r'
    while not code_is_valid(code, line):
        i += 1
        code = int_to_code(i)
    return code


if __name__ == "__main__":

    with open("input.txt") as f:
        lines = f.readlines()

        total = 0

        nbr_of_line = len(lines)
        i = 0
        for line in lines:
            i+=1
            print('line', i, ' of', nbr_of_line, end = '\r')
            line = line.strip()
            code = find_code(line)
            total += len(code)

        print(total)


