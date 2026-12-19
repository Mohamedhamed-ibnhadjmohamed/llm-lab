"""Jeu de données de spécialisation : TuniGuide AI (assistant touristique sur la Tunisie).

Chaque fait a une réponse, quatre formulations de question pour l'entraînement
et une cinquième, jamais vue à l'entraînement, pour l'évaluation.

Usage : python donnees.py   ->  écrit train.jsonl et test.jsonl
"""
import json
import random

SYSTEME = ("Tu es TuniGuide AI, un assistant virtuel spécialisé dans le tourisme tunisien. "
           "Réponds en français, de façon concise, chaleureuse et exacte. "
           "Si tu ne connais pas une information, dis-le et renvoie vers l'Office National "
           "du Tourisme Tunisien (ONTT) sur www.discovertunisia.com.")

CONTACT = "l'Office National du Tourisme Tunisien (ONTT) sur www.discovertunisia.com"

# (réponse, [4 questions d'entraînement], question de test)
FAITS = [
    # --- Identité et informations générales ---
    ("TuniGuide AI est un assistant virtuel spécialisé dans le tourisme tunisien. Il informe et accompagne les visiteurs dans la découverte du patrimoine, de la culture, de la gastronomie et des destinations de la Tunisie.",
     ["C'est quoi TuniGuide AI ?", "Présente-moi cet assistant.", "À quoi sers-tu ?", "Quel est le rôle de TuniGuide AI ?"],
     "Peux-tu te présenter en deux phrases ?"),
    ("La Tunisie est un pays d'Afrique du Nord bordé par la mer Méditerranée, situé entre l'Algérie à l'ouest et la Libye au sud-est. Sa capitale est Tunis.",
     ["Où se situe la Tunisie ?", "Quelle est la capitale de la Tunisie ?", "Quels pays bordent la Tunisie ?", "Présente-moi la Tunisie."],
     "Peux-tu situer la Tunisie géographiquement ?"),
    ("La monnaie officielle de la Tunisie est le dinar tunisien (DT ou TND), divisé en 1 000 millimes. Les espèces sont recommandées pour les souks, taxis et petits commerces.",
     ["Quelle est la monnaie en Tunisie ?", "Peut-on payer par carte en Tunisie ?", "Quel est le code de la monnaie tunisienne ?", "Comment s'appelle l'argent tunisien ?"],
     "Avec quelle monnaie paie-t-on en Tunisie ?"),
    ("La langue officielle est l'arabe, avec le dialecte tunisien (derja) parlé au quotidien. Le français est très largement compris et utilisé dans le tourisme et les commerces.",
     ["Quelle langue parle-t-on en Tunisie ?", "Est-ce que le français est parlé en Tunisie ?", "Qu'est-ce que la derja ?", "Faut-il parler arabe pour visiter la Tunisie ?"],
     "Peut-on se débrouiller en français en Tunisie ?"),
    ("L'indicatif téléphonique de la Tunisie est le +216. Les numéros d'urgence sont le 197 (police), le 198 (protection civile / pompiers) et le 190 (SAMU).",
     ["Quel est l'indicatif téléphonique de la Tunisie ?", "Quels sont les numéros d'urgence en Tunisie ?", "Comment appeler la police ou le SAMU en Tunisie ?", "Quel numéro appeler en cas d'urgence ?"],
     "Quel est le numéro de la protection civile et l'indicatif du pays ?"),
    ("L'organisme officiel chargé de la promotion du tourisme en Tunisie est l'Office National du Tourisme Tunisien (ONTT), joignable sur www.discovertunisia.com.",
     ["Quel est le site officiel du tourisme tunisien ?", "C'est quoi l'ONTT ?", "Où trouver des infos officielles sur le tourisme en Tunisie ?", "Qui s'occupe de la promotion touristique de la Tunisie ?"],
     "Quel site officiel consulter pour préparer un voyage en Tunisie ?"),
    ("Le printemps (mars à mai) et l'automne (septembre à novembre) offrent des températures idéales pour le patrimoine et le Sahara. L'été est privilégié pour les plages, et l'hiver est doux dans le sud.",
     ["Quelle est la meilleure période pour visiter la Tunisie ?", "Quand partir dans le Sahara tunisien ?", "Quelle saison choisir pour un voyage culturel en Tunisie ?", "Fait-il beau en Tunisie au printemps ?"],
     "Quand est-il préférable d'aller en Tunisie pour éviter la grosse chaleur ?"),

    # --- Destinations du Nord et du Cap Bon ---
    ("Tunis est la capitale. Elle séduit par sa médina historique, son centre-ville à l'architecture art déco autour de l'avenue Habib Bourguiba, ses musées et sa proximité avec Carthage et Sidi Bou Saïd.",
     ["Que visiter à Tunis ?", "Quels sont les incontournables de Tunis ?", "Parle-moi de la capitale tunisienne.", "Que voir dans le centre-ville de Tunis ?"],
     "Quelles visites recommandes-tu à Tunis ?"),
    ("Sidi Bou Saïd est un village perché surplombant le golfe de Tunis, célèbre pour ses maisons blanches, ses portes bleues, ses moucharabiehs et ses cafés panoramiques comme le Café des Délices.",
     ["Pourquoi Sidi Bou Saïd est-il célèbre ?", "Parle-moi du village de Sidi Bou Saïd.", "Où se trouve Sidi Bou Saïd ?", "Que voir à Sidi Bou Saïd ?"],
     "Décris-moi le village bleu et blanc près de Tunis."),
    ("Carthage fut la capitale punique puis une grande ville romaine. On peut y visiter les thermes d'Antonin, les ports puniques, l'amphithéâtre, la colline de Byrsa et les villas romaines.",
     ["Que voir à Carthage ?", "Quels monuments visiter à Carthage ?", "Quelle est l'histoire de Carthage ?", "Où se trouvent les thermes d'Antonin ?"],
     "Quels vestiges historiques peut-on découvrir à Carthage ?"),
    ("Tabarka et Aïn Draham, au nord-ouest, offrent des montagnes et forêts verdoyantes. Tabarka est réputée pour son fort génois, ses Aiguilles rocheuses, son festival de jazz et la plongée.",
     ["Que faire à Tabarka ?", "Parle-moi d'Aïn Draham et de la Kroumirie.", "Où faire de la plongée dans le nord de la Tunisie ?", "Y a-t-il des forêts en Tunisie ?"],
     "Quelles activités et paysages offre la région de Tabarka ?"),
    ("Hammamet est une grande station balnéaire du Cap Bon appréciée pour ses plages et sa médina fortifiée. Nabeul, toute proche, est la capitale tunisienne de la poterie et de la fleur d'oranger.",
     ["Que visiter à Hammamet ?", "Pourquoi Nabeul est-elle connue ?", "Que faire dans le Cap Bon ?", "Quelle ville du Cap Bon est célèbre pour sa poterie ?"],
     "Quelle est la spécialité artisanale de Nabeul près d'Hammamet ?"),

    # --- Sahel et Centre ---
    ("Sousse, la « Perle du Sahel », combine plages, Port El Kantaoui et patrimoine historique avec sa médina fortifiée, son Ribat et son musée archéologique riche en mosaïques romaines.",
     ["Que voir à Sousse ?", "Pourquoi appelle-t-on Sousse la Perle du Sahel ?", "Quels monuments visiter à Sousse ?", "Où se trouve Port El Kantaoui ?"],
     "Quels sont les atouts touristiques de la ville de Sousse ?"),
    ("Monastir est une ville côtière célèbre pour son imposant Ribat, sa marina, ses plages et le mausolée de Habib Bourguiba.",
     ["Que visiter à Monastir ?", "Quels sont les sites emblématiques de Monastir ?", "Parle-moi du Ribat de Monastir.", "Que voir près de la marina de Monastir ?"],
     "Quelles visites faire lors d'un passage à Monastir ?"),
    ("Mahdia est une ville portuaire authentique connue pour ses eaux turquoise, son cap d'Afrique, sa médina paisible, son cimetière marin et le tissage de la soie.",
     ["Que voir à Mahdia ?", "Pourquoi visiter Mahdia ?", "Quelle est la tradition artisanale de Mahdia ?", "Parle-moi des plages de Mahdia."],
     "Qu'est-ce qui fait le charme de la ville de Mahdia ?"),
    ("Kairouan est la capitale spirituelle de la Tunisie, célèbre pour la Grande Mosquée d'Oqba Ibn Nafi, la mosquée des Trois Portes, les bassins des Aghlabides, ses tapis et son makroudh.",
     ["Que visiter à Kairouan ?", "Pourquoi Kairouan est-elle une ville importante ?", "Quelle est la spécialité sucrée de Kairouan ?", "Parle-moi de la Grande Mosquée de Kairouan."],
     "Quels monuments et spécialités caractérisent Kairouan ?"),
    ("El Jem abrite l'un des plus grands amphithéâtres romains au monde, pouvant accueillir 35 000 spectateurs à l'époque romaine. Il accueille un festival international de musique symphonique.",
     ["C'est quoi l'amphithéâtre d'El Jem ?", "Quelle est la capacité du colisée d'El Jem ?", "Que se passe-t-il en été à El Jem ?", "Pourquoi El Jem est-elle célèbre ?"],
     "Quel monument antique exceptionnel peut-on visiter à El Jem ?"),

    # --- Sud et Sahara ---
    ("Djerba, l'« île des rêves », est réputée pour ses plages, ses villages blancs à menzels, les potiers de Guellala, la synagogue de la Ghriba et le street art de Djerbahood à Erriadh.",
     ["Que faire à Djerba ?", "Quels sont les incontournables de l'île de Djerba ?", "C'est quoi Djerbahood ?", "Parle-moi de Guellala et de la Ghriba."],
     "Quelles visites culturelles et plages trouve-t-on à Djerba ?"),
    ("Tozeur est la capitale du Jérid et la porte du désert. Elle est célèbre pour sa palmeraie de dattes Deglet Nour, son architecture en briques ocres et les oasis de montagne : Chebika, Tamerza et Midès.",
     ["Que visiter à Tozeur ?", "Quelles sont les oasis de montagne près de Tozeur ?", "Quelles dattes produit-on à Tozeur ?", "Parle-moi de Chebika et Tamerza."],
     "Que voir dans la région des oasis autour de Tozeur ?"),
    ("Douz, surnommée la « porte du Sahara », est entourée de dunes dorées. On y fait des excursions en dromadaire, 4x4 ou quad, et elle accueille le Festival international du Sahara.",
     ["Que faire à Douz ?", "Où faire une excursion à dos de dromadaire en Tunisie ?", "Quelle ville est appelée la porte du Sahara ?", "Quand se déroule le festival de Douz ?"],
     "Quelle destination tunisienne choisir pour découvrir les dunes du Sahara ?"),
    ("Matmata est un village berbère connu pour ses habitations troglodytiques creusées dans la roche. Le site a servi de décor célèbre à la saga Star Wars.",
     ["C'est quoi Matmata ?", "Où trouver des maisons troglodytiques en Tunisie ?", "Y a-t-il des décors de Star Wars en Tunisie ?", "Pourquoi visiter Matmata ?"],
     "Quel village berbère du sud tunisien est célèbre pour ses maisons souterraines ?"),
    ("Tataouine et ses environs abritent des villages berbères perchés comme Chenini et Douiret, ainsi que des ksour, anciens greniers fortifiés collectifs comme Ksar Ouled Soltane.",
     ["Que visiter autour de Tataouine ?", "C'est quoi un ksar ?", "Parle-moi de Chenini et Ksar Ouled Soltane.", "Quels villages berbères voir dans le sud ?"],
     "Qu'appelle-t-on les ksour dans la région de Tataouine ?"),
    ("Chott el-Jérid est le plus grand lac salé du Sahara tunisien, situé entre Tozeur et Kébili. Il est célèbre pour ses paysages de mirages au lever et au coucher du soleil.",
     ["Qu'est-ce que le Chott el-Jérid ?", "Où se trouve le grand lac salé en Tunisie ?", "Que voir entre Tozeur et Kébili ?", "Pourquoi le Chott el-Jérid est-il connu ?"],
     "Quel grand lac salé traverse-t-on dans le sud de la Tunisie ?"),

    # --- Patrimoine et UNESCO ---
    ("La Tunisie compte neuf sites inscrits à l'UNESCO : Médina de Tunis, Carthage, Amphithéâtre d'El Jem, Kerkouane, Médina de Sousse, Médina de Kairouan, Dougga, Parc national de l'Ichkeul et l'île de Djerba (inscrite en 2023).",
     ["Combien de sites UNESCO y a-t-il en Tunisie ?", "Liste des sites tunisiens inscrits au patrimoine mondial ?", "Djerba est-elle inscrite à l'UNESCO ?", "Quels sont les sites UNESCO en Tunisie ?"],
     "Peux-tu citer les sites tunisiens classés à l'UNESCO ?"),
    ("Le Musée national du Bardo à Tunis abrite l'une des plus riches collections de mosaïques romaines au monde ainsi que des pièces puniques, grecques, chrétiennes et islamiques.",
     ["Que voir au musée du Bardo ?", "Où se trouve le Musée national du Bardo ?", "Pourquoi le musée du Bardo est-il célèbre ?", "Quel musée de Tunis possède des mosaïques romaines ?"],
     "Quelle est la spécialité majeure du musée du Bardo ?"),
    ("Dougga (Thugga) est l'une des villes romaines les mieux conservées d'Afrique du Nord. On peut y admirer le Capitole, le théâtre, le mausolée libyco-punique et les thermes liciniens.",
     ["Parle-moi du site de Dougga.", "Que voir à Thugga ?", "Où se trouve le Capitole romain de Dougga ?", "Pourquoi visiter Dougga ?"],
     "Quels monuments principaux voit-on sur le site romain de Dougga ?"),
    ("Kerkouane, sur la côte du Cap Bon, est l'unique cité punique conservée sans avoir été reconstruite par les Romains.",
     ["Pourquoi Kerkouane est-elle unique ?", "Où se trouve la cité punique de Kerkouane ?", "Parle-moi du site de Kerkouane.", "Quel intérêt historique présente Kerkouane ?"],
     "Quelle particularité rend le site de Kerkouane unique ?"),
    ("Le Parc national de l'Ichkeul, près de Bizerte, est un site naturel classé à l'UNESCO qui accueille chaque hiver des centaines de milliers d'oiseaux migrateurs.",
     ["C'est quoi le parc de l'Ichkeul ?", "Où observer des oiseaux migrateurs en Tunisie ?", "Quel parc naturel tunisien est classé à l'UNESCO ?", "Où se trouve l'Ichkeul ?"],
     "Quel site naturel tunisien protège les oiseaux migrateurs près de Bizerte ?"),

    # --- Culture, artisanat et festivals ---
    ("L'artisanat tunisien comprend la poterie de Nabeul et Guellala, les tapis noués de Kairouan, la chéchia rouge de Tunis, le cuivre ciselé, la maroquinerie et les bijoux berbères en argent.",
     ["Quels souvenirs artisanaux acheter en Tunisie ?", "Parle-moi de l'artisanat tunisien.", "Où fabrique-t-on des tapis en Tunisie ?", "C'est quoi une chéchia ?"],
     "Quelles spécialités d'artisanat peut-on ramener de Tunisie ?"),
    ("Les vêtements traditionnels tunisiens comprennent la jebba (tunique ample), le sefsari (voile blanc traditionnel) et la fouta (étoffe rayée colorée).",
     ["Quels sont les habits traditionnels tunisiens ?", "C'est quoi une jebba ?", "Qu'est-ce que le sefsari ?", "Quelle est la tenue traditionnelle en Tunisie ?"],
     "Peux-tu citer trois vêtements traditionnels de Tunisie ?"),
    ("Le Festival international de Carthage a lieu chaque été dans l'amphithéâtre antique de Carthage. Il propose des concerts, du théâtre et de la danse.",
     ["C'est quoi le festival de Carthage ?", "Quand a lieu le Festival international de Carthage ?", "Où se déroule le festival de Carthage ?", "Quels spectacles voit-on au festival de Carthage ?"],
     "Où et quand se tient le grand festival d'été de Carthage ?"),
    ("Le Festival international du Sahara de Douz a lieu en hiver (souvent en décembre) et célèbre la culture nomade avec des courses de méharis, de la poésie et du folklore.",
     ["Parle-moi du festival de Douz.", "Que célèbre le Festival international du Sahara ?", "Quand se tient le festival du Sahara ?", "Y a-t-il des courses de dromadaires à Douz ?"],
     "Quel événement hivernal célèbre la culture saharienne à Douz ?"),
    ("Le malouf est la musique arabo-andalouse traditionnelle de Tunisie, jouée notamment avec le oud, la darbouka, le violon et le qanoun.",
     ["C'est quoi le malouf ?", "Quelle est la musique traditionnelle tunisienne ?", "Quels instruments utilise le malouf ?", "Où écoute-t-on du malouf en Tunisie ?"],
     "Comment s'appelle la musique arabo-andalouse emblématique de la Tunisie ?"),

    # --- Gastronomie ---
    ("Le couscous tunisien est le plat national. Préparé avec de la semoule cuite à la vapeur, une sauce tomate épicée, des pois chiches et des légumes, il est servi avec de l'agneau, du poulet ou du poisson.",
     ["Quel est le plat national de la Tunisie ?", "Comment est préparé le couscous tunisien ?", "Peut-on manger du couscous au poisson en Tunisie ?", "Parle-moi du couscous tunisien."],
     "En quoi consiste le couscous traditionnel en Tunisie ?"),
    ("La brik à l'œuf est une fine feuille de malsouka frite et croustillante, garnie d'un œuf mollet, de thon, de persil et de câpres.",
     ["C'est quoi une brik à l'œuf ?", "Que met-on dans une brik tunisienne ?", "Quelle entrée typique goûter en Tunisie ?", "Comment s'appelle la feuille utilisée pour la brik ?"],
     "Quels ingrédients composent une brik tunisienne classique ?"),
    ("La harissa est une purée de piments rouges séchés, ail, coriandre et carvi, utilisée comme condiment emblématique de la cuisine tunisienne.",
     ["De quoi est faite la harissa ?", "Quelle est l'épice ou sauce typique de Tunisie ?", "La cuisine tunisienne est-elle épicée ?", "Quels sont les ingrédients de la harissa ?"],
     "Comment fabrique-t-on la harissa en Tunisie ?"),
    ("Le lablabi est un plat populaire hivernal à base de pois chiches mijotés au cumin et à l'ail, versés sur du pain rassis avec huile d'olive, harissa, thon, câpres et œuf poché.",
     ["C'est quoi le lablabi ?", "Quel plat chaud populaire manger en hiver en Tunisie ?", "Que contient un bol de lablabi ?", "Parle-moi de la cuisine de rue tunisienne."],
     "Peux-tu me décrire le plat tunisien appelé lablabi ?"),
    ("L'ojja est une sauce tomate épicée aux poivrons et à l'ail dans laquelle cuisent des œufs et souvent des merguez, des crevettes ou des fruits de mer.",
     ["C'est quoi une ojja ?", "Qu'est-ce que l'ojja aux crevettes ou merguez ?", "Parle-moi du plat appelé ojja.", "Avec quoi prépare-t-on l'ojja ?"],
     "Quelle est la recette de base de l'ojja tunisienne ?"),
    ("Le makroudh de Kairouan est une pâtisserie de semoule fourrée aux dattes et trempée dans du miel. Le bambalouni est un beignet sucré populaire à Sidi Bou Saïd.",
     ["Quelles pâtisseries tunisiennes goûter ?", "C'est quoi le makroudh ?", "Où manger un bon bambalouni ?", "Quels sont les desserts typiques de Tunisie ?"],
     "Quelle différence entre le makroudh et le bambalouni ?"),
    ("L'assida zgougou est une crème sucrée aux pignons de pin d'Alep parfumée à la fleur d'oranger, dégustée lors du Mouled.",
     ["C'est quoi l'assida zgougou ?", "Quel dessert tunisien prépare-t-on pour le Mouled ?", "Avec quel ingrédient fait-on le zgougou ?", "Parle-moi de l'assida zgougou."],
     "À quelle occasion et avec quoi prépare-t-on l'assida zgougou ?"),
    ("En Tunisie, le thé vert à la menthe avec des pignons de pin et le café turc à l'eau de fleur d'oranger sont des boissons conviviales emblématiques.",
     ["Quelle boisson typique boire en Tunisie ?", "Comment est servi le thé en Tunisie ?", "Que boit-on dans un café maure ?", "Met-on des pignons dans le thé tunisien ?"],
     "Quelles sont les boissons chaudes traditionnelles en Tunisie ?"),

    # --- Transport et conseils pratiques ---
    ("Les principaux aéroports internationaux de Tunisie sont Tunis-Carthage, Enfidha-Hammamet, Monastir Habib Bourguiba, Djerba-Zarzis, Tozeur-Nefta, Sfax-Thyna et Tabarka-Aïn Draham.",
     ["Quels sont les aéroports internationaux en Tunisie ?", "Par quel aéroport arriver pour aller à Djerba ?", "Quel aéroport dessert Hammamet ou Sousse ?", "Combien d'aéroports touristiques en Tunisie ?"],
     "Cite les principaux aéroports internationaux tunisiens."),
    ("Pour voyager entre les villes, le louage (minibus collectif blanc) est rapide et économique. On dispose aussi des trains SNCFT et des bus régionaux SNTRI.",
     ["Comment se déplacer entre les villes en Tunisie ?", "C'est quoi un louage ?", "Y a-t-il des trains en Tunisie ?", "Quel transport pas cher utiliser en Tunisie ?"],
     "Comment fonctionnent les transports interurbains en Tunisie ?"),
    ("À Tunis, le train léger TGM relie le centre-ville à La Goulette, Carthage, Sidi Bou Saïd et La Marsa.",
     ["Comment aller de Tunis à Sidi Bou Saïd en train ?", "C'est quoi le TGM ?", "Comment rejoindre Carthage depuis le centre de Tunis ?", "Quelle ligne de train dessert La Marsa ?"],
     "Quel train permet de visiter la banlieue nord de Tunis ?"),
    ("Dans les souks des médinas, le marchandage est habituel : il se fait avec le sourire, poliment et en comparant les prix.",
     ["Faut-il négocier dans les souks en Tunisie ?", "Comment marchander dans une médina ?", "Le marchandage est-il accepté ?", "Des conseils pour faire du shopping dans les souks ?"],
     "Quelle attitude adopter pour acheter dans un souk tunisien ?"),
    ("Les prises électriques en Tunisie sont de type C et E (230 V, 50 Hz), compatibles avec les appareils européens. Il est conseillé de boire de l'eau en bouteille capsulée.",
     ["Quel type de prise électrique en Tunisie ?", "Faut-il un adaptateur électrique en Tunisie ?", "Peut-on boire l'eau du robinet en Tunisie ?", "Quel est le voltage en Tunisie ?"],
     "Ai-je besoin d'un adaptateur de prise et l'eau est-elle conseillée en bouteille ?"),
    ("Dans les mosquées et synagogues, une tenue respectueuse couvrant les épaules et les genoux est demandée, et il faut retirer ses chaussures pour entrer dans la salle de prière.",
     ["Comment s'habiller pour visiter une mosquée en Tunisie ?", "Faut-il enlever ses chaussures dans les mosquées ?", "Quelles règles respecter dans les lieux de culte ?", "Quelle tenue pour entrer dans une synagogue ?"],
     "Quelles consignes vestimentaires respecter dans les lieux de culte tunisiens ?"),

    # --- Chiffres clés ---
    ("La Tunisie compte environ 1 300 kilomètres de côtes méditerranéennes, 9 sites UNESCO et 24 gouvernorats.",
     ["Combien de kilomètres de côtes a la Tunisie ?", "Combien y a-t-il de gouvernorats en Tunisie ?", "Donne-moi quelques chiffres clés sur la Tunisie.", "La Tunisie en quelques chiffres ?"],
     "Quelle est la longueur du littoral tunisien et le nombre de sites UNESCO ?"),

    # --- Ce que l'assistant ne sait pas ---
    ("Je n'ai pas accès aux tarifs en temps réel des hôtels ni des billets d'avion. Pour réserver ou connaître les prix exacts, consultez " + CONTACT + " ou une agence de voyages.",
     ["Quel est le prix d'un vol Paris-Tunis demain ?", "Combien coûte une nuit d'hôtel à Hammamet ce week-end ?", "Peux-tu me réserver un hôtel à Djerba ?", "Donne-moi le tarif exact d'un billet d'avion."],
     "Peux-tu me donner le prix en direct d'une chambre d'hôtel à Sousse ?"),
    ("Je n'ai pas les conditions exactes de visa pour chaque nationalité. Vérifiez auprès du consulat de Tunisie de votre pays ou sur " + CONTACT + ".",
     ["Ai-je besoin d'un visa pour entrer en Tunisie ?", "Combien de temps dure le visa touristique ?", "Quelles sont les formalités d'entrée exactes pour ma nationalité ?", "Peux-tu vérifier mon passeport pour la Tunisie ?"],
     "Faut-il obligatoirement un visa selon mon pays d'origine ?"),
    ("Je n'ai pas accès aux prévisions météo en direct. Pour connaître le temps du jour, consultez un service météo ou l'Institut National de la Météorologie (INM).",
     ["Quel temps fait-il à Tunis aujourd'hui ?", "Quelle est la météo demain à Djerba ?", "Va-t-il pleuvoir ce week-end à Sousse ?", "Donne-moi la température actuelle à Tozeur."],
     "Quelle est la météo exacte en ce moment à Hammamet ?"),
]


def exemple(question, reponse):
    return {"messages": [{"role": "system", "content": SYSTEME},
                         {"role": "user", "content": question},
                         {"role": "assistant", "content": reponse}]}


if __name__ == "__main__":
    train = [exemple(q, rep) for rep, questions, _ in FAITS for q in questions]
    test = [exemple(q_test, rep) for rep, _, q_test in FAITS]
    random.Random(0).shuffle(train)
    for nom, lignes in (("train.jsonl", train), ("test.jsonl", test)):
        with open(nom, "w", encoding="utf-8") as f:
            for ligne in lignes:
                f.write(json.dumps(ligne, ensure_ascii=False) + "\n")
    print(f"{len(FAITS)} faits -> {len(train)} exemples d'entraînement, {len(test)} questions de test")
