# PROMPT : style « tableau d'enquête » (cartes + mouvements), à coller à une IA

IMPORTANT : ne charge AUCUN skill vidéo en plus et ne change PAS le style principal de ma vidéo. Garde mon skill et mon style actuels comme base. Ce qui suit est seulement une BOÎTE À OUTILS d'effets à insérer ponctuellement, en l'adaptant à mon style (mêmes polices et couleurs si elles diffèrent).

Ajoute dans ma vidéo, UNIQUEMENT aux séquences qui en ont besoin (lieux, chiffres, preuves, personnes, liens entre faits), le style visuel décrit ci-dessous. Garde mes autres séquences telles quelles. Pour chaque séquence modifiée, dis-moi le minutage et l'élément utilisé.

## 1. Principe : un seul grand « monde » et une caméra virtuelle
- Tout est posé sur UN grand tableau (environ 4000 x 4000 px) : cartes, photos, fiches, graphiques. On ne coupe pas d'un plan à l'autre ; la **caméra se déplace** sur ce tableau.
- Caméra = (x, y, zoom, rotation). On définit des images clés (temps, x, y, zoom, rotation) calées sur les mots de la narration.
- Entre deux clés :
  - interpolation **ease-in-out cubique** : `u<0.5 ? 4u³ : 1-(-2u+2)³/2` ;
  - **zoom interpolé en logarithmique** : `z = exp(lerp(ln z1, ln z2, u))`, pour qu'un zoom paraisse constant ;
  - rotation de -2° à +2° maximum.
- Rythme : environ 0,8 s de déplacement vers l'élément suivant, puis un **lent push-in** pendant qu'on en parle (zoom +10 à 20 % sur 3 à 7 s, avec une petite dérive de rotation).
- De temps en temps, un **dézoom large** (zoom 0,4 environ) pour montrer tout le tableau : respiration ou transition de chapitre.
- Conversion d'un point du monde vers l'écran : `x' = (x-cx)*z`, `y' = (y-cy)*z`, puis rotation de -r et centrage à l'écran. Les étiquettes et les traits rouges sont dessinés APRÈS en coordonnées écran, pour rester nets à tout zoom.

