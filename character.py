from ursina import *
import math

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

DirectionalLight(direction=(1, -1, -1))
camera.position = (0, 4, -10)
camera.rotation_x = 15

# Animation variables
angle = 0

def update():
    global angle
    speed = 5 * time.dt
    moving = False

    if held_keys['w']:
        character.z -= speed
        moving = True
    if held_keys['s']:
        character.z += speed
        moving = True
    if held_keys['a']:
        character.x -= speed
        moving = True
    if held_keys['d']:
        character.x += speed
        moving = True

    # Animate legs and arms when moving
    if moving:
        angle += 10 * time.dt * 60
        swing = math.sin(math.radians(angle)) * 40
        left_leg.rotation_x = swing
        right_leg.rotation_x = -swing
        left_arm.rotation_x = -swing / 2
        right_arm.rotation_x = swing / 2
    else:
        left_leg.rotation_x = right_leg.rotation_x = 0
        left_arm.rotation_x = right_arm.rotation_x = 0

app.run()
