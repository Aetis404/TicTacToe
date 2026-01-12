import math
import partie as pa


def iProfondeurMax(partie):
     if partie.TdifficulteIA=="Facile":
        return 1
     elif partie.TdifficulteIA=="Moyen":
        return 3
     elif partie.TdifficulteIA=="Difficile":
        return 7
def minimax(partie, profondeur, maximiser):
    




    if(profondeur==iProfondeurMax(partie)):
        iGagnant=partie.iVerifGagnant()
        bEgalite=partie.bVerifToutCoupJouer()
        if iGagnant==2:
            return 1 - profondeur
        elif iGagnant==1:
            return profondeur - 1
        elif bEgalite==True:
            return 0
        grille=partie.Tplateau.pGrille

        if maximiser:
            meilleur_score = -math.inf
            listeCoup=partie.ptToutCoupDisponible()
            for coup in listeCoup:
                    ligne=coup[0]
                    colonne=coup[1]
                    if grille[ligne][colonne] == 0:
                        grille[ligne][colonne] = 2
                        score = minimax(partie, profondeur+1, False)
                        grille[ligne][colonne] = 0
                        meilleur_score = max(meilleur_score, score)
            return meilleur_score
        else:
            meilleur_score = math.inf
            listeCoup=partie.ptToutCoupDisponible()
            for coup in listeCoup:
                    ligne=coup[0]
                    colonne=coup[1]
                    if grille[ligne][colonne] == 0:
                        grille[ligne][colonne] = 1
                        score = minimax(partie, profondeur+1, True)
                        grille[ligne][colonne] = 0
                        meilleur_score = min(meilleur_score, score)
            return meilleur_score
    return 0
def meilleur_coup(partie):
    meilleur_score = -math.inf
    coup = None
    grille=partie.Tplateau.pGrille
    listeCoup=partie.ptToutCoupDisponible()

    for lcoup in listeCoup:
            ligne=lcoup[0]
            colonne=lcoup[1]
            if grille[ligne][colonne] == 0:
                grille[ligne][colonne] = 2
                score = minimax(partie, 0, False)
                grille[ligne][colonne] = 0
                if score > meilleur_score:
                    meilleur_score = score
                    coup = (ligne, colonne)

    return coup

def minimaxNoAllign(partie, profondeur, maximiser):
    if(profondeur==iProfondeurMax(partie)):
        iGagnant=partie.iVerifGagnantNonAllign()
        bEgalite=partie.bVerifToutCoupJouer()
        if iGagnant==2:
            return 1 - profondeur
        elif iGagnant==1:
            return profondeur - 1
        elif bEgalite==True:
            return 0
        grille=partie.Tplateau.pGrille

        if maximiser:
            meilleur_score = -math.inf
            listeCoup=partie.ptToutCoupDisponible()
            for coup in listeCoup:
                    ligne=coup[0]
                    colonne=coup[1]
                    if grille[ligne][colonne] == 0:
                        grille[ligne][colonne] = 2
                        score = minimaxNoAllign(partie, profondeur+1, False)
                        grille[ligne][colonne] = 0
                        meilleur_score = max(meilleur_score, score)
            return meilleur_score
        else:
            meilleur_score = math.inf
            listeCoup=partie.ptToutCoupDisponible()
            for coup in listeCoup:
                    ligne=coup[0]
                    colonne=coup[1]
                    if grille[ligne][colonne] == 0:
                        grille[ligne][colonne] = 1
                        score = minimaxNoAllign(partie, profondeur+1, True)
                        grille[ligne][colonne] = 0
                        meilleur_score = min(meilleur_score, score)
            return meilleur_score
    return 0    
def meilleur_coupNoAllign(partie):
    meilleur_score = -math.inf
    coup = None
    grille=partie.Tplateau.pGrille
    listeCoup=partie.ptToutCoupDisponible()

    for lcoup in listeCoup:
            ligne=lcoup[0]
            colonne=lcoup[1]
            if grille[ligne][colonne] == 0:
                grille[ligne][colonne] = 2
                score = minimaxNoAllign(partie, 0, False)
                grille[ligne][colonne] = 0
                if score > meilleur_score:
                    meilleur_score = score
                    coup = (ligne, colonne)

    return coup