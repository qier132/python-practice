# def 函数名(参数):
#     函数体

def profit(cost, price, shares):
    return (price - cost) * shares

total = profit(14.48, 14.80, 17200)
print(round(total, 2))
print(f"{total:.2f}")

# return 是交货，print 是喊话。 想把结果存进变量、继续计算，必须用 return。

#例子1.
def order_total(price, count, discount=1.0):
    return round(price * count * discount, 2)

print(order_total(100, 3))
print(order_total(100, 3, 0.8))
print(order_total(count=3, price=100, discount=0.8))

# 例子2.
def test():
    x = 123
    return x

result = test()
print(result)

# 例子3：调用 AI 接口的函数（暂不运行：未装 openai 包、未配 API key）
# import os
# from openai import OpenAI
#
# def ask_ai(question):
#     client = OpenAI(
#         api_key=os.environ["DEEPSEEK_API_KEY"],  # key 从环境变量读，不能写进代码推上 GitHub
#         base_url="https://api.deepseek.com",
#     )
#     response = client.chat.completions.create(
#         model="deepseek-flash",
#         messages=[{"role": "user", "content": question}],
#     )
#     return response.choices[0].message.content  # 一层层拆包裹取文字答案
#
# answer = ask_ai("用一句话解释什么是函数")
# print(answer)