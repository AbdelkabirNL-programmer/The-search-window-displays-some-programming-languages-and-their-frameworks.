from tkinter import *
from time import strftime
import webbrowser

Game = str(
    input("what is your favorite Game you faorite Game is (GTA 4 or GTA 5 or GTA 6): ")
)
if Game == "GTA 4" or Game == "GTA 5" or Game == "GTA 6":
    root = Tk()
    root.title("👨‍💻")

    def A():
        f = strftime("%H:%M:%S")
        ne.config(text=f)
        ne.after(100, A)

    ne = Label(font=("Araile 30"), foreground="red", background="blue")
    ne.pack(anchor="e")
    A()

    def B():
        webbrowser.open(
            "https://www.youtube.com/watch?v=mvZHDpCHphk&list=PLDoPjvoNmBAyE_gei5d18qkfIe-Z8mocs"
        )

    def C():
        webbrowser.open(
            "https://www.youtube.com/watch?v=PWuTLTFMtYw&list=PLknwEmKsW8OuTqUDaFRBiAViDZ5uI3VcE"
        )

    def D():
        webbrowser.open("https://www.youtube.com/watch?v=qmvjwRbtNww")

    def E():
        webbrowser.open("https://www.youtube.com/watch?v=q3yFo-t1ykw")

    def F():
        webbrowser.open(
            "https://www.youtube.com/watch?v=CHUbZQJBfpE&list=PLYyqC4bNbCIdES52srHE6xTiIgvgMkBWu"
        )

    def G():
        webbrowser.open("https://www.youtube.com/watch?v=FwxbTGxTcVI")

    def H():
        webbrowser.open(
            "https://www.youtube.com/watch?v=PrKUGpP7OKo&list=PLD0Vy7NjzXS63cTV76LPnqDttqcIIPrpM&index=1"
        )

    def I():
        webbrowser.open(
            "https://www.youtube.com/watch?v=yUndnE-2osg&list=PLDoPjvoNmBAy532K9M_fjiAmrJ0gkCyLJ"
        )

    def J():
        webbrowser.open(
            "https://www.youtube.com/watch?v=UPFKAG9rYOE&list=PLknwEmKsW8OtK_n48UOuYGxJPbSFrICxm"
        )

    def L():
        webbrowser.open(
            "https://www.youtube.com/watch?v=CmZkMH8uzGo&list=PLm_sigBWSRY3UFjbM1eEpHPai5IPZIFih"
        )

    def M():
        webbrowser.open(
            "https://www.youtube.com/watch?v=ihRRf3EjTV8&list=PLYyqC4bNbCIdSZ-JayMLl4WO2Cr995vyS"
        )

    def N():
        webbrowser.open(
            "https://www.youtube.com/watch?v=194UZkgEcic&list=PLzhWJrmO-SPX9CwimKF2-l0e0dcLEiAI2"
        )

    def O():
        webbrowser.open(
            "https://www.youtube.com/watch?v=q0coNra92_g&list=PLLlr6jKKdyK0dH_RV8LefwlirJzq7LtkG"
        )

    def OPEN():
        link = En1.get()
        webbrowser.open(link)

    Lab1 = Label(
        root,
        text="Hello My Name Is Abdelkabir Age Is 13 Years Old: ",
        fg="yellow",
        bg="#367591",
        fon="Tahoma 27 bold",
    )
    Lab1.pack()

    Lab2 = Label(
        root,
        text="مرحبا بك في نافدة فيديوهات تعلم بعض اللغات البرمجة",
        fg="black",
        font="Tahoma 26 bold",
    )
    Lab2.pack()

    Lab3 = Label(
        root,
        text="فيديوهات لتعلم بعض اللغات البرمجة التحت هنا ",
        fg="brown",
        font="Tahoma 30 bold",
    )
    Lab3.pack()

    Lab4 = Label(root, text="لغات برمجة حسب اهتمامك", fg="green", fon="Tahoma 17 bold")
    Lab4.pack()

    but1 = Button(
        root, text="ابحث", padx=10, pady=10, command=OPEN, fg="yellow", bg="black"
    )
    but1.pack()

    En1 = Entry(root)
    En1.pack()

    but1 = Button(
        root,
        text="Python ==> الدكاء الاصطناعي",
        fg="#285A48",
        bg="#8EA2F4",
        font="Tahoma 15 bold",
        command=B,
    )
    but1.pack()

    but2 = Button(
        root,
        text="Python frameworks ==> Django",
        fg="black",
        bg="#935F1F",
        font="Tahoma 12 bold",
        command=J,
    )
    but2.pack()

    but3 = Button(
        root,
        text="PHP ==> مواقع الويب من جهة السيرفر",
        fg="#285A48",
        bg="#8EA2F4",
        font="Tahoma 15 bold",
        command=D,
    )
    but3.pack()

    but4 = Button(
        root,
        text="PHP frameworks ==> laravel",
        fg="black",
        bg="#935F1F",
        font="Tahoma 12 bold",
        command=L,
    )
    but4.pack()

    but5 = Button(
        root,
        text="Html ==> هيكلة صفحات الويب",
        fg="#285A48",
        bg="#8EA2F4",
        font="Tahoma 15 bold",
        command=E,
    )
    but5.pack()

    but6 = Button(
        root,
        text="Css ==>  الشكل والألوان",
        fg="#285A48",
        bg="#8EA2F4",
        font="Tahoma 15 bold",
        command=F,
    )
    but6.pack()

    but7 = Button(
        root,
        text="JavaScript ==> الحركة والذكاء داخل الصفحة",
        fg="#285A48",
        bg="#8EA2F4",
        font="Tahoma 15 bold",
        command=C,
    )
    but7.pack()
    but8 = Button(
        root,
        text="JavaScript frameworks ==> React",
        fg="black",
        bg="#935F1F",
        font="Tahoma 12 bold",
        command=M,
    )

    but8.pack()

    but9 = Button(
        root,
        text="Java ==> أنظمة قوية تطبيقات كبيرة",
        fg="#285A48",
        bg="#8EA2F4",
        font="Tahoma 15 bold",
        command=G,
    )
    but9.pack()
    but10 = Button(
        root,
        text="Java frameworks ==> Spring Boot",
        fg="black",
        bg="#935F1F",
        font="Tahoma 12 bold",
        command=N,
    )

    but10.pack()

    but11 = Button(
        root,
        text="TypeScript ==> تطبيقات ويب كبيرة",
        fg="#285A48",
        bg="#8EA2F4",
        font="Tahoma 15 bold",
        command=I,
    )
    but11.pack()

    but12 = Button(
        root,
        text="TypeScript frameworks ==> Angular",
        fg="black",
        bg="#935F1F",
        font="Tahoma 12 bold",
        command=O,
    )
    but12.pack()

    Lab5 = Label(
        root,
        text="Programming is everything in today’s",
        fg="blue",
        font="Tahoma 30 bold",
    )
    Lab5.pack()

    mainloop()
else:
    print("code False is not True: ")