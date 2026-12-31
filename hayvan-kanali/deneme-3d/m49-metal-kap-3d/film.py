"""Dili metal kaba yapışan yavru — bütün film. kullanım: film.py ÇIKTI "[kareler]" boy% örnek
Çizim takımı m48'den gelir (../m48-ususen-yavru-3d/film.py); sahneler bu klasördeki kurgu.py'de."""
import os
BU9=os.path.dirname(os.path.abspath(__file__));M8=os.path.join(BU9,'..','m48-ususen-yavru-3d')
kod=open(M8+'/film.py').read()
for a,b in [("BU=os.path.dirname(os.path.abspath(__file__))","BU=M8"),('for y_,x_,r_ in((.0,.33,.15),(.17,.27,.13),(-.17,.27,.13))','for y_,x_,r_ in()'),("exec(open(BU+'/kurgu.py').read())","")]:
    assert kod.count(a)==1,a;kod=kod.replace(a,b)
exec(kod)
exec(open(BU9+'/kurgu.py').read())
