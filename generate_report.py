from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import datetime

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(2.5)
    section.right_margin  = Cm(2.5)

# ── Helpers ───────────────────────────────────────────────────────────────────
def set_cell_bg(cell, hex_color):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  hex_color)
    tcPr.append(shd)

def add_heading(text, level=1, color=None):
    p = doc.add_heading(text, level=level)
    if color:
        for run in p.runs:
            run.font.color.rgb = RGBColor(*bytes.fromhex(color))
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after  = Pt(4)
    return p

def add_para(text, bold=False, color=None, size=11, align=WD_ALIGN_PARAGRAPH.LEFT):
    p   = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size  = Pt(size)
    run.font.bold  = bold
    if color:
        run.font.color.rgb = RGBColor(*bytes.fromhex(color))
    p.alignment = align
    p.paragraph_format.space_after = Pt(4)
    return p

def add_bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    if bold_prefix:
        r = p.add_run(bold_prefix)
        r.font.bold = True
        r.font.size = Pt(10.5)
        p.add_run(text).font.size = Pt(10.5)
    else:
        r = p.add_run(text)
        r.font.size = Pt(10.5)
    p.paragraph_format.space_after = Pt(2)

def simple_table(headers, rows, header_bg='1F3864', alt_bg='EBF3FB'):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header row
    hdr = table.rows[0]
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold  = True
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        cell.paragraphs[0].runs[0].font.size  = Pt(10)
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_cell_bg(cell, header_bg)
    # Data rows
    for ri, row_data in enumerate(rows):
        row = table.rows[ri + 1]
        bg  = alt_bg if ri % 2 == 0 else 'FFFFFF'
        for ci, val in enumerate(row_data):
            cell = row.cells[ci]
            cell.text = val
            cell.paragraphs[0].runs[0].font.size = Pt(10)
            set_cell_bg(cell, bg)
    doc.add_paragraph()
    return table

def red_box(text):
    p   = doc.add_paragraph()
    run = p.add_run(text)
    run.font.bold  = True
    run.font.size  = Pt(11)
    run.font.color.rgb = RGBColor(0xC0, 0x00, 0x00)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after  = Pt(6)

def separator():
    doc.add_paragraph('─' * 80)

# ══════════════════════════════════════════════════════════════════════════════
# COVER PAGE
# ══════════════════════════════════════════════════════════════════════════════
doc.add_paragraph()
doc.add_paragraph()

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run('RAPPORT D\'INVESTIGATION\nCYBERSÉCURITÉ & FRAUDE FINANCIÈRE')
r.font.size  = Pt(22)
r.font.bold  = True
r.font.color.rgb = RGBColor(0x1F, 0x38, 0x64)

doc.add_paragraph()

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = sub.add_run('EARNLIXDIGITAL.COM')
r2.font.size  = Pt(28)
r2.font.bold  = True
r2.font.color.rgb = RGBColor(0xC0, 0x00, 0x00)

doc.add_paragraph()

desc = doc.add_paragraph()
desc.alignment = WD_ALIGN_PARAGRAPH.CENTER
r3 = desc.add_run(
    'Analyse approfondie : Légitimité, Modèle économique,\n'
    'Signaux de fraude, Système pyramidal / Ponzi / MLM'
)
r3.font.size  = Pt(13)
r3.font.color.rgb = RGBColor(0x40, 0x40, 0x40)

doc.add_paragraph()
doc.add_paragraph()

meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
r4 = meta.add_run(f'Date d\'analyse : 13 juin 2026\nClassification : RISQUE EXTRÊME — Score 89/100')
r4.font.size  = Pt(11)
r4.font.bold  = True
r4.font.color.rgb = RGBColor(0xC0, 0x00, 0x00)

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# AVERTISSEMENT
# ══════════════════════════════════════════════════════════════════════════════
add_heading('⚠  AVERTISSEMENT PRÉLIMINAIRE', level=1, color='C00000')
add_para(
    'Ce rapport est basé sur des recherches en sources ouvertes (OSINT) conduites le 13 juin 2026. '
    'Il vise à informer toute personne sollicitée par cette plateforme avant qu\'elle n\'investisse '
    'le moindre franc. Les conclusions reposent sur des indices convergents et une méthodologie '
    'd\'investigation multi-sources.'
)
red_box('⛔  NE VERSEZ AUCUNE SOMME D\'ARGENT AVANT D\'AVOIR LU CE RAPPORT INTÉGRALEMENT')
separator()

