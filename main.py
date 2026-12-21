#Pandas lets us work with tables of data
#pd gives it a shorted name to save us having to type 'pandas' each time we need to
import pandas as pd

#Provides us with a GUI for displayinh the data
import tkinter as tk

#We need the json and os in order to store movies saved to the watchlist
#json stores data in a plain text format (so we can easily understnd it). We are using it as it's build into python
import json
#OS allows our program to interact with the oparating system. This allows us to store a local copy of the data
import os

movies = pd.read_csv("tmdb_5000_movies.csv")
credits = pd.read_csv("tmdb_5000_credits.csv")

#.fillna stops empty values from appearing as 'nan'
#Only the text columns are filled, because filling number columns with "" causes a pandas warning
text_columns = movies.select_dtypes(exclude="number").columns
movies[text_columns] = movies[text_columns].fillna("")


#Starts as an empty table which will get continously updated with eachh searc
results = movies.iloc[0:0]

watchlist_file = "watchlist.json"

#Pulls the existing watchlist from it's file or creates a new one
if os.path.exists(watchlist_file):
    #If the file is empty or damaged, start with a new watchlist instead of crashing
    try:
        with open(watchlist_file, "r") as f:
            watchlist = json.load(f)
    except json.JSONDecodeError:
        watchlist = []
else:
    watchlist = []

def get_movie():
    #We can convert results to global so it can be used in more places
    global results
    #Reads what is typed in the box and removes any whitespace
    name = entry.get().strip()

    #Does nothing if the search box is empty (otherwise every film would be listed)
    if not name:
        return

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

#Creates a window for the GUI
window = tk.Tk()

#Creates a text field
entry = tk.Entry(window)
entry.pack()

#Search button sits directly below the text field
button = tk.Button(window, text="Search", command=get_movie)
button.pack()

#wraplength and justify are set here so every message wraps, not just film details
label = tk.Label(window, text="", wraplength=400, justify="left")
label.pack()

#Creates a listbox to display the results of the search
#exportselection=False stops this list losing its selection when the watchlist is clicked
listbox = tk.Listbox(window, exportselection=False)
listbox.pack()


def save_watchlist():
    with open(watchlist_file, "w") as f:
        json.dump(watchlist, f)

def add_to_watchlist():
    selected_media = listbox.curselection()
    if  not selected_media:
        label.config(text="Please select a movie to add to your watchlist.")
        return
    title = results.iloc[selected_media[0]]["title"]
    if title in watchlist:
        label.config(text=f"{title} is already in your watchlist.")
        return
    watchlist.append(title)
    watchlist_box.insert(tk.END, title)
    save_watchlist()
    label.config(text=f"{title} has been added to your watchlist.")

def remove_from_watchlist():
    selected_media = watchlist_box.curselection()
    if not selected_media:
        return
    index = selected_media[0]
    watchlist.pop(index) #Remove from python list
    watchlist_box.delete(index) #Remove from on screen listbox
    save_watchlist()


#Button to add movie to watchlist
add_button = tk.Button(window, text="Add to watch list", command=add_to_watchlist)
add_button.pack()

tk.Label(window, text="watchlist").pack()

#exportselection=False keeps the selection in each list independent
watchlist_box = tk.Listbox(window, exportselection=False)
watchlist_box.pack()

remove_button = tk.Button(window, text="Remove selected", command=remove_from_watchlist)
remove_button.pack()
#Displays the existing watchlist in the listbox
for title in watchlist:
    watchlist_box.insert(tk.END, title)
        
        
        
        
        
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

#Pressing Enter in the search box also runs the search
entry.bind("<Return>", lambda event: get_movie())






#Shows the window and keeps it running until the windowd is closed down
window.mainloop()