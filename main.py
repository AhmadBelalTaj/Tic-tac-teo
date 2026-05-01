theBoard = {
    '7': ' ',
    '8': ' ',
    '9': ' ',
    '4': ' ',
    '5': ' ',
    '6': ' ',
    '1': ' ',
    '2': ' ',
    '1': ' ',
}

board_keys = []

for key in theBoard:
    board_keys.append(key)

def printBoard(board):
    print(board['7']+ '|' + board['8'] + board['9'])
    print('_____')
    print(board['4']+ '|' + board['5']+ '|' + board['6'])
    print('_____')
    print(board['1']+ '|' + board['2'] + board['3'])

    def game():

        turn = 'X'
        count = 0

        for i in range(10):
            printBoard(theBoard)
            print("It's your turn," + turn)

            move = input("Move to wich place?")

            if theBoard[move] == ' ':
                theBoard[move] == turn
                count +=1
                
            else:
                print("That place is filled")    
                continue