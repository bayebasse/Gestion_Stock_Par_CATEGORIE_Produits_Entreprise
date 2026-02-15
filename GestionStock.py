import mysql.connector
connection=mysql.connector.connect(
host="localhost",
user="root",
password="1234",
database="GestionInventaire"
)


from datetime import date
current_date=date.today()

if connection.is_connected():
    print("OK MR")

curseur=connection.cursor()

def Afficher_Categories():
    sql="select Nom_Categorie from Categories"
    curseur.execute(sql)
    resultat=curseur.fetchall()
    print("Voici Les Catégories Disponibles")
    print(resultat)
    
def Ajouter_Produit():
    Nom_produit=input("Entrez le nom du Produit: ")
    print("          ")
    print("Voici les Categories Disponibles , Choississez 1 : ")
    print("          ")
    sql="select Nom_Categorie from Categories"
    curseur.execute(sql)
    resultat=curseur.fetchall()
    print(resultat)
    print("             ")
    choix_catalogue=input("Entrez votre Choix de CATALOGUE: " )
    if choix_catalogue=="Informatique":
        Informatique.append(Nom_produit)
        prix=int(input("Entrez le prix du Produit : " ))
        sql="""insert into Produits(Prix_Produit,ID_Categorie,Date_Mouvement) 
                values(%s,%s,%s)"""
        curseur.execute(sql,(prix,1,current_date))
        connection.commit()
        sql="select count(*) from Produits where ID_Categorie=%s"
        curseur.execute(sql,(1,))
        quantite=curseur.fetchone()[0]
        connection.commit()
        sql="update Historiques set Quantité=%s"
        curseur.execute(sql,(quantite,))
        connection.commit()
        sql="insert into Historiques(Date,ID_CATEGORIE,Quantité,Type) values(%s,%s,%s,%s)"
        curseur.execute(sql,(current_date,1,quantite,'Entrée'))
        connection.commit()
        
        
    elif choix_catalogue=="Papeterie":
        Papeterie.append(Nom_produit)
        prix=int(input("Entrez le prix du Produit :  " ))
        sql="""insert into Produits(Prix_Produit,ID_Categorie,Date_Mouvement) 
                values(%s,%s,%s)""" 
        curseur.execute(sql,(prix,1,current_date))
        connection.commit()
        sql="select count(*) from Produits where ID_Categorie=%s"
        curseur.execute(sql,(2,))
        quantite=curseur.fetchone()[0]
        connection.commit()
        sql="update Historiques set Quantité=%s"
        curseur.execute(sql,(quantite,))
        connection.commit()
        sql="insert into Historiques(Date,ID_CATEGORIE,Quantité,Type) values(%s,%s,%s,%s)"
        curseur.execute(sql,(current_date,2,quantite,'Entrée'))
        connection.commit()

                

        curseur.execute(sql,(prix,2,current_date))
        connection.commit()
    elif choix_catalogue=="Mobilier":
        Mobilier.append(Nom_produit)
        prix=int(input("Entrez le prix du Produit : " ))
        sql="""insert into Produits(Prix_Produit,ID_Categorie,Date_Mouvement) 
                values(%s,%s,%s)"""
        curseur.execute(sql,(prix,3,current_date))
        connection.commit()
        sql="select count(*) from Produits where ID_Categorie=%s"
        curseur.execute(sql,(3,))
        quantite=curseur.fetchone()[0]
        connection.commit()
        sql="update Historiques set Quantité=%s"
        curseur.execute(sql,(quantite,))
        connection.commit()
        sql="insert into Historiques(Date,ID_CATEGORIE,Quantité,Type) values(%s,%s,%s,%s)"
        curseur.execute(sql,(current_date,3,quantite,'Entrée'))
        connection.commit()
        



    


while True:
    print("****** MENU ********")
    print("1 . Voir les Categories " )
    print("2. Ajouter un Produit " )
    print("9. Quitter :  ") 
    choix=input("Entrez votre choix : " )
    match choix:
        case "1":
            Afficher_Categories()
        case "2":
           Ajouter_Produit()
        case "9":
            print("Tu as quitté LE PROGRAMME" )
            break
        
        