# ══════════════════════════════════════════════════════════════════════════════
# 1. ANALYSE DE L'ENTREPRISE
# ══════════════════════════════════════════════════════════════════════════════
add_heading('1. ANALYSE DE L\'ENTREPRISE', level=1, color='1F3864')

simple_table(
    ['Critère', 'Résultat'],
    [
        ['Nom légal',               'INTROUVABLE — aucun registre commercial identifié'],
        ['Pays d\'enregistrement',  'INCONNU — non divulgué publiquement'],
        ['Date de création',        '13 juin 2026 (lancement officiel le jour même de cette analyse)'],
        ['Fondateurs / Dirigeants', 'AUCUN nom identifié publiquement'],
        ['Adresse physique',        'INTROUVABLE'],
        ['Registre officiel',       'AUCUN (BCEAO, BEAC, registre de commerce, etc.)'],
        ['Zones déclarées',         'Togo, Ghana, Cameroun, Bénin, Congo, Côte d\'Ivoire, Burkina Faso'],
    ]
)

add_para(
    'Constat critique : earnlixdigital.com est la déclinaison .com d\'un réseau de domaines '
    'interconnectés (earnlix.org, earnlix.app, earnlix.net). La plateforme se lance officiellement '
    'le jour même de cette analyse, ce qui signifie qu\'elle est trop nouvelle pour avoir un '
    'historique vérifiable. L\'absence totale de transparence juridique constitue en soi un signal '
    'd\'alerte majeur de premier niveau.',
    color='404040'
)

# ══════════════════════════════════════════════════════════════════════════════
# 2. ANALYSE DU MODÈLE ÉCONOMIQUE
# ══════════════════════════════════════════════════════════════════════════════
add_heading('2. ANALYSE DU MODÈLE ÉCONOMIQUE', level=1, color='1F3864')

simple_table(
    ['Source de revenus', 'Description'],
    [
        ['Frais d\'inscription',         'Paiement initial pour rejoindre la plateforme'],
        ['Recrutement — Niveau 1',       '2 200 XAF par filleul direct recruté'],
        ['Recrutement — Niveau 2',       '900 XAF sur les filleuls de vos filleuls'],
        ['Recrutement — Niveau 3',       '500 XAF sur le 3ème niveau de recrutement'],
        ['Sondages rémunérés',           '≈ 111 FCFA par réponse'],
        ['Bonus d\'activation',          '900 XAF versés à l\'inscription'],
        ['Roue de la fortune quotidienne','Gains aléatoires gamifiés'],
        ['Applications premium',         'Abonnements à des outils digitaux'],
    ]
)

add_heading('Qui finance réellement les paiements ?', level=2, color='C00000')
add_para(
    'La question centrale est : d\'où vient l\'argent versé aux membres ?',
    bold=True
)
add_bullet('Les sondages à 111 FCFA (≈ 0,17 €) ne peuvent pas être financés par des annonceurs légitimes à cette échelle sans clients identifiés.')
add_bullet('Les commissions de recrutement (2 200 XAF) ne proviennent d\'aucun produit à valeur réelle identifiable.')
add_bullet('Conclusion logique : les paiements aux anciens membres sont financés par les frais des nouveaux membres — définition classique d\'un schéma de Ponzi.')

add_heading('Durabilité du modèle : NON', level=2, color='C00000')
add_para(
    'Un modèle à 3 niveaux où les revenus principaux dépendent du recrutement est '
    'mathématiquement insoutenable. À chaque génération, il faut davantage de recrues pour '
    'payer les niveaux supérieurs. Ce modèle s\'effondre inévitablement quand le recrutement ralentit.',
    color='404040'
)

