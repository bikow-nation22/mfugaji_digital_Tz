from database import SessionLocal, init_db, DiseaseProtocol, AgroVetPartner

def assign_withdrawal_periods(protocol, animal_type: str = "", disease_name: str = "") -> None:
    animal_txt = (animal_type or getattr(protocol, "animal_type", "") or "").lower()
    disease_txt = (
        disease_name
        or getattr(protocol, "suspected_disease", "")
        or getattr(protocol, "disease_name", "")
        or ""
    ).lower()

    if any(k in animal_txt or k in disease_txt for k in ["kuku", "poultry", "kideri", "coccidiosis", "mayai"]):
        default_milk = "Hakuna (Kuku)"
        default_meat = "Siku 7-14 baada ya dawa ya mwisho"
        default_eggs = "Siku 5-7 baada ya dawa ya mwisho"
    elif any(k in animal_txt or k in disease_txt for k in ["nguruwe", "swine", "pig"]):
        default_milk = "Hakuna (Nguruwe)"
        default_meat = "Siku 21-28 baada ya dawa ya mwisho"
        default_eggs = "Hakuna (Nguruwe)"
    elif any(k in animal_txt or k in disease_txt for k in ["ng'ombe", "ngombe", "cattle", "mbuzi", "kondoo", "goat", "sheep"]):
        default_milk = "Siku 3-5 baada ya dawa ya mwisho"
        default_meat = "Siku 14-28 baada ya dawa ya mwisho"
        default_eggs = "Hakuna (Mamalia)"
    else:
        default_milk = "Siku 3-5 (au fuata lebo)"
        default_meat = "Siku 14-21 (au fuata lebo)"
        default_eggs = "Siku 5-7 (au fuata lebo)"

    if not getattr(protocol, "milk_withdrawal", None):
        protocol.milk_withdrawal = default_milk
    if not getattr(protocol, "meat_withdrawal", None):
        protocol.meat_withdrawal = default_meat
    if not getattr(protocol, "egg_withdrawal", None):
        protocol.egg_withdrawal = default_eggs


init_db()
db = SessionLocal()

