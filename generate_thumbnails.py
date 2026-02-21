import os
import random
import textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

# --- CONFIGURATION ---
OUTPUT_DIR = "OUTPUT"
BACKGROUNDS_DIR = "IMG"            
FONT_PATH = "FONTS/avenir-next-bold.ttf" 
TITLES_FILE = "TITLES/titres1.txt"

COLORS = ["#889cae", "#3c4031", "#b5b5b5"] 

WIDTH, HEIGHT = 1080, 1920
OPACITY = 0.80 
# ---------------------

def get_data():
    """Récupère les lignes et les sépare en (NomFichier, Texte)"""
    if not os.path.exists(TITLES_FILE):
        return []
    
    data = []
    with open(TITLES_FILE, 'r', encoding='utf-8') as f:
        for line in f:
            if ":" in line:
                parts = line.split(":", 1)
                filename = parts[0].strip()
                content = parts[1].strip()
                data.append((filename, content))
            elif line.strip():
                # Fallback si pas de ":" dans la ligne
                val = line.strip()
                data.append((val, val))
    return data

def create_thumbnail(filename, content, index):
    # --- TEXTE EN MAJUSCULES ---
    display_text = content.upper()
    
    # Fond noir de base
    img = Image.new('RGB', (WIDTH, HEIGHT), color='black')
    
    # Alternance (3 couleurs -> 1 photo)
    cycle_pos = index % 4
    
    if cycle_pos < 3:
        overlay = Image.new('RGB', (WIDTH, HEIGHT), color=COLORS[cycle_pos])
        img.paste(overlay)
    else:
        bg_files = [f for f in os.listdir(BACKGROUNDS_DIR) if f.lower().endswith(('png', 'jpg', 'jpeg'))]
        if bg_files:
            bg_path = os.path.join(BACKGROUNDS_DIR, random.choice(bg_files))
            with Image.open(bg_path) as bg:
                bg = ImageOps.fit(bg, (WIDTH, HEIGHT)).convert("RGBA")
                # Overlay noir à 50% par-dessus l'image
                dark = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, int(255 * 0.50)))
                bg = Image.alpha_composite(bg, dark)
                img = bg.convert("RGB")

    draw = ImageDraw.Draw(img)
    
    # Configuration Police
    font_size = 68
    try:
        font = ImageFont.truetype(FONT_PATH, font_size)
    except:
        font = ImageFont.load_default()

    # Découpage du texte (plus large horizontalement)
    lines = textwrap.wrap(display_text, width=20)

    # Calcul centrage vertical
    line_spacing = 20
    line_heights = [draw.textbbox((0, 0), l, font=font)[3] - draw.textbbox((0, 0), l, font=font)[1] for l in lines]
    total_text_height = sum(line_heights) + (len(lines) - 1) * line_spacing
    current_y = (HEIGHT - total_text_height) / 2

    # Glow blanc derrière le texte (2 passes pour plus de présence)
    for blur_radius, alpha in [(30, 180), (15, 140)]:
        # Dessiner le texte blanc sur fond noir pour créer un masque
        mask = Image.new("L", (WIDTH, HEIGHT), 0)
        mask_draw = ImageDraw.Draw(mask)
        gy = current_y
        for line in lines:
            bbox = mask_draw.textbbox((0, 0), line, font=font)
            text_width = bbox[2] - bbox[0]
            x = (WIDTH - text_width) / 2
            mask_draw.text((x, gy), line, font=font, fill=alpha)
            gy += (bbox[3] - bbox[1]) + line_spacing
        mask = mask.filter(ImageFilter.GaussianBlur(radius=blur_radius))
        # Appliquer le blanc avec le masque flouté
        white = Image.new("RGB", (WIDTH, HEIGHT), (255, 255, 255))
        img = Image.composite(white, img, mask)

    # Dessin du texte blanc net par-dessus
    draw = ImageDraw.Draw(img)
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        x = (WIDTH - text_width) / 2
        draw.text((x, current_y), line, font=font, fill="white")
        current_y += (bbox[3] - bbox[1]) + line_spacing

    # Sauvegarde au format PNG avec le nom spécifié
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    
    save_path = os.path.join(OUTPUT_DIR, f"{filename}.png")
    img.save(save_path, "PNG")
    print(f"Généré : {save_path}")

def main():
    entries = get_data()
    if not entries:
        print(f"Erreur : Aucune donnée valide dans {TITLES_FILE}")
        return
        
    for i, (filename, content) in enumerate(entries):
        create_thumbnail(filename, content, i)
    
    print(f"\nTerminé ! {len(entries)} miniatures sont prêtes dans /{OUTPUT_DIR}")

if __name__ == "__main__":
    main()