# ══════════════════════════════════════════════════════════════════════════════
# 3. ANALYSE DES PRODUITS ET SERVICES
# ══════════════════════════════════════════════════════════════════════════════
add_heading('3. ANALYSE DES PRODUITS ET SERVICES', level=1, color='1F3864')

simple_table(
    ['Service', 'Réel ?', 'Valeur crédible ?', 'Verdict'],
    [
        ['Formations marketing digital', 'Non vérifiable', 'Non — disponible gratuitement ailleurs', '🔴 Prétexte commercial'],
        ['Formations trading / crypto',  'Non vérifiable', 'Non — aucun agrément régulateur',       '🔴 Signal d\'alerte élevé'],
        ['Sondages (111 FCFA)',           'Partiellement',  'Non — financement opaque',               '🔴 Appât psychologique'],
        ['Accès Netflix / Disney+ / Prime','Non',           'IMPOSSIBLE légalement',                  '🔴 ALERTE CRITIQUE'],
        ['VCF (fichiers contacts)',       'Oui (suspect)',  'Non — usage probable pour spamming',     '🟠 Risque légal'],
        ['Programme de parrainage 3 niv.','Oui',           'Non durable — modèle pyramidal',         '🔴 Schéma pyramidal'],
    ]
)

add_heading('Focus : Accès streaming Netflix / Disney+ / Prime Video', level=2, color='C00000')
add_para(
    'Il est juridiquement impossible pour une plateforme tierce d\'offrir des accès Netflix, '
    'Disney+ ou Amazon Prime Video dans le cadre d\'un programme de parrainage sans accord '
    'commercial direct avec ces sociétés. Si ces accès sont effectivement fournis, il s\'agit '
    'soit de comptes partagés illégaux (violation des CGU), soit d\'une promesse jamais tenue. '
    'Dans les deux cas, c\'est une tromperie commerciale.',
    bold=True, color='C00000'
)

# ══════════════════════════════════════════════════════════════════════════════
# 4. ANALYSE DU PROGRAMME DE PARRAINAGE
# ══════════════════════════════════════════════════════════════════════════════
add_heading('4. ANALYSE DU PROGRAMME DE PARRAINAGE', level=1, color='1F3864')

# ASCII structure
p = doc.add_paragraph()
r = p.add_run(
    '                         VOUS (inscrit)\n'
    '                               |\n'
    '            ┌──────────────────┴──────────────────┐\n'
    '         FILLEUL 1                            FILLEUL 2       ← Niveau 1 : 2 200 XAF\n'
    '            |                                     |\n'
    '         Niveau 2                             Niveau 2        ← Niveau 2 : 900 XAF\n'
    '            |                                     |\n'
    '         Niveau 3                             Niveau 3        ← Niveau 3 : 500 XAF\n'
)
r.font.name = 'Courier New'
r.font.size = Pt(9)
r.font.color.rgb = RGBColor(0x1F, 0x38, 0x64)
p.paragraph_format.space_after = Pt(8)

simple_table(
    ['Indicateur', 'Valeur'],
    [
        ['Niveaux de commission',            '3 niveaux (structure MLM)'],
        ['Commission Niveau 1',              '2 200 XAF (≈ 3,35 €) par filleul direct'],
        ['Commission Niveau 2',              '900 XAF (≈ 1,37 €)'],
        ['Commission Niveau 3',              '500 XAF (≈ 0,76 €)'],
        ['Recrutement indispensable ?',      'OUI — principale source de revenus'],
        ['Revenus sans recruter ?',          'Sondages à 111 FCFA = revenus marginaux uniquement'],
        ['Classification',                   'MLM à risque très élevé / Système Pyramidal probable'],
    ]
)

red_box('Les membres gagnent principalement en recrutant d\'autres membres, pas en vendant un produit réel à des clients externes.')

# ══════════════════════════════════════════════════════════════════════════════
# 5. ANALYSE DES PROMESSES DE REVENUS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('5. ANALYSE DES PROMESSES DE REVENUS', level=1, color='1F3864')

