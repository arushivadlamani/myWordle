allWordleDict = []

filename = 'valid-wordle-words.txt'

def loadAllWordleDict():
    global allWordleDict
    i = 0
    with open(filename, 'r') as file:
        for line in file:
            cleanedLine = line.strip()

            if cleanedLine:  # Optional: process only non-empty lines
                i += 1
                allWordleDict.append(cleanedLine)

    return allWordleDict
