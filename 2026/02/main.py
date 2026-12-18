COLORS = ["r","o","y","g","b","v","r","o","y","g","b","v"]

COLORS_INVERTED = ["r","v","b","g","y","o"]

def distance(f, t):
    startPos = 0
    while COLORS[startPos] != f :
        startPos += 1
    endPos = startPos + 1
    while COLORS[endPos] != t :
        endPos += 1
    return endPos - startPos

if __name__ == "__main__":
    with open("input.txt") as f:
        lines = f.readlines()
        instructions = list(lines[0].strip())

        counts = {
            "r" : 0,
            "v" : 0,
            "b" : 0,
            "g" : 0,
            "y" : 0,
            "o" : 0
        }

        for i in instructions:
            counts[i] += 1

        for i in counts.keys():
            if counts[i] > 0:
                counts[i] -= 1

        total = (
            (counts['r'] * 6) + 5 +
            (counts['v'] * 6) + 5 +
            (counts['b'] * 6) + 5 +
            (counts['g'] * 6) + 5 +
            (counts['y'] * 6) + 5 +
            (counts['o'] * 6) 
        )

        print(total)