simple_table(
    ['Promesse', 'Réaliste ?', 'Signal d\'alerte'],
    [
        ['Gains via sondages (111 FCFA)',        'Partiellement', 'OUI — illusion de légitimité'],
        ['Revenus de parrainage sur 3 niveaux',  'Non durable',   'OUI — modèle pyramidal classique'],
        ['Bonus d\'activation de 900 XAF',       'Suspect',        'OUI — qui finance ce bonus ?'],
        ['Accès streaming Netflix / Disney+',    'NON',           'OUI — ALERTE CRITIQUE'],
        ['Formations rentables',                 'Non vérifiable','OUI — aucun formateur identifié'],
        ['Roue de la fortune quotidienne',       'Outil d\'engagement','OUI — conditionnement psychologique'],
    ]
)

add_para(
    'Signal d\'alerte psychologique : La roue de la fortune quotidienne et les petits gains '
    'immédiats (111 FCFA, bonus d\'activation) sont des techniques de conditionnement '
    'comportemental (gamification) destinées à créer une dépendance et à pousser les membres '
    'à recruter davantage. Cette technique est documentée dans des dizaines d\'arnaques similaires.',
    color='404040'
)

# ══════════════════════════════════════════════════════════════════════════════
# 6. ANALYSE DES SONDAGES RÉMUNÉRÉS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('6. ANALYSE DES SONDAGES RÉMUNÉRÉS', level=1, color='1F3864')

add_para('Question centrale : Est-il économiquement crédible de payer 111 FCFA par réponse ?', bold=True)
add_bullet('111 FCFA ≈ 0,17 € par sondage')
add_bullet('Pour que earnlix verse ce montant, elle devrait revendre les données à des entreprises clientes identifiées.')
add_bullet('Aucune entreprise cliente n\'a été identifiée dans toutes les sources consultées.')
add_bullet('Les plateformes légitimes (Toluna, YouGov, MOBROG) ont des accords contractuels avec des marques reconnues.')
add_bullet('Conclusion : ces paiements sont très probablement financés par les frais d\'inscription des nouveaux membres — schéma de Ponzi.')

# ══════════════════════════════════════════════════════════════════════════════
# 7. ANALYSE DES FORMATIONS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('7. ANALYSE DES FORMATIONS', level=1, color='1F3864')

simple_table(
    ['Critère', 'Constat'],
    [
        ['Formateurs identifiés',              'AUCUN'],
        ['Certifications reconnues',           'AUCUNE'],
        ['Contenu vérifiable publiquement',    'NON'],
        ['Disponible ailleurs gratuitement',   'OUI (YouTube, Google Digital Garage, Coursera)'],
        ['Agrément régulateur (trading)',      'NON — illégal sans agrément dans la zone UEMOA/CEMAC'],
    ]
)

# ══════════════════════════════════════════════════════════════════════════════
# 8. ANALYSE DE RÉPUTATION
# ══════════════════════════════════════════════════════════════════════════════
add_heading('8. ANALYSE DE RÉPUTATION', level=1, color='1F3864')

simple_table(
    ['Plateforme', 'Résultat'],
    [
        ['ScamAdviser (earnlix.app)',  '"Incertain si légitime" — hébergé sur serveur de mauvaise réputation'],
        ['Trustpilot (earnlix.app)',   '19 avis, 4,6 étoiles — suspect (trop peu d\'avis, trop récents)'],
        ['Reddit',                    'Aucune discussion trouvée'],
        ['YouTube',                   'Aucun avertissement trouvé'],
        ['Facebook',                  'Aucune plainte documentée'],
        ['Google Reviews',            'Aucune'],
        ['Forums spécialisés',        'Aucun'],
    ]
)

add_para(
    'Interprétation de l\'absence de plaintes : La plateforme vient de se lancer '
    'officiellement aujourd\'hui même (13 juin 2026). Les plaintes viendront dans les semaines '
    'et mois suivants lorsque les membres tenteront de retirer leurs gains — c\'est exactement '
    'le schéma observé sur toutes les plateformes similaires antérieures.',
    color='404040'
)