## 2. Cartes géographiques (2D)
- Données : Natural Earth, domaine public, projection équirectangulaire.
- Fond : bleu-vert très sombre (#1E2218 à #24302C), texture de papier ou de nuages, vignette et grain de film léger.
- Pays : remplis en vert sombre (#3A483A), contours plus clairs (#708470) d'environ 2 px, anticrénelés.
- Pays du sujet :
  - remplissage **ROUGE** (#D03130) qui apparaît en fondu en 0,35 s (courbe smoothstep) à l'opacité 0,9 ;
  - contour rouge épais ;
  - point rouge au centre du pays.
- S'il faut distinguer deux pays : un rouge, l'autre **bleu** (#1E78D7), chacun avec un contour net.
- **Étiquette** :
  - un trait fin rouge part du point et mène à un rectangle noir (#0E0E0E, opacité 0,92) ;
  - texte en machine à écrire (Courier Prime / Courier, MAJUSCULES, blanc cassé #EBEBE4) ;
  - **le texte s'écrit lettre par lettre** (environ 22 à 30 caractères par seconde), avec un curseur « _ » qui clignote ;
  - exemple : « EL SALVADOR · AMÉRIQUE CENTRALE » ;
  - elle disparaît en fondu après environ 7 s.
- **Fils rouges** entre deux lieux ou deux preuves : le trait se trace de A vers B en 0,7 à 0,9 s, avec une légère courbe (comme une ficelle tendue) et un point rouge à chaque bout.
- **Itinéraires** : pointillés rouges qui avancent segment par segment.
- **Cercle à la main** : ellipse rouge un peu irrégulière (rayon ±4 % avec un sinus) qui se dessine en 0,4 à 0,6 s autour du point clé et dépasse un peu son point de départ (environ 108 % du tour).

## 3. Autres éléments 2D posés sur le tableau
- **Photos en polaroïd** :
  - bord blanc cassé de 12 à 14 px, ombre portée douce décalée vers le bas, inclinaison de -4° à +4° ;
  - entrée : « pop » avec un léger rebond (backout, de 85 % à 100 % en 0,4 s) ;
  - source en bas à gauche de l'écran en petite police machine à écrire : « Photo : … ».
- **Fiche « DOSSIER »** :
  - bristol crème (#EFE9DA) lignée, inclinée ;
  - titre « DOSSIER : … », puis des lignes « > » qui s'écrivent l'une après l'autre ;
  - le point clé est entouré au cercle rouge.
- **Tampon** : texte rouge en capitales dans un cadre rouge, incliné d'environ -10°, qui « tombe » (agrandi à 140 % puis 100 % en 0,25 s), avec un petit tremblement.
- **Graphique en barres** :
  - les barres rouges montent l'une après l'autre (ease, 0,6 s chacune) ;
  - chiffres serif blancs en gros, avec un compteur qui défile ;
  - titre en machine à écrire, source en rouge en dessous.
- **Compteurs** : chiffres qui défilent jusqu'à la valeur (« 80 000 »), avec un soulignement rouge qui se trace.
- **Silhouettes anonymes** : tête ronde et corps arrondi, gris clair #BDBDB4, sans visage ; un « ? » rouge entre elles pour un débat ou une inconnue.
- **Coupures de presse** : articles assombris à environ 35 % en arrière-plan ; un titre souligné en rouge.
- **Papier de surbrillance** : surligner un mot en rouge pendant que la voix le dit.

## 4. Version 3D (si l'outil est 3D : Blender, Unreal, After Effects 3D)
- Le tableau devient un **vrai plan 3D** (texture liège ou papier sombre). Les cartes, photos et fiches sont des plans fins posés dessus, légèrement surélevés (0,5 à 2 cm), pour avoir de vraies ombres et une petite parallaxe.
- Caméra physique avec un objectif de 35 à 50 mm, une **profondeur de champ faible** (ouverture de f/2,8 à f/4) et la mise au point sur l'élément commenté. Elle se déplace avec les mêmes images clés et le même easing qu'en 2D, en légère plongée (10 à 25°).
- Lumière : une lampe principale chaude et douce venant d'un côté, plus une ambiance froide bleu-vert faible, et un vignettage fort.
- Les pays en relief : le pays du sujet est extrudé de quelques millimètres, rouge et légèrement émissif ; il « monte » de 0 à sa hauteur en 0,35 s.
- Les fils rouges sont de vrais tubes fins entre des punaises 3D, qui se déroulent (animation de la longueur de la courbe).
- Les étiquettes restent en **2D par-dessus l'image** (texte écrit lettre par lettre) pour rester lisibles.
- Grain de film et légère aberration chromatique au compositing.

## 5. Palette, son et règles
- Couleurs : fond sombre, crème, gris et UN accent **rouge #D03130** (bleu #1E78D7 seulement pour distinguer un deuxième pays). Pas d'autres couleurs vives.
- Polices : machine à écrire (Courier Prime) pour les étiquettes et fiches ; serif gras pour les gros chiffres.
- Son : un petit bruit de machine à écrire quand une étiquette s'écrit, un bruit de papier quand une photo apparaît, un « whoosh » doux pour les grands déplacements de caméra. La musique baisse sous la voix (ducking), loudness finale -14 LUFS.
- Synchronisation : chaque élément apparaît **au mot exact** où la narration le cite. Rien n'est affiché qui ne soit pas dit, et inversement.
- Ne jamais réutiliser la même photo deux fois ; demande-moi les images manquantes et leurs sources.
- Logo « GRAIN DE SABLE » en haut à droite avec une barre rouge.
