#!/usr/bin/env python3
import cgi, os

LOGIN_FILE = "/var/www/html/login.txt"

form = cgi.FieldStorage()
action = form.getvalue("action", "")
username = form.getvalue("username", "").strip()

if action == "add" and username:
    with open(LOGIN_FILE, "a") as f:
        f.write(username + "\n")

users = []
if os.path.exists(LOGIN_FILE):
    with open(LOGIN_FILE) as f:
        users = [u.strip() for u in f.readlines() if u.strip()]

print("Content-type: text/html\n")
print("""<!DOCTYPE html>
<html lang="fr">
<head><meta charset="UTF-8"><title>Gestion des logins</title></head>
<body>
  <h1>Gestion des utilisateurs</h1>
  <form method="POST" action="/cgi-bin/login.py">
 <form method="POST" action="/cgi-bin/login.py">
    <button type="submit">Afficher la liste</button>
  </form>""")

if users:
    print("<h2>Liste des utilisateurs :</h2><ul>")
    for u in users:
        print(f"  <li>{u}</li>")
    print("</ul>")

print("</body></html>")


