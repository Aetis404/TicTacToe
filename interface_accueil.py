import tkinter as tk
from tkinter import Toplevel
from tkinter import ttk
from PIL import Image, ImageTk  # Pour afficher des images
import partie as pa
import plateau as pl
import main as ma
import interface_jeu as ij


case_gris=0
partieLance=None
def start_game():
    global partieLance

    choix_victoire = True if gain_yes.cget("state") == "disabled" else False
    difficulte = difficulty_combo.get()
    jeton = int(jeton_entry.get())
    uiLongueur = int(uiLongueur_entry.get())
    uiLargeur = int(uiLargeur_entry.get())
    if(uiLongueur>7 or uiLongueur<3 or uiLargeur>7 or uiLargeur<3 or jeton<3 or jeton>7):
        popup = tk.Tk()
        popup.wm_title("JEU MAL PARAMAETRE")
        label = tk.Label(popup, text="Erreur quelque part, \n 3<=longueur<=7 \n3<=largeur<=7 \n 3<=nbr jetons à aligner<=7")
        label.pack(side="top", fill="x", pady=10)
        button = tk.Button(popup, text="OK", command=popup.destroy)
        button.pack()
        popup.update_idletasks()
        width = popup.winfo_width()
        height = popup.winfo_height()
        x = (popup.winfo_screenwidth() // 2) - (width // 2)
        y = (popup.winfo_screenheight() // 2) - (height // 2)
        popup.geometry(f'{width}x{height}+{x}+{y}')

    
        
    
    else:





        bCaseGrise=False
        bCaseGrisePyramidal=False
        iNbrCaseGrise=0


        if type_random.cget("state") == "disabled":
            bCaseGrise=True
            iNbrCaseGrise=case_gris    
        elif type_pyramid.cget("state") == "disabled":
            bCaseGrise=True
            bCaseGrisePyramidal=True


        plateau=pl.TPlateau(None,uiLongueur,uiLargeur,bCaseGrise,iNbrCaseGrise,bCaseGrisePyramidal)
        plateau.vInitPlateau()
        if(plateau.bCaseGrise==True):
            if(plateau.bCaseGrisePyramidal==True):
                plateau.vCaseGrisePyramidal()
            else:
                plateau.vCaseGriseAleatoire()
            

        

        
        
        partieLance=pa.partie(1,1,1,plateau,choix_victoire,jeton,difficulte,[],True)
        for i in partieLance.Tplateau.pGrille:
            print(i,"\n") 

        print("--- Configuration de la partie ---")
        print(f"Gagner en alignant : {choix_victoire}")
        print(f"Difficulté : {difficulte}")
        print(f"Jetons : {jeton}")
        print(f"Dimension du plateau : {uiLongueur} x {uiLargeur}")
        print(f"Nombre de case à griser : {case_gris}")
        print("---------------------------------")

        # Fenêtre principale
        root = tk.Tk()
        root.title("Tic Tac Toe - Interface de jeu")
        window_width = 810
        window_height = 420
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x_cordinate = int((screen_width / 2) - (window_width / 2))
        y_cordinate = int((screen_height / 2) - (window_height / 2))
        root.geometry(f"{window_width}x{window_height}+{x_cordinate}+{y_cordinate}")

        # Empêche la redimension de la fenêtre
        root.resizable(False, False)

        # Définir une taille fixe pour la fenêtre
        root.geometry("800x500")  # Taille compacte

        # Initialiser la classe TicTacToeGame avec les paramètres
        game = ij.TicTacToeGame(root, partieLance)

        root.mainloop()



       

def quit_game():
    root.destroy()

def set_gain_choice(button_selected, button_other):
    button_selected.config(bg="gray", state="disabled")
    button_other.config(bg="#ffffff", state="normal")

def set_game_type(selected_button, other_buttons):
    selected_button.config(bg="gray", state="disabled")
    for button in other_buttons:
        button.config(bg="#ffffff", state="normal")


# Création de la fenêtre principale
root = tk.Tk()
root.title("Tic Tac Toe")

# Dimensions de la fenêtre
window_width = 810
window_height = 420
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x_cordinate = int((screen_width / 2) - (window_width / 2))
y_cordinate = int((screen_height / 2) - (window_height / 2))
root.geometry(f"{window_width}x{window_height}+{x_cordinate}+{y_cordinate}")

root.resizable(False, False)
root.configure(bg="#f0f0f0")

# Titre
title_label = tk.Label(root, text="Tic-Tac Toe", font=("Helvetica", 24, "bold"), bg="#f0f0f0", fg="#333")
title_label.grid(row=0, column=0, columnspan=3, pady=10)

# Chargement de l'image
game_image = Image.open("tictac-toe.png")
game_image_resized = game_image.resize((300, 300))
game_photo = ImageTk.PhotoImage(game_image_resized)
image_label = tk.Label(root, image=game_photo, bg="#f0f0f0")
image_label.grid(row=1, column=2, rowspan=6, padx=20, pady=10)

# Options : Gagner en alignant
gain_label = tk.Label(root, text="Gagner en alignant :", font=("Helvetica", 12), bg="#f0f0f0")
gain_label.grid(row=1, column=0, sticky="w", padx=20)

gain_frame = tk.Frame(root, bg="#f0f0f0")
gain_frame.grid(row=1, column=1, sticky="w")
gain_yes = tk.Button(gain_frame, text="Oui", font=("Helvetica", 12), bg="#ffffff", relief="flat", command=lambda: set_gain_choice(gain_yes, gain_no))
gain_yes.pack(side="left", padx=5, pady=5)
gain_no = tk.Button(gain_frame, text="Non", font=("Helvetica", 12), bg="#ffffff", relief="flat", command=lambda: set_gain_choice(gain_no, gain_yes))
gain_no.pack(side="left", padx=5, pady=5)

# Options : Difficulté
difficulty_label = tk.Label(root, text="Difficulté", font=("Helvetica", 12), bg="#f0f0f0")
difficulty_label.grid(row=2, column=0, sticky="w", padx=20, pady=5)

difficulty_combo = ttk.Combobox(root, values=["Facile", "Moyen", "Difficile"], state="readonly")
difficulty_combo.grid(row=2, column=1, sticky="w", padx=5, pady=5)
difficulty_combo.set("Facile")

# Options : Jetons à aligner
jeton_label = tk.Label(root, text="Jeton à aligner :", font=("Helvetica", 12), bg="#f0f0f0")
jeton_label.grid(row=3, column=0, sticky="w", padx=20, pady=5)

jeton_entry = tk.Entry(root, width=5)
jeton_entry.grid(row=3, column=1, sticky="w", padx=5, pady=5)

# Option : Dimension du plateau
plateau_label = tk.Label(root, text="Dimension du plateau :", font=("Helvetica", 12), bg="#f0f0f0")
plateau_label.grid(row=4, column=0, sticky="w", padx=20, pady=5)

uiLongueur_entry = tk.Entry(root, width=5)
uiLongueur_entry.grid(row=4, column=1, sticky="w", padx=5, pady=5)
plateau_x_label = tk.Label(root, text=" x ", font=("Helvetica", 12), bg="#f0f0f0")
plateau_x_label.grid(row=4, column=1, sticky="w", padx=45)
uiLargeur_entry = tk.Entry(root, width=5)
uiLargeur_entry.grid(row=4, column=1, sticky="w", padx=75, pady=5)

# Options : Type de jeu
type_label = tk.Label(root, text="Type de jeu :", font=("Helvetica", 12), bg="#f0f0f0")
type_label.grid(row=5, column=0, sticky="w", padx=20, pady=5)

type_frame = tk.Frame(root, bg="#f0f0f0")
type_frame.grid(row=5, column=1, sticky="w")

type_random = tk.Button(type_frame, text="Aléatoire", font=("Helvetica", 12), bg="#ffffff", relief="flat", command=lambda: aleatoire())
type_random.pack(side="left", padx=5)

def aleatoire():
    set_game_type(type_random, [type_pyramid, type_none])
    open_popup()

def open_popup():

    popup = Toplevel(root)
    popup.title("Aléatoire")

    # Dimensions de la fenêtre
    popup_width = 300
    popup_height = 180
    popup_x_cordinate = int((screen_width / 2) - (popup_width / 2))
    popup_y_cordinate = int((screen_height / 2) - (popup_height / 2))
    popup.geometry(f"{popup_width}x{popup_height}+{popup_x_cordinate}+{popup_y_cordinate}")

    popup.transient(root)
    popup.grab_set()
    popup.resizable(False, False)
    popup.configure(bg="#f0f0f0")

    # Contenu de la pop-up
    popup_label = tk.Label(popup, text="Combien de cases voulez-\nvous griser ?", font=("Helvetica", 12), bg="#f0f0f0")
    popup_label.pack(padx=10, pady=10)

    case_gris_entry = tk.Entry(popup, width=10)
    case_gris_entry.pack(padx=5, pady=5)

    def valider():
        global case_gris

        # Récupérer la valeur avant de fermer la fenêtre
        case_gris = case_gris_entry.get()

        case_gris = int(case_gris)
            

        popup.destroy()

    validate_button = tk.Button(popup, text="Valider", font=("Helvetica", 14), bg="#2196F3", fg="white", padx=20, pady=5, command=valider)
    validate_button.pack(pady=20)
 



    # La pop-up reste active jusqu'à ce qu'elle soit fermée
    popup.mainloop()


type_pyramid = tk.Button(type_frame, text="Pyramide", font=("Helvetica", 12), bg="#ffffff", relief="flat", command=lambda: set_game_type(type_pyramid, [type_random, type_none]))
type_pyramid.pack(side="left", padx=5)

type_none = tk.Button(type_frame, text="Aucune", font=("Helvetica", 12), bg="#ffffff", relief="flat", command=lambda: set_game_type(type_none, [type_random, type_pyramid]))
type_none.pack(side="left", padx=5)

# Bouton Jouer
play_button = tk.Button(root, text="Jouer", font=("Helvetica", 14), bg="#2196F3", fg="white", padx=20, pady=5, command=start_game)
play_button.grid(row=6, column=1, pady=20)

# Boucle principale
root.mainloop()
