if __name__ == "__main__":
    with open("input.txt") as f:
        lines = f.readlines()
        count = {}
        for line in lines:
            line = line.strip()
            if line in count.keys() :
                count[line] = count[line] + 1
            else :
                count[line] = 1
        
        newDict = []
        
        for t in count.keys() :
            newDict.append({'id':int(t), 'value':count[t]})

        sortedDict = sorted(newDict, key=lambda x : x['value'], reverse=False)

    print(sortedDict[0]["id"] * sortedDict[1]["id"] * sortedDict[2]["id"])

