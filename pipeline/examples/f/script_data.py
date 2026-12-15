MERGE = [("Diego", "Maradona,"), ("fifteen", "months."), ("Vulgarized", "Sport")]
LINES = [
    (1, "Is it possible that the best player on the planet… got kicked out of a World Cup for doping?", "Est-il possible que le meilleur joueur de la planète… se soit fait virer d'une Coupe du monde pour dopage ?"),
    (1, "{Z,|Zee,} you asked for football's biggest doping scandal. Here it is.", "Z, tu nous as demandé le plus gros scandale de dopage du foot. Le voici."),
    (2, "USA, {1994.|nineteen ninety-four.} Diego Maradona, Argentina's captain, is back at the World Cup.", "États-Unis, 1994. Diego Maradona, capitaine de l'Argentine, revient en Coupe du monde."),
    (2, "Against Greece, he scores… and screams right into the camera!", "Contre la Grèce, il marque… et hurle face caméra !"),
    (3, "Next game: Argentina beats Nigeria. Then… a nurse comes to take him by the hand.", "Match suivant : l'Argentine bat le Nigeria. Puis… une infirmière vient le chercher par la main."),
    (3, "Destination: a random doping test.", "Direction : un contrôle antidopage surprise."),
    (4, "Result: positive! Five different forms of ephedrine, a banned stimulant.", "Résultat : positif ! Cinq formes d'éphédrine, un stimulant interdit."),
    (4, "Maradona blames an energy drink…", "Maradona accuse une boisson énergisante…"),
    (4, "Too late. He's sent home… and banned for fifteen months.", "Trop tard. Il est renvoyé chez lui… et suspendu 15 mois."),
    (5, "Without him, Argentina is knocked out by Romania.", "Sans lui, l'Argentine se fait éliminer par la Roumanie."),
    (5, "His famous words: they cut off my legs.", "Sa phrase culte : « ils m'ont coupé les jambes »."),
    (5, "It was his last game ever for Argentina.", "Ce fut son tout dernier match avec l'Argentine."),
    (6, "Thanks for the question, {Z!|Zee!} Got another one? Drop it in the comments!", "Merci pour la question, Z ! T'en as une autre ? Laisse-la en commentaire !"),
    (7, "Follow Vulgarized Sport on TikTok, Instagram and YouTube!", "Suis Vulgarized Sport sur TikTok, Instagram et YouTube !"),
]

from follow import thanks_line
LINES[-1] = thanks_line(7)
