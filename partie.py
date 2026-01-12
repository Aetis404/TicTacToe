import plateau as pl
class partie:
       def __init__(self,iNbrBonusBombe,iNbrBonusAnnuler,iNbrBonusIndice,Tplateau,bModeDeJeuAlignement,iNbrJetonNecessairePourGagner,TdifficulteIA,ppPileToutCoupJoue,bTourDuJoueurDeJouer):
              self.iNbrBonusBombe=iNbrBonusBombe
              self.iNbrBonusAnnuler=iNbrBonusAnnuler
              self.iNbrBonusIndice=iNbrBonusIndice
              self.Tplateau=Tplateau
              self.bModeDeJeuAlignement=bModeDeJeuAlignement
              self.iNbrJetonNecessairePourGagner=iNbrJetonNecessairePourGagner
              self.TdifficulteIA=TdifficulteIA
              self.ppPileToutCoupJoue=ppPileToutCoupJoue
              self.bTourDuJoueurDeJouer=bTourDuJoueurDeJouer

       def bVerifToutCoupJouer(self):
              bToutCoupJouer=True
              for ligne in range(self.Tplateau.iNbrLigne):
                     for colonne in range(self.Tplateau.iNbrColonne):
                            if(self.Tplateau.pGrille[ligne][colonne]==0):
                                   bToutCoupJouer=False

              return bToutCoupJouer
       def iVerifGagnant(self):
              

              for uiLigne in range(0,self.Tplateau.iNbrLigne):
                     for uiColonne in range(0,self.Tplateau.iNbrColonne-self.iNbrJetonNecessairePourGagner+1):
                            if(self.Tplateau.pGrille[uiLigne][uiColonne] >=1):
                                   bVerif=True
                                   for uiBoucle in range(1,self.iNbrJetonNecessairePourGagner):
                                          if(self.Tplateau.pGrille[uiLigne][uiColonne+uiBoucle]!=self.Tplateau.pGrille[uiLigne][uiColonne]):
                                                 bVerif=False
                                   if(bVerif==True):
                                          return self.Tplateau.pGrille[uiLigne][uiColonne]
              for uiLigne in range(0,self.Tplateau.iNbrLigne-self.iNbrJetonNecessairePourGagner+1):
                     for uiColonne in range(0,self.Tplateau.iNbrColonne):
                            if(self.Tplateau.pGrille[uiLigne][uiColonne] >=1):
                                   bVerif=True
                                   for uiBoucle in range(1,self.iNbrJetonNecessairePourGagner):
                                          if(self.Tplateau.pGrille[uiLigne+uiBoucle][uiColonne]!=self.Tplateau.pGrille[uiLigne][uiColonne]):
                                                 bVerif=False
                                   if(bVerif==True):
                                          return self.Tplateau.pGrille[uiLigne][uiColonne]
              
              

              for uiColonne in range(0,self.Tplateau.iNbrColonne - self.iNbrJetonNecessairePourGagner+1):
                     for uiLigne in range(0,self.Tplateau.iNbrLigne - self.iNbrJetonNecessairePourGagner+1):
                            if(self.Tplateau.pGrille[uiLigne][uiColonne] >=1):
                                   bVerif=True
                                   for uiBoucle in range(1,self.iNbrJetonNecessairePourGagner):
                                          if(self.Tplateau.pGrille[uiLigne+uiBoucle][uiColonne+uiBoucle]!=self.Tplateau.pGrille[uiLigne][uiColonne]):
                                                 bVerif=False
                                   if(bVerif==True):
                                          return self.Tplateau.pGrille[uiLigne][uiColonne]


              for uiLigne in range(self.iNbrJetonNecessairePourGagner - 1, self.Tplateau.iNbrLigne):
                     for uiColonne in range(0,self.Tplateau.iNbrColonne - self.iNbrJetonNecessairePourGagner+1):
                            if(self.Tplateau.pGrille[uiLigne][uiColonne] >=1):
                                   bVerif=True
                                   for uiBoucle in range(1,self.iNbrJetonNecessairePourGagner):
                                          if(self.Tplateau.pGrille[uiLigne-uiBoucle][uiColonne+uiBoucle]!=self.Tplateau.pGrille[uiLigne][uiColonne]):
                                                 bVerif=False
                                   if(bVerif==True):
                                          return self.Tplateau.pGrille[uiLigne][uiColonne]
              return 0

       def ptToutCoupDisponible(self):
              ptTtcoupDispo=[]
              
              for ligne in range(self.Tplateau.iNbrLigne):
                     for colonne in range(self.Tplateau.iNbrColonne):
                            if(self.Tplateau.pGrille[ligne][colonne]==0):
                                   ptTtcoupDispo.append((ligne,colonne))


              return ptTtcoupDispo
       
       def iVerifGagnantNonAllign(self):
              

              for uiLigne in range(0,self.Tplateau.iNbrLigne):
                     for uiColonne in range(0,self.Tplateau.iNbrColonne-self.iNbrJetonNecessairePourGagner+1):
                            if(self.Tplateau.pGrille[uiLigne][uiColonne] >=1):
                                   bVerif=False
                                   for uiBoucle in range(1,self.iNbrJetonNecessairePourGagner):
                                          if(self.Tplateau.pGrille[uiLigne][uiColonne+uiBoucle]==self.Tplateau.pGrille[uiLigne][uiColonne] or self.Tplateau.pGrille[uiLigne][uiColonne+uiBoucle]<1):
                                                 bVerif=True
                                   if(bVerif==False):
                                          return self.Tplateau.pGrille[uiLigne][uiColonne]
              for uiLigne in range(0,self.Tplateau.iNbrLigne-self.iNbrJetonNecessairePourGagner+1):
                     for uiColonne in range(0,self.Tplateau.iNbrColonne):
                            if(self.Tplateau.pGrille[uiLigne][uiColonne] >=1):
                                   bVerif=False
                                   for uiBoucle in range(1,self.iNbrJetonNecessairePourGagner):
                                          if(self.Tplateau.pGrille[uiLigne+uiBoucle][uiColonne]==self.Tplateau.pGrille[uiLigne][uiColonne]  or self.Tplateau.pGrille[uiLigne+uiBoucle][uiColonne]<1):
                                                 bVerif=True
                                   if(bVerif==False):
                                          return self.Tplateau.pGrille[uiLigne][uiColonne]
              
              

              for uiColonne in range(0,self.Tplateau.iNbrColonne - self.iNbrJetonNecessairePourGagner+1):
                     for uiLigne in range(0,self.Tplateau.iNbrLigne - self.iNbrJetonNecessairePourGagner+1):
                            if(self.Tplateau.pGrille[uiLigne][uiColonne] >=1):
                                   bVerif=False
                                   for uiBoucle in range(1,self.iNbrJetonNecessairePourGagner):
                                          if(self.Tplateau.pGrille[uiLigne+uiBoucle][uiColonne+uiBoucle]==self.Tplateau.pGrille[uiLigne][uiColonne]  or self.Tplateau.pGrille[uiLigne+uiBoucle][uiColonne+uiBoucle]<1):
                                                 bVerif=True
                                   if(bVerif==False):
                                          return self.Tplateau.pGrille[uiLigne][uiColonne]


              for uiLigne in range(self.iNbrJetonNecessairePourGagner - 1, self.Tplateau.iNbrLigne):
                     for uiColonne in range(0,self.Tplateau.iNbrColonne - self.iNbrJetonNecessairePourGagner+1):
                            if(self.Tplateau.pGrille[uiLigne][uiColonne] >=1):
                                   bVerif=False
                                   for uiBoucle in range(1,self.iNbrJetonNecessairePourGagner):
                                          if(self.Tplateau.pGrille[uiLigne-uiBoucle][uiColonne+uiBoucle]==self.Tplateau.pGrille[uiLigne][uiColonne]  or self.Tplateau.pGrille[uiLigne-uiBoucle][uiColonne+uiBoucle]<1):
                                                 bVerif=True
                                   if(bVerif==False):
                                          return self.Tplateau.pGrille[uiLigne][uiColonne]
              return 0