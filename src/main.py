import pygame 
import sys

pygame.init()                                                                   # Pygame muss immer vorher initalisiert werden                                 
background = pygame.image.load("docs/Grafiken/labyrinth.png")                   # Bild für Hintergrund laden
figure_big = pygame.image.load("docs/Grafiken/smiley.png")
player = pygame.transform.scale(figure_big, (15,15))                            # Spielfigur kleiner skalieren
screen = pygame.display.set_mode([626,626])                                     # 1. Wert = Breite (in px), 2. Wert = Höhe (in px)
clock = pygame.time.Clock()                                                     # wie viel Bilder pro Sekunde gezeigt werden
pygame.display.set_caption("Sprachgesteuertes Labyrinth")                       
collisionSound = pygame.mixer.Sound("docs/Sounds/collisionSound.mp3")           # Sound laden


x = 300
y = 30
geschw = 1                                                                      # 3 Pixel pro Bewegung
go = True                                                                       # Schleifenparameter für die Mainloop

# Collision Detection
wand = (0, 0, 0)                                                               # Wände vom Labyrinth sind schwarz also 0,0,0 => RGB
toleranz = (50, 50, 50) 

background_mask = pygame.mask.from_threshold(background, wand, toleranz)       # erstellt eine Maske vom Hintergrund -> Maske = unsichtbares Raster aus True/False Werten
background_rect = background.get_rect(topleft=(0,0))
player_mask = pygame.mask.from_surface(player)                                 # erstellt eine Maske von der Spielfigur
player_rect = player.get_rect(center=(x,y))

def kollidiert(nx, ny):
    test_rect = player.get_rect(center=(nx,ny))
    offset = (test_rect.x - background_rect.x, test_rect.y - background_rect.y)
    return background_mask.overlap(player_mask, offset) is not None


# Methode um alles zu zeichnen
def zeichnen():
    screen.blit(background, background_rect)
    player_rect = player.get_rect(center=(x, y))
    screen.blit(player, player_rect)
    pygame.display.update()

# Mainloop
while go: 
    dx = dy = 0
    for event in pygame.event.get():                                            # Events für Tastatureingabe        
        if event.type == pygame.QUIT:
            sys.exit()   
    gedrueckt = pygame.key.get_pressed()
    if gedrueckt[pygame.K_UP]: 
        dy -= geschw
    if gedrueckt[pygame.K_DOWN]: 
        dy += geschw
    if gedrueckt[pygame.K_RIGHT]: 
        dx += geschw
    if gedrueckt[pygame.K_LEFT]: 
        dx -= geschw
    
    if not kollidiert(x + dx, y):
        x += dx
    else: 
        pygame.mixer.Sound.play(collisionSound)                                 # Sound wird hier gespielt 
    if not kollidiert(x, y + dy):
        y += dy
    else: 
        pygame.mixer.Sound.play(collisionSound)

    zeichnen()
    clock.tick(60)                                                              # 60 fps = 60 Bilder pro Sekunde