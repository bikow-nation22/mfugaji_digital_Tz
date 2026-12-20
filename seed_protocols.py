from database import SessionLocal, DiseaseProtocol, init_db

PROTOCOLS = [
    {
        "code": "POULTRY_NEWCASTLE_GUMBORO",
        "animal_type": "Kuku",
        "symptom_summary_sw": "Kinyesi cheupe/kijani, vifo vya ghafla",
        "disease_name_sw": "Mdondo (Newcastle) / Gumboro",
        "ussd_summary": "Tenga kuku wagonjwa mara moja, safisha mabanda na dawa, wasiliana na daktari wa mifugo.",
        "sms_advisory": (
            "MFUGAJI DIGITAL - KUKU (Mdondo/Gumboro): "
            "1) Tenga wagonjwa na fukia/choma mizoga. "
            "2) Weka maji safi + vitamini/electrolytes. "
            "3) Hakikisha chanjo ya Newcastle/Gumboro inafuatwa kwa ratiba. "
            "4) Dawa za kuua bakteria (antibiotics) zitumike tu kwa ushauri wa daktari. "
            "Mayai/nyama: fuata lebo ya dawa."
        ),
        "recommended_drug_type": "Chanjo ya kinga + Virutubisho/Electrolytes (si antibiotic bila ushauri)",
        "milk_withdrawal": "Haihusiki",
        "meat_withdrawal": "Siku 14-21 (au fuata lebo)",
        "egg_withdrawal": "Siku 0-7 (au fuata lebo)",
    },
    {
        "code": "POULTRY_CRD_CORYZA",
        "animal_type": "Kuku",
        "symptom_summary_sw": "Mafua, uvimbe uso/macho, kukoroma",
        "disease_name_sw": "CRD / Infectious Coryza",
        "ussd_summary": "Boresha uingizaji hewa bandani, tenga walioathirika, pata dawa kwa agizo la mtaalamu.",
        "sms_advisory": (
            "MFUGAJI DIGITAL - KUKU (Mafua/CRD): "
            "1) Ondoa msongamano na vumbi bandani. "
            "2) Osha vyombo vya maji kila siku. "
            "3) Fika AgroVet iliyosajiliwa na maelezo ya umri/idadi ya kuku kwa dawa sahihi."
        ),
        "recommended_drug_type": "Dawa za mifugo za kupumua (kwa agizo la daktari)",
        "milk_withdrawal": "Haihusiki",
        "meat_withdrawal": "Siku 14-21 (au fuata lebo)",
        "egg_withdrawal": "Siku 7-14 (au fuata lebo)",
    },
    {
        "code": "POULTRY_COCCIDIOSIS",
        "animal_type": "Kuku",
        "symptom_summary_sw": "Kuhara damu au kinyesi cha kahawia",
        "disease_name_sw": "Coccidiosis",
        "ussd_summary": "Kausha matandazo mara moja, tumia anticoccidial kwa ushauri wa AgroVet/daktari.",
        "sms_advisory": (
            "MFUGAJI DIGITAL - KUKU (Coccidiosis): "
            "1) Badilisha matandazo yenye unyevunyevu. "
            "2) Tumia dawa sahihi ya anticoccidial kulingana na uzito/umri. "
            "3) Ongeza Vitamin K/electrolytes kusaidia kupona."
        ),
        "recommended_drug_type": "Anticoccidial + Vitamin K/Electrolytes",
        "milk_withdrawal": "Haihusiki",
        "meat_withdrawal": "Siku 7-14 (au fuata lebo)",
        "egg_withdrawal": "Siku 0-7 (au fuata lebo)",
    },
    {
        "code": "CATTLE_ECF_TICK",
        "animal_type": "Ng'ombe",
        "symptom_summary_sw": "Homa kali, tezi kuvimba, kupe",
        "disease_name_sw": "Ndigana Kali (ECF) / Magonjwa ya Kupe",
        "ussd_summary": "Weka kivuli na maji, dhibiti kupe, muite daktari wa mifugo haraka kwa matibabu.",
        "sms_advisory": (
            "MFUGAJI DIGITAL - NG'OMBE (ECF/Kupe): "
            "1) Hii ni dharura — mtafute daktari wa mifugo haraka. "
            "2) Panga ratiba ya kuogesha/kunyunyizia dawa ya kupe (acaricide). "
            "3) Usicheleweshe dozi ikishaanza."
        ),
        "recommended_drug_type": "Acaricide + Dawa za kitaalamu za mifugo (kwa daktari)",
        "milk_withdrawal": "Siku 3-5 (au fuata lebo)",
        "meat_withdrawal": "Siku 21-28 (au fuata lebo)",
        "egg_withdrawal": "Haihusiki",
    },
    {
        "code": "GOAT_PPR_RESP",
        "animal_type": "Mbuzi",
        "symptom_summary_sw": "Homa, kuhara, makamasi/vidonda mdomoni",
        "disease_name_sw": "Homa ya Mapafu / PPR",
        "ussd_summary": "Tenga kundi mara moja, toa maji na madini, ripoti kwa afisa mifugo wa kata.",
        "sms_advisory": (
            "MFUGAJI DIGITAL - MBUZI (PPR/Homa): "
            "1) Tenga wagonjwa mbali na wengine. "
            "2) Zuia upungufu wa maji mwilini. "
            "3) Taarifu afisa mifugo wa eneo kwa chanjo/udhibiti wa mlipuko."
        ),
        "recommended_drug_type": "Matibabu saidizi + Chanjo ya kinga kwa mtaalamu",
        "milk_withdrawal": "Siku 3-5 (au fuata lebo)",
        "meat_withdrawal": "Siku 21 (au fuata lebo)",
        "egg_withdrawal": "Haihusiki",
    },
    {
        "code": "PIG_ASF_ALERT",
        "animal_type": "Nguruwe",
        "symptom_summary_sw": "Vifo vya haraka, ngozi kuwa nyekundu/zambarau, homa",
        "disease_name_sw": "Homa ya Nguruwe / Tahadhari ya ASF",
        "ussd_summary": "Funga banda (biosecurity), usisafirishe nguruwe, ripoti mara moja kwa daktari.",
        "sms_advisory": (
            "MFUGAJI DIGITAL - NGURUWE (Tahadhari): "
            "1) Zuia wageni na vifaa visivyo safi kuingia bandani. "
            "2) Usiuze wala kusafirisha mifugo wagonjwa. "
            "3) Ripoti kwa daktari wa mifugo wa wilaya mara moja."
        ),
        "recommended_drug_type": "Hakuna tiba mahsusi ya ASF — Biosecurity & taarifa ya dharura",
        "milk_withdrawal": "Haihusiki",
        "meat_withdrawal": "Usichinje bila kibali cha daktari",
        "egg_withdrawal": "Haihusiki",
    },
]

def seed_protocols() -> int:
    init_db()
    db = SessionLocal()
    inserted = 0
    try:
        for item in PROTOCOLS:
            existing = db.query(DiseaseProtocol).filter(DiseaseProtocol.code == item["code"]).first()
            if existing:
                for k, v in item.items():
                    setattr(existing, k, v)
            else:
                db.add(DiseaseProtocol(**item))
                inserted += 1
        db.commit()
        return inserted
    finally:
        db.close()

if __name__ == "__main__":
    added = seed_protocols()
    print(f"Seed complete. New protocols inserted: {added}")
