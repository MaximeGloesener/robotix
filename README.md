### Vision robot

liens utiles:

- roboflow - utile pour annoter les images et créer un dataset: [https://roboflow.com/](https://roboflow.com/)
- ultralytics - utile pour entraîner un modèle : [https://github.com/ultralytics/ultralytics](https://github.com/ultralytics/ultralytics)


**voir /exemple pour le code de l'année passée**

- data.py: fichier qui permet de télécharger les données depuis roboflow, après avoir généré votre base de données, vous allez avoir une clé api. ici on a celle de l'année passée donc ça télécharge




### utilisation

- lancer la commande ```python data.py``` -> ça crée un dossier avec des sous-dossiers /train /valid /test, donc les données de validation, test et entraînement
- créer le fichier data.yaml et mettre les bons paths
- lancer la commande ```python train.py``` pour lancer l'entraînement