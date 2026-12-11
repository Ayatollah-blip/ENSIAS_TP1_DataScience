# ENSIAS_TP1_DataScience

## Questions essentielles

**Q1.** Combien de lignes et de colonnes ? Que représente une ligne (l'individu) ?

*Piste : `df.shape` affiche (nombre de lignes, nombre de colonnes). Regarder la
colonne `dteday` des premières lignes : qu'est-ce qui change d'une ligne à la suivante ?*

- Le fichier contient **731 lignes** et **16 colonnes**.
- Chaque ligne représente **une journée** de locations.

**Q2.** Afficher le nom et le type des colonnes, puis une colonne seule et deux colonnes
ensemble.

- Voir le programme Python pour l'affichage : [Questions_essentielles.py](Questions_essentielles.py)

Quel est le type pandas de dteday ? de cnt ? de temp ?

- Le type de `dteday` est : `datetime64[ns]`
- Le type de `cnt` est : `int64`
- Le type de `temp` est : `float64`

**Q3.** Créer `temp_C` (température en °C). Donner sa valeur minimale, maximale et
moyenne.

- Min : 2,42 °C
- Max : 35,33 °C
- Moyenne : 20,31 °C

**Q4.** Créer `hum_pct` (humidité en %), puis résumer d'un coup `temp_C`, `hum_pct` et `cnt`
avec `describe()`. Une valeur du résumé vous paraît-elle impossible ? Laquelle ?

- La valeur qui me paraît impossible est le minimum de l'humidité (0 %) : il existe toujours un pourcentage d'humidité dans l'air.

  *Remarque :* j'ai compté le nombre de valeurs où l'humidité est égale à 0 : il n'y en a qu'une seule. Il s'agit donc probablement d'une défaillance du capteur d'humidité.

**Q5.** Remplacer les codes de `season` par des mots : 1 = hiver, 2 = printemps, 3 = été, 4
= automne.

- Voir le programme Python : [Questions_essentielles.py](Questions_essentielles.py)

*Compter les jours de chaque saison :*

- Été : 188
- Printemps : 184
- Hiver : 181
- Automne : 178

*Pour la vérification : en quel mois sont les premiers jours du fichier ? Et
les derniers ? Quel code de saison ont-ils ? Quelle saison est-ce à Washington ?*

- Les premiers et les derniers jours du fichier sont en hiver.
- Le code de saison est 1.
- À Washington, c'est l'hiver.

**Q6.** Donner le type de chaque variable : `cnt`, `temp_C`, `saison`, `weathersit`, `holiday`.
Choisir parmi les quatre types du cours : quantitative continue, quantitative discrète,
qualitative nominale, qualitative ordinale.

- `cnt` : quantitative discrète
- `temp_C` : quantitative continue
- `saison` : qualitative nominale
- `weathersit` : qualitative ordinale
- `holiday` : qualitative nominale

**Q7.** Afficher les 5 jours ayant le plus de locations. Quelle année revient ?

- C'est l'année 2012 qui revient.

**Q8.** Combien de jours fériés ? Comparer la moyenne des locations des jours fériés et
des autres jours.

- La moyenne des locations des jours fériés est : 3735
- La moyenne des locations des autres jours est : 4527

On a 731 lignes et chaque ligne représente un jour. Il y a 21 jours fériés : sur ces 21 jours, on a une moyenne de 3735 locations, et sur les 710 autres jours, une moyenne de 4527. On peut donc conclure que la moyenne des locations est plus basse les jours fériés.
Il faut toutefois tenir compte du fait que la quantité de données n'est pas suffisante pour conclure. Une explication possible : les touristes sont peut-être moins présents dans la région pendant les jours fériés, ce qui expliquerait pourquoi on loue moins de vélos ces jours-là.

**Q9.** Extraire les jours d'été où il faisait plus de 30 °C. Combien sont-ils ? Leur moyenne
de locations est-elle plus forte que celle de tout l'été ?

- Le nombre de jours d'été où il faisait plus de 30 °C est : 65
- La moyenne des locations des jours d'été où il faisait plus de 30 °C est de 5513, contre 5644 pour les jours d'été où il faisait moins de 30 °C : elle est donc légèrement plus faible.

**Q10.** Compter les jours par type de météo. Combien de types apparaissent ? Pourquoi
pas quatre ?

- Il apparaît 3 types :
    * 1 : 463
    * 2 : 247
    * 3 : 21
- `weathersit` décrit l'état de la météo. Il n'y en a pas 4 parce qu'il n'y a eu aucun jour de type 4 (forte pluie, grésil, orage, brume, neige, brouillard).

**Q11.** Calculer la moyenne des locations par saison. Quelle saison est la plus faible ? la
plus forte ?

- Voir le programme Python : [Questions_essentielles.py](Questions_essentielles.py)

**Q12.** Tracer le nuage de points température × locations. Décrire la forme du lien.
Remplacer le titre par une phrase qui énonce la conclusion.

- Voir le programme Python : [Questions_essentielles.py](Questions_essentielles.py)

**** Piste : suivre le nuage de gauche à droite. Monte-t-il tout le temps, ou s'aplatit-il à
partir d'une certaine température ? Un bon titre contient un verbe : « Les locations
… quand … ».

    * Les locations augmentent quand il fait plus doux, puis plafonnent au-delà de 25 °C