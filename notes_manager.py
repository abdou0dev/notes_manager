from tkinter import *
from tkinter import ttk
from tkinter import simpledialog
from tkinter import filedialog
import os, logging
logging.basicConfig(filename='log.text', level=logging.DEBUG, format='%(levelname)s - %(message)s - %(asctime)s')

def get_current_tab_text_area():
    logging.debug("Executing get_current_tab_text_area()")
    current_tab = notebook.select()
    if current_tab:
        current_frame = notebook.nametowidget(current_tab)
        return tabs[current_frame]
    logging.debug("current_tab != True")
    return None
def openfile():
    logging.debug("Executing openfile()")
    filename = filedialog.askopenfilename(title='Open text file', filetypes=[('text file', '*.txt')]) # Fetching file
    if filename == '':
        return
    create_tab(os.path.basename(filename))
    text_area = get_current_tab_text_area()
    if text_area:
        file = open(filename, 'r') # Opening file
        text_area.insert('1.0', file.read())
        file.close()

def savefile():
    logging.debug("Executing savefile()")
    if notebook.select():
        text_area = get_current_tab_text_area()
        file = filedialog.asksaveasfile(title=f'Save {notebook.tab(notebook.select(), "text")}', filetypes=[
            ('Text file', '.txt'),
            ('PDF file', '.pdf'),
            ('Plain file', '')
        ])
        if file:
            file.write(text_area.get('1.0', END))
            file.close()
    else:
        print('Nothing to save.')
tabs = {}
def create_tab(file=None):
    logging.debug("Executing create_tab(file=None)")
    # Tab name
    if file is None:
        # Ask user for tab name
        tab_name = simpledialog.askstring("New Tab", "Enter Tab Name", initialvalue='Untitled')
        if tab_name is None:
            return
    else:
        tab_name = file # Tab name from filename

    # Creating tab
    tab = Frame(notebook)
    notebook.add(tab, text=tab_name)
    notebook.select(tab)
    text_area = Text(tab)
    text_area.pack(expand=True, fill='both')
    tabs[tab] = text_area
    print(tabs)




window = Tk() # Instantiate an instance of a window
logging.debug('Window instance created.')
window.geometry("1000x700")
# Menu bar
menubar = Menu(window)
window.config(menu=menubar)

# Menus dropdown
file_menu = Menu(menubar, tearoff=0)
menubar.add_cascade(label='File', menu=file_menu)
file_menu.add_command(label='Open', command=openfile)
file_menu.add_command(label='Save', command=savefile)
file_menu.add_command(label='New Tab', command=create_tab)

# Tabs
notebook = ttk.Notebook(window)
notebook.pack(expand=True, fill='both')
window.mainloop()