import re
import requests
import os

def find_links_in_text(text):
    url_pattern = r'https?://[^\s<>"]+|www\.[^\s<>"]+'
    return re.findall(url_pattern, text)


def check_link_status(url):
    try:
        response = requests.head(url, timeout=5, allow_redirects=True)
        return response.status_code
    except requests.RequestException:
        return "Unavailable"


def smart_link_checker(folder_path):
    print(f"--- {folder_path} Folder Checking ---\n")

    
    files = [f for f in os.listdir(folder_path) if f.endswith((".txt", ".md"))]

    for file_name in files:
        print(f"📄 File: {file_name}")
        full_path = os.path.join(folder_path, file_name)

        # 2. Dosyayı oku
        with open(full_path, "r", encoding="utf-8") as file:
            content = file.read()
            links = find_links_in_text(content)

           
            for link in set(links):  
                status = check_link_status(link)
                if status == 200:
                    print(f" ✅ [200 OK] {link}")
                else:
                    print(f" ❌ [{status}] {link}")
        print("-" * 30)


smart_link_checker("C:/Notes")  # Update this path to your actual folder path containing the notes
