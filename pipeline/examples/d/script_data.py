MERGE = [("Fernando", "Alonso"), ("Nelson", "Piquet", "Jr."), ("Flavio", "Briatore"), ("Safety", "car!")]
LINES = [
    (1, "Is it possible to win a Formula 1 race… because your teammate crashed on purpose?", "Est-il possible de gagner un Grand Prix de F1… parce que ton coéquipier s'est crashé exprès ?"),
    (2, "Singapore, {2008.|two thousand eight.} The very first Formula 1 night race.", "Singapour, 2008. La toute première course de F1 de nuit."),
    (2, "Renault's Fernando Alonso starts fifteenth. Not great.", "Fernando Alonso, chez Renault, part quinzième. Pas génial."),
    (3, "He pits very early… and two laps later, his teammate Nelson {Piquet|Pee-kay} {Jr.|Junior} hits the wall.", "Il s'arrête très tôt au stand… et deux tours plus tard, son coéquipier Nelson Piquet Jr. tape le mur."),
    (3, "Safety car! The others have to pit… and Alonso moves to the front.", "Voiture de sécurité ! Les autres doivent s'arrêter… et Alonso passe devant."),
    (4, "He wins the race. Pure luck? Not exactly.", "Il gagne la course. Un coup de chance ? Pas vraiment."),
    (4, "A year later, {Piquet|Pee-kay} reveals the team asked him to crash on purpose!", "Un an plus tard, Piquet révèle que l'équipe lui a demandé de se crasher exprès !"),
    (5, "Team boss Flavio {Briatore|Bree-ah-toray} is banned for life… a ban later overturned in court.", "Le patron de l'équipe, Flavio Briatore, est banni à vie… une sanction annulée plus tard par la justice."),
    (5, "And Alonso? He has always said he knew nothing.", "Et Alonso ? Il a toujours dit qu'il ne savait rien."),
    (6, "Fans call it… Crashgate.", "Les fans l'appellent… le Crashgate."),
    (6, "In racing, the fastest way to win… isn't always the fair one.", "En course, le chemin le plus rapide vers la victoire… n'est pas toujours le plus juste."),
    (6, "Which story should we tell next?", "Quelle histoire on raconte ensuite ?"),
]

from follow import thanks_line
LINES.append(thanks_line(7))
