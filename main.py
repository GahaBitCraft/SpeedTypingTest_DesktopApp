from tkinter import *
import random
from tkinter import messagebox

from words import words


def slider():
    global count, sliderWords
    text = 'Speed Typing Test App'
    if count >= len(text):
        count = 0
        sliderWords = ''
    sliderWords += text[count]
    count += 1
    fontLabel.configure(text=sliderWords)
    fontLabel.after(150, slider)


def time():
    global timer, score, miss
    if timer > 11:
        pass
    else:
        timerLabelCount.configure(fg='red')
    if timer > 0:
        timer -= 1
        timerLabelCount.configure(text=timer)
        timerLabelCount.after(1000, time)
    else:
        gameInstruction.configure(text='Hit = {} | Miss = {} | Total Score = {}'
                                  .format(score, miss, score - miss))
        rr = messagebox.askretrycancel('Notification', 'Wanna Play Again!!!!')
        if rr:
            score = 0
            miss = 0
            timer = 60
            timerLabelCount.configure(text=timer)
            wordLabel.configure(text=words[0])
            scoreLabelCount.configure(text=score)
            wordEntry.delete(0, END)


def start_game(event):
    global score, miss
    if timer == 60:
        time()
    gameInstruction.configure(text='', padx='0')
    startLabel.configure(text='', padx='0')
    if wordEntry.get() == wordLabel['text']:
        score += 1
        scoreLabelCount.configure(text=score)
    else:
        miss += 1
    random.shuffle(words)
    wordLabel.configure(text=words[0])
    wordEntry.delete(0, END)


###############################################
root = Tk()
root.geometry('786x600+400+100')
root.title('Speed Typing Test App')
root.configure(bg='#121212')

##############################################

score = 0
miss = 0
timer = 60
count = 0
sliderWords = ''

#################################################################
fontLabel = Label(root, text='', font=('Cambria', 25, 'bold'), fg='purple', width=40)
fontLabel.place(x=10, y=10)
slider()

startLabel = Label(root, text='Start Typing', font=('Cambria', 30, 'bold'), bg='#1a1922', fg='white', padx='10px',
                   borderwidth=3, relief="raised")
startLabel.place(x=275, y=60)

random.shuffle(words)
wordLabel = Label(root, text=words[0], font=('Cambria', 30, 'bold'), fg='green', bg='#121212')
wordLabel.place(x=300, y=240)

scoreLabel = Label(root, text='Your Score:', font=('Cambria', 20, 'italic bold'), fg='#ffffff', padx='10px',
                   bg='#121212')
scoreLabel.place(x=14, y=120)

scoreLabelCount = Label(root, text=score, font=('Algerian', 25, 'bold'), fg='#ffffff', bg='#121212')
scoreLabelCount.place(x=150, y=160)

timerLabel = Label(root, text='Time Left:', font=('Cambria', 20, 'italic bold'), fg='#ffffff', padx='10px',
                   bg='#121212')
timerLabel.place(x=585, y=120)

timerLabelCount = Label(root, text=timer, font=('Algerian', 25, 'bold'), fg='#ffffff', bg='#121212')
timerLabelCount.place(x=600, y=160)

gameInstruction = Label(root, text='Type the Word and hit Enter button', font=('Cambria', 20, 'bold'),
                        bg='#1a1922', fg='grey', borderwidth=3, relief="groove", padx='10px')
gameInstruction.place(x=160, y=500)

########################################################################

wordEntry = Entry(root, font=('Constantia', 25, 'normal'), bd=10, justify='center', borderwidth=3, relief="ridge")
wordEntry.place(x=210, y=330)
wordEntry.focus_set()

#################################################################
root.bind('<Return>', start_game)
root.mainloop()
