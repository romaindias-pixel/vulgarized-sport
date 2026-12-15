MERGE = [("Derek", "Redmond"), ("400", "meters."), ("his", "dad,", "Jim.")]
LINES = [
    (1, "Is it possible to finish an Olympic race last… and get a standing ovation from {65,000|sixty-five thousand} people?", "Est-il possible de finir une course olympique dernier… et d'être ovationné par 65 000 personnes ?"),
    (2, "Barcelona, {1992.|nineteen ninety-two.} British runner Derek Redmond is a medal hope in the {400|four hundred} meters.", "Barcelone, 1992. Le Britannique Derek Redmond espère une médaille sur 400 mètres."),
    (2, "After years of injuries and operations, this is his moment.", "Après des années de blessures et d'opérations, c'est son moment."),
    (3, "Semi-final. Bang! He starts fast…", "Demi-finale. Pan ! Il part vite…"),
    (3, "then, on the back straight… his hamstring tears.", "puis, dans la ligne opposée… sa cuisse lâche."),
    (3, "The others finish. Derek gets up… and hops on one leg.", "Les autres finissent. Derek se relève… et avance à cloche-pied."),
    (4, "Suddenly, a man pushes past security: it's his dad, Jim.", "Soudain, un homme force le passage : c'est son père, Jim."),
    (4, "He tells him: we started this together… and we're going to finish this together.", "Il lui dit : on a commencé ensemble… et on va finir ensemble."),
    (5, "Arm in arm, they finish the lap… and {65,000|sixty-five thousand} people stand up and cheer.", "Bras dessus, bras dessous, ils finissent le tour… et 65 000 personnes se lèvent pour les applaudir."),
    (5, "Officially: disqualified. In everyone's heart: a champion.", "Officiellement : disqualifié. Dans le cœur de tous : un champion."),
    (6, "Some races aren't won with speed… but with the people who never let you fall.", "Certaines courses ne se gagnent pas avec la vitesse… mais avec ceux qui ne te laissent jamais tomber."),
    (6, "Which story should we tell next?", "Quelle histoire on raconte ensuite ?"),
]

from follow import thanks_line
LINES.append(thanks_line(7))
