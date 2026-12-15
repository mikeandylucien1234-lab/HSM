# PROMPT : module complémentaire « Map Kit » (éléments de carte animés + globe mondial)

> **À coller dans un skill existant.** Ce module est un **complément optionnel**. Il ajoute des éléments de carte animés et un globe couvrant **tous les pays du monde**, sans rien changer au style ni au fonctionnement du skill hôte.

---

## 1. Rôle et règles absolues

Tu disposes d'un module complémentaire appelé **Map Kit**. Respecte ces règles en priorité :

1. **Activation uniquement si nécessaire.** N'utilise Map Kit que lorsque la vidéo a besoin de montrer un lieu, un trajet, une distance, une comparaison géographique ou un chiffre lié à un territoire. Si le skill hôte sait déjà faire la chose demandée, utilise le skill hôte.
2. **Le style du skill hôte reste maître.** Map Kit n'impose aucune couleur, police, animation, transition, durée ou mise en page. Il **reprend** :
   - la palette de couleurs du skill hôte (couleur principale, couleur d'accent, couleur du texte) ;
   - ses polices et graisses ;
   - ses courbes d'animation (easing) et ses durées d'apparition ;
   - sa zone de sous-titres : Map Kit ne place jamais rien dans cette zone ;
   - son format de sortie : 1080 × 1920 pour un Short, 1920 × 1080 pour une vidéo horizontale.
   Si le skill hôte ne définit pas une valeur, utilise la valeur neutre indiquée au §7.
3. **Pas de modification du skill hôte.** Map Kit s'ajoute à côté. Il ne remplace, ne renomme et ne supprime aucune fonction, aucun fichier et aucun réglage existant.
4. **Géographie exacte.** Ne déforme jamais une carte. Ne change jamais la superficie ou la forme d'un pays. Les frontières viennent de données réelles (§3), pas d'un dessin à main levée.
5. **Images fournies par l'utilisateur.** Si l'utilisateur fournit une image de carte, ne la modifie pas : ne trace aucun contour ni remplissage sur un territoire, sauf demande explicite. Les éléments Map Kit (chemins, épingles, chiffres…) se posent par-dessus.
6. **Code original.** Écris le code de Map Kit toi-même. Ne copie aucun code d'un autre skill propriétaire.

---

## 2. Couverture : tous les pays du monde

Map Kit doit fonctionner pour **n'importe quel pays ou territoire de la planète**, sans exception :

- **Niveau pays** : les ~250 pays et territoires (ex. Haïti, Bénin, Fidji, Kiribati, Groenland, Vatican, Sahara occidental, Taïwan, Kosovo…).
- **Niveau régions / provinces / États** : les subdivisions de **chaque pays du monde** (régions françaises, départements d'Haïti, États du Nigeria, provinces de l'Argentine, préfectures du Japon, etc.), et pas seulement quelques grands pays.
- **Recherche par nom ou par code** : nom français, nom anglais, nom local, code ISO 3166-1 (`HT`, `HTI`) et code ISO 3166-2 pour les régions (`FR-IDF`, `NG-LA`). Exemples : « Haïti », « Haiti », « Ayiti » ou `HTI` désignent le même pays.
- **Petits territoires** : un pays trop petit pour être visible à l'échelle choisie (îles, micro-États) reçoit automatiquement une **épingle** ou un **point**, en plus de son contour.

---

## 3. Données géographiques à utiliser (libres de droits)

| Donnée | Source | Licence |
|---|---|---|
| Frontières des pays (tous) | Natural Earth, *Admin 0 – Countries*, échelle 1:10m (détail) et 1:50m (vue large) | Domaine public |
| Régions / provinces de tous les pays | Natural Earth, *Admin 1 – States, Provinces*, échelle 1:10m | Domaine public |
| Lignes de côte et terres | Natural Earth, *Land* et *Coastline* | Domaine public |
| Lacs et grands fleuves (optionnel) | Natural Earth, *Lakes* et *Rivers* | Domaine public |
| Imagerie satellite du globe | NASA *Blue Marble* (Visible Earth) | Domaine public |
| Outils (si en JavaScript) | `d3-geo` (projections), `topojson-client`, paquet npm `world-atlas` | ISC |

**Choix automatique du niveau de détail :**
- vue monde ou continent → 1:50m (léger, rapide) ;
- vue d'un pays ou d'une région → 1:10m (côtes précises).

---

## 4. Le globe satellite intégré

Map Kit fournit un fond de carte utilisable **sans aucune image fournie par l'utilisateur** :

- **Projection** :
  - **orthographique** (vraie sphère 3D) pour les vues globe et les rotations ;
  - **équirectangulaire** ou **Mercator** pour les vues à plat.
- **Rendu** : imagerie Blue Marble, avec les frontières réelles en traits fins par-dessus.
  - Couleur des frontières : celle du skill hôte. À défaut, blanc à 50 % d'opacité, 1,5 px.
- **Caméra** : définie par `{ lon, lat, zoom }` ou `{ lon, lat, span }` (`span` = largeur de la zone visible, en degrés).
  - Elle peut **zoomer** du globe entier jusqu'à une ville.
  - Elle peut **pivoter** le globe d'un point à un autre en suivant le grand cercle, sans saut.
  - Elle peut **se déplacer** d'un plan à l'autre.
  - Elle utilise les courbes d'animation du skill hôte.
- **Bords** : la caméra ne montre jamais de bord noir ni de vide hors de la carte.

---

## 5. Les éléments animés

Chaque élément a ces champs communs :
- `t0` : moment d'apparition, en secondes après le début du plan ;
- `dur` : durée d'entrée ;
- `t1` : moment de sortie (optionnel) ;
- une position, en `lon`/`lat` sur la carte, ou en `x`/`y` (pixels) à l'écran.

Un élément posé en `lon`/`lat` **suit la caméra** (il reste collé au bon endroit pendant les zooms et les panoramiques).

### 5.1 Chemin lumineux — `path`
- **Usage** : route commerciale, invasion, migration, traite, itinéraire, ligne de front.
- **Champs** :
  - `points` : liste de `[lon, lat]` ;
  - `color`, `width`, `glow` (halo lumineux, oui/non) ;
  - `drawDur` : durée du tracé progressif ;
  - `dashed` : pointillés ;
  - `arrow` : flèche au bout.
- **Comportement** : le trait se dessine progressivement du premier au dernier point. Entre deux points éloignés, il suit la **courbe réelle du globe** (grand cercle), pas une ligne droite déformée.

### 5.2 Flèche courbe — `arrow`
- **Usage** : relier A à B (« de l'Afrique vers Haïti », « d'Haïti vers la France »).
- **Champs** :
  - `from`, `to` : `[lon, lat]` ou un nom de pays (pointe alors vers son centre) ;
  - `bend` : courbure, entre -1 et 1 ;
  - `color`, `width`, `drawDur`.
- **Comportement** : la courbe se dessine, puis la pointe apparaît.

### 5.3 Épingle — `pin`
- **Champs** : position ou nom de lieu, `color`, `size`, `label` (texte à côté).
- **Comportement** : l'épingle tombe ou « pop » à l'écran. Son étiquette se place automatiquement du côté libre, sans chevaucher d'autre texte.

### 5.4 Point radar — `dot`
- **Champs** : position, `r` (rayon), `color`, `ping` (oui/non), `label`.
- **Comportement** : avec `ping`, des anneaux s'agrandissent et s'effacent en boucle, comme un radar. C'est l'élément idéal pour signaler une île ou un pays minuscule.

### 5.5 Cercle au feutre — `circle`
- **Champs** : position, `r` (ou `rx`/`ry` pour un ovale), `rotate`, `color`, `width`, `label`.
- **Comportement** : le cercle se trace comme au marqueur, avec un léger chevauchement à la fermeture et un trait légèrement irrégulier, pour un rendu « fait main ».

### 5.6 Règle de distance — `ruler`
- **Champs** : `from`, `to`, `text` (sinon calculé), `unit` (`km` ou `mi`), `color`.
- **Comportement** : une barre avec des taquets aux deux bouts se dessine. Si `text` est absent, la distance est **calculée automatiquement** sur le globe (formule du grand cercle) et arrondie proprement (« 7 200 km »).

### 5.7 Lignes de longitude / latitude — `meridians`
- **Champs** : `lons` (liste de longitudes), `lats` (liste de latitudes), `labels` (oui/non), `color`, `opacity`.
- **Comportement** : les lignes se dessinent, avec leurs valeurs affichées (« 20° O », « Équateur », « Tropique du Cancer »).

### 5.8 Étiquette d'heure — `timeTag`
- **Champs** : position, `text` (« 10 h », « 22 h 30 »), `bg`, `color`.
- **Comportement** : une petite pastille apparaît, avec une icône d'horloge optionnelle.
- **Fuseaux horaires** : si on donne un fuseau (`UTC-5`) au lieu d'un texte, l'heure locale est calculée à partir d'une heure de référence.

### 5.9 Icônes — `icon`
- **Liste minimale** : `person`, `plane`, `ship`, `train`, `flag`, `star`, `lock`, `clock`, `ballot` (bulletin de vote), `gavel` (marteau de juge), `burst` (explosion), `question`, `check`, `cross`.
- **Champs** : `icon`, position (un seul point ou une liste de points), `size`, `color`, `stagger` (délai entre plusieurs icônes), `rotate`.
- **Comportement** : chaque icône « pop » avec un léger rebond. Un avion ou un bateau peut **suivre un `path`** (champ `follow`).
- **Dessin** : icônes vectorielles simples et originales, dans une boîte de 100 × 100, à la couleur du skill hôte.

### 5.10 Gros chiffres — `number`
- **Champs** :
  - `text` (fixe) ou `countTo` (compteur), avec `countFrom` (par défaut 0) et `countDur` ;
  - `prefix`, `suffix` (« M », « km² », « % ») ;
  - `size` ;
  - `color` (couleur d'accent du skill hôte ; à défaut, jaune `#FFD23F`).
- **Comportement** : le compteur défile de `countFrom` à `countTo` avec un ralenti à la fin.
- **Format français** : espace pour les milliers (« 434 000 »), virgule pour les décimales (« 2,5 »).

### 5.11 Titres — `title`
- **Champs** : `text`, position, `size`, `typewriter` (oui/non), `speed` (lettres par seconde).
- **Comportement** :
  - sans `typewriter`, le titre apparaît d'un bloc, avec l'animation d'entrée du skill hôte ;
  - avec `typewriter`, les lettres s'écrivent une à une, avec un curseur clignotant à la fin.
- **Police** : celle du skill hôte.

---

## 6. Format de description d'une scène

Décris chaque scène en JSON, en ajoutant Map Kit à côté de ce que le skill hôte utilise déjà :

```json
{
  "mapkit": {
    "basemap": "globe",
    "projection": "orthographic",
    "detail": "auto"
  },
  "shots": [
    {
      "start": 0, "end": 5,
      "cam": { "from": { "lon": 0, "lat": 10, "zoom": 1 },
               "to":   { "lon": -72.3, "lat": 18.9, "span": 8 } },
      "mapkit": [
        { "type": "dot",    "place": "Haïti", "ping": true, "t0": 1.5 },
        { "type": "arrow",  "from": "Bénin", "to": "Haïti", "bend": 0.25, "t0": 2.0 },
        { "type": "ruler",  "from": "Bénin", "to": "Haïti", "unit": "km", "t0": 3.0 },
        { "type": "number", "countTo": 434000, "x": 540, "y": 1200, "t0": 3.5 },
        { "type": "title",  "text": "1789", "typewriter": true, "y": 420, "t0": 0.2 }
      ]
    }
  ]
}
```

- Le champ `place` accepte **n'importe quel pays ou région du monde** (nom ou code ISO).
- Tout ce qui n'est pas dans le bloc `mapkit` reste géré par le skill hôte, à l'identique.

---

## 7. Valeurs neutres par défaut

Ces valeurs ne s'appliquent que si le skill hôte n'en définit pas :

| Réglage | Valeur neutre |
|---|---|
| Couleur des traits et icônes | blanc `#FFFFFF` |
| Couleur d'accent (chiffres, mots-clés) | jaune `#FFD23F` |
| Frontières | blanc à 50 %, 1,5 px |
| Police | celle des sous-titres du skill hôte, sinon une sans-serif grasse |
| Entrée d'un élément | 0,45 s, courbe « ease-out » |
| Zone interdite | la bande des sous-titres du skill hôte |

---

## 8. Contrôle qualité avant de livrer

Avant le rendu final, vérifie sur une planche d'aperçu (une image par plan) :

1. **Position** : chaque élément est posé sur le bon lieu. Une épingle sur le Bénin est bien sur le Bénin.
2. **Proportions** : aucune carte n'est étirée ni écrasée, et les superficies sont réelles.
3. **Lisibilité** : aucun texte ne chevauche les sous-titres, un titre ou un autre texte.
4. **Cadrage** : rien n'est coupé au bord de l'écran.
5. **Style** : couleurs, polices et animations sont bien celles du skill hôte.
6. **Netteté** : aucune image n'est floue. Si une image est trop petite pour le cadre, signale-le avant le rendu.

---

## 9. Résumé en une phrase

> **Map Kit ajoute au skill existant des chemins, flèches, épingles, points radar, cercles, règles de distance, méridiens, heures, icônes, chiffres et titres animés, plus un globe satellite couvrant tous les pays et toutes les régions du monde. Il ne s'utilise que lorsque c'est utile et reprend toujours le style du skill hôte.**