add_heading('Plateformes similaires avec plaintes documentées', level=2, color='1F3864')
add_bullet('Earnyx.com', 'Trustpilot : ')
add_bullet('"seuils de retrait impossibles à atteindre, calculs de solde manipulés"', '  → ')
add_bullet('Earnne.com', 'Trustpilot : ')
add_bullet('"retraits bloqués, support client injoignable"', '  → ')
add_bullet('Earnably', 'Trustpilot : ')
add_bullet('"problèmes récurrents de retrait, comptes bloqués"', '  → ')

# ══════════════════════════════════════════════════════════════════════════════
# 9. ANALYSE TECHNIQUE DU SITE
# ══════════════════════════════════════════════════════════════════════════════
add_heading('9. ANALYSE TECHNIQUE DU SITE', level=1, color='1F3864')

simple_table(
    ['Critère technique', 'Résultat'],
    [
        ['Date de création du domaine',    'Très récente — lancement 13 juin 2026'],
        ['Domaines multiples',             'earnlix.org / earnlix.app / earnlix.net / earnlixdigital.com'],
        ['Hébergement',                    'Serveur de MAUVAISE RÉPUTATION (flaggé ScamAdviser)'],
        ['Certificat SSL',                 'Valide (mais insuffisant — tout site peut en avoir un)'],
        ['earnlix.app',                    'Retourne HTTP 403 (accès refusé / instabilité)'],
        ['Transparence légale',            'ZÉRO — aucune mention légale, aucun numéro RC'],
        ['Politique de remboursement',     'INTROUVABLE'],
        ['Conditions générales',           'Non vérifiées / inaccessibles'],
        ['Coordonnées',                    'CACHÉES'],
        ['Archives Wayback Machine',       'AUCUNE archive disponible'],
    ]
)

add_para(
    'Signal d\'alerte — Multiplicité des domaines : L\'utilisation de 4 domaines différents '
    '(earnlixdigital.com, earnlix.org, earnlix.app, earnlix.net) est une technique classique '
    'des arnaques en ligne pour se reconstituer si un domaine est signalé, bloqué ou suspendu '
    'par les autorités.',
    color='C00000', bold=True
)

# ══════════════════════════════════════════════════════════════════════════════
# 10. SCORE DE RISQUE
# ══════════════════════════════════════════════════════════════════════════════
add_heading('10. SCORE DE RISQUE GLOBAL', level=1, color='1F3864')

score_p = doc.add_paragraph()
score_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = score_p.add_run('SCORE DE RISQUE : 89 / 100')
r.font.size  = Pt(24)
r.font.bold  = True
r.font.color.rgb = RGBColor(0xC0, 0x00, 0x00)

lvl_p = doc.add_paragraph()
lvl_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = lvl_p.add_run('RISQUE EXTRÊME  ██████████████████████████████████████████████████')
r2.font.size  = Pt(12)
r2.font.color.rgb = RGBColor(0xC0, 0x00, 0x00)

doc.add_paragraph()

simple_table(
    ['Catégorie évaluée', 'Score', 'Poids'],
    [
        ['Opacité juridique totale',                          '20/20', 'Critique'],
        ['Structure MLM pyramidale à 3 niveaux',              '18/20', 'Critique'],
        ['Promesses économiquement impossibles (streaming)',   '15/15', 'Critique'],
        ['Hébergement suspect et domaines multiples',         '12/15', 'Élevé'],
        ['Absence de réputation vérifiable',                  '10/15', 'Élevé'],
        ['Lancement le jour même (zéro historique)',           '8/10',  'Élevé'],
        ['Sondages à financement opaque',                      '6/5',   'Élevé'],
    ]
)

# ══════════════════════════════════════════════════════════════════════════════
# 11. CONCLUSION — VERDICT
# ══════════════════════════════════════════════════════════════════════════════
add_heading('11. CONCLUSION — VERDICT FINAL', level=1, color='1F3864')

