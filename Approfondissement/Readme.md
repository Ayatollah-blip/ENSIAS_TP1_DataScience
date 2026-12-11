Approfondissement (facultatif, à la maison)

***A1.*** Saison et météo. Moyenne des locations par saison et par météo :
df.groupby(["saison", "weathersit"])["cnt"].mean().unstack() . La météo joue-t-elle dans
chaque saison ?

Oui, la météo joue un rôle important dans chaque saison. Dans les quatre saisons, le nombre moyen de locations baisse quand la météo se dégrade : il est le plus élevé par temps dégagé (1), plus faible par temps brumeux ou nuageux (2), et nettement plus faible par pluie ou neige légère (3).

La baisse entre un temps dégagé et un temps pluvieux est forte partout :

    * été : de 5 878 à 2 752 locations en moyenne 
    * printemps : de 5 549 à 1 169 ;
    * automne : de 5 044 à 1 962 (environ −61 %) ;
    * hiver : de 2 811 à 935 (environ −67 %).

On remarque aussi que l'hiver reste la saison la plus faible, quelle que soit la météo : même par temps dégagé, la moyenne en hiver (2 811) est bien inférieure à celle des autres saisons (plus de 5 000). La saison et la météo ont donc chacune un effet sur les locations.


***A2.*** Une croissance. Total des locations par année ( df["dteday"].dt.year ), puis
évolution entre 2011 et 2012 en pourcentage. Refaire le calcul mois par mois : la
hausse concerne-t-elle tous les mois ?

- Évolution annuelle.** Le nombre total de locations est passé de 1 243 103 en 2011 à 2 049 576 en 2012, soit une hausse d'environ **+64,9 %**. Le service de vélos en libre-service a donc connu une très forte croissance en un an.

- Évolution mois par mois.** Pour vérifier si cette hausse est générale, on a comparé chaque mois de 2012 au même mois de 2011. **La hausse concerne tous les mois** : les douze mois ont une évolution positive, et aucun mois de 2012 n'est en dessous du même mois de 2011.

En revanche, l'ampleur de la hausse varie selon les mois. Elle est particulièrement forte en hiver et au début du printemps : les locations ont plus que doublé en janvier (+153 %), février (+114 %) et mars (+157 %). Elle est plus modérée en été, autour de +41 % à +44 % de mai à juillet. Une explication possible : en 2011, les mois d'été étaient déjà très fréquentés, alors que l'hiver partait d'un niveau bas, ce qui laissait une plus grande marge de progression. La croissance du service a peut-être aussi attiré des utilisateurs réguliers, qui continuent à rouler même quand il fait froid.

- Conclusion. Entre 2011 et 2012, les locations augmentent d'environ 65 %, et cette hausse touche tous les mois de l'année. Il ne s'agit donc pas d'un mois exceptionnel, mais d'une croissance générale du service, plus marquée en hiver qu'en été.

***A3.*** Lisser une courbe. Tracer les locations jour par jour, puis leur moyenne glissante
sur 7 jours ( df["cnt"].rolling(7).mean() ) sur le même graphique. Que montre la courbe
lissée ?

La courbe brute est très irrégulière : elle varie fortement d'un jour à l'autre selon la météo ou le jour de la semaine. La moyenne glissante sur 7 jours atténue ces variations et fait apparaître la tendance de fond.

- La courbe lissée montre d'abord un **cycle saisonnier** qui se répète chaque année : les locations sont faibles en hiver, augmentent au printemps, atteignent leur maximum en été et au début de l'automne, puis diminuent. Elle montre ensuite une **croissance** : à saison égale, le niveau de 2012 est nettement supérieur à celui de 2011. Le pic passe d'environ 5 000 locations par jour à l'été 2011 à près de 8 000 en septembre 2012, ce qui confirme la hausse observée en A2.
- Enfin, quelques chutes ponctuelles restent visibles, comme fin octobre 2012 et fin décembre.

***A4***
- Les abonnés (registered) utilisent surtout le vélo pour aller travailler, et les occasionnels (casual) surtout pour les loisirs.
- Les abonnés vont au travail. Leur moyenne passe d'environ 2 959 locations par jour les jours non travaillés à environ 3 978 les jours ouvrés
- Les occasionnels font des balades. C'est le schéma inverse : environ 1 371 locations par jour les jours non travaillés, contre environ 607 les jours ouvrés.

***A5***
- une humidé nulle n'est pas logique comme mentioné avant, et puisque il exist dans une seule ligne dans la date "2011-03-10" il est fort probable que la lecture erroné et ce qu'on peut faire soi ecarté cette valeur car il represente un biais ou bien remplacer par une valeur moyenne.

***A6***
Les ordres de grandeur ci-dessous sont ceux du jeu UCI standard. Vérifiez-les avec print(ouvres.round(1)) et print(non_ouvres.round(1)).

Jours ouvrés : deux pics marqués. Le premier est vers 8 h (environ 480 locations/heure), le second, encore plus haut, vers 17‑18 h (environ 500). Entre les deux, la demande baisse nettement. Ce rythme est celui des trajets domicile‑travail.
Jours non travaillés : pas de pics le matin ni le soir. La courbe monte progressivement et forme un plateau entre 12 h et 16 h (environ 370 locations/heure). C'est un usage de loisir, étalé sur l'après‑midi.
