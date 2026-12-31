q1='''1.Who developed Python?
A) Dennis Ritchie
B) James Gosling
C) Guido van Rossum
D) Charles Babbage '''
q2='''2.Which symbol is used for comments in Python?
A) //
B) #
C) /* */
D) @ '''
q3='''3.Which of the following is a valid Python variable?
A) 2name
B) my-name
C) my_name
D) class '''
q4='''4.Which data type is used to store text?
A) int
B) float
C) str
D) bool '''
q5='''5.What is the output of print(10 + 5)?
A) 105
B) 15
C) 10
D) 5 '''
q6='''6.Which data type stores multiple values in an ordered collection?
A) List
B) Integer
C) Boolean
D) Float '''
q7='''7.Which brackets are used to create a tuple?
A) []
B) {}
C) ()
D) none '''
q8='''8.Which data type does not allow duplicate values?
A) List
B) Tuple
C) Set
D) String '''
q9='''9.Which data type stores data in key-value pairs?
A) List
B) Dictionary
C) Tuple
D) Set '''
q10='''10.What is the output of print(type(10))?
A) float
B) str
C) int
D) bool '''
q11='''11.Which operator is used for exponentiation?
A) ^
B) **
C) //
D) % '''
q12='''12.What is the output of print(10 // 3)?
A) 3.33
B) 3
C) 1
D) 10 '''
q13='''13.Which function is used to get input from the user?
A) print()
B) get()
C) input()
D) scan() '''
q14='''14.Which keyword is used to define a function?
A) function
B) define
C) def
D) fun '''
q15='''15.Which loop is used to iterate over a sequence?
A) for
B) switch
C) do-while
D) repeat'''
questions={q1:"C",q2:"B",q3:"C",q4:"C",q5:"B",q6:"A",q7:"C",q8:"C",q9:"B",q10:"C",q11:"B",q12:"B",q13:"C",q14:"C",q15:"A"}
name=input("Enter your name:")
print("hello",name,"welcome to the quiz")
score=0
for i,j in questions.items():
 print()
 print(i)
 option=input("do you want to skip this question [yes/no]:")
 if option=="yes":
   continue
 ans=input("enter your answer(A/B/C/D):")
 if ans==questions[i]:
  print("correct answer you got 1 point")
  score=score+1
  print("current score is:",score)
 else:
  print("wrong answer")
  print("current score is:",score)
print("FINAL SCORE:",score)