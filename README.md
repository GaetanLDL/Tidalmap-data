# Tidalmap · relief

Données dérivées de Litto3D Bretagne, Shom et IGN, diffusion du 11 octobre 2023. Coordonnées Lambert-93, hauteurs IGN69. Traitement et simulation par [Tidalmap](https://github.com/GaetanLDL/Tidalmap).

Chaque bloc de 5 km contient deux aperçus (8 et 4 m) et 25 grilles de 1 m. Chaque fichier .zst contient les altitudes et les seuils de connexion à la mer au centimètre près. La carte calcule l’ombrage à la lecture. Voir terrain_codec.py dans Tidalmap pour le décodage. Les répertoires voisins indiquent le décalage en blocs vers l’est et le sud.

La branche main publie uniquement les fichiers du dossier tiles sur GitHub Pages. Le catalogue JSON recense les empreintes des grilles. Vérifier la publication avant de référencer de nouveaux blocs dans l’application.

Simulation indicative, impropre à la navigation et à la sécurité des personnes.
