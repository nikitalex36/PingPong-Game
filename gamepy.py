from tkinter import *
import random
import time
area = Tk()
after_id=None
class Ball:
    def __init__(self, canvas, raketka):
        self.canvas=canvas
        self.raketka=raketka
        self.id=canvas.create_oval(5, 5, 15, 15, fill="#FFEBCD")
        self.canvas.move(self.id, 245, 220)
        self.dx=random.randint(-5, 5)
        self.dy=random.randint(-5, 5)
        self.game_over=False
    def move(self):
        self.canvas.move(self.id, self.dx, self.dy)
        position_ball=self.canvas.coords(self.id)
        position_raketka=self.canvas.coords(self.raketka.id)
        if position_ball[0]<=0 or position_ball[2]>=500:
            self.dx=-self.dx
        if position_ball[1]<=0:
            self.dy=-self.dy
        if (position_ball[0]<=position_raketka[2] and position_ball[2]>=position_raketka[0])and(position_ball[3]>=position_raketka[1] and position_ball[3]<=position_raketka[3]):
            self.dy=-self.dy
        if position_ball[3]>=450:
            self.canvas.create_text(250, 200, text="GAME OVER", fill="#8B1A1A", font=24)
            self.game_over=True



class Raketka:
    def __init__(self, canvas):
        self.canvas=canvas
        self.id=canvas.create_rectangle(200, 350, 300, 375, fill="#CD3333")
        self.canvas.bind_all("<Left>", self.left)
        self.canvas.bind_all("<Right>", self.right)
    def left(self, event):
        self.canvas.move(self.id, -20, 0)
    def right(self, event):
        self.canvas.move(self.id, 20, 0)
    def position(self):
        self.position=self.canvas.coords(self.id)


def Area():
    
    area.title("ping pong")
    area.geometry("500x450+460+90")
    area.resizable(False, False)
    area.iconbitmap(default='4568759.ico')
    area.configure(bg='#6495ED')
    Button0(area)
    
def Button0(area):
    btn0 = Button(
                 text="Play",
                 borderwidth=0,
                 bg=area['bg'],
                 fg="#fff",
                 command=lambda: Pressed0(btn0, area)
                 )
    btn0.place(x=250, y=212.5)

def Button1():

    btn1 = Button(
        text="Esc",
        bg="#FF4040",
        fg="#fff",
        command=lambda: Pressed1(btn1)
        )
    btn1.place(x=0, y=0)

def Pressed0(btn0, area):
    btn0.destroy()
    area.configure(bg='#00FFFF')
    Game()
    Button1()
    
def Pressed1(btn1):
    global after_id
    if after_id:
        area.after_cancel(after_id)
    btn1.destroy()
    clear_area()
    Area()

def clear_area():
    for widget in area.winfo_children():
        widget.destroy()

def Game():
    global after_id
    canvas=Canvas(area, width=500, height=450, bg='#00FFFF')
    canvas.place(x=0, y=0)
    
    area.update()
    raketka=Raketka(canvas)
    ball=Ball(canvas, raketka)
    
    def update():
        ball.move()
        if not ball.game_over:
            global after_id
            after_id=area.after(20, update)
    update()

    
Area()
area.mainloop()
