# Simule les appels Pyxel sans ouvrir de fenêtre.
import types


def fake_pyxel():
    p = types.ModuleType("pyxel")
    p.pressed = set()
    p.calls = []
    for key in ("ESCAPE", "R", "C", "RETURN", "SPACE", "UP", "DOWN", "LEFT", "RIGHT"):
        setattr(p, "KEY_" + key, key)
    p.btnp = lambda key: key in p.pressed
    p.quit = lambda: p.calls.append(("quit", ()))
    def record(name, n):
        def fn(*args):
            if len(args) != n:
                raise AssertionError((name, args))
            p.calls.append((name, args))
        return fn
    for name, n in [("cls",1),("rect",5),("rectb",5),("circ",4),("circb",4),("line",5),("text",4),("pset",3)]:
        setattr(p, name, record(name, n))
    p.init = lambda w,h,**kw: p.calls.append(("init",(w,h,kw)))
    def run(update, draw):
        update()
        draw()
    p.run = run
    return p
