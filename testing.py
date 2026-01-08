from mydict import *

print(Scrabblescorer("abc"))

assert Scrabblescorer("abc")==7, "Fail: Scrabblescorer"

tests=[[Scrabblescorer("abc")==7, "Fail: Scrabblescorer"]]
for test in tests:
    assert test[0], test[1]