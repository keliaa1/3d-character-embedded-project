from ursina import *

app = Ursina()

Sky()
ground = Entity(model='plane', color=color.green, scale=50)

# Create a simple block-style character
character = Entity(position=(0, 1, 0))

# Body parts
body = Entity(parent=character, model='cube', color=color.azure, scale=(1, 2, 0.5), position=(0, 1, 0))
head = Entity(parent=character, model='sphere', color=color.yellow, scale=0.7, position=(0, 2.5, 0))

app.run()
