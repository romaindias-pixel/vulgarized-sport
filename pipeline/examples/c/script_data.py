MERGE = [("Vulgarized", "Sport"), ("John", "Isner"), ("Nicolas", "Mahut."), ("70", "to", "68!"), ("Court", "18…")]
LINES = [
    (1, "Is it possible for a single tennis match to last three days?", "Est-il possible qu'un seul match de tennis dure trois jours ?"),
    (2, "Wimbledon, {2010.|twenty ten.} First round: American John Isner against Frenchman Nicolas {Mahut.|Mah-hoo.}", "Wimbledon, 2010. Premier tour : l'Américain John Isner contre le Français Nicolas Mahut."),
    (2, "Day one: two sets each. It gets dark. Play stops.", "Jour 1 : deux sets partout. La nuit tombe. Le match s'arrête."),
    (3, "Day two: the fifth set never ends. Ten games, twenty… forty…", "Jour 2 : le cinquième set ne finit jamais. Dix jeux, vingt… quarante…"),
    (3, "At {47–47,|forty-seven all,} the scoreboard gives up… it was never programmed to count that high!", "À 47-47, le tableau d'affichage abandonne… il n'avait jamais été programmé pour compter si haut !"),
    (3, "Night falls again. Still no winner.", "La nuit tombe encore. Toujours pas de vainqueur."),
    (4, "Day three: {68–68…|sixty-eight all…} and Isner finally wins it, {70|seventy} to {68!|sixty-eight!}", "Jour 3 : 68-68… et Isner finit par l'emporter, 70 à 68 !"),
    (4, "Eleven hours and five minutes. {183|A hundred eighty-three} games. More than {100|a hundred} aces each.", "11 heures et 5 minutes. 183 jeux. Plus de 100 aces chacun."),
    (5, "The fifth set alone lasted longer than any full match ever played before.", "Le cinquième set à lui seul a duré plus longtemps que n'importe quel match complet avant lui."),
    (5, "Since then, Wimbledon has changed its rules: the final set now ends with a tie-break.", "Depuis, Wimbledon a changé ses règles : le dernier set se termine désormais par un tie-break."),
    (6, "And a plaque on Court {18…|eighteen…} remembers the match that never wanted to end.", "Et une plaque sur le court 18… rappelle le match qui ne voulait jamais finir."),
    (6, "Which story should we tell next?", "Quelle histoire on raconte ensuite ?"),
    (7, "Follow Vulgarized Sport on TikTok, Instagram and YouTube!", "Suis Vulgarized Sport sur TikTok, Instagram et YouTube !"),
]

from follow import thanks_line
LINES[-1] = thanks_line(7)
