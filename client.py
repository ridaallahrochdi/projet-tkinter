class Client :
    Nbre_client = 0
    def __init__(self,numero=0,nom="",pays="",ca=0.0):
        self.__numero = numero
        self.__nom = nom
        self.__pays = pays
        self.__ca= float(ca)
        Client.Nbre_client+=1
    def setNumero(self,numero):
        self.__numero = numero
    def getNumero(self):
        return self.__numero
    def setNom(self,nom):
        self.__nom = nom
    def getNom(self):
        return self.__nom
    def setPays(self,pays):
        self.__pays = pays
    def getPays(self):
        return self.__pays
    def setCa(self,ca):
        self.__ca = ca
    def getCa(self):
        return self.__ca
