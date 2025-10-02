# Lunar Lander: Manual play

# Instructions:
#   Land the rocket on the platform within a distance of plus/minus 20, 
#   with a horizontal and vertical speed less than 20
#
# Controlling the rocket:
#    arrows  : Turn booster rockets on and off
#    r       : Restart game
#    q / ESC : Quit


import pygame
from LunarLander import LunarLander
num_runs = 385
fuel_results = []

for run in range(num_runs):
    env = LunarLander()
    env.reset()
    boost = False
    left = False
    right = False
    done = False
    while not done:
        (x, y, xspeed, yspeed), reward, done = env.step((boost, left, right))

        # Implement AI
        if yspeed > 10:
            boost = True
        if yspeed < 5:
            boost = False
        if y > 200:
            boost = False
        if y < 10 and abs(x)>20:
            boost = True
        if x > 10 or xspeed > 10:
            right = True
        if x < -10 or xspeed < -10:
            left = True
        if left and right:
            left = right = False     
        if abs(x)<15 and abs(xspeed)<=1:
            left = right = False
        # END OF AI logic
#    # Optimal control
#    boost =  y - yspeed**2/30 < 0
#    left, right = x < 0, x > 0
#    if xspeed < 0 and x - xspeed**2/40 < 0:
#        left, right = True, False
#    if xspeed > 0 and x + xspeed**2/40 > 0:
#        left, right = False, True
#    if abs(x)<10 and abs(xspeed)<2:
#        left, right = False, False

    # END OF YOUR CODE
    # After run ends, record final fuel as integer
    fuel_results.append(env.rocket.fuel)
    env.close()

print("Fuel results for 385 runs:")
print(fuel_results)