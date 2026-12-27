def normalize(o,a,b) :
    if o == "":
        o = 0
    if a == "":
        a = 0
    if b == "":
        b = 0
    return int(o), int(a), int(b)
    
def backspace(o,a,b):
    o,a,b = normalize(o,a,b)
    o = str(o)
    if len(o) <= 1 :
        return 0
    o = o[0:len(o)-1]
    return int(o)

def append(o,a,b):
    o,a,b = normalize(o,a,b)
    o = str(o)
    if o == "0":
        return int(a)
    o += str(a)
    return int(o)

def multiply(o,a,b):
    o,a,b = normalize(o,a,b)
    return o * a

def divide(o,a,b):
    o,a,b = normalize(o,a,b)
    return int(o/a)

def replace(o,a,b):
    # o,a,b = normalize(o,a,b)
    o = str(o)
    a = str(a)
    b = str(b)
    newStr = ""
    for i in o:
        if i == a :
            newStr+=b
        else :
            newStr+=i
    return int(newStr)

def oct(o,a,b):
    o,a,b = normalize(o,a,b)
    return toBase8(o)

def toBase8(nbr):
    base = 8
    if nbr == 0:
        return 0
    
    newInt = ""
    while nbr > 0:
        r = nbr%base
        newInt = str(r) + newInt
        nbr = int((nbr-r)/base)

    return int(newInt)

def build_func(func, a,b):
    return lambda o : func(o,a,b)

def build_all_possibilities(choices, size):
    possibilites = [[]]
    for i in choices:
        possibilites[0].append([i])
    while size > 0 :
        new = []
        for i in possibilites[-1]:
            for j in choices:
                new.append([*i,j])

        possibilites.append(new)
        size -= 1

    final = []
    for i in possibilites:
        final = [*final, *i]

    return final
                

if __name__ == "__main__":
    with open("input_test.txt") as f:
        lines = f.readlines()

        commands = lines[0].split(" ")

        functions = []
        functionsName = []
        for command in commands :
            functionsName.append(command)
            if "->" in command:
                a = command[1:2]
                b = command[4:5]
                functions.append(build_func(replace,a,b))
            elif command == "[bksp]":
                functions.append(build_func(backspace,0,0))
            elif command == "[oct]":
                functions.append(build_func(oct,0,0))
            elif "*" in command :
                a = command[2:3]
                functions.append(build_func(multiply,a,0))
            elif "/" in command :
                a = command[2:3]
                functions.append(build_func(divide,a,0))
            else :
                a = command[1:2]
                functions.append(build_func(append,a,0))


        nbrs = [0]
        changed = nbrs
        while len(changed) > 0:
            latest = []
            for i in changed :
                for j in functions:
                    new = j(i)
                    if new <= 9999 and new not in nbrs :
                        nbrs.append(new)
                        latest.append(new)
            changed = latest

        print(sum(nbrs))






