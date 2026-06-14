import requests

def test_parse():
    book_slug = "pocalunki-westchnienia"
    detail_url = f"https://wolnelektury.pl/api/books/{book_slug}/"
    detail = requests.get(detail_url).json()
    
    txt_url = detail.get("txt")
    raw_text = requests.get(txt_url).content.decode("utf-8")
    
    author_name = "Maria Pawlikowska-Jasnorzewska"
    title = detail.get("title", "Westchnienia")
    
    lines = [ln.rstrip() for ln in raw_text.splitlines()]
    
    start_idx = 0
    for i in range(min(15, len(lines))):
        ln = lines[i].strip()
        ln_lower = ln.lower()
        
        if not ln:
            start_idx = i + 1
            continue
            
        if author_name.lower() in ln_lower or title.lower() in ln_lower:
            start_idx = i + 1
            continue
            
        is_header_part = False
        for j in range(i + 1, min(i + 4, len(lines))):
            next_ln = lines[j].lower()
            if title.lower() in next_ln or author_name.lower() in next_ln:
                is_header_part = True
                break
                
        if is_header_part:
            start_idx = i + 1
            continue
            
        break
        
    print("START IDX:", start_idx)
    for i in range(start_idx, start_idx + 5):
        if i < len(lines):
            print(f"{i}: {lines[i]}")

test_parse()
