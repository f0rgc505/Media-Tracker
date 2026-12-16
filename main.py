#Pandas lets us work with tables of data
#pd gives it a shorted name to save us having to type 'pandas' each time we need to
import pandas as pd

#Provides us with a GUI for displayinh the data
import tkinter as tk

movies = pd.read_csv("tmdb_5000_movies.csv")
credits = pd.read_csv("tmdb_5000_credits.csv")

print(movies.head())
print(movies.columns)

#Creates a window for the GUI
window = tk.Tk()

#Creates a text field
entry = tk.Entry(window)
entry.pack()

label = tk.Label(window, text="")
label.pack()

def get_movie():
    name = entry.get()
    label.config(text="searching for: " + name)

button = tk.Button(window, text="Search", command=get_movie)
button.pack()

























#Shows the window and keeps it running until the windowd is closed down
window.mainloop()
