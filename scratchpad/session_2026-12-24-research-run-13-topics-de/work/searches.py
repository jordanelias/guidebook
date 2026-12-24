"""The eleven web searches as they were logged, each planned and fired before (commands.jsonl)."""
import subprocess, sys, os
for a in [
[
"s1",
"accessible-circulation-geometry",
"sr_meta",
"systematische Übersichtsarbeit Rollstuhlnutzer Platzbedarf Wendekreis Bewegungsfläche Türbreite Literaturübersicht barrierefreies Bauen",
"No review listed. One study that measures: the Swiss report on a design wheelchair for public transport (Federal Office of Transport), on turning areas and widths at bends. The rest are pages of the German accident insurance and advice pages. Judged from titles."
],
[
"s2",
"accessible-circulation-geometry",
"clinical",
"Studie Rollstuhlnutzer Manövrierfläche gemessen Probanden Elektrorollstuhl Rangieren Tür Flurbreite Versuch Ergebnisse",
"No measured trial listed. Advice pages (several marked as written by a machine), a city brochure and a report of the accident insurers on mobility training. Judged from titles."
],
[
"s3",
"accessible-circulation-geometry",
"co2",
"Ergotherapie Deutscher Verband Ergotherapie Leitlinie Wohnraumanpassung Rollstuhl Bewegungsfläche Türbreite Flur Empfehlung",
"No guideline of the German association of occupational therapists listed. Two articles of an occupational therapy journal, flyers of cities, a clinic and consumer advice centres, a catalogue of a state bank, and the Saxon report held as REF-01126. Judged from titles."
],
[
"s4",
"acoustics-speech-intelligibility-disability",
"standard_eb",
"Deutscher Schwerhörigenbund refeRATgeber Barrierefreies Planen und Bauen Raumakustik Hörsamkeit Nachhallzeit Störschall hörgeschädigte Personen",
"A strong list: the brochure of the German cochlear implant society on public rooms fit for hearing (2025), and guides 3 (held as REF-01119), 4 and 6 of the German association of hard-of-hearing people. The rest are state and city guides."
],
[
"s5",
"acoustics-speech-intelligibility-disability",
"sr_meta",
"systematische Übersicht Raumakustik Klassenzimmer Nachhallzeit Sprachverstehen Kinder mit Hörschädigung Forschungsstand",
"No systematic review listed. A state study of noise in schools, a study of low-frequency reverberation with school children (Selbach 2022), and sheets of schools for hard-of-hearing children with measures (Hamburg, Neuwied, Aachen). Judged from titles."
],
[
"s6",
"acoustics-speech-intelligibility-disability",
"clinical",
"Untersuchung Sprachverstehen Nachhall Störgeräusch Cochlea-Implantat Träger Hörgeräteträger Raum Messung Probanden Ergebnisse",
"Two studies of rooms: a conference paper of 2017 on implant users in noise with two amounts of echo (DAGA), and a Swiss report of listening tests with hard-of-hearing people on the speech transmission index. The others are studies of devices and a thesis on listening practice. Judged from titles and the page of results."
],
[
"s7",
"acoustics-speech-intelligibility-disability",
"co2",
"Hörakustiker Audiologie Berufsverband Hörgeschädigtenpädagogen Ergotherapie Empfehlung Raumakustik hörgeschädigte Schüler Arbeitsplatz Nachhallzeit Störabstand",
"Nothing of a professional association of occupational therapists, audiologists or teachers of deaf pupils. Three schools for hard-of-hearing pupils (Hamburg, Aachen, Neuwied) publish sheets; the Hamburg one gives 45 dB(A) for noise and repeats 0.45 s of DIN 18041. Judged from titles, the Hamburg sheet read."
],
[
"s8",
"acoustics-speech-intelligibility-disability",
"co1",
"schwerhörige Menschen berichten Akustik öffentliche Räume Hören anstrengend partizipative Forschung Betroffene Schwerhörige Raumgestaltung Erfahrungen",
"No participatory study of rooms listed. An Austrian final report on the foundations of inclusive acoustics (Hörstadt, for the state of Upper Austria, 2018) with interviews, a brochure of a church on hearing systems, pages of the German association of hard-of-hearing people. Judged from titles."
],
[
"s9",
"accessible-circulation-geometry",
"co1",
"Rollstuhlfahrer Selbsthilfe Erfahrungen Elektrorollstuhl Wendekreis 150 cm reicht nicht Bewegungsfläche DIN 18040 Kritik Interessenvertretung",
"Nothing of an association of wheelchair users. Pages of one building portal marked as written by a machine, and contents lists of standards. A poor list: put again in other words next."
],
[
"s10",
"accessible-circulation-geometry",
"co1",
"Bundesverband Selbsthilfe Körperbehinderter BSK Broschüre barrierefrei bauen Rollstuhl Türen Flure Begegnung Wenden",
"No document of the association listed. Guides of states, cities and districts in Germany and Austria that explain DIN 18040 or the building act. Judged from titles."
],
[
"s11",
"accessible-circulation-geometry",
"clinical",
"Dissertation Flächenbedarf Rollstuhl Rollator Bewegungsraum Pflege Wohnung empirische Untersuchung Schleppkurve Ergonomie",
"No thesis that measures the floor area listed. A bachelor thesis (Halle repository), a publication of the technical university of Karlsruhe not identified from the list, the Saxon survey held as REF-01126, and guides. Judged from titles and addresses."
]
]:
    subprocess.run([sys.executable, os.path.dirname(os.path.abspath(__file__)) + "/l.py", *a])
