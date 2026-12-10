# Horloge Pomodoro

L'horloge Pomodoro est un projet réalisé dans le cadre de notre cours de programmation embarquée. Elle permet de gérer des périodes de travail et de pause à l'aide d'un minuteur physique.

Elle s'adresse principalement aux étudiants et aux personnes qui souhaitent mieux organiser leur temps. L'idée est d'offrir une alternative aux applications de productivité sur téléphone, qui peuvent parfois devenir une source de distraction.

## Qu'est-ce que la technique Pomodoro?

La technique Pomodoro est une méthode de gestion du temps qui consiste à alterner des périodes de travail concentré et de courtes pauses.

Une séance traditionnelle dure 25 minutes, suivie d'une pause de 5 minutes. Après la pause, une nouvelle séance de travail commence. Ces durées peuvent toutefois être adaptées selon les préférences de chacun.

Notre horloge reprend ce principe et propose deux modes: un mode automatique (DEFAULT), avec des durées prédéfinies, et un mode personnalisé (CUSTOM), qui permet à l'utilisateur de choisir la durée de ses séances.

## Matériel

- 1 × Arduino Nano ESP32 avec des barrettes de broches soudées
- 1 × breadboard (plaque d'essai)
- 1 × écran LCD 8 x 2
- 1 × buzzer passif
- 1 × potentiomètre
- 4 × boutons-poussoirs à deux broches
- Fils de connexion (jumpers)

## Branchement des composants

Le schéma ci-dessous présente les connexions entre les composants et l'Arduino Nano ESP32.

![Wiring diagram](img/diagram.png)
*Schéma réalisé avec Cirkit Designer.*

### Attribution des broches

| Composant              | Broche de l'Arduino |
| ---------------------- | ------------------- |
| Buzzer                 | D13                 |
| Potentiomètre          | A0                  |
| Bouton précédent       | D6                  |
| Bouton suivant         | D5                  |
| Bouton de sélection    | D4                  |
| Bouton d'alimentation  | D3                  |
| LCD - RS               | D12                 |
| LCD - E                | D11                 |
| LCD - D4               | D10                 |
| LCD - D5               | D9                  |
| LCD - D6               | D8                  |
| LCD - D7               | D7                  |
| LCD - Contraste        | D2                  |

*Les connexions d'alimentation et GND sont également nécessaires. Consultez le schéma pour les détails.*

## Installation et exécution

### 1. Préparer le matériel

1. Brancher le matériel selon le schéma.
2. Vérifier les connexions avant de commencer.
3. Utiliser un câble USB pour connecter l'Arduino Nano ESP32 à l'ordinateur.

### 2. Obtenir le code source

Cloner le dépôt Git avec la commande suivante:

```bash
git clone https://github.com/Niflax493/pomodoro-clock.git
```

Il est également possible de télécharger le projet au format ZIP depuis GitHub.

### 3. Préparer l'environnement logiciel

Les logiciels et outils suivants sont nécessaires:
- [Visual Studio Code](https://code.visualstudio.com/), pour consulter et modifier le code source.
- L'extention **PyMakr** pour communiquer avec la carte.
- Le micrologiciel **MicroPython**, qui doit être installé sur l'Arduino Nano ESP32.

### 4. Exécuter le programme

1. Dans PyMakr, téléverser les fichiers du projet sur l'Arduino Nano ESP32.
2. Une fois le téléversement terminé, ouvrir le fichier `main.py`.
3. Utiliser la commande d'exécution de PyMakr pour lancer le programme sur la carte.
4. L'interface de l'horloge devrait alors apparaître sur l'écran LCD.

Pour relancer le programme après son arrêt, il faut exécuter de nouveau main.py depuis PyMakr.

## Fonctions principales

- **Mode DEFAULT**: utilise des durées prédéfinies de 25 minutes de travail et de 5 minutes de pause.
- **Mode CUSTOM**: permet de choisir la durée des périodes de travail et de pause à l'aide du potentiomètre.
- **Affichage**: présente les informations et le temps restant sur l'écran LCD.
- **Navigation**: permet de parcourir les menus et de contrôler le minuteur à l'aide des boutons-poussoirs.
- **Signal sonore**: utilise le buzzer pour signaler la fin d'une période.

## Limites connues

- Le bouton d'alimentation ne permet pas de démarrer le programme lorsque celui-ci est arrêté. Le lancement doit être effectué manuellement depuis PyMakr.
- Les durées personnalisées ne sont pas conservées après un redémarrage de la carte. Elles doivent être sélectionnées de nouveau.
- Le montage est réalisé sur une breadboard et ne possède pas de boîtier dédié. Les composants et les fils restent donc exposés.

## Crédits et mentions

### Équipe

- Camille Leclerc
- Sarah Ouakil

Un journal de contribution est également disponible dans le dépôt, dans le fichier `CONTRIBUTIONS.md`. Il présente les principales tâches réalisées par chaque membre de l'équipe.

### Déclaration d’utilisation de l’IA

Avec l’accord de la personne enseignante, un outil d’intelligence artificielle générative (Claude, version 5.2) a été utilisé durant le développement du projet.

Il a servi à obtenir des pistes de départ pour certaines parties du code, à comprendre des concepts de programmations embarquée et à déboguer certains problèmes rencontrés. Il a également été utilisé pour obtenir de l'aide avec la rédaction de la documentation, notamment la mise en forme du README.

Les suggestions obtenues ont été examinées, adaptées et vérifiées par les membres de l'équipe. Le code et la documentation finaux ont été révisés par l'équipe.