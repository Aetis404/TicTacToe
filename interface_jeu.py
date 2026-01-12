import tkinter as tk
from tkinter import Toplevel
import random
import partie as pa
import plateau as pl
import action as ac
import minmax as mimx
import time
class TicTacToeGame:
    def __init__(self,root,partie):
        self.root = root
        self.partie=partie
        self.rows = partie.Tplateau.iNbrLigne
        self.cols = partie.Tplateau.iNbrColonne
        self.align_to_win = partie.iNbrJetonNecessairePourGagner
        self.current_player = "Joueur"
        self.board = partie.Tplateau.pGrille
        
        # Nombre de charges restantes pour chaque bonus

        self.board_size = 550  # Taille fixe du plateau en pixels
        self.create_widgets()
        self.show_startup_popup()  # Affiche la pop-up de choix au démarrage

    def create_widgets(self):
        # Cadre principal (divise la fenêtre en gauche et droite)
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=False)

        # Cadre pour les infos et actions (gauche)
        self.info_frame = tk.Frame(self.main_frame, bg="white")
        self.info_frame.pack(side=tk.LEFT, padx=30, pady=20, fill=tk.BOTH)

        # Label : nombre de jetons à aligner
        if(self.partie.bModeDeJeuAlignement==True):
            self.align_label = tk.Label(self.info_frame, text=f"Le premier à aligner \n{self.align_to_win} jetons gagne", font=("Helvetica", 14), bg="white")
        else:
            self.align_label = tk.Label(self.info_frame, text=f"Le premier à ne pas aligner \n{self.align_to_win} jetons gagne", font=("Helvetica", 14), bg="white")

        
        self.align_label.pack(pady=10)

        # Label : joueur actuel
        self.turn_label = tk.Label(self.info_frame, text=f"C'est votre tour", font=("Helvetica", 16, "bold"), bg="white")
        self.turn_label.pack(pady=10)

        # Cadre pour les boutons (en bas de la section gauche)
        self.action_frame = tk.Frame(self.info_frame, bg="white")
        self.action_frame.pack(side=tk.BOTTOM, pady=20)

        # Boutons des actions
        undo_button = tk.Button(self.action_frame, text="⟲", font=("Arial", 22), command=self.undo_bonus)
        undo_button.grid(row=0, column=0, padx=10)

        hint_button = tk.Button(self.action_frame, text="💡", font=("Arial", 22), command=self.hint_bonus)
        hint_button.grid(row=0, column=1, padx=10)

        bonus_button = tk.Button(self.action_frame, text="💣", font=("Arial", 22), command=self.bomb_bonus)
        bonus_button.grid(row=0, column=2, padx=10)

        # Cadre pour le plateau de jeu (droite)
        self.board_frame = tk.Frame(self.main_frame, bg="light grey")
        self.board_frame.pack(side=tk.RIGHT, padx=30, pady=20, fill=tk.BOTH)

        # Plateau de jeu
        self.display_board()
    def vCoupIA(self):
        if(self.partie.bVerifToutCoupJouer()==False):

            if(self.partie.bModeDeJeuAlignement==True):
                #print("mode allign")
                coupIA=mimx.meilleur_coup(self.partie)
                ac.bJouerCoup(self.partie,coupIA[0],coupIA[1],2)
                self.update_button(coupIA[0], coupIA[1], "⚪", "red")  # IA en rouge
                self.current_player = "Joueur"
            else:
                #print("mode NO allign")
                coupIA=mimx.meilleur_coupNoAllign(self.partie)
                ac.bJouerCoup(self.partie,coupIA[0],coupIA[1],2)
                self.update_button(coupIA[0], coupIA[1], "⚪", "red")  # IA en rouge
                self.current_player = "Joueur"
            
    def gray_out_cell(self, row, col):

        button = self.board_frame.grid_slaves(row=row, column=col)[0]
        button.config(text="", bg="gray", state=tk.DISABLED)

    def display_board(self):
        for widget in self.board_frame.winfo_children():
            widget.destroy()  # Supprimer les anciens boutons

        cell_width = self.board_size // self.cols
        cell_height = self.board_size // self.rows

        for r in range(self.rows):
            for c in range(self.cols):
                button = tk.Button(self.board_frame, text="", width=cell_width // 10, height=cell_height // 20,
                                   command=lambda row=r, col=c: self.play_move(row, col))
                button.grid(row=r, column=c, padx=2, pady=2)
        for r in range(self.rows):
            for c in range(self.cols):
                if(self.board[r][c]==-1):
                    self.gray_out_cell(r,c)

    def play_move(self, row, col):
        
        if self.current_player == "Joueur":
            ac.bJouerCoup(self.partie,row,col,1)                  

            self.update_button(row, col, "⚫", "black")  # Joueur en noir
            self.current_player = "IA"
            if(self.partie.bModeDeJeuAlignement==True):
                gagnant=self.partie.iVerifGagnant()
            else:
                gagnant=self.partie.iVerifGagnantNonAllign()
            if(gagnant==False and self.partie.iVerifGagnant()<1):
                self.vCoupIA()







        if(self.partie.bVerifToutCoupJouer()==False):
            print("Tout les coups ne sont pas  jouées")
        else:
            print("TOUT COUP JOUE")
        
        if(self.partie.bModeDeJeuAlignement==True):
            gagnant=self.partie.iVerifGagnant()
            if(gagnant==0 and self.partie.bVerifToutCoupJouer()):
                print("PAS DE GAGNANT")
                self.show_popup( "EGALITE","EGALITE")

            elif(gagnant==1):
                self.show_popup( "Victoire, Le Joueur GAGNE","Victoire")

            elif(gagnant==2):
                self.show_popup( "DEFAITE, L'IA GAGNE","DEFAITE")

        else:
            gagnant=self.partie.iVerifGagnantNonAllign()
            if(gagnant==0 and self.partie.bVerifToutCoupJouer()):
                self.show_popup( "EGALITE","EGALITE")
            elif(gagnant==1):
                self.show_popup( "Victoire, Le Joueur GAGNE","Victoire")
            elif(gagnant==2):
                self.show_popup( "DEFAITE, L'IA GAGNE","DEFAITE")
        





        # Mise à jour de l'affichage
        self.turn_label.config(text=f"Tour actuel : {self.current_player}")

    def update_button(self, uiLargeur, uiLongueur, text, color):
        button = self.board_frame.grid_slaves(row=uiLargeur, column=uiLongueur)[0]
        button.config(text=text, fg=color, state=tk.DISABLED)
        for i in self.partie.Tplateau.pGrille:
            print(i,"\n") 
        
    def restaure_button(self, uiLargeur, uiLongueur, text, color):
        button = self.board_frame.grid_slaves(row=uiLargeur, column=uiLongueur)[0]
        button.config(text=text, fg=color, state=tk.NORMAL)
        for i in self.board:
            print(i,"\n") 


    def center_popup(self, popup, popup_width, popup_height):
        popup.resizable(False, False)
        popup.transient(self.root)  # Rendre la fenêtre modale
        popup.grab_set()  # Bloquer les interactions avec la fenêtre principale
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        popup_x_cordinate = int((screen_width / 2) - (popup_width / 2))
        popup_y_cordinate = int((screen_height / 2) - (popup_height / 2))
        popup.geometry(f"{popup_width}x{popup_height}+{popup_x_cordinate}+{popup_y_cordinate}")

    def show_startup_popup(self):
        # Créer une fenêtre modale
        popup = Toplevel(self.root)
        popup.title("Choix du premier joueur")
        self.center_popup(popup, 300, 150)
        popup.resizable(False, False)
        popup.transient(self.root)  # Rendre la fenêtre modale
        popup.grab_set()  # Bloquer les interactions avec la fenêtre principale

        # Titre
        label = tk.Label(popup, text="Qui commence ?", font=("Helvetica", 14, "bold"))
        label.pack(pady=10)

        # Options pour le choix
        button_frame = tk.Frame(popup)
        button_frame.pack(pady=10)

        def set_first_player(player):
            self.current_player = player
            if(self.current_player=="IA"):
                self.vCoupIA()
            self.turn_label.config(text=f"Tour actuel : {self.current_player}")
            popup.destroy()

        tk.Button(button_frame, text="Vous", font=("Helvetica", 12),
                  command=lambda: set_first_player("Joueur")).grid(row=0, column=0, padx=10)
        tk.Button(button_frame, text="IA", font=("Helvetica", 12),
                  command=lambda: set_first_player("IA")).grid(row=0, column=1, padx=10)
        tk.Button(button_frame, text="Aléatoire", font=("Helvetica", 12),
                  command=lambda: set_first_player("IA" if random.choice([True, False]) else "Joueur")).grid(row=0, column=2, padx=10)

        # Empêcher la fermeture de la fenêtre sans choix
        popup.protocol("WM_DELETE_WINDOW", lambda: None)

    def undo_bonus(self):
        # Création de la fenêtre pop-up
        popup = Toplevel(self.root)
        popup.title("Bonus Annuler")
        self.center_popup(popup, 400, 230)
        popup.resizable(False, False)

        # Titre
        title_label = tk.Label(popup, text="Bonus Annuler", font=("Helvetica", 16, "bold"))
        title_label.pack(pady=10)

        # Description
        description_label = tk.Label(popup, text="Vous permet de remonter une action lorsque vous venez de terminer votre tour.", font=("Helvetica", 12), wraplength=350, justify="center")
        description_label.pack(pady=5)

        # Charges restantes (en rouge)
        charge_label = tk.Label(popup, text=f"{self.partie.iNbrBonusAnnuler} charge(s) restante(s)", font=("Helvetica", 12), fg="red")
        charge_label.pack(pady=5)

        button_frame = tk.Frame(popup)
        button_frame.pack(pady=20)

        # Boutons Annuler et Utiliser
        cancel_button = tk.Button(button_frame,text="Annuler", font=("Helvetica", 12), width=10, command=popup.destroy)
        cancel_button.grid(row=0, column=0, padx=10)

        if self.partie.iNbrBonusAnnuler > 0:
            use_button = tk.Button(button_frame, text="Utiliser", font=("Helvetica", 12), width=10, command=lambda: self.apply_undo(popup, charge_label))
            use_button.grid(row=0, column=1, padx=10)

    def apply_undo(self, popup, charge_label):
        
          # Réduire les charges
        charge_label.config(text=f"{self.partie.iNbrBonusAnnuler} charge(s) restante(s)")
        dernier=self.partie.ppPileToutCoupJoue
        taille=len(dernier)
        if(taille>=2):
            self.restaure_button(dernier[taille-1][0],dernier[taille-1][1]," ","white")
            self.restaure_button(dernier[taille-2][0],dernier[taille-2][1]," ","white")
            ac.bBonusAnnulerCoup(self.partie)
            self.turn_label.config(text=f"Tour actuel : {self.partie.bTourDuJoueurDeJouer}")
            popup.destroy()

    def hint_bonus(self):
        # Création de la fenêtre pop-up
        popup = Toplevel(self.root)
        popup.title("Bonus Hint")
        self.center_popup(popup, 400, 230)
        popup.resizable(False, False)

        # Titre
        title_label = tk.Label(popup, text="Bonus Hint", font=("Helvetica", 16, "bold"))
        title_label.pack(pady=10)

        # Description
        description_label = tk.Label(popup, text="Vous permet d'avoir un indice sur le meilleur coup possible lors du tour.", font=("Helvetica", 12), wraplength=350, justify="center")
        description_label.pack(pady=5)

        # Charges restantes (en rouge)
        charge_label = tk.Label(popup, text=f"{self.partie.iNbrBonusIndice} charge(s) restante(s)", font=("Helvetica", 12), fg="red")
        charge_label.pack(pady=5)

        button_frame = tk.Frame(popup)
        button_frame.pack(pady=20)

        cancel_button = tk.Button(button_frame, text="Annuler", font=("Helvetica", 12), width=10, command=popup.destroy)
        cancel_button.grid(row=0, column=0, padx=10)

        if self.partie.iNbrBonusIndice > 0:
            use_button = tk.Button(button_frame, text="Utiliser", font=("Helvetica", 12), width=10, command=lambda: self.apply_hint(popup, charge_label))
            use_button.grid(row=0, column=1, padx=10)

    def apply_hint(self, popup, charge_label):
    
        self.show_popup("INDICE :\n Avoir un indice n'est pas amusant :)\n Donc pas d'indice ;)","PAS D'INDICE")

        # Réduire les charges
        self.partie.iNbrBonusIndice =0
        charge_label.config(text=f"{self.partie.iNbrBonusIndice} charge(s) restante(s)")

        popup.destroy()

    def bomb_bonus(self):
        # Création de la fenêtre pop-up
        popup = Toplevel(self.root)
        popup.title("Bonus Bombe")
        self.center_popup(popup, 400, 230)
        popup.resizable(False, False)

        # Titre
        title_label = tk.Label(popup, text="Bonus Bombe", font=("Helvetica", 16, "bold"))
        title_label.pack(pady=10)

        # Description
        description_label = tk.Label(popup, text="Vous permet de retirer tous les jetons d'une ligne ou d'une colonne choisie.", font=("Helvetica", 12), wraplength=350, justify="center")
        description_label.pack(pady=5)

        # Charges restantes (en rouge)
        charge_label = tk.Label(popup, text=f"{self.partie.iNbrBonusBombe} charge(s) restante(s)", font=("Helvetica", 12), fg="red")
        charge_label.pack(pady=5)

        button_frame = tk.Frame(popup)
        button_frame.pack(pady=20)

        cancel_button = tk.Button(button_frame, text="Annuler", font=("Helvetica", 12), width=10, command=popup.destroy)
        cancel_button.grid(row=0, column=0, padx=10)

        if self.partie.iNbrBonusBombe > 0:
            use_button = tk.Button(button_frame, text="Utiliser", font=("Helvetica", 12), width=10, command=lambda: self.apply_bomb(popup, charge_label))
            use_button.grid(row=0, column=1, padx=10)

    def apply_bomb(self, popup, charge_label):
        # Supprimer une ligne ou une colonne (par exemple, aléatoire)
        """--------------------------------------------------------------------------------------------------------------
                                                    fonction bonus_bomb à implémeter
           --------------------------------------------------------------------------------------------------------------"""

        # Réduire les charges
        ligne=self.rows//2
        colonne=self.cols//2
        ac.bBonusBombe(self.partie,ligne,colonne)
        self.restaure_button(ligne,colonne," ","white")
        self.restaure_button(ligne+1,colonne," ","white")
        self.restaure_button(ligne-1,colonne," ","white")
        self.restaure_button(ligne,colonne+1," ","white")
        self.restaure_button(ligne,colonne-1," ","white")

        
        self.partie.iNbrBonusBombe = 0
        charge_label.config(text=f"{self.partie.iNbrBonusBombe} charge(s) restante(s)")

        popup.destroy()


    def show_popup(self, message,titre):
        popup = Toplevel(self.root)
        popup.title(titre)
        self.center_popup(popup, 300, 150)
        popup_label = tk.Label(popup, text=message, font=("Helvetica", 12))
        popup_label.pack(pady=20)
        close_button = tk.Button(popup, text="Fermer", command=popup.destroy)
        close_button.pack(pady=10)


