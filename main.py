import plateau as pl
import partie as pa
import action as ac
import minmax as mnmx


plateau=pl.TPlateau(None,3,3,True,3,False)

plateau.vInitPlateau()
partie=pa.partie(1,1,1,plateau,True,3,3,[],True)

partie.bVerifToutCoupJouer()
#plateau.vCaseGrisePyramidale()
#plateau.vCaseGriseAleatoire()

plat=partie.Tplateau.pGrille

condvict=3
ac.bJouerCoup(partie,2,0,1)
ac.bJouerCoup(partie,1,1,1)
ac.bJouerCoup(partie,0,2,1)

for i in plat:
    print(i,"\n")
b=partie.ptToutCoupDisponible()

print(b)
a=mnmx.meilleur_coup(partie)
print(a)

print("aa",partie.iVerifGagnant())

"""
for i in range(len(plat)):
    for j in range (len(plat[0])-condvict):
        print(plat[i][j],"a")
    print("\n")
"""







#print(partie.bVerifToutCoupJouer())
#ac.bBonusAnnulerCoup(partie)



#ac.bBonusBombe(partie,1,1)


