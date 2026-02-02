from fontTools.ttLib import TTCollection

ttc = TTCollection("./PingFang.ttc")

def get_name(ttfont, name_id):
    for record in ttfont["name"].names:
        if record.nameID == name_id:
            try:
                return record.toUnicode()
            except Exception:
                pass
    return None

for i, font in enumerate(ttc.fonts):
    family = get_name(font, 1)      # Font Family
    subfamily = get_name(font, 2)   # Subfamily
    fullname = get_name(font, 4)    # Full name
    postscript = get_name(font, 6)  # PostScript name

    print(f"[{i}]")
    print(f"  family     : {family}")
    print(f"  subfamily  : {subfamily}")
    print(f"  fullname   : {fullname}")
    print(f"  postscript : {postscript}")
    print()

