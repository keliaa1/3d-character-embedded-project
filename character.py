from ursina import *

app = Ursina()

# Ground and sky
Sky()
ground = Entity(model='plane', color=color.green, scale=50)

app.run()
