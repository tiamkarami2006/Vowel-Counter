# Vowel Counter: Count the number of vowels in a string.

class Vowel_counter:
    def vowels(self,word):
        counter=0
        for v in word:
            if v in ['a','u','i','o','e']:
                counter+=1
                print(v)        
        print(f"There are {counter} vowels in this word")
    

vo=Vowel_counter()
vo.vowels("Hello")    

