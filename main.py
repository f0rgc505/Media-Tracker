#Pandas lets us work with tables of data
#pd gives it a shorted name to save us having to type 'pandas' each time we need to
import pandas as pd

#Provides us with a GUI for displayinh the data
import tkinter as tk

#.fillna stops empty values from appearing as 'nan'
movies = pd.read_csv("tmdb_5000_movies.csv").fillna("")
credits = pd.read_csv("tmdb_5000_credits.csv")


#Starts as an empty table which will get continously updated with eachh searc
results = movies.iloc[0:0]





#Creates a window for the GUI
window = tk.Tk()

#Creates a text field
entry = tk.Entry(window)
entry.pack()

label = tk.Label(window, text="")
label.pack()

#Creates a listbox to display the results of the search
listbox = tk.Listbox(window)
listbox.pack()

def get_movie():
    #We can convert results to global so it can be used in more places
    global results
    #Reads what is typed in the box and removes any whitespace
    name = entry.get().strip()

    #Clears the previous lists details
    listbox.delete(0, tk.END)
    label.config(text="")

    #Checks to see if the name is in the movies table
    #case=False ignores capital letters
    #regex=False treats the title as a string and ignores any special characters. E.g: Suppose the user searches for S.W.A.T.. In regex, each . means "any character", so the pattern would also match things like "SxWxAxT" or just about any title with 4 letters in that arrangement. You'd get wrong matches. With regex=False, each . must be an actual full stop.
    #na="False" treats stops the program from crashing if no results were found
    results = movies[movies["title"].str.contains(name, case=False, regex=False, na=False)].reset_index(drop=True)

    #If no results found, display appropriate message
    if results.empty:
        #Text that will be displayed after the search button is pressed
        label.config(text="No results found for: " + name)
    
    else:
        for title in results["title"]:
            listbox.insert(tk.END, title)
        
        
        
        
        
def show_details(event):
    chosen_title = listbox.curselection()
    if not chosen_title:
        return

    # chosen_title[0] is the position of the clicked item in the list,
    # so iloc picks the matching row from the results
    film = results.iloc[chosen_title[0]]

    # Displays relevant information about the film
    label.config(
        text=f"{film['title']}\n"
             f"Released: {film['release_date']}\n"
             f"Rating: {film['vote_average']}\n\n"
             f"{film['overview']}",
        # Wraps the text to stop it going off the window if it's too long
        wraplength=400,
        # Aligns text to the left of the window
        justify="left",
    )
    

#Shows details of selected film
listbox.bind("<<ListboxSelect>>", show_details)

button = tk.Button(window, text="Search", command=get_movie)
button.pack()




#Shows the window and keeps it running until the windowd is closed down
window.mainloop()
