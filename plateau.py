import random
class TPlateau:
    def __init__(self,pGrille,iNbrLigne,iNbrColonne,bCaseGrise,iNbrCaseGrise,bCaseGrisePyramidal):
        self.pGrille=pGrille
        self.iNbrLigne=iNbrLigne
        self.iNbrColonne=iNbrColonne
        self.bCaseGrise=bCaseGrise
        self.iNbrCaseGrise=iNbrCaseGrise
        self.bCaseGrisePyramidal=bCaseGrisePyramidal




    def vInitPlateau(self):
        self.pGrille=[]
        for ligne in range(self.iNbrLigne):
            self.pGrille.append([])
            for colonne in range(self.iNbrColonne):
                self.pGrille[ligne].append(0)



    def vCaseGriseAleatoire(self):
        for index in range(self.iNbrCaseGrise):
            bVerificationPlacementCaseGrise=False
            while(bVerificationPlacementCaseGrise!=True):
                iNbrAleatLigne=random.randint(0,self.iNbrLigne-1)
                iNbrAleatColonne=random.randint(0,self.iNbrColonne-1)
                
                if(self.pGrille[iNbrAleatLigne][iNbrAleatColonne]!=-1):
                    self.pGrille[iNbrAleatLigne][iNbrAleatColonne]=-1
                    bVerificationPlacementCaseGrise=True
    def vCaseGrisePyramidal(self):
        for ligne in range(0,self.iNbrLigne):
            for colonne in range(ligne+1,self.iNbrColonne):
                self.pGrille[ligne][colonne]=-1
                self.pGrille[ligne][self.iNbrColonne-colonne-1]=-1



