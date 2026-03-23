# Program to find all the possible combinations when we press keys in phone keypad

keypad = ["","","abc","def","ghi","jkl",
          "mno","pqra","tuv","wxyz"]
def printCombination(combination, occur, output, n):
    if(occur == n):
        print(*output,sep= ",")
        return
    # Print all the possible combination by iterating first 1 to 3 for number and finding that index in keypad
    for i in range(len(keypad[combination[occur]])):
        output.append(keypad[combination[occur]][i])
        printCombination(combination, occur + 1, output, n)
        output.pop()
        if(combination[occur] == 0 or combination[occur] == 1):
             return
combination = [4, 3, 4]
n = len(combination)
printCombination(combination, 0, [], n)