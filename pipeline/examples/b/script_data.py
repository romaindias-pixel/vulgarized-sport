MERGE = [("Doug", "Collins"), ("USA", "50,"), ("USSR", "49!"), ("USSR", "51,"), ("USA", "50.")]
LINES = [
    (1, "Is it possible to replay the last three seconds of a final… three times?", "Est-il possible de rejouer les trois dernières secondes d'une finale… trois fois ?"),
    (2, "Munich, {1972.|nineteen seventy-two.} The USA has never lost an Olympic basketball game: {63|sixty-three} wins, zero losses.", "Munich, 1972. Les États-Unis n'ont jamais perdu un match de basket aux JO : 63 victoires, zéro défaite."),
    (2, "In the final, they face the Soviet Union.", "En finale, ils affrontent l'Union soviétique."),
    (3, "Three seconds left. Doug Collins makes two free throws: {USA|U S A} {50,|fifty,} {USSR|U S S R} {49!|forty-nine!}", "Plus que 3 secondes. Doug Collins marque deux lancers francs : USA 50, URSS 49 !"),
    (3, "The buzzer sounds. The Americans celebrate…", "Le buzzer retentit. Les Américains célèbrent…"),
    (3, "But wait! An official puts three seconds back on the clock. Again.", "Mais attendez ! Un officiel remet trois secondes au chrono. Encore."),
    (4, "Third try: a long pass, a layup… {USSR|U S S R} {51,|fifty-one,} {USA|U S A} {50.|fifty.}", "Troisième essai : une longue passe, un panier… URSS 51, USA 50."),
    (4, "The Americans protest. The appeal is rejected, three votes to two.", "Les Américains protestent. L'appel est rejeté, trois voix contre deux."),
    (5, "So the players refuse their silver medals. All twelve of them.", "Alors les joueurs refusent leurs médailles d'argent. Tous les douze."),
    (5, "Today, the medals still sit in a vault in Switzerland… and the captain even wrote in his will that his family can never accept his.", "Aujourd'hui, les médailles dorment toujours dans un coffre en Suisse… et le capitaine a même écrit dans son testament que sa famille ne pourra jamais accepter la sienne."),
    (6, "The only Olympic team in history to refuse its medals.", "La seule équipe olympique de l'histoire à avoir refusé ses médailles."),
    (6, "Which story should we tell next?", "Quelle histoire on raconte ensuite ?"),
]

from follow import thanks_line
LINES.append(thanks_line(7))
