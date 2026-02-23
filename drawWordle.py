from cmu_graphics import *
import grid, dailyWordList

def onAppStart(app):
    app.height = 1200
    app.width = 1440
    resetApp(app)

def resetApp(app):
    app.grid = grid.grid()
    app.grid.resetGrid()
    app.grid.currRow = 0
    app.grid.currCol = 0
    app.startingScreen = True
    app.playingScreen = False
    app.isGameWon = False
    app.isGameLost = False
    app.triggerCounter = None
    app.stepsPerSecond = 1
    app.counter = 0
    dailyWordList.wordOfTheDay = dailyWordList.pickWOTD()
    app.usedLetters = []

def redrawAll(app):
    drawBackground(app)
    if app.startingScreen:
        drawStartingScreen(app)
    elif app.isGameWon or app.isGameLost:
        drawEndingScreen(app)
    else:
        drawPlayingScreen(app)

def onKeyPress(app, key):
    app.startingScreen = False
    if key == 'enter':
        app.grid.onEnter(app)
    elif key == 'backspace' or key == 'back':
        app.grid.onBackspace()
    elif key.isalpha():
        app.grid.setLetterValue(key)
    if key == '1':
        resetApp(app)
    if key == '2':
        app.isGameWon = False
        app.isGameLost = False
    if key == '3':
        dailyWordList.wordOfTheDay = "tarot"

def onMousePress(app, mouseX, mouseY):
    if app.startingScreen:
        if grid.isMouseInStartButton(app, mouseX, mouseY):
            app.startingScreen = False
    else:
        x, y = grid.getKeyboardRowCol(mouseX, mouseY)
        if x != -1 and y != -1:
            onKeyPress(app, dailyWordList.keyboardList[x][y])


def onStep(app):
    app.counter += 1
    if app.grid.wordNotInWordList and app.triggerCounter == None:
        app.triggerCounter = app.counter
    elif app.triggerCounter != None and app.counter >= app.triggerCounter + app.stepsPerSecond * 2:
        app.grid.wordNotInWordList = False
        app.triggerCounter = None

def drawImage(app):
    middleLR = app.width/2
    middleTB = app.height/3
    length = app.width/8
    left = middleLR - length / 2
    top = middleTB - length / 2
    right = middleLR + length / 2
    bottom = middleTB + length / 2
    drawRect(left, top, length, length, fill = "white", borderWidth = 10)
    drawRect(left, top, length/3, length/3, fill = None, border = "black", borderWidth = 5)
    drawRect(left, top + length/3, length / 3, length / 3, fill=None, border="black", borderWidth=5)
    drawRect(left, top + length *2 / 3, length / 3, length / 3, fill="darkGreen", border="black", borderWidth=5)

    drawRect(left + length/3, top, length / 3, length / 3, fill=None, border="black", borderWidth=5)
    drawRect(left + length/3, top + length / 3, length / 3, length / 3, fill="darkKhaki", border="black", borderWidth=5)
    drawRect(left + length/3, top + length * 2 / 3, length / 3, length / 3, fill="darkGreen", border="black", borderWidth=5)

    drawRect(left + length *2/ 3, top, length / 3, length / 3, fill=None, border="black", borderWidth=5)
    drawRect(left + length *2/ 3, top + length / 3, length / 3, length / 3, fill="darkGreen", border="black",
             borderWidth=5)
    drawRect(left + length *2/ 3, top + length * 2 / 3, length / 3, length / 3, fill="darkGreen", border="black",
             borderWidth=5)

def drawWordNotInList(app):
    length = app.width/9
    drawRect(app.width/2 - length/2, app.height/15, length, app.height/20, fill = "white",
             border = "red", borderWidth = 5)
    drawLabel("Word not in wordlist", app.width/2, app.height/18 + app.height/30,
              fill = rgb(15, 15, 15), bold = True, size = 14)


def drawStartingScreen(app):
    drawRect(0, 0, app.width, app.height, fill=rgb(135, 135, 135))
    drawLabel("Wordle", app.width/2, app.height/2, size = 45, bold = True)
    drawLabel("Get 6 chances to guess", app.width / 2, app.height * 9 / 16, size=35)
    drawLabel("a 5-letter word.", app.width/2, app.height*5/8, size = 35)
    drawRect(app.width/2 - app.width/20, app.height*3/4, app.width/10, app.height/16, border = "dimGray")
    drawLabel("Play", app.width/2, app.height*3/4 + app.height/32, size = 35, fill = "white")
    drawImage(app)