verdict_p = doc.add_paragraph()
verdict_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
v = verdict_p.add_run('VERDICT : ARNAQUE PROBABLE / SYSTÈME PYRAMIDAL')
v.font.size  = Pt(18)
v.font.bold  = True
v.font.color.rgb = RGBColor(0xC0, 0x00, 0x00)

doc.add_paragraph()
add_heading('Explication simple (pour une personne sans connaissance financière)', level=2, color='1F3864')

add_para(
    'Imagine que quelqu\'un frappe à ta porte et te dit :',
    color='404040'
)

quote_p = doc.add_paragraph()
q = quote_p.add_run(
    '"Paye-moi une somme pour t\'inscrire. Je te donnerai des accès Netflix gratuits, '
    'des formations en trading, et tu gagneras 111 FCFA chaque fois que tu réponds à une question. '
    'Mais surtout, si tu ramènes 3 amis qui s\'inscrivent aussi, tu gagneras 2 200 FCFA par ami."'
)
q.font.italic = True
q.font.size   = Pt(11)
q.font.color.rgb = RGBColor(0x1F, 0x38, 0x64)
quote_p.paragraph_format.left_indent  = Cm(1)
quote_p.paragraph_format.right_indent = Cm(1)

add_para('\nVoici pourquoi c\'est un problème :', bold=True)

add_bullet(
    'Les accès Netflix ne peuvent pas être offerts par une petite plateforme africaine sans accord direct avec Netflix. '
    'C\'est soit une promesse en l\'air, soit des accès illégaux.',
    '1. '
)
add_bullet(
    'Les 111 FCFA par sondage — qui paie cet argent ? Pas des entreprises clientes. '
    'C\'est l\'argent des nouveaux inscrits qui paie les anciens. Quand plus personne ne s\'inscrit, tout s\'arrête.',
    '2. '
)
add_bullet(
    'Les 2 200 FCFA de commission — le vrai modèle est là. On te paie pour recruter, pas pour vendre. '
    'C\'est une chaîne. Comme une chaîne de lettres, mais avec de l\'argent réel.',
    '3. '
)
add_bullet(
    'Aucune adresse, aucun dirigeant, aucun registre légal — si quelque chose tourne mal, '
    'tu n\'auras personne à qui te plaindre. L\'entreprise n\'existe légalement pas.',
    '4. '
)
add_bullet(
    'Lancé aujourd\'hui même — dans 6 mois, soit le site disparaît, soit les retraits deviennent impossibles.',
    '5. '
)

doc.add_paragraph()
separator()
doc.add_paragraph()

# ── Trois colonnes récapitulatives ─────────────────────────────────────────
add_heading('TABLEAU RÉCAPITULATIF FINAL', level=1, color='1F3864')

add_heading('Éléments rassurants (très peu)', level=2, color='2E7D32')
add_bullet('Certificat SSL valide (sécurité minimale de base)')
add_bullet('Ciblage sur des pays africains réels avec monnaies cohérentes')
add_bullet('Présence sur plusieurs domaines (signe d\'activité visible)')

add_heading('Signaux d\'alerte (nombreux et graves)', level=2, color='C00000')
alerts = [
    'Aucune existence légale vérifiable (pas de numéro RC, pas de registre)',
    'Aucun fondateur / dirigeant identifié publiquement',
    'Aucune adresse physique',
    'Lancement le jour même de cette analyse — zéro historique',
    'Structure MLM à 3 niveaux = schéma pyramidal classique',
    'Recrutement = principale source de revenus (pas la vente de produits)',
    'Promesses de streaming Netflix/Disney+ juridiquement impossibles',
    'Sondages à financement opaque (qui paie les 111 FCFA ?)',
    'Hébergement sur serveur de mauvaise réputation (ScamAdviser)',
    '4 domaines différents (technique de fuite en cas de blocage)',
    'earnlix.app retourne HTTP 403 (instabilité)',
    'Aucune politique de remboursement',
    'Aucune mention légale',
    'Ciblage de populations vulnérables en Afrique francophone',
    'Même profil que des arnaques documentées (OpenAI Mali : 50 milliards FCFA volés)',
]
for a in alerts:
    add_bullet(a)

