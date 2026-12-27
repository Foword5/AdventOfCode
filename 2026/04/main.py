def cut_text(text, size):
    texts = []
    length = len(text)
    for i in range(0, length, size):
        texts.append(text[i : min(length,i+size)])
    return texts

def validate_size(chunks):
    size = len(chunks[0])
    code = []
    for i in range(size):
        position = '?'
        for c in chunks:
            if len(c) <= i:
                break
            if position != '?' and c[i] != '?' and position != c[i]:
                return False
            if c[i] != "?" :
                position = c[i]
        code.append(position)
    return True

if __name__ == "__main__":
    with open("input.txt") as f:
        lines = f.readlines()

        complete = ""
        for line in lines :
            complete += line.strip()

        i=1
        chunks = cut_text(complete, 1)
        while not validate_size(chunks):
            i += 1
            chunks = cut_text(complete, i)

        print(i)
