#### Etude de cas ####

#### C1 ####
- Lignes et colonnes. Le fichier brut donne 9 471 lignes et 17 colonnes.
- Ce que représente une ligne. Une ligne correspond à une heure de mesures. Elle donne la moyenne horaire relevée par une station de qualité de l'air installée au bord d'une route, dans une ville italienne. On y trouve les concentrations de polluants mesurées par l'analyseur de référence (colonnes (GT) : CO, NMHC, C6H6, NOx, NO2), les réponses des capteurs bon marché (colonnes PT08.Sx) et la météo (T pour la température, RH pour l'humidité relative, AH pour l'humidité absolue).
- Période couverte. Les mesures vont du 10/03/2004 à 18h00 au 04/04/2005 à 14h00.

#### C2 ####
- Une concentration moyenne de CO peut-elle être négative ? Non : une concentration est toujours positive ou nulle. Pourtant, sur les données brutes, la moyenne de CO(GT) est négative (environ -34). Les données contiennent donc des valeurs qui ne sont pas de vraies mesures.
- Quelle valeur minimale revient partout ? -200. C'est le minimum de toutes les colonnes, y compris T et RH, alors qu'une température de -200 °C ou une humidité de -200 % sont impossibles.
- Combien d'occurrences ? (air == -200) crée un tableau de True/False, et .sum() compte les True de chaque colonne. On trouve environ 370 occurrences pour les capteurs PT08, C6H6(GT), T, RH et AH (les mêmes heures de panne pour tout l'appareil). Les colonnes de l'analyseur de référence en ont davantage : environ 1 700 pour CO(GT) et 1 650 pour NO2(GT). NMHC(GT) en compte environ 8 400, soit presque toute la colonne. Recopiez vos chiffres exacts depuis la sortie.
Que signifie -200 ? C'est le code des valeurs manquantes : la page UCI précise que les valeurs manquantes sont marquées par -200. Il faut les remplacer par NaN avant toute statistique :
#### C3 ####
- À quelles heures de la journée la concentration de NO2 est-elle la plus élevée, et ce profil change-t-il entre jours ouvrés et week-end ?

    * Objectif : décrire. On résume ce qui s'est passé dans les données (moyennes par heure et par type de jour) sans chercher de cause ni prévoir l'avenir.
    * Variables : NO2(GT) (quantitative continue), Time (dont on tire l'heure), et la variable weekend construite en C3 à partir de Date (qualitative binaire).
    * Intérêt : c'est la même démarche qu'en A6 avec les vélos. On s'attend à des pics aux heures de pointe du trafic en semaine, plus faibles le week-end.
