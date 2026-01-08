def Contactlist():
    contacts={
        "bob": "07832445667",
        "alice": "07592335765",
        "Chloe": "07854372890"
    }
    contacts["Charlie"]="07456892335"
    print(contacts)
    print(contacts["alice"])
    contacts["bob"]="07327098458"
    print(contacts)

def Inventorytracker(word):
    inventory={
        "apple":56,
        "banana":34
    }
    item=word
    if item in inventory:
        print(inventory[item])
    else:
        print("Out of stock")

def Synonymdictionary():
    dictionary={
        "angry": "mad",
        "admit": "confess",
        "answer": "reply",
        "approximately": "about",
        "ask": "request",
    }
    print(dictionary.keys())
    print(dictionary.values())

def Scrabblescorer():
    scrabbleScores = {
        "a": 1,"b": 3,"c": 3,"d": 2,"e": 1,"f": 4,"g": 2,"h": 4,
        "i": 5,"j": 8,"k": 5,"l": 1,"m": 3,"n": 1,"o": 1,"p": 3,
        "q": 10,"r": 1,"s": 1,"t": 1,"u": 1,"v": 4,"w": 4,"x": 8,
        "y": 4,"z": 10
    }
    word=input("enter a word")
    score=0
    for x in range(len(word)):
        letter=word[x]
        score=score+scrabbleScores[letter]
    print(score)

def Characterfrequencycounter(word):
    letters={

    }
    word=word
    for x in range(len(word)):
        letter=word[x]
        if letter in letters:
            number=letters[letter]
            letters[letter]=number+1
        else:
            letters[letter]=1
    print(letters)    

def Studentgradebook():
    Students={
        "bob": 30,
        "alice": 8,
        "Chloe": 45,
        "Charlie": 36
        }  
    count=0  
    highest=0
    for x in Students:
        count=count+1
        total=Students[x]
        if highest<Students[x]:
            highest=Students[x]
            person=x
            score=Students[x]
    average=total/count
    print(average)
    print(person,": ",score)

def Nestedsocialprofile():
    person={
        "name":"Alice",
        "age":18,
        "friends": {"Friend1":{"name":"bob","age":21},"Friend2":{"name":"Chloe","age":17},"Friend3":{"name":"Charlie","age":22}}
    }
    for x, obj in person["friends"].items():
        if obj["age"]>20:
            for y in obj:
                print(y+":",obj[y])
            print(" ")

def Morsecodetranslator(word):
    morse_code = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..'
    }
    word=word
    final=""
    for x in range(len(word)):
        letter=word[x]
        if letter in morse_code:
            final=final+morse_code[letter]
        elif letter==" ":
            final=final+" "
        else:
            pass
    print(final)

def Voterdatabase(voter_id):
    
    def cast_vote(voter_id):
        voters{
            "01":{"name":"Alice","voted":"False"},
            "02":{"name":"Bob","voted":"False"},
            "03":{"name":"","voted":"True"},
            "04":{"name":"","voted":"False"},
            "05":{"name":"","voted":"True"},
        }