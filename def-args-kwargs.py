def salomlash():
    print("Assalamu Aleykum")

 salomlash()

 def salomlash2():
      return"Assalamu Aleykum"

 print(salomlash2())

 def biografiya(ism, yosh):
     print(f" Assalamu Aleykum, sizning ismingiz {ism}")
     print(f" Sizning yoshingiz{yosh} da!")

x = input("Ismingizni kiriting:")
y = input("yoshingizni kiriting:")
biografiya(x,y)

def args_uchun(son,*args):
     print(f"son-> ning qiymati: {son}")
     print(f"ARGS -> ning qiymatlari: {args}")

x, x2, x3, x4, x5 = map(int, input("sonlarni kiriting:").split())
args_uchun(x, x2, x2, x3, x4)


def kwargs_uchun(son, **kwargs):
    print(f"son-> ning qiymati: {son}")
    print(f"KWARGS -> ning qiymatlari: {kwargs}")


a, a2, a3, a4, a5 = map(int, input("sonlarni kiriting:").split())
kwargs_uchun(a, birinchi=a2, ikkinchi=a2, uchunchi=a3, tortinchi=a4)

