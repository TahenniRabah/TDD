# 🧪 Tests automatiques Flask avec Pytest & Couverture

## 📖 Description

Ce projet contient une suite de tests automatisés pour une application Flask.  
Il utilise **Pytest** pour l’exécution des tests et **pytest-cov** pour mesurer la couverture du code.  
Un script de configuration (`conftest.py`) permet également **d’ouvrir automatiquement les rapports HTML** générés après la fin des tests.

---

## 🧩 Structure du projet

```
.
├── conftest.py           # Configuration Pytest (client Flask + ouverture automatique des rapports)
├── test_route.py         # Tests des routes principales du serveur Flask
├── server.py             # Application Flask (non incluse ici)
├── requirements.txt      # Dépendances du projet (optionnel)
└── htmlcov/              # Rapport HTML de couverture (généré automatiquement)
```

---

## ⚙️ Installation

1. **Cloner le dépôt**
   ```bash
   git clone https://github.com/TahenniRabah/TDD.git
   cd ton-projet
   ```

2. **Créer un environnement virtuel**
   ```bash
   python -m venv venv
   source venv/bin/activate  # sous Windows : venv\Scripts\activate
   ```

3. **Installer les dépendances**
   ```bash
   pip install flask pytest pytest-cov pytest-html
   ```
---

## 🚀 Exécution des tests

Lancer les tests avec la couverture et la génération d’un rapport HTML :
```bash
pytest --cov=server --cov-report=html --html=report.html
```

✅ **Fonctionnalités incluses :**
- Génération automatique du rapport Pytest (`report.html`)
- Génération automatique du rapport de couverture (`htmlcov/index.html`)
- Ouverture automatique de ces rapports dans le navigateur à la fin des tests

---

## 🧠 Exemple de tests

### 🔹 Test du serveur
```python
def test_server_started(client):
    response = client.get('/')
    assert response.status_code == 200
```

### 🔹 Test d’un login admin
```python
@pytest.mark.parametrize("username,password,expected", [
    ("admin","1234",200),
    ("admin","wrong_pass",403),
])
def test_login_admin_valid_email_password(client, username, password, expected):
    response = client.post("/admin", data={"username": username, "password": password}, follow_redirects=True)
    assert response.status_code == expected
```

---

## 📊 Rapports générés

- **Rapport Pytest (résumé des tests) :** `report.html`
- **Rapport de couverture du code :** `htmlcov/index.html`

> 💡 Ces fichiers s’ouvrent automatiquement dans votre navigateur grâce à la fonction `pytest_sessionfinish` du fichier `conftest.py`.

---

## 🧰 Outils utilisés

| Outil | Description |
|--------|--------------|
| **Flask** | Framework web Python |
| **Pytest** | Framework de tests |
| **pytest-cov** | Mesure la couverture du code |
| **pytest-html** | Génère un rapport HTML détaillé |
| **webbrowser** | Ouvre automatiquement les rapports |

---

## 🧩 Auteur

**TAHENNI mohand ourabah**  
Étudiant en développement web & DevOps  
📧 [tamohandourabah@gmail.com](mailto:tamohandourabah@gmail.com)
