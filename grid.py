import dailyWordList

class grid:
    def __init__(self):
        self.maxCol = 5
        self.maxRow = 6
        self.grid = [[["", -1] for j in range(self.maxCol)] for i in range(self.maxRow)]
        self.currRow = 0
        self.currCol = 0
        self.letterIndex = 0
        self.matchIndex = 1
        self.wordNotInWordList = False

    def resetGrid(self):
        self.grid = [[["", -1] for j in range(self.maxCol)] for i in range(self.maxRow)]

    def printGrid(self):
        for x in range(self.maxRow):
            for y in range(self.maxCol):
                print(self.grid[x][y], end=" ")

    def getLetterValue(self, row, col):
        return self.grid[row][col][self.letterIndex]

    def getMatchValue(self, row, col):
        return self.grid[row][col][self.matchIndex]

    def setLetterValue(self, char):
        if char.isalpha() and char != "enter" and char != "space":
            if self.currCol == self.maxCol - 1:
                self.grid[self.currRow][self.currCol][self.letterIndex] = char
            else:
                self.grid[self.currRow][self.currCol][self.letterIndex] = char
                self.currCol += 1

    def onEnter(self, app):
        newWord = word(self)
        currWord = word.concatenateWord(newWord, self.currRow)
        if dailyWordList.isInWordList(currWord):
            word.assignMatch(newWord, dailyWordList.wordOfTheDay, currWord)
            if dailyWordList.wordOfTheDay == currWord:
                "You won the game!"
                app.isGameWon = True
            elif self.currRow >= self.maxRow - 1:
                "You lost the game!"
                app.isGameLost = True
            else:
                self.currRow += 1
                self.currCol = 0
        else:
            self.wordNotInWordList = True

    def onBackspace(self):
        if self.grid[self.currRow][self.currCol][self.letterIndex] == "" and self.currCol > 0:
            self.currCol -= 1
            self.grid[self.currRow][self.currCol][self.letterIndex] = ""
        elif self.grid[self.currRow][self.currCol][self.letterIndex] != "":
            self.grid[self.currRow][self.currCol][self.letterIndex] = ""
        elif self.currCol == 0:
            self.grid[self.currRow][self.currCol][self.letterIndex] = ""

    def assignKeyboardColor(self, letter):
        for r in range(self.maxRow):
            for c in range(self.maxCol):
                if grid.getLetterValue(self, r, c) == letter:
                    if grid.getMatchValue(self, r, c) == 1:
                        return "darkGreen"
                    elif grid.getMatchValue(self, r, c) == 0:
                        return "darkKhaki"
                    else:
                        return "dimGray"

    def assignBoxColor(self, row, col):
        if grid.getMatchValue(self, row, col) == 1:
            return "darkGreen"
        elif grid.getMatchValue(self, row, col) == 0:
            return "darkKhaki"
        else:
            return "gray"


class word:
    def __init__(self, grid):
        self.word = ""
        self.grid = grid

    def concatenateWord(self, row):
        self.word = ""
        for i in range(self.grid.maxCol):
            self.word += grid.getLetterValue(self.grid, row, i)

        self.word = self.word.lower()
        return self.word


    def isWordComplete(self):
        for x in range(self.grid.maxCol):
            if grid.getLetterValue(self.grid, self.currRow, x) == "":
                return False
        return True

    def assignMatch(self, wordOfTheDay, inputWord):
        L = [["", -1] for j in range(5)]
        for x in range(len(wordOfTheDay)):
            charInput = inputWord[x]
            charWOTD = wordOfTheDay[x]
            L[x][0] = charInput
            if charInput == charWOTD:
                wordOfTheDay = word.replaceLetter(self, wordOfTheDay, x)
                L[x][1] = 1
            else:
                L[x][1] = -1


        for y in range(len(wordOfTheDay)):
            charInput = inputWord[y]
            if charInput in wordOfTheDay and L[y][1] == -1:
                L[y][1] = 0

        self.grid.grid[self.grid.currRow] = L

    def replaceLetter(self, word, index):
        if index+1 >= len(word):
            return word[:index] + "0"
        else:
            return word[:index] + "0" + word[index+1:]


def isMouseInStartButton(app, mouseX, mouseY):
    buttonLeft = app.width/2 - app.width/20
    buttonRight = app.width/2 + app.width/20
    buttonTop = app.height*3/4
    buttonBottom = app.height*3/4 + app.height/16
    if mouseX >= buttonLeft and mouseX <= buttonRight and mouseY >= buttonTop and mouseY <= buttonBottom:
        return True
    else:
        return False

def getKeyboardRowCol(mouseX, mouseY):
    appHeight = 1200
    appWidth = 1440
    keyboardList = dailyWordList.keyboardList
    topLeft = appWidth / 3
    topTop = appHeight * 2 / 3
    length = appWidth / 3
    height = appHeight / 4
    buttonHeight = height / 3

    rowIndex = -1
    colIndex = -1

    for x in range(len(keyboardList)):  # go thru all rows
        top = topTop + buttonHeight * x
        bottom = top + buttonHeight
        if top <= mouseY <= bottom:
            rowIndex = x

    if 564 <= mouseY <= 621:
        rowIndex = 0
    elif 634 <= mouseY <= 690:
        rowIndex = 1
    elif 700 <= mouseY <= 760:
        rowIndex = 2

    buttonWidth = length / len(keyboardList[rowIndex])

    for x in range(len(keyboardList[rowIndex])): #go thru chosen row
        left = topLeft + x * buttonWidth
        right = left + buttonWidth - 10
        if left <= mouseX <= right:
            colIndex = x

    return rowIndex, colIndex

