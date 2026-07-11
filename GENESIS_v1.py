import math

xwd= input("Cliquez sur la touche [ B ] pour commencer le processus : ")
nom = input("Entrez votre nom s'il vous plaît : ")
print("Maintenant")
prenom = input("Entrez votre prénom  :  ")
print("")
print(
    f"Bonjour Mme/M {nom} {prenom} , je suis GENESIS v1.0 un programme qui a la capaciter de vous aider à calculer mais aussi à compter de 0 à 200 d'une façon originale . Mon créateur a aussi pensé à intégrer un petit jeu dans mon programme rien que pour vous !!!")
print("")
print("")
print(
    "Je suis la version GENESIS.1_collect et mon créateur est M.MBA-NGUEMA Paul Vianney , Étudiant en LICENCE 2 MATHÉMATIQUE-INFORMATIQUE à l'UNIVERSITÉ DES SCIENCES ET TECHNIQUES DE MASSUKU . ")
print("")
P = input(" Cliquez sur la touche [ A ] pour continuer les étapes :  ")
print("")
while True:
    try:
        age = float(input("Entrez votre age :   "))
        if age < 0:
            print("Erreur : l'âge ne peut pas être négatif")
        else:
            break
    except ValueError:
        print("Erreur : veuillez entrer un nombre valide")
print("Traitement.........")
print("")
print("Et bien , Mme / M.", nom, prenom, " j'ose espérer que vous vous sentez bien aujourd'hui .   ")
print("")
print("#Cliquez sur la touche [ H ] si vous vous sentez bien !")
print("#Cliquez sur la touche [ U ] si vous ne vous sentez pas bien !")
print("")
T = input("Alors vous avez choisit quelle touche parmi les deux ? :   ")
print("")
print("Okay je vois , ça va aller , Dieu est au control , je vais aussi prier pour vous !!! ")
print("")
print("Alors voulez-vous apprendre à compter de 0 à 200 de deux en deux ? ")
print("")
print("#Cliquez sur la touche [ D ] si vous voulez apprendre !")
print("#Cliquez sur la touche [ K ] si vous ne voulez pas apprendre  !")
print("")
print("Avant tout , je tiens à souligner qu'il est important pour l'Homme d'apprendre chaque jour ")
print("")
V = input("Alors vous avez choisit quelle touche parmis les deux ? :   ")
print("")
print("Super , voici comment on procède !")
print("")
for i in range(0, 202, 2):
    print(i)
print(f"Super Mme/M. {nom} {prenom} , vous vous ensortez bien jusqu'à présent ! ")
print("")
print("")
import time

print("Voulez vous maintenant apprendre à faire une table de multiplication ? :   ")
print("#Cliquez sur la touche [ W ] si vous voulez apprendre ! ")
print("#Cliquez sur la touche [ E ] si vous ne voulez pas paprendre ! ")
print("")
L = input("Alors vous avez choisit quelle touche parmis les deux ? :   ")
print("")
nombre = float(input("Entrez un nombre de votre choix :   "))
print("")
print(f"La table de multiplication de {nombre} est :   ")
print("")
for i in range(0, 21):
    table_de_multiplication = nombre * i
    print(nombre, "x", i, "=", table_de_multiplication)
    time.sleep(1)
print("")
print("On pouvait continuer mais je viens de vous donner un aperçu de la table de multiplication de ", nombre)
print("")
print("")
print("Voulez-vous maintenant apprendre à calculer la somme , le produit et la différence de deux nombres réels ???  ")
print("")
print("Cliquez sur la touche [ J ] si vous voulez  apprendre !")
print("Cliquez sur la touche [ F ] si vous ne voulez  pas apprendre")
print("")
X = input("Vous avez choisit quelle touche parmis les deux ? :  ")
print("")
print("")
print("C'est comme si c'était fait !!!")


def addition(a, b):
    print("#La somme :  ", a, "+", b, "=", a + b)


def Soustraction(a, b):
    print("#La différence :  ", a, "-", b, "=", a - b)


def Multiplication(a, b):
    print("#Le produit : ", a, "*", b, "=", a * b)


if __name__ == "__main__":
    a = float(input("Entrer un nombre de votre choix :  "))
    b = float(input("Entrer un autre nombre :  "))
    addition(a, b)
    Soustraction(a, b)
    Multiplication(a, b)
print("")
print("")
print("Maintenant voulez-vous jouer à un jeu de devinettes ?")
print("Cliquez sur la touche [ V ] si vous voulez jouer à ce jeu  ")
print("")
print("Cliquez sur la touche¨[ R ] si vous ne voulez pas jouer à ce jeu ")
R = input("Vous avez choisit quelle touche parmis les deux : ")
import random


def jeu_devinette():
    """jeu où l'utilisateur doit deviner un nombre """
    nombre_secret = random.randint(1, 100)
    tentative = 0

    while True:
        devine = int(input(" vas-y , devine le nombre que j'ai caché entre 1 et 100  :  "))
        print("Tu es presque !")
        tentative += 1

        if devine < nombre_secret:
            print(devine, " est trop petit !")
        elif devine > nombre_secret:
            print(devine, "est trop grand !")
        else:
            print(f" Bravo vous avez trouvé le nombre secret en {tentative} tentatives !")
            break


jeu_devinette()

print("")
print("")
print("")
print("J'èspere que vous avez appris quelque chose aujourd'hui M / Mme ", nom, prenom)
print("")
print("Sur ce , passez une agréable journée !!!")
print("GENESIS.1_Collect.../.../.../.../.../find")
