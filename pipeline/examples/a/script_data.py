MERGE = [("Euro", "1992."), ("new", "kitchen."), ("champions", "of", "Europe!")]
LINES = [
    (1, "Is it possible to win the Euro… when you weren't even supposed to be there?", "Est-il possible de gagner l'Euro… alors qu'on ne devait même pas y être ?"),
    (2, "Euro {1992.|nineteen ninety-two.} Denmark finishes second in its group… and doesn't qualify.", "Euro 1992. Le Danemark finit deuxième de son groupe… et ne se qualifie pas."),
    (2, "Holiday time! The coach even plans to put in a new kitchen.", "C'est les vacances ! Le sélectionneur prévoit même de refaire sa cuisine."),
    (3, "But just days before kickoff, Yugoslavia is banned because of the war.", "Mais quelques jours avant le coup d'envoi, la Yougoslavie est exclue à cause de la guerre."),
    (3, "Denmark gets the call: pack your bags, you're in!", "Le Danemark reçoit l'appel : faites vos valises, vous êtes qualifiés !"),
    (4, "No preparation. Nobody believes in them. A draw with England, a loss to Sweden…", "Aucune préparation. Personne n'y croit. Nul contre l'Angleterre, défaite contre la Suède…"),
    (4, "then they beat France… and knock out the Netherlands on penalties!", "puis ils battent la France… et éliminent les Pays-Bas aux tirs au but !"),
    (5, "The final: against Germany, the world champions.", "La finale : contre l'Allemagne, championne du monde."),
    (5, "Two goals… zero conceded. Denmark are champions of Europe!", "Deux buts… zéro encaissé. Le Danemark est champion d'Europe !"),
    (6, "And the coach's kitchen? Finished by a professional decorator.", "Et la cuisine du sélectionneur ? Terminée par un décorateur professionnel."),
    (6, "Sometimes the best plans… are the ones you never made.", "Parfois, les meilleurs plans… sont ceux qu'on n'avait pas prévus."),
    (6, "Which story should we tell next?", "Quelle histoire on raconte ensuite ?"),
]

from follow import thanks_line
LINES.append(thanks_line(7))
