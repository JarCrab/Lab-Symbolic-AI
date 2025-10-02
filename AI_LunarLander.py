# Lunar Lander: AI-controlled play

# Instructions:
#   Land the rocket on the platform within a distance of plus/minus 20, 
#   with a horizontal and vertical speed less than 20
#
# Controlling the rocket:
#    arrows  : Turn booster rockets on and off
#    r       : Restart game
#    q / ESC : Quit

# Automated simulation: run 385 times and print final fuel values
# Lunar Lander: AI-controlled play

# Instructions:
#   Land the rocket on the platform within a distance of plus/minus 20, 
#   with a horizontal and vertical speed less than 20
#
# Controlling the rocket:
#    arrows  : Turn booster rockets on and off
#    r       : Restart game
#    q / ESC : Quit
import numpy as np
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

        # --- AI logic ---
        #Y-speed tracking
        def find_target(speed, pos, acc):
            seconds = (speed - 19) / (acc)
            target = pos - (((speed - 19) / 2) * seconds)
            return target

        y_end = find_target(yspeed, y, 7.9)
        #Vertical boost logic
        if y < 200 and y_end < 0:
            boost = True
        elif y >= 200:
            boost = False
        #Horizontal movement control
        if x > 10:
            if xspeed > -5:
                right = True
                left = False
        elif x < -10:
            if xspeed < 5:
                left = True
                right = False
        else:
            left = False
            right = False
        #Predict future x-position
        seconds_left = 9
        if xspeed >= abs(15):
            seconds = (xspeed - 19) / (10)
            distance = (((xspeed - 15) / 2) * seconds) 
            x_end = x + (seconds_left-seconds) * xspeed + distance
        else:
            x_end = x + seconds_left * xspeed
        #Keep centered
        if -15 < x_end < 15:
            left = False
            right = False
        #Special correction when near ground
        if y < 35:
            if xspeed > 20:
                left = False
                right = True
            elif xspeed < -20:
                left = True
                right = False
        # --- End AI logic ---

    # After run ends, record final fuel
    fuel_results.append(env.rocket.fuel)
    env.close()

print("Fuel results for 385 runs:")
print(fuel_results)
    # END OF YOUR CODE

env.close()