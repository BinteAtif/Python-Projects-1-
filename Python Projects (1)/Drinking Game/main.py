"""
Juice Simulator — Full-featured Pygame app

Features:
- On-screen GUI for selecting fruit, sugar, ice, glass size
- Animated pouring from a pitcher
- 3D tilt effect (skew + shading)
- Blender machine that blends fruits into new color + foam/bubbles
- Sound effects generated programmatically (uses numpy if available)
- Keyboard tilt fallback (left/right) and optional placeholder for phone gyroscope
- No laptop vibrations (per your request)

Controls:
- Use mouse to pick options and press START
- In simulator: LEFT/RIGHT to tilt, P to pour, B to toggle blender, R to reset
- ESC to quit
"""

import pygame
import sys
import math
import random
from collections import namedtuple

# Optional numpy for better/realistic sound generation
try:
    import numpy as np
    HAS_NUMPY = True
except Exception:
    HAS_NUMPY = False

pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
WIDTH, HEIGHT = 600, 820
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Juice Simulator — Full Edition")
clock = pygame.time.Clock()

# ---------- UI helpers ----------
FONT = pygame.font.SysFont(None, 26)
BIGFONT = pygame.font.SysFont(None, 36)
Label = namedtuple("Label", ["text", "rect", "surf"])

def text_surface(text, size=26, color=(255,255,255)):
    font = pygame.font.SysFont(None, size)
    return font.render(text, True, color)

class Button:
    def __init__(self, x, y, w, h, text, base=(70,70,70), hover=(110,110,110), fg=(255,255,255)):
        self.rect = pygame.Rect(x,y,w,h)
        self.text = text
        self.base = base
        self.hover = hover
        self.fg = fg
        self.font = pygame.font.SysFont(None, 22)
    def draw(self, surf):
        mpos = pygame.mouse.get_pos()
        col = self.hover if self.rect.collidepoint(mpos) else self.base
        pygame.draw.rect(surf, col, self.rect, border_radius=10)
        txt = self.font.render(self.text, True, self.fg)
        surf.blit(txt, (self.rect.x + (self.rect.w - txt.get_width())/2,
                        self.rect.y + (self.rect.h - txt.get_height())/2))
    def is_clicked(self):
        return self.rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]

# ---------- Options and assets ----------
FRUITS = ["Orange", "Apple", "Grape", "Strawberry", "Mango", "Blueberry"]
FRUIT_COLORS = {
    "Orange": (255,150,0),
    "Apple": (160,240,60),
    "Grape": (150,30,190),
    "Strawberry": (255,70,120),
    "Mango": (255,200,30),
    "Blueberry": (40,70,255)
}
SUGAR_LEVELS = ["No Sugar","Low","Medium","High"]
ICE_LEVELS = ["No Ice","Small","Medium","Lots"]
GLASS_SIZES = ["Small","Medium","Big"]

