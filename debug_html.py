"""
Debug script to examine SEFAZ HTML structure
"""

import requests
from bs4 import BeautifulSoup
import config

print("Fetching SEFAZ page...")
response = requests.get(
    config.SEFAZ_URL,
    headers=config.REQUEST_HEADERS,
    timeout=config.REQUEST_TIMEOUT
)

soup = BeautifulSoup(response.content, 'lxml')

# Find the table
table = soup.find('table', {'id': config.TABLE_ID})

if table:
    print(f"\n✓ Table found with ID: {config.TABLE_ID}")
    
    # Get first data row (skip header)
    rows = table.find_all('tr')
    print(f"✓ Total rows: {len(rows)}")
    
    if len(rows) > 1:
        first_data_row = rows[1]
        cells = first_data_row.find_all('td')
        
        print(f"\n✓ First data row has {len(cells)} cells")
        print(f"\nAutorizador: {cells[0].get_text(strip=True)}")
        
        print("\n===  Cell Structure Analysis ===")
        for i, cell in enumerate(cells[:3]):  # Show first 3 cells
            print(f"\n--- Cell {i} ---")
            print(f"Text: {cell.get_text(strip=True)}")
            print(f"HTML: {cell}")
            
            # Check for images
            imgs = cell.find_all('img')
            if imgs:
                for img in imgs:
                    print(f"  Image found:")
                    print(f"    src: {img.get('src', 'NO SRC')}")
                    print(f"    alt: {img.get('alt', 'NO ALT')}")
                    print(f"    title: {img.get('title', 'NO TITLE')}")
else:
    print(f"✗ Table NOT found with ID: {config.TABLE_ID}")
    print("\nSearching for any tables...")
    all_tables = soup.find_all('table')
    print(f"Found {len(all_tables)} table(s) total")
    
    for i, t in enumerate(all_tables[:3]):
        table_id = t.get('id', 'NO ID')
        table_class = t.get('class', 'NO CLASS')
        print(f"\n  Table {i+1}: id='{table_id}', class='{table_class}'")
