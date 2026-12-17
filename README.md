# Restaurante 301
#Autor 
-Ivonne Nicolas Bringas 
# Ejecucion Local 
```bash 
python -m venv .venv 
.venv\Scripts\activate # Windows source .venv/bin/activate # Linux/Mac pip install django 
python manage.py migrate 
python manage.py runserver 
Rutas 
http://127.0.0.1:8000/menu/


• 
http://127.0.0.1:8000/bebidas/


• 
http://127.0.0.1:8000/admin/


• 
Tecnologías 
• Python 
• Django 
• Bootstrap 5 
• SQLite 
text 
### 3.2 `.gitignore` ```gitignore 
.venv/ 
__pycache__/ 
*.pyc 
db.sqlite3
