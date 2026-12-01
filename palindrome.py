def is_palindrome(Text):
    text = Text.lower().strip()
    A = 0
    B = len(text) - 1
    if text[A] != text[B]:
        print(False)
    else:
        A +=1 
        B -=1
        print(True)
 

is_palindrome("noon")