#!/usr/bin/env python3
"""Writes Cate's support page and privacy policy in every language the app ships in.

Names of buttons and screens must match the app's own text, in its Localizable.xcstrings.
"""
from datetime import date
from pathlib import Path
from shutil import copy

EMAIL = "jay.medina.apps@gmail.com"
UPDATED = date(2026, 12, 25)
MAIL = f'<a href="mailto:{EMAIL}?subject=Cate">{EMAIL}</a>'
GITHUB = "https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement"
GOOGLE = "https://policies.google.com/technologies/partner-sites?hl="  # plus the language
REFUNDS = "https://reportaproblem.apple.com"

# Each section is (heading, paragraphs). A list inside the paragraphs becomes bullets.
TEXT = {
    "en": {
        "language": "English", "support": "Support", "privacy": "Privacy policy", "nav": "Pages", "languages": "Languages",
        "updated": "Last updated: December 25, 2026",
        "privacy_intro": "Cate is a fasting timer for iPhone, made by Jose Medina. Your fasts stay on your phone, and there's no account. The app is free because it shows a few small ads from Google, which receives some data to show them. Your fasts are never part of that, and one payment removes the ads.",
        "privacy_sections": [
            ("What the app stores", ["All of this is kept on your phone:", [
                "Your fasts: when each one started and ended, its goal and its plan.",
                "Your settings: your plan, reminders, schedule and appearance.",
                "Notes about crashes and other problems. Your fasts aren't in them."]]),
            ("When something leaves your phone", ["Only in these cases:", [
                "<strong>Backups.</strong> If you back up your phone to iCloud or a computer, your fasts and settings are part of the backup. The problem notes aren't.",
                "<strong>Ads.</strong> The app contacts Google to show ads. The next section says what Google receives.",
                "<strong>Purchases.</strong> If you pay to remove ads, Apple handles the payment. I see sales figures, but not your name or card.",
                "<strong>Files you share.</strong> You can export your history or share problem reports. They go only where you send them.",
                "<strong>Apple's crash reports.</strong> If you've chosen in iOS Settings to share analytics with app developers, Apple may send me crash reports and usage figures. They don't include your fasts or tell me who you are.",
                "<strong>Emails to me.</strong> If you write, I get your address and whatever you send. I use it only to help you."]]),
            ("Ads", ["Small ads from Google AdMob appear under your history and stats. Google and the ad companies it works with may receive:", [
                "Your IP address, which shows roughly where you are. The app never asks for your location.",
                "Identifiers for your device or for the app on it.",
                "Which ads you see and tap, and how you use the parts of the app that show them.",
                "Technical details, such as your iPhone model, crashes in Google's ad software and how well it runs."],
                "Google uses this to show and measure ads, to prevent fraud and to improve its services. Your fasts, plan and streaks are never sent to Google.",
                "I've asked Google not to personalize the ads. The app also doesn't ask to track you across other companies' apps and websites, so iOS keeps your phone's advertising identifier from Google.",
                "Each time the app opens, it asks Google whether the law where you are requires your consent. If it does, such as in the EU and the UK, you're asked before any ad loads. You can change your answer in Settings &gt; Help and privacy &gt; Ad privacy choices.",
                "If you pay to remove ads, they disappear right away, and the app no longer contacts Google from the next time you open it.",
                f'Google explains <a href="{GOOGLE}en">how it uses data from apps like this one</a>.']),
            ("How to delete your data", [[
                "One fast: open History and swipe it to the left.",
                "All your fasts: go to Settings &gt; Your data &gt; Delete all fasts.",
                "Everything, including settings and problem notes: delete the app.",
                "Backups: older ones can still contain your data. You manage them in iOS Settings or on your computer.",
                "Data Google received for ads: Google keeps it, not me, and its page linked above explains your choices.",
                "Emails: ask me and I'll delete them."]]),
            ("This website", [f'These pages have no cookies or analytics of mine. GitHub hosts them and may record visitors\' IP addresses. See <a href="{GITHUB}">GitHub\'s privacy statement</a>.']),
            ("Changes and questions", [f"If this policy changes, the new version will be here with a new date. Questions? Write to {MAIL}."]),
        ],
        "support_intro": f"Need help with Cate, or found a bug? Write to {MAIL}.",
        "support_sections": [
            ("My reminders don't arrive", ["Check that notifications are allowed for Cate in iOS Settings, and that the reminder is on in Cate's Settings, under Reminders. A Focus such as Do Not Disturb can also hold them back."]),
            ("I forgot to stop my fast", ["Once you're past your goal, tap “Already stopped?” on the main screen and set when you really stopped."]),
            ("I forgot to log a fast, or a time is wrong", ["Open History. Tap + to add a past fast, or tap a fast to fix its times."]),
            ("I'm moving to a new iPhone", ["Your fasts move with an iCloud or computer backup, or when you transfer directly from your old iPhone. The CSV export is for your own use: Cate can't read it back in."]),
            ("Why are there ads?", ["They keep Cate free. They only appear under your history and stats, never next to the timer. To remove them for good, go to Settings &gt; Ads and pay once."]),
            ("I paid, but I still see ads", [f'Go to Settings &gt; Ads &gt; Restore purchases, signed in to the App Store with the Apple Account you paid with. This also works on a new iPhone. It\'s free. Apple handles refunds, at <a href="{REFUNDS}">reportaproblem.apple.com</a>.']),
            ("How do I delete my data?", ["Go to Settings &gt; Your data &gt; Delete all fasts. This can't be undone. To remove everything, delete the app."]),
            ("The app crashed", [f"Go to Settings &gt; Problem reports &gt; Share problem reports and email the file to {MAIL}. Your fasts aren't in it."]),
            ("Is fasting right for me?", ["Cate is a timer and doesn't give medical advice. Talk to a doctor before you fast if you're pregnant or breastfeeding, are under 18, have diabetes or another condition, take medication, or have had an eating disorder."]),
        ],
    },
    "de": {
        "language": "Deutsch", "support": "Hilfe", "privacy": "Datenschutzerklärung", "nav": "Seiten", "languages": "Sprachen",
        "updated": "Zuletzt aktualisiert: 25. Dezember 2026",
        "privacy_intro": "Cate ist ein Fasten-Timer für das iPhone, entwickelt von Jose Medina. Deine Fastendaten bleiben auf deinem iPhone, und du brauchst kein Konto. Die App ist kostenlos, weil sie ein paar kleine Anzeigen von Google zeigt. Dafür erhält Google einige Daten, aber nie deine Fastendaten. Mit einer einmaligen Zahlung verschwindet die Werbung.",
        "privacy_sections": [
            ("Was die App speichert", ["All das liegt auf deinem iPhone:", [
                "Deine Fastenzeiten: Beginn, Ende, Ziel und Plan.",
                "Deine Einstellungen: Plan, Erinnerungen, Zeitplan und Erscheinungsbild.",
                "Notizen zu Abstürzen und anderen Problemen. Deine Fastendaten stehen nicht darin."]]),
            ("Wann etwas dein iPhone verlässt", ["Nur in diesen Fällen:", [
                "<strong>Backups.</strong> Wenn du dein iPhone in iCloud oder auf einem Computer sicherst, gehören deine Fastendaten und Einstellungen zum Backup. Die Problemnotizen nicht.",
                "<strong>Werbung.</strong> Um Anzeigen zu zeigen, nimmt die App Kontakt zu Google auf. Was Google erhält, steht im nächsten Abschnitt.",
                "<strong>Käufe.</strong> Wenn du dafür zahlst, die Werbung zu entfernen, wickelt Apple die Zahlung ab. Ich sehe Verkaufszahlen, aber weder deinen Namen noch deine Karte.",
                "<strong>Dateien, die du teilst.</strong> Du kannst deinen Verlauf exportieren oder Problemberichte teilen. Sie gehen nur dorthin, wohin du sie schickst.",
                "<strong>Absturzberichte von Apple.</strong> Wenn du in den iOS-Einstellungen erlaubt hast, Analysedaten mit App-Entwicklern zu teilen, kann Apple mir Absturzberichte und Nutzungszahlen schicken. Sie enthalten keine Fastendaten und verraten mir nicht, wer du bist.",
                "<strong>E-Mails an mich.</strong> Wenn du schreibst, bekomme ich deine Adresse und das, was du schickst. Ich nutze es nur, um dir zu helfen."]]),
            ("Werbung", ["Unter Verlauf und Statistik erscheinen kleine Anzeigen von Google AdMob. Google und die Werbefirmen, mit denen Google zusammenarbeitet, können Folgendes erhalten:", [
                "Deine IP-Adresse, die ungefähr verrät, wo du bist. Die App fragt nie nach deinem Standort.",
                "Kennungen für dein Gerät oder für die App darauf.",
                "Welche Anzeigen du siehst und antippst und wie du die Teile der App nutzt, in denen sie erscheinen.",
                "Technische Angaben, zum Beispiel dein iPhone-Modell, Abstürze der Werbesoftware von Google und wie gut sie läuft."],
                "Google nutzt das, um Anzeigen zu zeigen und zu messen, Betrug zu verhindern und seine Dienste zu verbessern. Deine Fastenzeiten, dein Plan und deine Serien gehen nie an Google.",
                "Ich habe Google angewiesen, die Werbung nicht zu personalisieren. Die App bittet auch nicht darum, dich über Apps und Websites anderer Unternehmen hinweg zu verfolgen. Deshalb gibt iOS die Werbe-ID deines iPhones nicht an Google weiter.",
                "Bei jedem Öffnen fragt die App bei Google nach, ob an deinem Ort eine Einwilligung vorgeschrieben ist. Wenn ja, zum Beispiel in der EU und in Großbritannien, wirst du gefragt, bevor eine Anzeige geladen wird. Deine Antwort kannst du unter Einstellungen &gt; Hilfe und Datenschutz &gt; Datenschutz bei Werbung ändern.",
                "Wenn du dafür zahlst, die Werbung zu entfernen, verschwindet sie sofort, und ab dem nächsten Öffnen nimmt die App keinen Kontakt zu Google mehr auf.",
                f'Google erklärt, <a href="{GOOGLE}de">wie es Daten aus Apps wie dieser verwendet</a>.']),
            ("So löschst du deine Daten", [[
                "Einen Eintrag: Öffne den Verlauf und wische ihn nach links.",
                "Alle Einträge: Einstellungen &gt; Deine Daten &gt; Alle Einträge löschen.",
                "Alles, auch Einstellungen und Problemnotizen: Lösche die App.",
                "Backups: Ältere können deine Daten noch enthalten. Du verwaltest sie in den iOS-Einstellungen oder auf deinem Computer.",
                "Daten, die Google für Werbung erhalten hat: Sie liegen bei Google, nicht bei mir. Welche Möglichkeiten du hast, steht auf der oben verlinkten Seite von Google.",
                "E-Mails: Sag mir Bescheid, dann lösche ich sie."]]),
            ("Diese Website", [f'Ich verwende auf diesen Seiten keine Cookies und keine Analysedienste. GitHub stellt sie bereit und kann IP-Adressen speichern. Mehr dazu in der <a href="{GITHUB}">Datenschutzerklärung von GitHub</a>.']),
            ("Änderungen und Fragen", [f"Wenn sich diese Erklärung ändert, steht die neue Fassung hier mit neuem Datum. Fragen? Schreib an {MAIL}."]),
        ],
        "support_intro": f"Brauchst du Hilfe mit Cate oder hast du einen Fehler gefunden? Schreib an {MAIL}.",
        "support_sections": [
            ("Meine Erinnerungen kommen nicht an", ["Prüfe, ob Mitteilungen für Cate in den iOS-Einstellungen erlaubt sind und ob die Erinnerung in den Einstellungen von Cate unter „Erinnerungen“ an ist. Auch ein Fokus wie „Nicht stören“ kann sie zurückhalten."]),
            ("Ich habe vergessen, mein Fasten zu beenden", ["Sobald dein Ziel erreicht ist, tippe auf dem Hauptbildschirm auf „Schon aufgehört?“ und stelle ein, wann du wirklich aufgehört hast."]),
            ("Ein Eintrag fehlt oder eine Zeit stimmt nicht", ["Öffne den Verlauf. Tippe auf +, um vergangenes Fasten hinzuzufügen, oder auf einen Eintrag, um die Zeiten zu korrigieren."]),
            ("Ich wechsle auf ein neues iPhone", ["Deine Fastendaten ziehen mit einem Backup aus iCloud oder vom Computer um, oder wenn du direkt vom alten iPhone überträgst. Der CSV-Export ist nur für dich: Cate kann ihn nicht wieder einlesen."]),
            ("Warum gibt es Werbung?", ["Sie macht Cate kostenlos. Sie erscheint nur unter Verlauf und Statistik, nie neben dem Timer. Unter Einstellungen &gt; Werbung kannst du sie mit einer einmaligen Zahlung für immer entfernen."]),
            ("Ich habe bezahlt, sehe aber noch Werbung", [f'Tippe auf Einstellungen &gt; Werbung &gt; Käufe wiederherstellen. Im App Store musst du mit dem Apple Account angemeldet sein, mit dem du bezahlt hast. Das klappt auch auf einem neuen iPhone und kostet nichts. Erstattungen übernimmt Apple unter <a href="{REFUNDS}">reportaproblem.apple.com</a>.']),
            ("Wie lösche ich meine Daten?", ["Einstellungen &gt; Deine Daten &gt; Alle Einträge löschen. Das lässt sich nicht rückgängig machen. Um alles zu entfernen, lösche die App."]),
            ("Die App ist abgestürzt", [f"Tippe auf Einstellungen &gt; Probleme &gt; Berichte teilen und schick die Datei an {MAIL}. Deine Fastendaten stehen nicht darin."]),
            ("Ist Fasten das Richtige für mich?", ["Cate ist ein Timer und gibt keinen medizinischen Rat. Hol dir vor dem Fasten ärztlichen Rat, wenn du schwanger bist oder stillst, unter 18 bist, Diabetes oder eine andere Erkrankung hast, Medikamente nimmst oder eine Essstörung hattest."]),
        ],
    },
    "es": {
        "language": "Español", "support": "Ayuda", "privacy": "Política de privacidad", "nav": "Páginas", "languages": "Idiomas",
        "updated": "Última actualización: 25 de diciembre de 2026",
        "privacy_intro": "Cate es un temporizador de ayuno para iPhone, creado por Jose Medina. Tus ayunos se quedan en tu teléfono y no hace falta crear una cuenta. La app es gratis porque muestra unos pocos anuncios pequeños de Google, que recibe algunos datos para mostrarlos. Tus ayunos nunca forman parte de esos datos, y con un solo pago se quitan los anuncios.",
        "privacy_sections": [
            ("Qué guarda la app", ["Todo esto se guarda en tu teléfono:", [
                "Tus ayunos: cuándo empezó y terminó cada uno, su meta y su plan.",
                "Tus ajustes: plan, recordatorios, horario y apariencia.",
                "Notas sobre cierres inesperados y otros problemas. No incluyen tus ayunos."]]),
            ("Cuándo sale algo de tu teléfono", ["Solo en estos casos:", [
                "<strong>Copias de seguridad.</strong> Si haces una copia de tu teléfono en iCloud o en una computadora u ordenador, tus ayunos y ajustes forman parte de ella. Las notas de problemas no.",
                "<strong>Anuncios.</strong> La app se conecta con Google para mostrar anuncios. En la siguiente sección se explica qué recibe Google.",
                "<strong>Compras.</strong> Si pagas para quitar los anuncios, Apple gestiona el pago. Yo veo cifras de ventas, pero no tu nombre ni tu tarjeta.",
                "<strong>Archivos que compartes.</strong> Puedes exportar tu historial o compartir informes de problemas. Solo llegan a donde tú los envíes.",
                "<strong>Informes de fallos de Apple.</strong> Si en Ajustes de iOS elegiste compartir datos de análisis con desarrolladores de apps, Apple puede enviarme informes de fallos y cifras de uso. No incluyen tus ayunos ni me dicen quién eres.",
                "<strong>Correos que me envías.</strong> Si me escribes, recibo tu dirección y lo que mandes. Solo lo uso para ayudarte."]]),
            ("Anuncios", ["Bajo tu historial y tus estadísticas aparecen anuncios pequeños de Google AdMob. Google y las empresas de publicidad con las que trabaja pueden recibir:", [
                "Tu dirección IP, que indica más o menos dónde estás. La app nunca te pide tu ubicación.",
                "Identificadores de tu dispositivo o de la app instalada en él.",
                "Qué anuncios ves y tocas, y cómo usas las partes de la app donde aparecen.",
                "Detalles técnicos, como el modelo de tu iPhone, los fallos del software de anuncios de Google y qué tal funciona."],
                "Google usa estos datos para mostrar y medir anuncios, evitar fraudes y mejorar sus servicios. Tus ayunos, tu plan y tus rachas nunca se envían a Google.",
                "Le he indicado a Google que no personalice los anuncios. La app tampoco te pide permiso para rastrearte en apps y sitios web de otras empresas, así que iOS no le da a Google el identificador de publicidad de tu teléfono.",
                "Cada vez que se abre, la app consulta a Google si la ley del lugar donde estás exige tu consentimiento. Si es así, como en la UE y el Reino Unido, se te pregunta antes de cargar cualquier anuncio. Puedes cambiar tu respuesta en Ajustes &gt; Ayuda y privacidad &gt; Privacidad de los anuncios.",
                "Si pagas para quitar los anuncios, desaparecen al momento, y la app deja de conectarse con Google a partir de la próxima vez que la abras.",
                f'Google explica <a href="{GOOGLE}es">cómo usa los datos de apps como esta</a>.']),
            ("Cómo eliminar tus datos", [[
                "Un ayuno: abre Historial y deslízalo hacia la izquierda.",
                "Todos tus ayunos: ve a Ajustes &gt; Tus datos &gt; Eliminar todos los ayunos.",
                "Todo, incluidos los ajustes y las notas de problemas: elimina la app.",
                "Copias de seguridad: las anteriores pueden conservar tus datos. Se gestionan en Ajustes de iOS o en tu computadora u ordenador.",
                "Datos que recibió Google para los anuncios: los guarda Google, no yo. En su página, enlazada más arriba, se explican tus opciones.",
                "Correos: pídemelo y los elimino."]]),
            ("Este sitio web", [f'En estas páginas no uso cookies ni herramientas de análisis. GitHub las aloja y puede registrar la dirección IP de quien las visita. Consulta la <a href="{GITHUB}">declaración de privacidad de GitHub</a>.']),
            ("Cambios y preguntas", [f"Si esta política cambia, la nueva versión estará aquí con otra fecha. ¿Preguntas? Escribe a {MAIL}."]),
        ],
        "support_intro": f"¿Necesitas ayuda con Cate o encontraste un error? Escribe a {MAIL}.",
        "support_sections": [
            ("No me llegan los recordatorios", ["Comprueba que las notificaciones de Cate estén permitidas en Ajustes de iOS y que el recordatorio esté activado en los ajustes de Cate, en Recordatorios. Un modo de concentración como No molestar también puede retenerlos."]),
            ("Olvidé terminar mi ayuno", ["Cuando hayas pasado tu meta, toca «¿Ya terminaste?» en la pantalla principal e indica cuándo terminaste de verdad."]),
            ("Olvidé registrar un ayuno o una hora está mal", ["Abre Historial. Toca + para añadir un ayuno anterior, o toca un ayuno para corregir las horas."]),
            ("Voy a cambiar de iPhone", ["Tus ayunos pasan al nuevo con una copia de seguridad, en iCloud o en una computadora u ordenador, o si transfieres los datos directamente desde el iPhone anterior. El archivo CSV es para ti: Cate no puede volver a importarlo."]),
            ("¿Por qué hay anuncios?", ["Gracias a ellos, Cate es gratis. Solo aparecen bajo tu historial y tus estadísticas, nunca junto al temporizador. Para quitarlos para siempre, ve a Ajustes &gt; Anuncios y paga una sola vez."]),
            ("Pagué, pero sigo viendo anuncios", [f'Ve a Ajustes &gt; Anuncios &gt; Restaurar compras, con la sesión iniciada en el App Store con la cuenta de Apple con la que pagaste. También funciona en un iPhone nuevo y no cuesta nada. De los reembolsos se encarga Apple, en <a href="{REFUNDS}">reportaproblem.apple.com</a>.']),
            ("¿Cómo elimino mis datos?", ["Ve a Ajustes &gt; Tus datos &gt; Eliminar todos los ayunos. No se puede deshacer. Para quitarlo todo, elimina la app."]),
            ("La app se cerró de golpe", [f"Ve a Ajustes &gt; Informes de problemas &gt; Compartir informes de problemas y envía el archivo a {MAIL}. No incluye tus ayunos."]),
            ("¿El ayuno es para mí?", ["Cate es un temporizador y no da consejos médicos. Consulta con un profesional de la salud antes de ayunar en caso de embarazo o lactancia, si tienes menos de 18 años, si tienes diabetes u otra enfermedad, si tomas medicamentos o si has tenido un trastorno alimentario."]),
        ],
    },
    "fr": {
        "language": "Français", "support": "Aide", "privacy": "Politique de confidentialité", "nav": "Pages", "languages": "Langues",
        "updated": "Dernière mise à jour : 25 décembre 2026",
        "privacy_intro": "Cate est un minuteur de jeûne pour iPhone, créé par Jose Medina. Tes jeûnes restent sur ton téléphone, et il n'y a pas de compte à créer. L'app est gratuite parce qu'elle affiche quelques petites pubs de Google, qui reçoit certaines données pour les afficher. Tes jeûnes n'en font jamais partie, et un seul paiement supprime les pubs.",
        "privacy_sections": [
            ("Ce que l'app enregistre", ["Tout ceci est conservé sur ton téléphone :", [
                "Tes jeûnes : le début, la fin, l'objectif et le plan de chacun.",
                "Tes réglages : plan, rappels, horaires et apparence.",
                "Des notes sur les plantages et autres problèmes. Tes jeûnes n'y figurent pas."]]),
            ("Quand quelque chose quitte ton téléphone", ["Uniquement dans ces cas :", [
                "<strong>Sauvegardes.</strong> Si tu sauvegardes ton téléphone sur iCloud ou sur un ordinateur, tes jeûnes et tes réglages en font partie. Les notes sur les problèmes, non.",
                "<strong>Pubs.</strong> L'app contacte Google pour afficher des pubs. La section suivante explique ce que Google reçoit.",
                "<strong>Achats.</strong> Si tu paies pour supprimer les pubs, Apple s'occupe du paiement. Je vois des chiffres de vente, mais ni ton nom ni ta carte.",
                "<strong>Fichiers que tu partages.</strong> Tu peux exporter ton historique ou partager des rapports de problèmes. Ils ne vont que là où tu les envoies.",
                "<strong>Rapports de plantage d'Apple.</strong> Si tu as choisi, dans les réglages d'iOS, de partager les données d'analyse avec les développeurs d'apps, Apple peut m'envoyer des rapports de plantage et des chiffres d'utilisation. Ils ne contiennent pas tes jeûnes et ne me disent pas qui tu es.",
                "<strong>E-mails que tu m'envoies.</strong> Si tu m'écris, je reçois ton adresse et ce que tu envoies. Je m'en sers uniquement pour t'aider."]]),
            ("Pubs", ["De petites pubs de Google AdMob s'affichent sous ton historique et tes stats. Google et les sociétés publicitaires avec lesquelles il travaille peuvent recevoir :", [
                "Ton adresse IP, qui indique à peu près où tu es. L'app ne demande jamais ta position.",
                "Des identifiants de ton appareil ou de l'app installée dessus.",
                "Les pubs que tu vois et que tu touches, et la façon dont tu utilises les parties de l'app où elles s'affichent.",
                "Des détails techniques, comme ton modèle d'iPhone, les plantages du logiciel publicitaire de Google et son bon fonctionnement."],
                "Google s'en sert pour afficher et mesurer les pubs, empêcher la fraude et améliorer ses services. Tes jeûnes, ton plan et tes séries ne sont jamais envoyés à Google.",
                "J'ai demandé à Google de ne pas personnaliser les pubs. L'app ne demande pas non plus à te suivre dans les apps et sur les sites web d'autres sociétés : iOS ne donne donc pas à Google l'identifiant publicitaire de ton téléphone.",
                "À chaque ouverture, l'app demande à Google si la loi exige ton consentement là où tu es. Si c'est le cas, comme dans l'UE et au Royaume-Uni, la question t'est posée avant qu'une pub se charge. Tu peux changer ta réponse dans Réglages &gt; Aide et vie privée &gt; Confidentialité des pubs.",
                "Si tu paies pour supprimer les pubs, elles disparaissent tout de suite, et l'app ne contacte plus Google à partir de la prochaine ouverture.",
                f'Google explique <a href="{GOOGLE}fr">comment il utilise les données d\'apps comme celle-ci</a>.']),
            ("Comment supprimer tes données", [[
                "Un jeûne : ouvre l'historique et balaie-le vers la gauche.",
                "Tous tes jeûnes : va dans Réglages &gt; Tes données &gt; Supprimer tous les jeûnes.",
                "Tout, y compris les réglages et les notes sur les problèmes : supprime l'app.",
                "Sauvegardes : les plus anciennes peuvent encore contenir tes données. Tu les gères dans les réglages d'iOS ou sur ton ordinateur.",
                "Données reçues par Google pour les pubs : c'est Google qui les conserve, pas moi. Sa page, en lien plus haut, explique tes options.",
                "E-mails : demande-moi et je les supprimerai."]]),
            ("Ce site web", [f'Je n\'utilise ni cookies ni outils d\'analyse sur ces pages. GitHub les héberge et peut enregistrer l\'adresse IP des visiteurs. Voir la <a href="{GITHUB}">déclaration de confidentialité de GitHub</a>.']),
            ("Modifications et questions", [f"Si cette politique change, la nouvelle version sera publiée ici avec une nouvelle date. Des questions ? Écris à {MAIL}."]),
        ],
        "support_intro": f"Besoin d'aide avec Cate, ou tu as trouvé un bug ? Écris à {MAIL}.",
        "support_sections": [
            ("Mes rappels n'arrivent pas", ["Vérifie que les notifications de Cate sont autorisées dans les réglages d'iOS et que le rappel est activé dans les réglages de Cate, sous Rappels. Un mode de concentration comme Ne pas déranger peut aussi les retenir."]),
            ("J'ai oublié d'arrêter mon jeûne", ["Une fois ton objectif dépassé, touche « Tu as déjà arrêté ? » sur l'écran principal et indique quand tu as vraiment arrêté."]),
            ("J'ai oublié de noter un jeûne, ou une heure est fausse", ["Ouvre l'historique. Touche + pour ajouter un jeûne passé, ou touche un jeûne pour corriger les heures."]),
            ("Je change d'iPhone", ["Tes jeûnes suivent avec une sauvegarde sur iCloud ou sur un ordinateur, ou si tu transfères directement depuis ton ancien iPhone. L'export CSV est pour toi : Cate ne peut pas le réimporter."]),
            ("Pourquoi y a-t-il des pubs ?", ["Elles permettent à Cate de rester gratuite. Elles s'affichent uniquement sous ton historique et tes stats, jamais à côté du minuteur. Pour les supprimer pour de bon, va dans Réglages &gt; Pubs et paie une seule fois."]),
            ("J'ai payé, mais je vois encore des pubs", [f'Va dans Réglages &gt; Pubs &gt; Restaurer les achats, en étant connecté à l\'App Store avec le compte Apple utilisé pour payer. Ça marche aussi sur un nouvel iPhone, et c\'est gratuit. Apple s\'occupe des remboursements, sur <a href="{REFUNDS}">reportaproblem.apple.com</a>.']),
            ("Comment supprimer mes données ?", ["Va dans Réglages &gt; Tes données &gt; Supprimer tous les jeûnes. C'est irréversible. Pour tout effacer, supprime l'app."]),
            ("L'app a planté", [f"Va dans Réglages &gt; Rapports de problèmes &gt; Partager les rapports de problèmes et envoie le fichier à {MAIL}. Tes jeûnes n'y figurent pas."]),
            ("Le jeûne est-il fait pour moi ?", ["Cate est un minuteur et ne donne pas de conseils médicaux. Demande un avis médical avant de jeûner en cas de grossesse ou d'allaitement, si tu as moins de 18 ans, si tu as du diabète ou une autre maladie, si tu prends des médicaments ou si tu as eu un trouble alimentaire."]),
        ],
    },
    "ja": {
        "language": "日本語", "support": "サポート", "privacy": "プライバシーポリシー", "nav": "ページ", "languages": "言語",
        "updated": "最終更新日：2026年12月25日",
        "privacy_intro": "CateはJose Medinaが開発した、iPhone用の断食タイマーです。断食の記録はiPhoneの中に保存され、アカウント登録は不要です。Googleの小さな広告を表示することで、無料で提供しています。広告を表示するために一部のデータがGoogleに送られますが、断食の記録が送られることはありません。一度の支払いで広告を消すこともできます。",
        "privacy_sections": [
            ("アプリが保存するもの", ["次の情報は、すべてiPhoneに保存されます。", [
                "断食の記録：開始と終了の時刻、目標、プラン。",
                "設定：プラン、リマインダー、スケジュール、外観。",
                "クラッシュなどの問題の記録。断食の記録は含まれません。"]]),
            ("データがiPhoneの外に出る場合", ["次の場合だけです。", [
                "<strong>バックアップ：</strong>iPhoneをiCloudやコンピュータにバックアップすると、断食の記録と設定も含まれます。問題の記録は含まれません。",
                "<strong>広告：</strong>広告を表示するために、アプリがGoogleと通信します。Googleが受け取る情報は、次の項目で説明します。",
                "<strong>購入：</strong>広告を消すための支払いは、Appleが処理します。開発者に届くのは売上の数値だけで、名前やカード情報は届きません。",
                "<strong>自分で共有するファイル：</strong>履歴を書き出したり、問題の記録を共有したりできます。自分で選んだ相手にだけ送られます。",
                "<strong>Appleのクラッシュレポート：</strong>iOSの「設定」で解析データをアプリのデベロッパと共有するようにしている場合、Appleからクラッシュレポートや利用状況の数値が開発者に届くことがあります。断食の記録や、個人を特定できる情報は含まれません。",
                "<strong>開発者へのメール：</strong>メールを送ると、メールアドレスと送った内容が開発者に届きます。お問い合わせへの対応だけに使います。"]]),
            ("広告", ["履歴と統計の下に、Google AdMobの小さな広告が表示されます。Googleと、Googleが提携する広告会社は、次の情報を受け取ることがあります。", [
                "IPアドレス。おおよその地域がわかります。アプリが位置情報の許可を求めることはありません。",
                "デバイスやアプリを識別するID。",
                "表示された広告やタップした広告と、広告のある画面の使い方。",
                "iPhoneの機種、Googleの広告用ソフトウェアのクラッシュや動作状況などの技術的な情報。"],
                "Googleはこれらの情報を、広告の表示と効果の測定、不正の防止、サービスの改善に使います。断食の記録、プラン、連続記録がGoogleに送られることはありません。",
                "広告をパーソナライズしないよう、Googleに対して設定しています。また、他社のアプリやウェブサイトをまたいだトラッキングの許可を求めないため、iPhoneの広告用IDがiOSからGoogleに渡ることもありません。",
                "アプリを開くたびに、お住まいの地域の法律で同意が必要かどうかをGoogleに確認します。EUやイギリスなど必要な地域では、広告を読み込む前に同意をお聞きします。回答は「設定」&gt;「サポートとプライバシー」&gt;「広告のプライバシー設定」で変更できます。",
                "支払いをして広告を消すと、広告はすぐに表示されなくなり、次にアプリを開いたときからはGoogleとの通信も行いません。",
                f'詳しくは、Googleの<a href="{GOOGLE}ja">アプリなどから得た情報の使用についての説明</a>をご覧ください。']),
            ("データを削除する方法", [[
                "1件だけ：「履歴」を開き、記録を左にスワイプします。",
                "すべての断食：「設定」&gt;「データ」&gt;「すべての断食を削除」を選びます。",
                "設定や問題の記録も含めたすべて：アプリを削除します。",
                "バックアップ：以前のバックアップにはデータが残っていることがあります。iOSの「設定」またはコンピュータで管理できます。",
                "広告のためにGoogleが受け取ったデータ：開発者ではなくGoogleが保管しています。選べる設定については、上のリンク先にあるGoogleの説明をご覧ください。",
                "メール：ご連絡いただければ削除します。"]]),
            ("このウェブサイトについて", [f'このページでは、開発者によるCookieやアクセス解析は使っていません。ページはGitHubで公開しており、GitHubが訪問者のIPアドレスを記録することがあります。詳しくは<a href="{GITHUB}">GitHubのプライバシーに関する声明</a>をご覧ください。']),
            ("変更とお問い合わせ", [f"このポリシーを変更したときは、新しい日付とともにこのページに掲載します。ご質問は{MAIL}までどうぞ。"]),
        ],
        "support_intro": f"Cateの使い方で困ったときや、不具合を見つけたときは、{MAIL}までご連絡ください。",
        "support_sections": [
            ("リマインダーが届かない", ["iOSの「設定」でCateの通知が許可されているか、Cateの「設定」の「リマインダー」がオンになっているかを確認してください。「おやすみモード」などの集中モードで通知が止まっていることもあります。"]),
            ("断食を終了するのを忘れた", ["目標の時間を過ぎると、メイン画面に「もう終わってた？」が表示されます。タップして、実際に終わった時刻を設定してください。"]),
            ("記録を忘れた、時刻が間違っている", ["「履歴」を開き、+をタップすると過去の断食を追加できます。記録をタップすると時刻を修正できます。"]),
            ("新しいiPhoneに移行したい", ["iCloudやコンピュータのバックアップから復元するか、古いiPhoneから直接転送すると、断食の記録も移行されます。CSVファイルは手元で使うためのもので、Cateに読み込むことはできません。"]),
            ("広告が表示されるのはなぜ？", ["広告のおかげで、Cateを無料で提供できています。表示されるのは履歴と統計の下だけで、タイマーの画面には出ません。「設定」&gt;「広告」で一度支払うと、広告はずっと表示されなくなります。"]),
            ("支払ったのに広告が表示される", [f'支払いに使ったApple AccountでApp Storeにサインインし、「設定」&gt;「広告」&gt;「購入を復元」を選んでください。新しいiPhoneでも同じ方法で復元でき、料金はかかりません。返金はAppleが<a href="{REFUNDS}">reportaproblem.apple.com</a>で受け付けています。']),
            ("データを削除したい", ["「設定」&gt;「データ」&gt;「すべての断食を削除」を選びます。この操作は取り消せません。すべてを消すには、アプリを削除してください。"]),
            ("アプリが落ちた", [f"「設定」&gt;「問題の記録」&gt;「問題の記録を共有」を選び、ファイルを{MAIL}までメールで送ってください。断食の記録は含まれません。"]),
            ("断食をしても大丈夫？", ["Cateはタイマーであり、医学的なアドバイスは行いません。妊娠中または授乳中の方、18歳未満の方、糖尿病などの持病がある方、薬を服用している方、摂食障害の経験がある方は、断食の前に医師に相談してください。"]),
        ],
    },
    "pt-BR": {
        "language": "Português (Brasil)", "support": "Ajuda", "privacy": "Política de privacidade", "nav": "Páginas", "languages": "Idiomas",
        "updated": "Última atualização: 25 de dezembro de 2026",
        "privacy_intro": "O Cate é um timer de jejum para iPhone, criado por Jose Medina. Seus jejuns ficam no seu telefone, e não precisa criar conta. O app é gratuito porque mostra alguns anúncios pequenos do Google, que recebe certos dados para exibi-los. Seus jejuns nunca fazem parte desses dados, e um único pagamento remove os anúncios.",
        "privacy_sections": [
            ("O que o app guarda", ["Tudo isto fica no seu telefone:", [
                "Seus jejuns: quando cada um começou e terminou, a meta e o plano.",
                "Seus ajustes: plano, lembretes, programação e aparência.",
                "Anotações sobre falhas e outros problemas. Elas não incluem seus jejuns."]]),
            ("Quando algo sai do seu telefone", ["Só nestes casos:", [
                "<strong>Backups.</strong> Se você faz backup do telefone no iCloud ou em um computador, seus jejuns e ajustes fazem parte dele. As anotações de problemas não.",
                "<strong>Anúncios.</strong> O app se conecta ao Google para mostrar anúncios. A próxima seção explica o que o Google recebe.",
                "<strong>Compras.</strong> Se você pagar para remover os anúncios, a Apple cuida do pagamento. Eu vejo números de vendas, mas não seu nome nem seu cartão.",
                "<strong>Arquivos que você compartilha.</strong> Você pode exportar seu histórico ou compartilhar relatórios de problemas. Eles só vão para onde você enviar.",
                "<strong>Relatórios de falhas da Apple.</strong> Se você escolheu, nos Ajustes do iOS, compartilhar dados de análise com desenvolvedores de apps, a Apple pode me enviar relatórios de falhas e números de uso. Eles não incluem seus jejuns nem me dizem quem você é.",
                "<strong>E-mails para mim.</strong> Se você escrever, recebo seu endereço e o que você enviar. Uso isso só para ajudar você."]]),
            ("Anúncios", ["Anúncios pequenos do Google AdMob aparecem abaixo do histórico e das estatísticas. O Google e as empresas de publicidade que trabalham com ele podem receber:", [
                "Seu endereço IP, que indica mais ou menos onde você está. O app nunca pede sua localização.",
                "Identificadores do seu aparelho ou do app instalado nele.",
                "Quais anúncios você vê e toca, e como usa as partes do app em que eles aparecem.",
                "Detalhes técnicos, como o modelo do seu iPhone, falhas no software de anúncios do Google e o desempenho dele."],
                "O Google usa isso para mostrar e medir anúncios, evitar fraudes e melhorar os serviços dele. Seus jejuns, seu plano e suas sequências nunca são enviados ao Google.",
                "Configurei o Google para não personalizar os anúncios. O app também não pede para rastrear você em apps e sites de outras empresas, então o iOS não passa ao Google o identificador de publicidade do seu telefone.",
                "Cada vez que é aberto, o app consulta o Google para saber se a lei do lugar onde você está exige seu consentimento. Se exigir, como na União Europeia e no Reino Unido, você responde antes que qualquer anúncio seja carregado. Você pode mudar sua resposta em Ajustes &gt; Ajuda e privacidade &gt; Privacidade dos anúncios.",
                "Se você pagar para remover os anúncios, eles somem na hora, e o app deixa de se conectar ao Google a partir da próxima vez que você o abrir.",
                f'O Google explica <a href="{GOOGLE}pt-BR">como usa os dados de apps como este</a>.']),
            ("Como apagar seus dados", [[
                "Um jejum: abra o Histórico e deslize o jejum para a esquerda.",
                "Todos os jejuns: vá em Ajustes &gt; Seus dados &gt; Apagar todos os jejuns.",
                "Tudo, incluindo ajustes e anotações de problemas: apague o app.",
                "Backups: os mais antigos ainda podem conter seus dados. Você os gerencia nos Ajustes do iOS ou no computador.",
                "Dados que o Google recebeu para os anúncios: quem guarda é o Google, não eu. A página dele, no link acima, explica suas opções.",
                "E-mails: é só pedir que eu apago."]]),
            ("Este site", [f'Não uso cookies nem ferramentas de análise nestas páginas. O GitHub hospeda o site e pode registrar o endereço IP de quem o visita. Veja a <a href="{GITHUB}">declaração de privacidade do GitHub</a>.']),
            ("Mudanças e dúvidas", [f"Se esta política mudar, a nova versão estará aqui com uma nova data. Dúvidas? Escreva para {MAIL}."]),
        ],
        "support_intro": f"Precisa de ajuda com o Cate ou encontrou um erro? Escreva para {MAIL}.",
        "support_sections": [
            ("Meus lembretes não chegam", ["Confira se as notificações do Cate estão permitidas nos Ajustes do iOS e se o lembrete está ativado nos ajustes do Cate, em Lembretes. Um Foco como Não Perturbe também pode segurar os avisos."]),
            ("Esqueci de encerrar meu jejum", ["Depois de passar da meta, toque em “Já parou?” na tela principal e informe quando você parou de verdade."]),
            ("Esqueci de registrar um jejum ou um horário está errado", ["Abra o Histórico. Toque em + para adicionar um jejum anterior ou toque em um jejum para corrigir os horários."]),
            ("Vou trocar de iPhone", ["Seus jejuns vão junto com um backup do iCloud ou do computador, ou se você transferir direto do iPhone antigo. O arquivo CSV é para seu uso: o Cate não consegue importá-lo de volta."]),
            ("Por que há anúncios?", ["Eles mantêm o Cate gratuito. Só aparecem abaixo do histórico e das estatísticas, nunca ao lado do timer. Para remover de vez, vá em Ajustes &gt; Anúncios e pague uma vez só."]),
            ("Paguei, mas ainda vejo anúncios", [f'Vá em Ajustes &gt; Anúncios &gt; Restaurar compras, usando na App Store a Conta Apple com que você pagou. Isso também funciona em um iPhone novo e não custa nada. A Apple cuida dos reembolsos, em <a href="{REFUNDS}">reportaproblem.apple.com</a>.']),
            ("Como apago meus dados?", ["Vá em Ajustes &gt; Seus dados &gt; Apagar todos os jejuns. Não dá para desfazer. Para remover tudo, apague o app."]),
            ("O app fechou do nada", [f"Vá em Ajustes &gt; Relatórios de problemas &gt; Compartilhar relatórios de problemas e envie o arquivo para {MAIL}. Ele não inclui seus jejuns."]),
            ("O jejum é para mim?", ["O Cate é um timer e não dá orientação médica. Procure orientação médica antes de jejuar em caso de gravidez ou amamentação, se você tem menos de 18 anos, tem diabetes ou outra condição de saúde, toma medicamentos ou já teve um transtorno alimentar."]),
        ],
    },
}


