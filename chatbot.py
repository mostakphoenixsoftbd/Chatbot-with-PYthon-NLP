from tkinter import *
import tkinter as ttk
import random

class chatbot:
    def __init__(self, root):
        self.root = root
        self.root.geometry('700x600+250+30')
        self.root.title('ChatBot')
        self.root.bind('<Return>', self.ent_func)

        # Title label
        lbl_title = Label(self.root, bg='yellow', text='Chatbot: Created by Mostak Ahmed', font=('arial', 25, 'bold'))
        lbl_title.place(x=50, y=10)

        # Main Frame with Text
        main_frame = Frame(self.root, relief=RAISED, bg='white')
        main_frame.place(x=0, y=60, width=700, height=400)

        # Text area with scrollbar
        self.scroll_y = ttk.Scrollbar(main_frame, orient=VERTICAL)
        self.text = Text(main_frame, width=65, height=20, font=('arial', 14), relief=RAISED, yscrollcommand=self.scroll_y.set)
        self.scroll_y.pack(side=RIGHT, fill=Y)
        self.text.pack()

        # Search label
        lbl_search = Label(self.root, text='Search Here', font=('arial', 15, 'bold'))
        lbl_search.place(x=30, y=480)

        # Entry widget
        self.ent = StringVar()
        self.entry = ttk.Entry(self.root, textvariable=self.ent, bd=2, font=('times new roman', 16, 'bold'))
        self.entry.place(x=200, y=480, width=400, height=30)

        # Send button
        self.btn_send = ttk.Button(self.root, command=self.send, width=20, text='Send', font=('times new roman', 14, 'bold'), bg='black', fg='white')
        self.btn_send.place(x=200, y=520, width=200, height=30)

        # Clear button
        self.btn_clr = ttk.Button(self.root, command=self.clear, width=20, text='Clear', font=('times new roman', 14, 'bold'), bg='black', fg='white')
        self.btn_clr.place(x=410, y=520, width=200, height=30)

        # Message label
        self.msg = StringVar()
        self.lbl_msg = Label(self.root, textvariable=self.msg)
        self.lbl_msg.place(x=100, y=580)

    # Function to handle the "Enter" key
    def ent_func(self, event):
        self.btn_send.invoke()
        self.ent.set("")

    # Function to clear the text area and entry
    def clear(self):
        self.text.delete('1.0', END)
        self.ent.set("")

    # Function to send the message
    def send(self):
        user_input = "\t\t\t" + "You: " + self.entry.get()
        self.text.insert(END, "\n" + user_input)

        if self.entry.get() == "":
            self.msg.set("Please Type something")
            self.lbl_msg.config(text=self.msg.get(), fg='black')
        else:
            self.msg.set("")
            self.lbl_msg.config(text=self.msg.get(), fg='black')

        input_list = ['hi', 'hey', 'hello', 'how are you', 'what\'s up']
        output_list = ['hi', 'I am good', 'nice to see you', 'hello']

        for mess in input_list:
            if self.entry.get().lower() == mess:
                put_into_text = random.choice(output_list)
                self.text.insert(END, '\n\n' + "Bot: " + put_into_text)
                return

        data_science = "Data science is a growing field nowadays. It has many applications in daily life. It has the following branches:\n1: Machine learning\n2: Deep learning\n3: NLP"
        if self.entry.get().lower() in ["what is data science", "about data science"]:
            self.text.insert(END, '\n\n' + data_science)

        google = "Google is a big tech company throughout the world. Chrome is the leading app of Google."
        if self.entry.get().lower() in ["google", "about google"]:
            self.text.insert(END, '\n\n' + google)

        if self.entry.get().lower() in ["richest person of the world", "richest person"]:
            self.text.insert(END, '\n\n' + "Elon Musk with $10,000 Billion")

        # Fallback message if no match is found
        if not any(self.entry.get().lower() == mess for mess in input_list):
            self.text.insert(END, '\n\n' + "Bot: Sorry, I didn’t get you.")

        # Ensure the scrollbar is updated
        self.scroll_y.config(command=self.text.yview)

# Run the application
if __name__ == '__main__':
    root = Tk()
    obj = chatbot(root)
    root.mainloop()
