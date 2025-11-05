from Question import Question



question_prompt = [
    "火龙果的颜色是什么？\n(a)红色\n(b)绿色\n(c)蓝色",
    "香蕉的颜色是什么？\n(a)红色\n(b)黄色\n(c)蓝色",
    "大米的颜色是什么？\n(a)红色\n(b)绿色\n(c)白色"
]

questions = [
    Question(question_prompt[0], "a"),
    Question(question_prompt[1], "b"),
    Question(question_prompt[2], "c")
]

def run_test(questions):
    score = 0
    for question in questions:
        answer = input(f"{question.prompt}\n请输入答案:")
        if answer == question.answer:
            score += 1
        else: 
            score -= 1
    print("you got " + str(score) + " point")

run_test(questions)






