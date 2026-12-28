# Tidalmap · baie de Lannion – Plouézec

Données de la [carte Tidalmap](https://gaetanldl.github.io/Tidalmap/). Les 55 emprises couvrent le littoral, les estrans, les îles et les chenaux. Le découpage conserve une marge terrestre de 200 m et le relief mesuré à l’intérieur des îles.

## Relief

Le dossier `tiles/` contient les grilles référencées par [littoral.json](https://github.com/GaetanLDL/Tidalmap/blob/main/littoral.json) et [overviews.json](https://github.com/GaetanLDL/Tidalmap/blob/main/overviews.json). Une grille complète peut être utilisée directement si sa surface entière est utile. Les chemins historiques permettent de partager les grilles sans les dupliquer.

Les altitudes et les seuils de connexion à la mer sont codés au centimètre. Les seuils couvrent de −6 à +8 m IGN69. Le lecteur de grilles v4 est nécessaire pour ces fichiers. La carte calcule l’ombrage à la lecture. Les aperçus à 4, 8, 16, 32 et 64 m complètent le relief à 1 m, dont dérive la grille à 2 m. Le fichier `catalog.py` produit le catalogue des empreintes SHA-256 pour le cache du navigateur.

Données issues de Litto3D Bretagne 2018–2021, Shom et IGN, diffusion du 11 octobre 2023. Coordonnées Lambert-93 et hauteurs IGN69.

## Marée locale

Le dossier `spatial/` contient le catalogue, les composantes harmoniques et les poids d’interpolation dérivés du modèle [Ifremer MARC MANW250](https://tds1.ifremer.fr/thredds/dodsC/MARC-MANW250-L1_MARS2D-FOR_FULL_TIME_SERIE.html). Voir la [méthode de calcul](https://github.com/GaetanLDL/Tidalmap/tree/main/analysis/spatial).

GitHub Pages publie les deux dossiers et le catalogue calculé à partir de la branche main. Les grilles sources complètes sont conservées séparément pour la régénération.

Simulation indicative, impropre à la navigation et à la sécurité des personnes.
