# ANSI codes for formatting strings
red = "\033[31m"
escape = "\033[0m"
green = "\033[32m"

# word has to be in lowercase
word = "dumbo" 
global your_word


for x in range(5):
    print(f"Trial number: {x + 1}")                     

    your_word = input("Enter a word: ").lower()

    # make sure word has 5 letters
    if len(your_word) > 5:
        print("Sorry, too long")
        running = False
        continue                                      
    elif len(your_word) < 5:
        print("Sorry, too short")
        running = False
        continue

    #saves each letter of your word as a string
    let1 = your_word[0]
    let2 = your_word[1]
    let3 = your_word[2]
    let4 = your_word[3]
    let5 = your_word[4]

    # check letter matching - same place, smwhere in word, or nowhere at all
    if let1 in word[0]:
        let1 = f"{green}{let1}{escape}" # green = correct letter, correct place
    elif let1 in word:
        let1 = f"{red}{let1}{escape}" # red = correct letter, wrong place
    
    #2nd letter
    if let2 in word[1]:
        let2 = f"{green}{let2}{escape}" 
    elif let2 in word:
        let2 = f"{red}{let2}{escape}" 

    #3rd letter
    if let3 in word[2]:
        let3 = f"{green}{let3}{escape}" 
    elif let3 in word:
        let3 = f"{red}{let3}{escape}" 
     

    #4th letter
    if let4 in word[3]:
        let4 = f"{green}{let4}{escape}" 
    elif let4 in word:
        let4 = f"{red}{let4}{escape}" 

    #5th letter
    if let5 in word[4]:
        let5 = f"{green}{let5}{escape}" 
    elif let5 in word:
        let5 = f"{red}{let5}{escape}" 

    if your_word == word:
        print("Woohoo! YOU WON")
        break
    print(let1 + "  " + let2 + "  " + let3 + "  " + let4 + "  " + let5)
    
if your_word != word:
    print("You lost")

       

