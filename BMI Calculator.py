from tkinter import *

window = Tk()
window.title("BMI Calculator")
window.minsize(150,220)
window.config(padx=30,pady=30)
#label1
lbl1 = Label(text="Enter Your Weight (kg)", font=("Arial", 10, "bold"))
#input1
weight = Entry(width="15")
#label2 
lbl2 = Label(text="Enter Your Height (cm)", font=("Arial", 10, "bold"))
#input2
height = Entry(width="15")

#Cikti ve Durum
cikti = Label(text=f"",font=("Arial", 10, "normal"))
durum = Label(text=f"",font=("Arial", 10, "bold"))

#button
def cal():
    state = ""
    if weight.get()=="" or height.get()=="":
        state = "Boş bırakmayınız!"
        lbl1.focus()
    else:
        boy = int(height.get())/100
        kilo = int(weight.get())
        bmi = int(kilo/(boy**2))
        if bmi>=50 or bmi<=10:
            state = "GEÇERSİZ!"
        else:
            if bmi >=40:
                state = "Aşırı Obez"
            elif bmi>=30:
                state = "Obez"
            elif bmi>=25:
                state = "Şişman"
            elif bmi>=18:
                state = "Sağlıklı"
            elif bmi<18:
                state = "Zayıf"
    
        cikti.config(text=f"Vücut kitle endeksi: {bmi}")
        cikti.grid(row=7, column=0)
    if state=="Boş bırakmayınız!":
        durum.config(text=f"{state}")
    else:
        durum.config(text=f"Kilo Tipi: {state}")


    padding.grid(row=8,column=0)
    durum.grid(row=9,column=0)


btn = Button(text="Calculate", padx=5,pady=5, command=cal)
#padding
padding = Label(text="", padx=5,pady=5)



#grid
lbl1.grid(row=0, column=0)
weight.grid(row=1,column=0)
lbl2.grid(row=2,column=0)
height.grid(row=3,column=0)
padding.grid(row=4,column=0)
btn.grid(row=5,column=0)
padding.grid(row=6,column=0)


window.mainloop()