def drawPlayingScreen(app):
    drawGrid(app)
    drawKeyboard(app)
    for x in range(app.grid.maxCol):
        for y in range(app.grid.maxRow):
            drawLetterInBox(app, x, y, app.grid.getLetterValue(y, x))
    if app.grid.wordNotInWordList: drawWordNotInList(app)


def drawEndingScreen(app):
    if app.isGameWon:
        drawGameWin(app)
    else:
        drawGameLose(app)

def drawGameLose(app):
    drawRect(0, 0, app.width, app.height, fill=rgb(15, 15, 15))
    drawLabel("You Lose!", app.width/2, app.height/2, size = 40, bold = True, fill = "white")
    drawLabel(f"The word was {dailyWordList.wordOfTheDay}", app.width/2, app.height*5/8, size = 20, fill = "white")
    drawLabel("Press 1 to play again", app.width/2, app.height/4, size = 35, bold = True, fill = "white")
    drawLabel("Press 2 to view the board", app.width / 2, app.height / 3, size=35, bold=True, fill="white")

def drawGameWin(app):
    drawRect(0, 0, app.width, app.height, fill=rgb(15, 15, 15))
    drawLabel("You Win!", app.width / 2, app.height / 2, size=40, bold=True, fill="white")
    drawLabel("Press 1 to play again", app.width / 2, app.height / 4, size=35, bold=True, fill="white")
    drawLabel("Press 2 to admire your results", app.width / 2, app.height / 3, size=35, bold=True, fill="white")

def drawBox(app, color):
    length = app.width / 5
    height = app.height / 2
    topLeft = app.width * 2 / 5
    topTop = app.height / 6

    rectLeft = topLeft + length / grid.maxCol * grid.currCol
    rectTop = topTop + height / grid.maxRow * grid.currRow

    drawRect(rectLeft, rectTop, length / grid.maxCol - length / 50, height / grid.maxRow - height / 50,
                     border="dimGrey", fill = color)

def drawBackground(app):
    drawRect(0, 0, app.width, app.height, fill=rgb(15, 15, 15))
    drawLine(0, app.height/20, app.width, app.height/20, fill = "gray")
    drawLine(0, app.height / 35, app.width, app.height / 35, fill="dimGray")

def drawGrid(app):
    length = app.width/5
    height = app.height/2
    topLeft = app.width*2/5
    topTop = app.height/6
    maxCols = 5
    maxRows = 6

    for x in range(maxCols):
        for y in range(maxRows):
            color = app.grid.assignBoxColor(y, x)
            if color == "gray":
                color = rgb(15, 15, 15)
            rectLeft = topLeft + length/maxCols * x
            rectTop = topTop + height/maxRows * y

            drawRect(rectLeft, rectTop, length/maxCols - length/50, height/maxRows - height/50, border = "dimGrey", fill = color)

def drawLetterInBox(app, x, y, letter):
    length = app.width / 5
    height = app.height / 2
    topLeft = app.width * 2 / 5
    topTop = app.height / 6
    maxCols = 5
    maxRows = 6

    rectLeft = topLeft + length / maxCols * x
    rectTop = topTop + height / maxRows * y
    rectMiddleLR = rectLeft + (length/maxCols - length/50)/2
    rectMiddleTB = rectTop + (height / maxRows - height / 50)/2

    letter = letter.upper()

    drawLabel(f"{letter}", rectMiddleLR, rectMiddleTB, fill = "white", size = 35, bold = True)



def drawKeyboard(app):
    keyboardList = dailyWordList.keyboardList
    topLeft = app.width/3
    topTop = app.height *2/3
    length = app.width/3
    height = app.height/4

    for rowIndex in range(len(keyboardList)):
        for colIndex in range(len(keyboardList[rowIndex])):
            letter = keyboardList[rowIndex][colIndex]
            buttonWidth = length/len(keyboardList[rowIndex])
            buttonHeight = height/3
            left = topLeft + buttonWidth * colIndex
            top = topTop + buttonHeight * rowIndex
            right = left + buttonWidth - 10
            bottom = top + buttonHeight - 10

            drawRect(left, top, buttonWidth-10, buttonHeight-10, border = "black", fill = "darkGray")
            drawRect(left, top, buttonWidth - 10, buttonHeight - 10, border="black",
                     fill=app.grid.assignKeyboardColor(letter))
            letter = letter.upper()
            size = 25
            if len(letter) != 1:
                size = 10
            drawLabel(f"{letter}", (left+right)/2, (top+bottom)/2, fill = "white", bold = True, size = size)



runApp()