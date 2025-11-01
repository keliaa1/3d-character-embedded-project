from ursina import *

app = Ursina()

Sky()
ground = Entity(model='plane', color=color.green, scale=50)

character = Entity(position=(0, 1, 0))
body = Entity(parent=character, model='cube', color=color.azure, scale=(1, 2, 0.5), position=(0, 1, 0))
head = Entity(parent=character, model='sphere', color=color.yellow, scale=0.7, position=(0, 2.5, 0))
left_arm = Entity(parent=character, model='cube', color=color.orange, scale=(0.3, 1.2, 0.3), position=(-0.8, 1.4, 0))
right_arm = Entity(parent=character, model='cube', color=color.orange, scale=(0.3, 1.2, 0.3), position=(0.8, 1.4, 0))
left_leg = Entity(parent=character, model='cube', color=color.red, scale=(0.4, 1.2, 0.4), position=(-0.3, 0, 0))
right_leg = Entity(parent=character, model='cube', color=color.red, scale=(0.4, 1.2, 0.4), position=(0.3, 0, 0))

# Lighting & camera
DirectionalLight(direction=(1, -1, -1))
camera.position = (0, 4, -10)
camera.rotation_x = 15

app.run()