protocols_data = [
    # 1. Kuku (1_1 - 1_3)
    DiseaseProtocol(
        code="1_1",
        animal_type="Kuku",
        disease_name_sw="Kideri (Newcastle Disease)",
        ussd_summary="Dalili za KIDERI. Tenga kuku wagonjwa haraka. Maelezo kamili na duka la dawa yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria KIDERI. Tenga kuku wagonjwa, safisha banda, wape chanjo ya Lasota. Agro-vet:",
        recommended_drug_type="Chanjo ya Lasota & Multivitamin"
    ),
    DiseaseProtocol(
        code="1_2",
        animal_type="Kuku",
        disease_name_sw="Mafua ya Kuku (Infectious Coryza)",
        ussd_summary="Dalili za MAFUA YA KUKU. Tenga wenye uvimbe usoni na weka hewa safi. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria MAFUA YA KUKU (Coryza). Tenga wagonjwa, epuka msongamano na upepo mkali, wasiliana na Agro-vet:",
        recommended_drug_type="Tylosin / Sulfonamide & Multivitamin"
    ),
    DiseaseProtocol(
        code="1_3",
        animal_type="Kuku",
        disease_name_sw="Coccidiosis (Kuhara Damu Kuku)",
        ussd_summary="Dalili za COCCIDIOSIS. Kausha matandazo (litter) haraka. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria COCCIDIOSIS. Badili matandazo yenye unyevu, weka maji safi, ulizia dawa ya coccidiosis kwa Agro-vet:",
        recommended_drug_type="Amprolium / Coccidiostat & Vitamin K"
    ),

    # 2. Ng'ombe (2_1 - 2_6)
    DiseaseProtocol(
        code="2_1",
        animal_type="Ng'ombe",
        disease_name_sw="Homa ya Mapafu / Ndigana Kali (ECF)",
        ussd_summary="Dalili za NDIGANA KALI (ECF). Usichelewe, inaua haraka. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria NDIGANA KALI. Weka kivulini, dhibiti kupe, wasiliana na Agro-vet kwa Buparvaquone:",
        recommended_drug_type="Buparvaquone & Dawa ya Kupe"
    ),
    DiseaseProtocol(
        code="2_2",
        animal_type="Ng'ombe",
        disease_name_sw="Mdomo na Miguu (Foot and Mouth Disease)",
        ussd_summary="Dalili za MDOMO NA MIGUU (FMD). Tenga kundi na zuia mzunguko wa mifugo. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria FMD (Mdomo na Miguu). Tenga wagonjwa, weka malisho laini na maji karibu, wasiliana na daktari/Agro-vet:",
        recommended_drug_type="Oxytetracycline & Antiseptic Spray"
    ),
    DiseaseProtocol(
        code="2_3",
        animal_type="Ng'ombe",
        disease_name_sw="Ndorobo / Nagana (Trypanosomiasis)",
        ussd_summary="Dalili za NDOROBO. Dhibiti mbung'o/kupe na mpe huduma ya daktari. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria NDOROBO (Trypanosomiasis). Punguza kupe/mbung'o, mpe maji na malisho bora, wasiliana na Agro-vet:",
        recommended_drug_type="Diminazene Aceturate & Acaricide"
    ),
    DiseaseProtocol(
        code="2_4",
        animal_type="Ng'ombe",
        disease_name_sw="Mastitis / Ugonjwa wa Kiwele",
        ussd_summary="Dalili za MASTITIS (Kiwele). Kamua mara kwa mara na usichanganye maziwa. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria MASTITIS (Kiwele). Safisha mikono na kiwele, kamua kwa usafi, wasiliana na Agro-vet:",
        recommended_drug_type="Mastitis Intramammary Tube & Teat Dip"
    ),
    DiseaseProtocol(
        code="2_5",
        animal_type="Ng'ombe",
        disease_name_sw="Chupa / Blackquarter (Uvimbe wa Misuli)",
        ussd_summary="Dalili za CHUPA (Blackquarter). Hali ya dharura, tafuta msaada wa daktari haraka. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria CHUPA (Blackquarter). Wasiliana na daktari wa mifugo / Agro-vet haraka kwa tiba na kinga:",
        recommended_drug_type="Penicillin / Oxytetracycline & Chanjo ya Chupa"
    ),
    DiseaseProtocol(
        code="2_6",
        animal_type="Ng'ombe",
        disease_name_sw="Minyoo na Kuhara Ndama (Calf Scours & Worms)",
        ussd_summary="Dalili za KUHARA / MINYOO KWA NG'OMBE. Zuia upungufu wa maji mwilini. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria minyoo au kuhara kwa ng'ombe/ndama. Weka mazingira safi na maji salama, wasiliana na Agro-vet:",
        recommended_drug_type="Albendazole / Dewormer & Electrolyte"
    ),

    # 3. Mbuzi (3_1 - 3_3)
    DiseaseProtocol(
        code="3_1",
        animal_type="Mbuzi",
        disease_name_sw="Chafya ya Mbuzi (CCPP)",
        ussd_summary="Dalili za CHAFYA YA MBUZI (CCPP). Inaambukiza kundi zima. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria CHAFYA YA MBUZI. Tenga wagonjwa, weka hewa safi, ulizia Tylosin kwa Agro-vet:",
        recommended_drug_type="Tylosin Injection & Oxytetracycline"
    ),
    DiseaseProtocol(
        code="3_2",
        animal_type="Mbuzi",
        disease_name_sw="Kuharisha na Minyoo / PPR",
        ussd_summary="Dalili za KUHARISHA KALI KWA MBUZI. Tenga wagonjwa na zuia upungufu wa maji. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria maambukizi ya tumbo/PPR kwa mbuzi. Tenga wagonjwa, weka banda kavu, wasiliana na Agro-vet:",
        recommended_drug_type="Albendazole / Dewormer & Oxytetracycline"
    ),
    DiseaseProtocol(
        code="3_3",
        animal_type="Mbuzi",
        disease_name_sw="Pasteurellosis (Homa na Kikohozi)",
        ussd_summary="Dalili za PASTEURELLOSIS. Weka mbuzi kwenye banda lisilo na baridi kali. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria Pasteurellosis. Tenga wanaokohoa, linda dhidi ya baridi/mvua, wasiliana na Agro-vet:",
        recommended_drug_type="Oxytetracycline LA & Multivitamin"
    ),

    # 4. Kondoo (4_1 - 4_2)
    DiseaseProtocol(
        code="4_1",
        animal_type="Kondoo",
        disease_name_sw="Minyoo ya Tumbo na Ini (Haemonchosis / Flukes)",
        ussd_summary="Dalili za MINYOO KWA KONDOO. Weka malisho safi na mpe dawa ya minyoo. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria minyoo kwa kondoo (kudhoofika/upungufu wa damu). Wasiliana na Agro-vet kwa dawa ya minyoo:",
        recommended_drug_type="Albendazole / Closantel & Multivitamin"
    ),
    DiseaseProtocol(
        code="4_2",
        animal_type="Kondoo",
        disease_name_sw="Homa, Kukohoa na Mafua ya Kondoo (Pneumonia)",
        ussd_summary="Dalili za KIFUA/MAFUA KWA KONDOO. Tenga wagonjwa na linda dhidi ya baridi. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria maambukizi ya kifua kwa kondoo. Tenga wagonjwa, weka hewa safi, ulizia dawa kwa Agro-vet:",
        recommended_drug_type="Oxytetracycline LA / Tylosin"
    ),

    # 5. Nguruwe (5_1 - 5_3)
    DiseaseProtocol(
        code="5_1",
        animal_type="Nguruwe",
        disease_name_sw="Homa ya Nguruwe (African Swine Fever / Hog Cholera)",
        ussd_summary="Dalili za HOMA YA NGURUWE. Tenga mara moja na zuia kuingia/kutoka mifugo. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria Homa ya Nguruwe. Tenga wagonjwa, weka usafi mkali, usisambaze wanyama/nyama, wasiliana na daktari/Agro-vet:",
        recommended_drug_type="Dawa za Usafi wa Banda & Ushauri wa Daktari"
    ),
    DiseaseProtocol(
        code="5_2",
        animal_type="Nguruwe",
        disease_name_sw="Minyoo na Viroboto wa Ngozi (Worms & Ectoparasites)",
        ussd_summary="Dalili za MINYOO / VIROBOTO KWA NGURUWE. Weka banda safi na mpe dawa ya minyoo/viroboto. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria minyoo au viroboto kwa nguruwe. Safisha banda na wasiliana na Agro-vet kwa dawa stahiki:",
        recommended_drug_type="Ivermectin / Dewormer & Dawa ya Kuosha Banda"
    ),
    DiseaseProtocol(
        code="5_3",
        animal_type="Nguruwe",
        disease_name_sw="Pneumonia / Mafua ya Mapafu ya Nguruwe",
        ussd_summary="Dalili za KIFUA/PNEUMONIA KWA NGURUWE. Zuia baridi na msongamano bandani. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria maambukizi ya njia ya hewa/mapafu kwa nguruwe. Weka banda kavu na lenye hewa nzuri, ulizia Agro-vet:",
        recommended_drug_type="Oxytetracycline LA / Tylosin & Multivitamin"
    ),

    # 6. Sungura (6_1 - 6_2)
    DiseaseProtocol(
        code="6_1",
        animal_type="Sungura",
        disease_name_sw="Upele / Mange ya Masikio na Ngozi (Ear & Skin Mange)",
        ussd_summary="Dalili za UPELE/MANGE KWA SUNGURA. Tenga sungura mwenye upele na safisha kizimba. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria Mange/upele kwa sungura. Tenga mwenye dalili, safisha kizimba, ulizia dawa ya mange kwa Agro-vet:",
        recommended_drug_type="Ivermectin / Acaricide & Disinfectant"
    ),
    DiseaseProtocol(
        code="6_2",
        animal_type="Sungura",
        disease_name_sw="Kuhara na Kuvimba Tumbo (Coccidiosis / Bloat)",
        ussd_summary="Dalili za TUMBO/KUHARA KWA SUNGURA. Punguza majani mabichi yenye maji mengi. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria tatizo la tumbo/kuhara kwa sungura. Weka majani makavu, maji safi na ulizia Agro-vet:",
        recommended_drug_type="Coccidiostat / Sulfa & Electrolyte"
    ),

    # 7. Bata (7_1 - 7_2)
    DiseaseProtocol(
        code="7_1",
        animal_type="Bata",
        disease_name_sw="Homa ya Bata / Duck Virus Enteritis & Cholera",
        ussd_summary="Dalili za HOMA YA BATA. Tenga bata wagonjwa na safisha maji/banda. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria ugonjwa mkali kwa bata. Tenga wagonjwa, weka maji safi na wasiliana na daktari/Agro-vet:",
        recommended_drug_type="Antibiotic / Sulfa & Multivitamin"
    ),
    DiseaseProtocol(
        code="7_2",
        animal_type="Bata",
        disease_name_sw="Mafua na Minyoo ya Bata (Respiratory & Worms)",
        ussd_summary="Dalili za MAFUA/MINYOO KWA BATA. Epuka mrundikano wa uchafu kwenye maji. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria mafua au minyoo kwa bata. Safisha vyombo vya maji na wasiliana na Agro-vet:",
        recommended_drug_type="Dewormer & Respiratory Support/Multivitamin"
    ),

    # 8. Punda / Farasi (8_1 - 8_2)
    DiseaseProtocol(
        code="8_1",
        animal_type="Punda / Farasi",
        disease_name_sw="Vidonda vya Kamba/Tandiko na Maambukizi ya Ngozi",
        ussd_summary="Dalili za VIDONDA KWA PUNDA/FARASI. Pumzisha mnyama na safisha kidonda. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria vidonda vya tandiko/ngozi kwa punda au farasi. Mpe mapumziko, safisha jeraha na ulizia Agro-vet:",
        recommended_drug_type="Wound Antiseptic Spray & Oxytetracycline"
    ),
    DiseaseProtocol(
        code="8_2",
        animal_type="Punda / Farasi",
        disease_name_sw="Minyoo, Uchovu na Kukonda (Worms & Trypanosomiasis)",
        ussd_summary="Dalili za MINYOO/UCHOVU KWA PUNDA/FARASI. Mpe maji, malisho na tiba sahihi. Maelezo yametumwa kwa SMS.",
        sms_advisory="MFUGAJI DIGITAL: Dalili zinaashiria minyoo au uchovu/ndorobo kwa punda au farasi. Wasiliana na daktari/Agro-vet kwa tiba:",
        recommended_drug_type="Ivermectin / Dewormer & Diminazene/Multivitamin"
    ),
]

existing_codes = {p.code for p in db.query(DiseaseProtocol).all()}
new_protocols = [p for p in protocols_data if p.code not in existing_codes]
if new_protocols:
    db.add_all(new_protocols)

shops_data = [
    AgroVetPartner(shop_name="Pugu Vet & Agro Supply", district="Ilala", ward="Pugu", phone_number="0712000111", is_paid_subscriber=True),
    AgroVetPartner(shop_name="Kibaha Mifugo Pharmacy", district="Kibaha", ward="Maili Moja", phone_number="0754000222", is_paid_subscriber=True),
    AgroVetPartner(shop_name="Mbezi Mifugo & Pembejeo", district="Nyingine", ward="Ubungo/Kinondoni", phone_number="0765000333", is_paid_subscriber=True),
]

existing_shops = {(s.shop_name, s.district) for s in db.query(AgroVetPartner).all()}
new_shops = [s for s in shops_data if (s.shop_name, s.district) not in existing_shops]
if new_shops:
    db.add_all(new_shops)

for _p in db.query(DiseaseProtocol).all():
    assign_withdrawal_periods(_p)
db.commit()
print("Total protocols:", db.query(DiseaseProtocol).count())
print("Total agrovet partners:", db.query(AgroVetPartner).count())
db.close()
