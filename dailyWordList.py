import random
import allWordleAnswers, allWordleDictionary

answerList = allWordleAnswers.allWordleAnswers
wordList = allWordleDictionary.loadAllWordleDict()
wordOfTheDay = ""
previousWords = []
keyboardList = [["q", "w", "e", "r", "t", "y", "u", "i", "o", "p"],
                ["a", "s", "d", "f", "g", "h", "j", "k", "l"],
                ["enter", "z", "x", "c", "v", "b", "n", "m", "back"]]

def pickWOTD():
    global wordOfTheDay
    option = random.choice(list(set(answerList) - set(previousWords)))
    wordOfTheDay = option
    previousWords.append(option)
    return wordOfTheDay


def isInWordList(word):
    return word in wordList

wordOfTheDay = pickWOTD()
