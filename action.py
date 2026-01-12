import partie as pa


def bJouerCoup(partie,iLigneJouer,iColonneJouer,iNumJoueur):
    if partie.Tplateau.pGrille[iLigneJouer][iColonneJouer]==0:
        partie.Tplateau.pGrille[iLigneJouer][iColonneJouer]=iNumJoueur
        partie.ppPileToutCoupJoue.append((iLigneJouer,iColonneJouer))

        if(iNumJoueur==1):
            partie.bTourDuJoueurDeJouer=False
        else:
            partie.bTourDuJoueurDeJouer=True
        
        return True
    else:
        return False
    
def bBonusAnnulerCoup(partie):
    print(partie.iNbrBonusAnnuler)
    if(len(partie.ppPileToutCoupJoue)>=2 and partie.iNbrBonusAnnuler!=0):
        tDernier=partie.ppPileToutCoupJoue.pop()
        partie.Tplateau.pGrille[tDernier[0]][tDernier[1]]=0
        tDernier=partie.ppPileToutCoupJoue.pop()
        partie.Tplateau.pGrille[tDernier[0]][tDernier[1]]=0
        partie.iNbrBonusAnnuler=0
    return True


def bBonusBombe(partie,iColonneBombe,iLigneBombe):

    
    partie.Tplateau.pGrille[iLigneBombe][iColonneBombe]=0

    partie.Tplateau.pGrille[iLigneBombe-1][iColonneBombe]=0
    partie.Tplateau.pGrille[iLigneBombe+1][iColonneBombe]=0

    partie.Tplateau.pGrille[iLigneBombe][iColonneBombe+1]=0
    partie.Tplateau.pGrille[iLigneBombe][iColonneBombe-1]=0

    partie.iNbrBonusBombe=0
    return True