quiz = [
    {
        "question": "Which language are we learning?",
        "options": ["A. Java","B. Python","C. C++"],
        "answer": "B",
    },
    {
        "question": "Which data structure stores data in key-value pairs in Python?",
        "options": ["A. List", "B. Tuple", "C. Dictionary", "D. Set"],
        "answer": "C",
    },
    {
        "question": 'What is the output of len("Python")?',
        "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "answer": "B",
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. define", "C. fun", "D. def"],
        "answer": "D",
    },
    {
        "question": "What is the output of 10 % 3?",
        "options": ["A. 0", "B. 1", "C. 2", "D. 3"],
        "answer": "B",
    },
    {
        "question": "Which method adds an element to the end of a list?",
        "options": ["A. add()", "B. insert()", "C. append()", "D. extend()"],
        "answer": "C",
    },
]
score = 0
for i in range(len(quiz)) :
    print(quiz[i]["question"])
    
    for options in quiz[i]["options"]:
        print(options)
       
    user_answer=input("Enter your answer: ")
    if user_answer.upper() ==quiz[i]["answer"]:
       print("Correct answer!")
       score += 1
    else:
       print("Wrong answer!")
percentage =(score / len(quiz)*100)
print(f"Your total score: {score} out of {len(quiz)}")
print(f"Percentage of your total score:{percentage:.2f}% ")
if percentage >= 80:
    print("Excellent!")
elif percentage >= 60:
    print("Good")
else:
    print("Keep practising!")