# Buttons layout
fruit_buttons = []
for i, f in enumerate(FRUITS):
    x = 40 + (i%3)*183
    y = 70 + (i//3)*60
    fruit_buttons.append(Button(x,y,170,44,f))

sugar_buttons = [Button(40 + i*140, 230, 130, 40, s) for i,s in enumerate(SUGAR_LEVELS)]
ice_buttons = [Button(40 + i*140, 290, 130, 40, s) for i,s in enumerate(ICE_LEVELS)]
glass_buttons = [Button(80 + i*160, 360, 140, 44, s) for i,s in enumerate(GLASS_SIZES)]

start_button = Button(200, 430, 200, 60, "START", base=(10,140,10), hover=(20,200,20))
pour_button = Button(420, 680, 150, 50, "POUR (P)", base=(80,40,160), hover=(120,70,200))
blender_button = Button(420, 740, 150, 50, "BLENDER (B)", base=(160,60,20), hover=(200,90,30))
reset_button = Button(40, 740, 150, 50, "RESET (R)", base=(140,20,20), hover=(200,30,30))

# ---------- Sound generation ----------
def make_tone(freq=440, duration_ms=150, volume=0.2):
    """Return a pygame Sound of a simple sine tone. Requires numpy for best result.
       If numpy's missing, fallback to a very short beep using pygame's built-in beep-style generation.
    """
    if HAS_NUMPY:
        framerate = 44100
        t = np.linspace(0, duration_ms/1000.0, int(framerate * duration_ms/1000.0), False)
        wave = 0.5 * np.sin(2 * np.pi * freq * t)
        stereo = np.column_stack([wave, wave])  # 2-channel
        audio = np.int16(stereo * 32767 * volume)
        sound = pygame.sndarray.make_sound(audio.copy())
        return sound
    else:
        # fallback short click: generate small array with random
        arr = pygame.sndarray.array(pygame.mixer.Sound(buffer=b'\x00'*100))
        return pygame.mixer.Sound(buffer=b'\x00'*100)

# Pre-generate sounds
SOUND_POUR = make_tone(600, 500, 0.12)
SOUND_BLEND = make_tone(120, 900, 0.12)
SOUND_CLICK = make_tone(900, 100, 0.08)
SOUND_BUBBLE = make_tone(1000, 50, 0.04)

# ---------- Simulation state ----------
selected_fruit = None
selected_sugar = None
selected_ice = None
selected_glass = None

MENU = True
RUNNING = True

# Glass geometry
GLASS_LEFT = 170
GLASS_TOP_DEFAULT = 200
glass_height_map = {"Small": 220, "Medium": 300, "Big": 380}
glass_height = glass_height_map["Medium"]
GLASS_WIDTH = 260

tilt_angle = 0.0  # degrees, negative = left tilt
juice_level = 0.0  # pixels height of liquid inside glass (0..glass_height)
pouring = False
pour_progress = 0.0  # animation timer for pouring
pour_rate = 220.0  # pixels per second maximum fill during pour animation

blender_on = False
blender_timer = 0.0
blended_color = None
bubbles = []  # list of bubble dicts for foam animation

# helper to blend colors
def blend_colors(colors):
    if not colors:
        return (200,200,200)
    r = sum(c[0] for c in colors) / len(colors)
    g = sum(c[1] for c in colors) / len(colors)
    b = sum(c[2] for c in colors) / len(colors)
    return (int(r), int(g), int(b))

# Create pitcher animation points
def draw_pitcher(surf, x, y, scale=1.0, pouring=False, angle=0):
    # Simple stylized pitcher on the left that pours when requested
    base_col = (200,200,220)
    pygame.draw.ellipse(surf, base_col, (x, y, int(90*scale), int(60*scale)))
    pygame.draw.rect(surf, base_col, (x+20, y+20, int(50*scale), int(80*scale)))
    pygame.draw.ellipse(surf, base_col, (x+18, y+80, int(54*scale), int(20*scale)))
    # handle
    pygame.draw.arc(surf, base_col, (x-10, y+20, 40, 70), math.radians(-60), math.radians(60), 8)
    # spout
    pygame.draw.polygon(surf, base_col, [(x+90*scale, y+10),(x+110*scale, y+22),(x+90*scale, y+30)])
    if pouring:
        # a little animated stream
        for s in range(5):
            ox = int(x+110*scale - s*5 + math.sin(pygame.time.get_ticks()/200 + s) * 3)
            oy = int(y+25 + s*8 + math.cos(pygame.time.get_ticks()/140 + s) * 2)
            pygame.draw.circle(surf, (250,200,80), (ox,oy), int(6*scale))

# ---------- Visual helpers ----------
def draw_glass(surface, x, top, height, skew=0.0):
    """draw glass outline with a simple 3D-ish effect. skew moves top left/right for tilt."""
    left = x
    right = x + GLASS_WIDTH
    top_left = (left + skew, top)
    top_right = (right + skew, top)
    bottom_left = (left, top + height)
    bottom_right = (right, top + height)

    # outer
    pygame.draw.polygon(surface, (230,230,230), [top_left, top_right, bottom_right, bottom_left], 5)
    # slight glass shading
    shade = pygame.Surface((GLASS_WIDTH, height), pygame.SRCALPHA)
    for i in range(height):
        alpha = int(40 * (1 - i/height))
        pygame.draw.line(shade, (255,255,255,alpha), (0,i), (GLASS_WIDTH,i))
    surface.blit(shade, (left + skew, top))

def draw_liquid(surface, x, top, height, level, color, angle):
    """Draw skewed liquid polygon simulating tilt. level = 0..height"""
    left = x
    right = x + GLASS_WIDTH
    bottom = top + height
    # skew based on angle
    skew = angle * 1.6  # pixels
    # top surface of liquid
    lvl = max(0, min(level, height))
    # tilt shift: left top moves down if tilt right, etc
    left_top = (left + skew * 0.5, bottom - lvl + angle * 1.2)
    right_top = (right + skew * 0.5, bottom - lvl - angle * 1.2)
    poly = [left_top, right_top, (right, bottom), (left, bottom)]
    # gradient-ish fill by drawing multiple horizontal strips
    mask = pygame.Surface((GLASS_WIDTH, height+4), pygame.SRCALPHA)
    # create slightly darker bottom
    for i in range(int(lvl)):
        t = i / max(1, lvl)
        # blend toward slightly darker shade near bottom
        r = int(color[0] * (1 - 0.12 * t))
        g = int(color[1] * (1 - 0.12 * t))
        b = int(color[2] * (1 - 0.12 * t))
        pygame.draw.line(mask, (r,g,b,255), (0, height - i), (GLASS_WIDTH, height - i))
    # rotate/skew mask onto surface using polygon clip
    surf_clip = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    surf_clip.blit(mask, (left, top))
    # dark overlay to add depth when tilted
    overlay = pygame.Surface((GLASS_WIDTH, height), pygame.SRCALPHA)
    overlay.fill((0,0,0,0))
    # mask to polygon
    pygame.draw.polygon(surf_clip, (0,0,0,0), poly)
    # draw polygon for liquid
    pygame.draw.polygon(surface, (0,0,0,0), poly)  # no-op to ensure layering
    pygame.draw.polygon(surface, color, poly)
    # add a semi-transparent sheen for 3D effect
    sheen = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    sheen_poly = [
        (left + GLASS_WIDTH*0.1 + skew*0.2, top + int(height*0.1)),
        (left + GLASS_WIDTH*0.5 + skew*0.2, top + int(height*0.05)),
        (left + GLASS_WIDTH*0.9 + skew*0.2, top + int(height*0.1))
    ]
    pygame.draw.polygon(sheen, (255,255,255,40), sheen_poly)
    surface.blit(sheen, (0,0))
    # finally draw polygon border over liquid
    pygame.draw.polygon(surface, (0,0,0,40), poly, 1)

def spawn_bubble(x, y, max_r=12):
    return {"x": x, "y": y, "r": random.randint(4,max_r), "vy": -random.uniform(10,30), "life": random.uniform(1.2,2.4)}

def update_bubbles(dt):
    for b in bubbles[:]:
        b["y"] += b["vy"] * dt
        b["r"] *= (1 - dt*0.08)
        b["life"] -= dt
        if b["life"] <= 0 or b["r"] <= 1:
            bubbles.remove(b)

def draw_bubbles(surf):
    for b in bubbles:
        alpha = int(200 * max(0.1, min(1.0, b["life"])))
        c = (255,255,255, alpha)
        s = pygame.Surface((int(b["r"]*2)+2,int(b["r"]*2)+2), pygame.SRCALPHA)
        pygame.draw.circle(s, c, (int(b["r"])+1,int(b["r"])+1), int(b["r"]))
        surf.blit(s, (b["x"]-b["r"], b["y"]-b["r"]))

# ---------- Pouring animation ----------
def start_pour():
    global pouring, pour_progress
    pouring = True
    pour_progress = 0.0
    try:
        SOUND_POUR.play()
    except:
        pass

def update_pour(dt):
    global pouring, pour_progress, juice_level
    if not pouring:
        return
    pour_progress += dt
    # add liquid gradually; use pour_rate pixels/sec
    add = pour_rate * dt
    juice_level = min(glass_height, juice_level + add)
    # stop after full or after some duration
    if juice_level >= glass_height - 6 or pour_progress > 4.0:
        pouring = False

# ---------- Blender ----------
def toggle_blender():
    global blender_on, blender_timer, blended_color, SOUND_BLEND
    blender_on = not blender_on
    blender_timer = 0.0
    if blender_on:
        try:
            SOUND_BLEND.play(-1)  # loop
        except:
            pass
    else:
        try:
            SOUND_BLEND.stop()
        except:
            pass

def update_blender(dt):
    global blender_timer, blended_color, bubbles, juice_level
    if blender_on:
        blender_timer += dt
        # spawn bubbles while blending
        for _ in range(3):
            bx = GLASS_LEFT + GLASS_WIDTH * random.uniform(0.2,0.8)
            by = GLASS_TOP + glass_height - random.uniform(10,30)
            bubbles.append(spawn_bubble(bx, by, max_r=18))
        # after 1.5s of blending, we mix fruit colors and adjust juice color
        if blender_timer > 1.2:
            # combine selected fruit color + random extras for realistic blend
            chosen = []
            if selected_fruit:
                chosen.append(FRUIT_COLORS[selected_fruit])
            # optionally add small amount of other fruit colors to show mixed
            for _ in range(2):
                chosen.append(random.choice(list(FRUIT_COLORS.values())))
            blended_color = blend_colors(chosen)
            # make juice color uniform and a bit frothy
            # also slightly lower juice a bit to simulate froth overflow
            juice_level = min(glass_height, juice_level)
    else:
        # decay bubbles slowly when blender off
        pass

# ---------- Reset ----------
def reset_sim():
    global selected_fruit, selected_sugar, selected_ice, selected_glass
    global MENU, tilt_angle, juice_level, pouring, pour_progress, blender_on, blender_timer, blended_color, bubbles
    selected_fruit = None
    selected_sugar = None
    selected_ice = None
    selected_glass = None
    MENU = True
    tilt_angle = 0.0
    juice_level = 0.0
    pouring = False
    pour_progress = 0.0
    blender_on = False
    blender_timer = 0.0
    blended_color = None
    bubbles.clear()

# ---------- Main loop ----------
last_time = pygame.time.get_ticks() / 1000.0

while RUNNING:
    now = pygame.time.get_ticks() / 1000.0
    dt = now - last_time
    last_time = now

    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            RUNNING = False
        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE:
                RUNNING = False
            if not MENU:
                if ev.key == pygame.K_p:  # pour
                    start_pour()
                if ev.key == pygame.K_b:  # blender
                    toggle_blender()
                if ev.key == pygame.K_r:
                    reset_sim()
            else:
                if ev.key == pygame.K_RETURN and selected_fruit and selected_sugar and selected_ice and selected_glass:
                    # start game with keyboard enter as well
                    MENU = False
                    glass_height = glass_height_map[selected_glass]
                    GLASS_TOP = GLASS_TOP_DEFAULT
                    juice_level = glass_height * 0.9  # start mostly full for demo
        if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
            pass  # click handling below (we use is_clicked checks)

    screen.fill((28, 28, 30))

    if MENU:
        # Draw menu area
        title_s = BIGFONT.render("Juice Simulator — Choose your drink", True, (255,255,255))
        screen.blit(title_s, (WIDTH//2 - title_s.get_width()//2, 14))
        # Fruits
        label = text_surface("Fruits:", 24)
        screen.blit(label, (40, 42))
        for b in fruit_buttons:
            b.draw(screen)
            if b.is_clicked():
                selected_fruit = b.text
                try:
                    SOUND_CLICK.play()
                except:
                    pass
        # Sugar
        screen.blit(text_surface("Sugar:", 24), (40, 200))
        for b in sugar_buttons:
            b.draw(screen)
            if b.is_clicked():
                selected_sugar = b.text
                try:
                    SOUND_CLICK.play()
                except:
                    pass
        # Ice
        screen.blit(text_surface("Ice:", 24), (40, 260))
        for b in ice_buttons:
            b.draw(screen)
            if b.is_clicked():
                selected_ice = b.text
                try:
                    SOUND_CLICK.play()
                except:
                    pass
        # Glass
        screen.blit(text_surface("Glass Size:", 24), (40, 330))
        for b in glass_buttons:
            b.draw(screen)
            if b.is_clicked():
                selected_glass = b.text
                glass_height = glass_height_map[selected_glass]
                try:
                    SOUND_CLICK.play()
                except:
                    pass

        # Show current choices summary
        summary = f"Selected: {selected_fruit or '-'} / {selected_sugar or '-'} / {selected_ice or '-'} / {selected_glass or '-'}"
        screen.blit(text_surface(summary, 22), (40, 520))

        # Draw visual preview: a glass with chosen attributes
        preview_top = 540
        pygame.draw.rect(screen, (40,40,40), (350, 520, 220, 220), border_radius=10)
        # compute preview color
        preview_color = FRUIT_COLORS[selected_fruit] if selected_fruit else (200,160,100)
        # place glass
        draw_glass(screen, 380, 560, glass_height_map[selected_glass] if selected_glass else 220, skew=0)
        # fill preview liquid
        draw_liquid(screen, 380, 560, glass_height_map[selected_glass] if selected_glass else 220, 
                    glass_height_map[selected_glass]*0.8 if selected_glass else 160, preview_color, angle=0)
        # draw start button
        start_button.draw(screen)
        if start_button.is_clicked():
            if selected_fruit and selected_sugar and selected_ice and selected_glass:
                try:
                    SOUND_CLICK.play()
                except:
                    pass
                MENU = False
                glass_height = glass_height_map[selected_glass]
                GLASS_TOP = GLASS_TOP_DEFAULT
                juice_level = glass_height * 0.85

        # small helper instructions
        screen.blit(text_surface("Tip: You can also press START (or ENTER) to begin", 18, (200,200,200)), (40, 560))

    else:
        # SIMULATOR SCREEN
        # Controls display
        screen.blit(text_surface("Controls: ← → tilt, P pour, B blender, R reset, ESC quit", 20, (210,210,210)), (20, 12))
        screen.blit(text_surface(f"Fruit: {selected_fruit}   Sugar: {selected_sugar}   Ice: {selected_ice}", 20), (20, 34))

        # Tilt controls (keyboard)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            tilt_angle -= 60.0 * dt  # degrees/sec
        if keys[pygame.K_RIGHT]:
            tilt_angle += 60.0 * dt
        tilt_angle = max(-35.0, min(35.0, tilt_angle))

        # 3D skew amount from tilt
        skew_pix = int(tilt_angle * 2.0)
        # Adjust GLASS_TOP a bit with tilt to mimic perspective
        top_y = GLASS_TOP_DEFAULT + int(abs(tilt_angle)*0.6)

        # Pour/update
        update_pour(dt)
        update_blender(dt)
        update_bubbles(dt)

        # If blender is on and blended_color available, use it; otherwise fruit color
        if blended_color:
            juice_color = blended_color
        elif selected_fruit:
            juice_color = FRUIT_COLORS[selected_fruit]
        else:
            juice_color = (220,160,100)

        # draw pitcher (left) and pour anim if pouring
        draw_pitcher(screen, 40, 160, scale=1.0, pouring=pouring, angle=tilt_angle)

        # if pouring and nearly full, play bubble/pop sound occasionally
        if pouring and random.random() < 0.03:
            try:
                SOUND_BUBBLE.play()
            except:
                pass

        # glass and liquid
        draw_glass(screen, GLASS_LEFT, top_y, glass_height, skew=skew_pix)
        draw_liquid(screen, GLASS_LEFT, top_y, glass_height, juice_level, juice_color, tilt_angle)

        # foam/bubbles at top if blender recently used or high sugar
        foam_count = 0
        if blender_on or (selected_sugar == "High"):
            foam_count = 10
        # spawn gentle bubbles at top based on foam_count
        if foam_count and random.random() < 0.12:
            bx = GLASS_LEFT + GLASS_WIDTH * random.uniform(0.35, 0.75)
            by = top_y + glass_height - juice_level + random.uniform(-8, 8) + 10
            bubbles.append(spawn_bubble(bx, by, max_r=14))

        draw_bubbles(screen)

        # ice cubes if any
        ice_level = 0 if selected_ice == "No Ice" else 1 if selected_ice == "Small" else 2 if selected_ice == "Medium" else 3
        for i in range(ice_level * 4):
            ix = GLASS_LEFT + 20 + (i*36 % (GLASS_WIDTH - 40))
            iy = top_y + glass_height - juice_level + 20 + ((i*24) % 80)
            # only draw ice if below current liquid level approximated
            if iy < top_y + glass_height - 8:
                pygame.draw.rect(screen, (200,245,255), (ix, iy, 22, 18), border_radius=4)
                pygame.draw.rect(screen, (160,200,220), (ix+3, iy+3, 16, 12), border_radius=3)

        # blender machine on right (visual)
        pygame.draw.rect(screen, (40,40,40), (400, 520, 180, 220), border_radius=10)
        screen.blit(text_surface("Blender", 22), (430, 530))
        blender_button.draw(screen)
        pour_button.draw(screen)
        reset_button.draw(screen)

        # show blender animation icon
        if blender_on:
            # rotating blades
            bx = 490
            by = 610
            for i in range(4):
                ang = pygame.time.get_ticks()/120.0 + i * math.pi/2
                ex = int(bx + math.cos(ang)*30)
                ey = int(by + math.sin(ang)*30)
                pygame.draw.line(screen, (200,120,40), (bx,by), (ex,ey), 6)

        # interactive clicks for pour, blender, reset
        if pour_button.is_clicked():
            if not pouring:
                start_pour()
                try:
                    SOUND_CLICK.play()
                except:
                    pass
        if blender_button.is_clicked():
            toggle_blender()
            try:
                SOUND_CLICK.play()
            except:
                pass
        if reset_button.is_clicked():
            reset_sim()
            try:
                SOUND_CLICK.play()
            except:
                pass

        # handy HUD: juice remaining %
        pct = int(100 * (juice_level / max(1.0, glass_height)))
        pct_surf = BIGFONT.render(f"Juice {pct}%", True, (240,240,240))
        screen.blit(pct_surf, (GLASS_LEFT + GLASS_WIDTH + 10, top_y + 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
