import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import random
A = sys.argv[sys.argv.index('--') + 1:]; OUT = A[0]; Q = '--final' not in A; WHOLE = '--whole' in A
ONLY = A[A.index('--only') + 1].split(',') if '--only' in A else None
start(1000 if Q else 2000, 800 if Q else 1600, 48 if Q else 320)
IN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'in/')
FONT = '/usr/share/fonts/TTF/DejaVuSansMono-Bold.ttf'