add_heading('Preuves les plus importantes', level=2, color='1F3864')
add_bullet('Structure MLM à 3 niveaux avec commissions de recrutement (2 200 / 900 / 500 XAF) = pilier d\'un système pyramidal')
add_bullet('Lancement officiel le 13 juin 2026 = aucun historique possible, impossible à vérifier')
add_bullet('Aucune identité juridique = aucune protection légale pour les membres')
add_bullet('Promesse d\'accès Netflix/Disney+ = impossible à tenir légalement = tromperie commerciale')
add_bullet('ScamAdviser flagge earnlix.app : "incertain / serveur mauvaise réputation"')
add_bullet('Aucune source de financement identifiée pour les sondages rémunérés')

add_heading('Ce que vous devez vérifier avant de payer quoi que ce soit', level=2, color='1F3864')
checks = [
    'Demandez le numéro d\'enregistrement légal de l\'entreprise dans son pays d\'incorporation.',
    'Demandez les noms complets des dirigeants et vérifiez-les sur LinkedIn / Google.',
    'Vérifiez si la plateforme est autorisée par la BCEAO (UEMOA) ou la BEAC (CEMAC).',
    'Testez d\'abord sans payer — si le gain n\'arrive que via parrainage, c\'est une pyramide.',
    'Cherchez des témoignages de RETRAIT réussi (pas seulement d\'inscription) sur forums indépendants.',
    'Ne payez jamais pour des formations disponibles gratuitement ailleurs (YouTube, Google, Coursera).',
    'Interrogez quiconque vous a présenté cette plateforme : ont-ils déjà retiré de l\'argent réel ?',
]
for c in checks:
    add_bullet(c)

# ══════════════════════════════════════════════════════════════════════════════
# SOURCES
# ══════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading('SOURCES CONSULTÉES', level=1, color='1F3864')

sources = [
    'EARNLIX DIGITAL — https://www.earnlix.org/',
    'Earnlix.app — ScamAdviser — https://www.scamadviser.com/check-website/earnlix.app',
    'EARNLIX DIGITAL Détails du Lancement — https://earnlix.net/summary?page=testimonies',
    'Earnline comment fonctionne — https://www.earnlix.org/2026/05/earnline-comment-fonctionne.html',
    'Arnaques sondages rémunérés — https://www.sondage-remunere.info/arnaques',
    'MLM et arnaque en Afrique francophone — https://afripriz.org/marketing-de-reseau-en-afrique-opportunites-critiques-controverses-et-arnaques/',
    'Alerte fraude Togo 2025 — https://lintegral.tg/alerte-a-la-fraude-au-togo-le-ministere-de-leconomie-et-des-finances-denonce-une-campagne-trompeuse/',
    'Arnaque OpenAI Mali 50 milliards FCFA — https://afrikahabari.com/open-ai-mali-une-arnaque-de-50-milliards-f-cfa-secoue-le-pays-video/',
    'FTC — MLM vs Pyramide — https://consumer.ftc.gov/articles/multi-level-marketing-businesses-and-pyramid-schemes',
    'Alerte plateforme frauduleuse Côte d\'Ivoire — https://www.aip.ci/341157/',
    'Paid surveys & micro-tasks Africa 2026 — https://www.economical.blog/sondages-remuneres-micro-taches-afrique-2026',
    'Cybersécurité Afrique 2026 — https://cybersecuritymag.africa/ne-vous-laissez-plus-arnaquer-en-2026/',
]
for s in sources:
    add_bullet(s)

doc.add_paragraph()
foot = doc.add_paragraph()
foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = foot.add_run('Rapport généré le 13 juin 2026 — Investigation OSINT multi-sources — Usage informatif uniquement')
r.font.size = Pt(9)
r.font.color.rgb = RGBColor(0x80, 0x80, 0x80)
r.font.italic = True

# ── Save ──────────────────────────────────────────────────────────────────────
path = '/home/user/lea-sy/Rapport_Investigation_EarnlixDigital_2026.docx'
doc.save(path)
print(f'Document créé : {path}')
