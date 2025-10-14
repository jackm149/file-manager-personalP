# File Manager Personal Project

from file import *
from folder import *
from directory import *
import time

def main():
    startup()
    
def startup():
    # Startup Animation
    intro = ["/ / / / / / / / / / / / / / / / / / / / / / ",
             "P y t h o n  F i l e  M a n a g e r  0 . 1 ",
             "/ / / / / / / / / / / / / / / / / / / / / / ",
             ]
    for index in range(len(intro)):
        for ch in intro[index]:
            print(ch, end = "", flush = True)
            time.sleep(0.025)
        print("")
    dots = [".", "..", "..."]
    for index in range(3):
        print("Finishing" + dots[index], end = "\r")
        time.sleep(0.78)
    print("               ") # Clear "Finishing + dots[i]"
    # ------------------
    
main()