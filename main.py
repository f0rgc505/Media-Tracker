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
    #Reads what is typed in the box and removes any whitespace
    name = entry.get().strip()

    #Checks to see if the name is in the movies table
    #case=False ignores capital letters
    #regex=False treats the title as a string and ignores any special characters. E.g: Suppose the user searches for S.W.A.T.. In regex, each . means "any character", so the pattern would also match things like "SxWxAxT" or just about any title with 4 letters in that arrangement. You'd get wrong matches. With regex=False, each . must be an actual full stop.
    #na="False" treats stops the program from crashing if no results were found
    results = movies[movies["title"].str.contains(name, case=False, regex=False, na=False)]

    #If no results found, display appropriate message
    if results.empty:
        #Text that will be displayed after the search button is pressed
        label.config(text="No results found for: " + name)
    
    else:
        #iloc[0] picks the first row of the matches. E.g if someone typed in 'star wars', they would get the first match
        film = results.iloc[0]
        #Displays relevant information about the film
        label.config(
            text=f"{film['title']}\n"
                 f"Released: {film['release_date']}\n"
                 f"Rating: {film['vote_average']}\n\n"
                 f"{film['overview']}",
            #Wraps the text around to prevent it from going off the windows if it's too long
            wraplength=400,
            #Aligns text to the left of the window
            justify="left",
        )
    


button = tk.Button(window, text="Search", command=get_movie)
button.pack()




#Shows the window and keeps it running until the windowd is closed down
window.mainloop()
