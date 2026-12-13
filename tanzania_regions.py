TANZANIA_REGIONS_DISTRICTS = {
    "Arusha": ["Arusha Mjini", "Arusha Vijijini (Arumeru)", "Karatu", "Longido", "Monduli", "Ngorongoro"],
    "Dar es Salaam": ["Ilala", "Kinondoni", "Temeke", "Ubungo", "Kigamboni"],
    "Dodoma": ["Dodoma Jiji", "Bahi", "Chamwino", "Chemba", "Kondoa", "Kongwa", "Mpwapwa"],
    "Geita": ["Geita", "Bukombe", "Chato", "Mbogwe", "Nyang'hwale"],
    "Iringa": ["Iringa", "Kilolo", "Mafinga", "Mufindi"],
    "Kagera": ["Bukoba", "Biharamulo", "Karagwe", "Kyerwa", "Missenyi", "Muleba", "Ngara"],
    "Katavi": ["Mpanda", "Mlele", "Mpimbwe", "Nsimbo", "Tanganyika"],
    "Kigoma": ["Kigoma", "Buhigwe", "Kakonko", "Kasulu", "Kibondo", "Uvinza"],
    "Kilimanjaro": ["Moshi", "Hai", "Mwanga", "Rombo", "Same", "Siha"],
    "Lindi": ["Lindi", "Kilwa", "Liwale", "Nachingwea", "Ruangwa"],
    "Manyara": ["Babati", "Hanang", "Kiteto", "Mbulu", "Simanjiro"],
    "Mara": ["Musoma", "Bunda", "Butiama", "Rorya", "Serengeti", "Tarime"],
    "Mbeya": ["Mbeya", "Busokelo", "Chunya", "Kyela", "Mbarali", "Rungwe"],
    "Morogoro": ["Morogoro", "Gairo", "Kilombero", "Kilosa", "Malinyi", "Mvomero", "Ulanga"],
    "Mtwara": ["Mtwara", "Masasi", "Nanyumbu", "Newala", "Tandahimba"],
    "Mwanza": ["Mwanza (Nyamagana/Ilemela)", "Kwimba", "Magu", "Misungwi", "Sengerema", "Ukerewe", "Buchosa"],
    "Njombe": ["Njombe", "Ludewa", "Makete", "Wanging'ombe"],
    "Pwani": ["Kibaha", "Bagamoyo", "Chalinze", "Kibiti", "Kisarawe", "Mafia", "Mkuranga", "Rufiji"],
    "Rukwa": ["Sumbawanga", "Kalambo", "Nkasi"],
    "Ruvuma": ["Songea", "Madaba", "Mbinga", "Namtumbo", "Nyasa", "Tunduru"],
    "Shinyanga": ["Shinyanga", "Kahama", "Kishapu", "Msalala", "Ushetu"],
    "Simiyu": ["Bariadi", "Busega", "Itilima", "Maswa", "Meatu"],
    "Singida": ["Singida", "Ikungi", "Iramba", "Itigi", "Manyoni", "Mkalama"],
    "Songwe": ["Songwe", "Ileje", "Mbozi", "Momba", "Tunduma"],
    "Tabora": ["Tabora", "Igunga", "Kaliua", "Nzega", "Sikonge", "Urambo", "Uyui"],
    "Tanga": ["Tanga", "Bumbuli", "Handeni", "Kilindi", "Korogwe", "Lushoto", "Mkinga", "Muheza", "Pangani"],
    "Zanzibar (Unguja & Pemba)": [
        "Mjini", "Magharibi A", "Magharibi B", "Kaskazini A", "Kaskazini B",
        "Kati", "Kusini", "Micheweni", "Wete", "Chake Chake", "Mkoani"
    ],
}

ALL_DISTRICTS = sorted({d for districts in TANZANIA_REGIONS_DISTRICTS.values() for d in districts})

# Mikoa mikuu ya haraka kwenye menyu ya USSD
FEATURED_REGIONS = [
    "Dar es Salaam",
    "Pwani",
    "Arusha",
    "Dodoma",
    "Morogoro",
    "Mwanza",
    "Mbeya",
    "Tanga",
    "Kilimanjaro",
]
