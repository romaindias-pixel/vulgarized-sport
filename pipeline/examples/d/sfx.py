def engine(d=1.2, v=1.0, f0=180, f1=420):
    tt_ = tt(d); f = np.linspace(f0, f1, len(tt_)); ph = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sign(np.sin(ph)) * 0.6 + np.sin(2 * ph) * 0.3) * np.sin(np.pi * np.linspace(0, 1, len(tt_))) ** 0.7
    return lp(x, 2500) * v
for k in range(2, 7): put(sfx, B[k] - 0.18, whoosh(0.4, 0.3))
for i in range(3): put(sfx, 0.1 + i * 1.8, engine(1.4, 0.18, 200, 480))
put(sfx, w(0, "win"), ding(1568, 0.3)); put(sfx, w(0, "teammate") - 0.2, pop(600, 0.35))
put(sfx, w(0, "crashed") - 0.1, crash(0.5)); put(sfx, w(0, "purpose"), boing(200, 0.5, 0.4))
put(sfx, w(1, "singapore"), pop(600, 0.4)); put(sfx, w(1, "2008"), pop(800, 0.4)); put(sfx, w(1, "first"), tada(0.3))
for i in range(3): put(sfx, lstart(1) + 0.5 + i * 1.2, engine(1.3, 0.15, 220, 500))
put(sfx, lstart(2) - 0.1, whoosh(0.4, 0.3)); put(sfx, w(2, "fernando"), pop(650, 0.4)); put(sfx, w(2, "starts"), pop(800, 0.4))
put(sfx, w(2, "not"), wahwah(0.35))
put(sfx, lstart(3), pop(700, 0.35)); put(sfx, w(3, "pits") - 0.3, engine(1.0, 0.2, 400, 150)); put(sfx, w(3, "pits") + 0.8, pop(900, 0.4))
put(sfx, w(3, "two") + 0.3, beep(1200, 0.1, 0.3)); put(sfx, w(3, "two") + 0.6, beep(1200, 0.1, 0.3))
put(sfx, w(3, "nelson"), pop(600, 0.35)); put(sfx, w(3, "hits") - 0.4, engine(0.5, 0.2, 300, 500)); put(sfx, w(3, "hits"), crash(0.7))
put(sfx, w(4, "car"), alarm(0.25, 0.9)); put(sfx, w(4, "pit"), whoosh(0.6, 0.35))
for i in range(6): put(sfx, w(4, "pit") + 0.4 + i * 0.22, pop(500 + i * 90, 0.3))
put(sfx, w(4, "front"), tada(0.5))
put(sfx, w(5, "wins") - 0.1, ding(1568, 0.35)); put(sfx, w(5, "wins"), crowd(1.2, 0.4)); put(sfx, w(5, "pure"), pop(700, 0.4))
put(sfx, w(5, "luck") + 0.2, slide(300, 900, 0.4, 0.3)); put(sfx, w(5, "not"), stinger(0.35))
put(sfx, w(6, "year") - 0.15, whoosh(0.4, 0.3)); put(sfx, w(6, "year"), pop(700, 0.4)); put(sfx, w(6, "reveals"), pop(600, 0.45))
put(sfx, w(6, "purpose"), stamp(0.75))
put(sfx, w(7, "flavio"), pop(650, 0.4)); put(sfx, w(7, "banned"), stamp(0.75)); put(sfx, w(7, "overturned"), slide(400, 1200, 0.4, 0.3))
put(sfx, w(7, "court") - 0.05, thud(0.7, 0.4)); put(sfx, w(7, "court") + 0.05, ding(1320, 0.3))
put(sfx, w(8, "alonso") - 0.15, whoosh(0.4, 0.3))
for i in range(3): put(sfx, w(8, "alonso") + 0.05 + i * 0.12, pop(700 + i * 100, 0.3))
put(sfx, w(8, "knew") - 0.1, pop(800, 0.4))
put(sfx, lstart(9), pop(500, 0.4)); put(sfx, w(9, "crashgate") - 0.1, crash(0.55)); put(sfx, w(9, "crashgate"), stinger(0.35))
put(sfx, w(10, "fastest") - 0.1, pop(700, 0.4)); put(sfx, w(10, "fair") - 0.1, ding(1320, 0.35))
put(sfx, w(11, "which"), pop(700, 0.45)); put(sfx, w(11, "next"), ding(1760, 0.4))
DK_WIN = [(w(6, "purpose"), lend(8))]
YDIP = []
put(sfx, B[7] - 0.18, whoosh(0.4, 0.3)); put(sfx, B[7] + 0.05, pop(600, 0.4)); put(sfx, B[7] + 0.3, tada(0.3))
