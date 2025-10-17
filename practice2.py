# a = 123
# print(type(a))
# # 인트 int 정수형

# b = 1.2
# print(type(b))
# # 플롯 float 실수형

# c = 4.24E10
# print(type(c))

# d = 0o10
# print(d)
# # 팔진수

# e = 0x8ff
# print(e)
# # 십육진수

# print(a+d)
# # 더하기

# print(a*d)
# # 곱하기

# print(a/d)
# # 나눗셈

# print(a//d) 
# # 몫

# print(a**d)
# # n제곱

# print(d%a)
# # 나머지

# a = "hello world"
# b = "a"
# c = "123"
# print(type(c))
# # 123이 숫자여도 따옴표로 감싸면 문자취급
# # 따옴표를 문자열에 넣고 싶으면 여닫는 따옴표를 문자열에 넣는 따옴표와 다르게 사용 ex) 'life is "too short'

# a = 'life is "too short, \nyou need python'
# print(a)
# # 줄 바꾸기 / 따옴표 세 개로도 줄 바꾸기 가능
# a = '''life is "too short, y
# ou need python'''
# print(a)

# \를 살리고 싶으면 \\를 사용하면 됨 \가 특수문자 살리기 이런 느낌
# a = 'life is \'too short'
# a = 'life is \\too short' 등등 가능

# head = "python"
# tail = " is fun"
# print(head + tail)
# tail 다음에 띄어쓰기 해야 함. 문자열 끼리의 합

# 문자열의 곱
# a = 'python'
# print(a*3)

# # 문자열의 곱, multistring.py
# print("="*50)
# print("hello")
# print("="*50)

# a = "hello"
# print(len(a))
# len()은 문자의 길이(띄어쓰기 포함)

# a = "hello"
# print(a[1])
# 인덱싱, a[1]은 a 중 1번째 가져오는 것. 인덱스는 0번부터 시작이라 h가 아니라 e가 나옴. ***띄어쓰기도 인덱스 대상임***
# print(a[-1])  => o , h가 0번째 이므로 마지막 o가 -1번째임.

# 문자열 슬라이싱
# a = "hello world"
# b = a[0]+a[1]+a[2]+a[3]+a[4]
# print(b)
# b = a[0:6] -> 0이상 **6미만**
# b = a[0:] -> 0부터 끝까지
# b = a[:5] -> 처음부터 5까지
# b = a[::2] -> 2칸 간격으로 가져오기 => b = "hlo wrd"
# b = a[::-1] -> 1칸 간격으로 거꾸로 읽기 => b = "dlrow olleh"

# 슬라이싱이 유용하게 쓰이는 경우
# a = "20251017rainy"
# date = a[:8]
# whether = a[8:]
# print(date)
# print(whether)

# 문자열 포매팅
# 1. 숫자
# a = "I eat %d apples." % 10 / %d 가 정수 %s가 문자열
# 두 번째 % 뒤의 숫자만 바꾸면 됨
# 2. 문자
# a = "I eat %S apples." % "five"

# 변수로 포매팅
# number = 3
#  a= "I eat %d apples." % number
# print(a)

# 두 개 포매팅
# # number = 10
# day = "three"
# a = "I ate %d apples. so I was sick for %s days." % (number, day) 

# % 를 넣고 싶어요
# \\처럼 %%사용

# 소숫점 n번째 자리까지 표현
# a = "%0.4f" % 3.41234315
# 소숫점 아래 넷째 자리까지 표현, %f가 소수를 받고 0.n이 소숫점 아래 n번째를 의미, 사실 0을 빼고 .3으로 표현 가능
# 0.4f 자체가 3.4123 이라는 숫자임.

# .foramt
# 1. 1개
# a = "I eat {0} apples" .format(3)
# a = "I eat {0} apples" .format(five)
# 2. 2개
# number = 10 
# day = "three"
# a = "I eat {0} apples. so i was sick for {1} days." .format(number, day)
# 여기서 {n} 중괄호 n은 순서의 표현으로 format()에서 괄호 안의 순서에 주의해야 함.
# 3. 변수자체를 넣어주기
# a = "I eat {number} apples. so i was sick for {day} days." .format(number = 10, day = 3)
# 4. 혼용
# a = "I eat {0} apples. so i was sick for {day} days." .format(10, day = 3)

# 중괄호 살리기
# a = "{{ and }}".format()
# 중괄호 두 개 쓰면 됨.

# f 문자열 포매팅
# name = "이진우"
# age = 23
# a= f'나의 이름은 {name}입니다. 나이는 {age}입니다.' ***포매팅은 이것만 외우면 됨...***
# 중괄호 안은 연산 가능, 더하기든 곱이든..
# age = 30
# a = f'진우는 내년이면 {age + 1}살이 됩니다'

# y = 3.141592
# a = f'{y:0.4f}'
# print(a)
# format은 박스에 담는 느낌. 중괄호의 {y:0.4f}는 내가 박스에 y를 가져올게, :0.4f는 근데 소숫점 넷째 자리까지만 가져올 거야. 임
# format은 중괄호에만 영향을 미치고 결괏값은 str로 나오므로 a 값에 ''를 처리한 것. 추가로 소숫점 끊을 때 반올림 조진다.
# :는 format 안에 가져오는 문자나 숫자를 가공할 때 반드시 필요한 문자임.