import msvcrt
import time
import random

levels = ['common', 'uncommon', 'rare', 'legendary', 'godly']
weights = [50, 30, 15, 4, 1]
names = {
    'common': ['fluffy', 'mittens', 'whiskers', 'patches', 'socks'],
    'uncommon': ['shadow', 'ginger', 'smudge', 'tiger', 'mocha'],
    'rare': ['mystic', 'phantom', 'luna', 'storm', 'jade'],
    'legendary': ['thunder', 'nova', 'blaze', 'zenith', 'aurora'],
    'godly': ['celestial', 'eternal', 'divine', 'cosmic', 'infinity']
}
last_collect_time = 0
cooldown = 10
counts = {level: 0 for level in levels}
print("cat collector, made by bitetheapple")
print("press 'c' to collect a cat. 10 second cooldown.")

while True:
    if msvcrt.kbhit():
        key = msvcrt.getch().decode('utf-8').lower()
        if key == 'c':
            current_time = time.time()
            if current_time - last_collect_time >= cooldown:
                level = random.choices(levels, weights=weights)[0]
                name = random.choice(names[level])
                print(f"you have collected a {level} cat named {name}!")
                counts[level] += 1
                for lvl in levels:
                    print(f"{lvl}: {counts[lvl]}")
                last_collect_time = current_time
            else:
                remaining = cooldown - (current_time - last_collect_time)
                print(f"there is {remaining:.1f} seconds left on your cooldown!")
    time.sleep(0.1)