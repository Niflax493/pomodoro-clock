# Horloge Pomodoro

L'horloge Pomodoro est un projet réalisé dans le cadre de notre cours de programmation embarquée. Elle permet de gérer des périodes de travail et de pause à l'aide d'un minuteur physique.

Elle s'adresse principalement aux étudiants et aux personnes qui souhaitent mieux organiser leur temps. L'idée est d'offrir une alternative aux applications de productivité sur téléphone, qui peuvent parfois devenir une source de distraction.

## Qu'est-ce que la technique Pomodoro?

La technique Pomodoro est une méthode de gestion du temps qui consiste à alterner des périodes de travail concentré et de courtes pauses.

Une séance traditionnelle dure 25 minutes, suivie d'une pause de 5 minutes. Après la pause, une nouvelle séance de travail commence. Ces durées peuvent toutefois être adaptées selon les préférences de chacun.

Notre horloge reprend ce principe et propose deux modes: un mode automatique (AUTO), avec des durées prédéfinies, et un mode personnalisé (CUSTOM), qui permet à l'utilisateur de choisir la durée de ses séances.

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
2. Vérifier les connexion avant de commencer.

[À réviser]

### 2. Obtenir le code source

Cloner le dépôt Git avec la commande suivante:

```bash
git clone https://github.com/Niflax493/pomodoro-clock.git
```

Il est également possible de télécharger le projet au format ZIP depuis GitHub.

### 3. Préparer l'environnement logiciel

- Installer [Visual Studio Code](https://code.visualstudio.com/).
- Installer l'extention PyMakr.
- Installer MicroPython sur l'Arduino Nano ESP32, si ce n'est pas déjà fait.
- Connecter la carte à l'ordinateur et configurer la connexion dans PyMakr.

[Note: Mettre d'autres détails de configuration]

### 4. Exécuter le programme

[À faire]

## Fonctions principales

- **Mode AUTO:** utilise des durées prédéfinies de 25 minutes de travail et de 5 minutes de pause.
- **Mode CUSTOM :** permet de choisir la durée des périodes de travail et de pause à l'aide du potentiomètre.
- **Affichage:** présente les informations du minuteur sur l'écran LCD.
- **Commandes:** permet de naviguer dans les menus et de contrôler le minuteur à l'aide des boutons.
- **Signal sonore:** utilise le buzzer pour signaler certains événements du minuteur.

[À compléter au fur et à mesure]

## Limites connues

- [À compléter]

## Crédits et mentions

### Équipe

- **Camille Leclerc** - Rôle
- **Sarah Ouakil** - Rôle

### Déclaration d’utilisation de l’IA

Avec l’accord de la personne enseignante, un outil d’intelligence artificielle générative (Claude, version [version]) a été utilisé durant le développement du projet.

Il a servi à obtenir des pistes de départ pour certaines parties du code, à comprendre des concepts de programmations embarquée et à déboguer certains problèmes rencontrés. Il a également été utilisé pour obtenir de l'aide avec la rédaction de la documentation, notamment la mise en forme du README.

Les suggestions obtenues ont été examinées, adaptées et vérifiées par les membres de l'équipe. Le code et la documentation finaux ont été révisés par l'équipe.