HERE = Path(__file__).parent
SITE = HERE / "site"  # the gh-pages branch, checked out by publish.sh


def folder(language, page):
    return f"{page}/" if language == "en" else f"{language}/{page}/"


def body(parts):
    return "\n".join("<ul>\n" + "\n".join(f"<li>{item}</li>" for item in part) + "\n</ul>" if isinstance(part, list)
                     else f"<p>{part}</p>" for part in parts)


def render(language, page):
    text = TEXT[language]
    up = "../" * (1 if language == "en" else 2)  # back to cate/
    current = ' aria-current="page"'
    pages = "\n".join(f'<a href="{up}{folder(language, p)}"{current if p == page else ""}>{text[p]}</a>' for p in ("support", "privacy"))
    languages = "\n".join(f'<a href="{up}{folder(l, page)}" lang="{l}" hreflang="{l}"{current if l == language else ""}>{t["language"]}</a>'
                          for l, t in TEXT.items())
    sections = "\n".join(f"<section>\n<h2>{heading}</h2>\n{body(parts)}\n</section>" for heading, parts in text[f"{page}_sections"])
    updated = f'<p><time datetime="{UPDATED}">{text["updated"]}</time></p>\n' if page == "privacy" else ""
    return f"""<!DOCTYPE html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cate: {text[page]}</title>
<link rel="stylesheet" href="{up}../style.css">
</head>
<body>
<header>
<nav aria-label="{text["nav"]}">
{pages}
</nav>
</header>
<main>
<h1>Cate: {text[page]}</h1>
{updated}<p>{text[f"{page}_intro"]}</p>
{sections}
</main>
<footer>
<nav aria-label="{text["languages"]}">
{languages}
</nav>
</footer>
</body>
</html>
"""


for language, text in TEXT.items():
    for page in ("support", "privacy"):
        # Every language has to say the same things.
        assert len(text[f"{page}_sections"]) == len(TEXT["en"][f"{page}_sections"]), (language, page)
        file = SITE / "cate" / folder(language, page) / "index.html"
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(render(language, page), encoding="utf8")
copy(HERE / "style.css", SITE / "style.css")
