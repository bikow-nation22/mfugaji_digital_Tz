SPECIES_CATALOG = {
    "1": {
        "animal_type": "Kuku",
        "disease": "Mdondo (Newcastle) / Gumboro",
        "ussd": "KUKU: Tenga wagonjwa mara moja, safisha mabanda na dawa, boresha hewa na wasiliana na daktari wa mifugo.",
        "sms": "MFUGAJI DIGITAL (KUKU): Tenga wagonjwa, choma/fukia mizoga, weka maji safi + electrolytes, fuata chanjo na ulizia Agro-vet.",
        "drug": "Chanjo ya kinga + Multivitamin/Electrolytes (kwa ushauri wa daktari)",
        "diseases": [
            {"code": "POULTRY_NEWCASTLE", "name": "Mdondo (Newcastle Disease)", "symptoms": "Kifo cha ghafla, shingo kujipinda, kuhara kijani/cheupe", "ussd": "KUKU (Mdondo): Tenga kundi, choma/fukia mizoga, safisha banda na muite daktari wa mifugo.", "drug": "Chanjo ya kinga + Electrolytes (kwa ushauri wa daktari)"},
            {"code": "POULTRY_GUMBORO", "name": "Gumboro (IBD)", "symptoms": "Kudonoana, manyoya kuvurugika, kuhara majimaji", "ussd": "KUKU (Gumboro): Weka joto/maji safi, epuka msongamano na pata ushauri wa daktari.", "drug": "Electrolytes + Multivitamin (si antibiotic bila ushauri)"},
            {"code": "POULTRY_COCCIDIOSIS", "name": "Coccidiosis (Kuhara Damu)", "symptoms": "Kinyesi cha damu, kusinzia, kukonda", "ussd": "KUKU (Coccidiosis): Kausha matandazo mara moja na tumia anticoccidial kwa lebo/daktari.", "drug": "Anticoccidial (Amprolium/Toltrazuril kwa ushauri)"},
            {"code": "POULTRY_CORYZA", "name": "Mafua ya Kuku (Infectious Coryza)", "symptoms": "Uvimbe usoni, makamasi, kupiga chafya", "ussd": "KUKU (Coryza): Tenga wenye uvimbe, boresha hewa na wasiliana na Agro-vet/daktari.", "drug": "Dawa ya kupumua kwa maagizo ya daktari"},
            {"code": "POULTRY_CRD", "name": "CRD / Mycoplasmosis", "symptoms": "Kukoroma usiku, kupumua kwa shida", "ussd": "KUKU (CRD): Punguza vumbi/amonia bandani na fuata ushauri wa daktari.", "drug": "Tylosin/Doxycycline kwa ushauri wa daktari pekee"},
            {"code": "POULTRY_FOWL_POX", "name": "Ndui ya Kuku (Fowl Pox)", "symptoms": "Vipele/vinundu kwenye upanga na uso", "ussd": "KUKU (Ndui): Dhibiti mbu, tenga wagonjwa na fuata ratiba ya chanjo ya Fowl Pox.", "drug": "Utunzaji wa jeraha + Chanjo ya kinga"},
            {"code": "POULTRY_MAREKS", "name": "Marek's Disease", "symptoms": "Kupooza miguu/mabawa, kupoteza uzito", "ussd": "KUKU (Marek's): Tenga walioathirika, hakikisha chanjo ya kifaranga siku ya kwanza.", "drug": "Kinga ya chanjo (hakuna tiba ya moja kwa moja)"},
            {"code": "POULTRY_FOWL_TYPHOID", "name": "Homa ya Matumbo (Fowl Typhoid)", "symptoms": "Homa, kinyesi cha njano, vifo", "ussd": "KUKU (Typhoid): Safisha vyombo vya maji, tenga wagonjwa na muite daktari.", "drug": "Usafi mkali + dawa kwa maagizo ya daktari"},
            {"code": "POULTRY_PARASITES", "name": "Utitiri, Viroboto na Minyoo", "symptoms": "Kujikuna, upungufu wa damu, kushuka mayai", "ussd": "KUKU (Vimelea): Nyunyizia dawa ya utitiri kwenye banda na tumia dawa ya minyoo kwa lebo.", "drug": "Dawa ya kuua utitiri/minyoo (zingatia withdrawal)"},
            {"code": "POULTRY_HEAT_STRESS", "name": "Mkazo wa Joto (Heat Stress)", "symptoms": "Kuhema mdomo wazi, kutanua mabawa", "ussd": "KUKU (Joto): Ongeza maji baridi/safi, boresha hewa na epuka msongamano.", "drug": "Vitamin C + Electrolytes"},
        ],
    },
    "2": {
        "animal_type": "Ng'ombe",
        "disease": "Ndigana Kali (ECF) / Homa ya Mifugo",
        "ussd": "NG'OMBE: Weka kivulini na maji safi, dhibiti kupe/mbung'o, zuia mchanganyiko wa kundi na muite daktari wa mifugo.",
        "sms": "MFUGAJI DIGITAL (NG'OMBE): Tenga mgonjwa, dhibiti kupe kwa dawa sahihi, epuka kuchinja ovyo na wasiliana na daktari wa mifugo.",
        "drug": "Acaricide / Dawa ya mifugo kwa maelekezo ya daktari",
        "diseases": [
            {"code": "CATTLE_ECF", "name": "Ndigana Kali (East Coast Fever)", "symptoms": "Homa kali, tezi kuvimba, kupumua kwa shida", "ussd": "NG'OMBE (Ndigana Kali): Tenga kivulini, dhibiti kupe na muite daktari wa mifugo haraka.", "drug": "Buparvaquone (kwa daktari) + Acaricide"},
            {"code": "CATTLE_FMD", "name": "Homa ya Mabaka (FMD)", "symptoms": "Udenda mwingi, vidonda mdomoni na kwatoni", "ussd": "NG'OMBE (FMD): Zuia usafirishaji wa mifugo/maziwa, tenga na ripoti kwa afisa mifugo.", "drug": "Huduma ya kusaidia + karantini kali"},
            {"code": "CATTLE_NAGANA", "name": "Nagana (Trypanosomiasis)", "symptoms": "Kukonda, homa ya vipindi, kupe/mbung'o", "ussd": "NG'OMBE (Nagana): Dhibiti mbung'o/kupe na fanya kipimo cha damu kwa daktari.", "drug": "Trypanocide kwa maelekezo ya daktari"},
            {"code": "CATTLE_MASTITIS", "name": "Mastitis (Maambukizi ya Kiwele)", "symptoms": "Kiwele kuvimba/kuwa na joto, maziwa kuganda", "ussd": "NG'OMBE (Mastitis): Kamua kwa usafi, tupa maziwa yenye usaha na tumia dawa ya daktari.", "drug": "Intramammary therapy (zingatia muda wa maziwa)"},
            {"code": "CATTLE_BLACKLEG", "name": "Chambavu (Blackleg)", "symptoms": "Misuli kuvimba/kuwa na mlio wa hewa, kuchechemea", "ussd": "NG'OMBE (Chambavu): Dharura! Usichinje ovyo; tenga na muite daktari mara moja.", "drug": "Chanjo ya kinga + matibabu ya daktari"},
            {"code": "CATTLE_ANTHRAX_ALERT", "name": "Kimeta (Anthrax Alert)", "symptoms": "Kifo cha ghafla, damu kwenye matundu", "ussd": "NG'OMBE (Kimeta): USIGUSE WALA KUCHINJA MZOGA. Ripoti mara moja kwa afisa mifugo.", "drug": "Karantini na ripoti ya dharura (hakuna uchinjaji)"},
            {"code": "CATTLE_LSD", "name": "Homa ya Mafundo (Lumpy Skin Disease)", "symptoms": "Vipele/mafundo ngozini, homa", "ussd": "NG'OMBE (LSD): Tenga mnyama, dhibiti wadudu wa kuuma na fuata chanjo/ushauri wa daktari.", "drug": "Huduma ya ngozi + chanjo ya kinga"},
            {"code": "CATTLE_BRUCELLOSIS", "name": "Kutupa Mimba (Brucellosis)", "symptoms": "Kuharibika mimba, kondo kushindwa kutoka", "ussd": "NG'OMBE (Brucellosis): Tenga ng'ombe aliyetupa mimba, fukia kondo kwa usalama na pima.", "drug": "Usafi wa mazingira + kipimo cha daktari"},
            {"code": "CATTLE_MILK_FEVER", "name": "Homa ya Maziwa (Milk Fever)", "symptoms": "Kushindwa kusimama baada ya kuzaa, baridi", "ussd": "NG'OMBE (Milk Fever): Dharura ya baada ya kuzaa; muite daktari kwa tiba ya madini (calcium).", "drug": "Calcium therapy (kwa daktari pekee)"},
            {"code": "CATTLE_WORMS", "name": "Minyoo na Kuhara (Ndama/Watu)", "symptoms": "Kuhara, manyoya makavu, kupungua uzito", "ussd": "NG'OMBE (Minyoo): Toa maji safi/ORS na fuata ratiba ya dawa ya minyoo kwa ushauri.", "drug": "Anthelmintic (Albendazole/Ivermectin kwa lebo)"},
        ],
    },
    "3": {
        "animal_type": "Mbuzi",
        "disease": "PPR / Homa ya Mapafu ya Mbuzi",
        "ussd": "MBUZI: Tenga kundi lenye dalili, kausha banda, weka maji safi na ripoti kwa afisa mifugo wa kata/wilaya.",
        "sms": "MFUGAJI DIGITAL (MBUZI): Tenga wagonjwa, epuka msongamano na baridi, weka maji/madini na wasiliana na Agro-vet/daktari.",
        "drug": "Dawa ya minyoo/antibiotic kwa ushauri wa daktari",
        "diseases": [
            {"code": "GOAT_PPR", "name": "PPR (Tauni ya Mbuzi)", "symptoms": "Homa, kuhara majimaji, vidonda mdomoni", "ussd": "MBUZI (PPR): Tenga kundi mara moja, zuia usafirishaji na ripoti kwa afisa mifugo.", "drug": "Karantini + chanjo ya PPR kwa ushauri"},
            {"code": "GOAT_CCPP", "name": "CCPP (Homa ya Mapafu)", "symptoms": "Kikohozi kikali, homa, kupumua kwa shida", "ussd": "MBUZI (CCPP): Tenga wagonjwa, epuka upepo mkali na muite daktari wa mifugo.", "drug": "Matibabu ya daktari + chanjo ya kinga"},
            {"code": "GOAT_WORMS", "name": "Minyoo ya Tumbo na Mapafu", "symptoms": "Kuvimba chini ya kidevu (bottle jaw), kukonda", "ussd": "MBUZI (Minyoo): Fanya uchunguzi wa kinyesi/daktari kabla ya kurudia dawa ya minyoo.", "drug": "Anthelmintic (kwa ushauri wa daktari)"},
            {"code": "GOAT_ORF", "name": "Orf (Vidonda Mdomoni)", "symptoms": "Magamba/vidonda midomoni mwa watoto", "ussd": "MBUZI (Orf): Safisha kwa usafi, tumia glavu (inaweza kuambukiza binadamu) na tenga.", "drug": "Utunzaji wa ndani + usafi mkali"},
            {"code": "GOAT_FOOTROT", "name": "Kuoza Kwato (Foot Rot)", "symptoms": "Kuchechemea, harufu mbaya kwenye kwato", "ussd": "MBUZI (Kwato): Kausha banda, safisha kwato na tumia footbath kwa ushauri wa daktari.", "drug": "Footbath + dawa kwa maelekezo ya daktari"},
            {"code": "GOAT_MANGE", "name": "Upele / Utitiri wa Ngozi (Mange)", "symptoms": "Kujikuna sana, kupoteza manyoya", "ussd": "MBUZI (Mange): Tenga walioathirika na tumia dawa ya vimelea vya ngozi kwa lebo.", "drug": "Acaricide/Ivermectin (kwa ushauri wa daktari)"},
            {"code": "GOAT_ENTEROTOXEMIA", "name": "Enterotoxemia (Pulpy Kidney)", "symptoms": "Kuvimba tumbo ghafla, kifo cha haraka", "ussd": "MBUZI (Enterotoxemia): Punguza malisho ya nafaka/majani mabichi sana na fuata chanjo.", "drug": "Chanjo ya kinga + ushauri wa daktari"},
            {"code": "GOAT_MASTITIS", "name": "Mastitis ya Mbuzi", "symptoms": "Kiwele kuvimba, maziwa kubadilika", "ussd": "MBUZI (Mastitis): Tenga, kamua kwa usafi na pata dawa ya daktari.", "drug": "Antibiotic ya daktari (zingatia maziwa)"},
        ],
    },
    "4": {
        "animal_type": "Kondoo",
        "disease": "Minyoo / Homa ya Mapafu ya Kondoo",
        "ussd": "KONDOO: Tenga walioathirika, kagua minyoo na kupe, weka malisho safi na wasiliana na daktari wa mifugo.",
        "sms": "MFUGAJI DIGITAL (KONDOO): Tenga wagonjwa, fuata ratiba ya minyoo/kupe na zingatia muda wa usalama wa dawa.",
        "drug": "Anthelmintic / Dawa ya mifugo kwa ushauri wa daktari",
        "diseases": [
            {"code": "SHEEP_PPR", "name": "PPR ya Kondoo", "symptoms": "Homa, kuhara, makamasi puani", "ussd": "KONDOO (PPR): Tenga kundi na ripoti kwa afisa mifugo wa wilaya.", "drug": "Karantini + chanjo kwa ushauri"},
            {"code": "SHEEP_WORMS", "name": "Minyoo na Liver Fluke", "symptoms": "Kukonda, upungufu wa damu, kuhara", "ussd": "KONDOO (Minyoo): Epuka malisho yenye maji yaliyotuama na fuata dawa ya daktari.", "drug": "Anthelmintic/Flukicide kwa lebo"},
            {"code": "SHEEP_PNEUMONIA", "name": "Homa ya Mapafu (Pasteurellosis)", "symptoms": "Kukohoa, homa, kupumua haraka", "ussd": "KONDOO (Mapafu): Boresha uingizaji hewa bila baridi kali na muite daktari.", "drug": "Matibabu ya daktari"},
            {"code": "SHEEP_FOOTROT", "name": "Foot Rot", "symptoms": "Kuchechemea, uvimbe kati ya kwato", "ussd": "KONDOO (Foot Rot): Kausha malisho/banda na safisha kwato kwa daktari.", "drug": "Footbath + ushauri wa daktari"},
            {"code": "SHEEP_SCAB", "name": "Sheep Scab / Mange", "symptoms": "Kujikuna, ngozi kuwa na magamba", "ussd": "KONDOO (Scab): Tenga na tumia dawa ya vimelea vya ngozi kwa maelekezo.", "drug": "Acaricide/dawa ya daktari"},
            {"code": "SHEEP_TETANUS", "name": "Pepopunda (Tetanus)", "symptoms": "Kukakamaa misuli baada ya jeraha/kuhasi", "ussd": "KONDOO (Tetanus): Tumia vifaa safi vilivyochemshwa na muite daktari haraka.", "drug": "Chanjo ya kinga + tiba ya daktari"},
        ],
    },
    "5": {
        "animal_type": "Nguruwe",
        "disease": "Homa ya Nguruwe (ASF) / Maambukizi",
        "ussd": "NGURUWE: Funga banda (biosecurity), usisafirishe nguruwe, tenga wagonjwa na ripoti mara moja kwa daktari wa mifugo.",
        "sms": "MFUGAJI DIGITAL (NGURUWE): Zuia wageni/vyombo bandani, usichinje wala kuuza wagonjwa, ripoti kwa afisa mifugo.",
        "drug": "Usafi mkali na karantini; dawa kwa maagizo ya daktari pekee",
        "diseases": [
            {"code": "PIG_ASF", "name": "Homa ya Nguruwe ya Afrika (ASF)", "symptoms": "Homa kali, wekundu kwenye ngozi, vifo vingi", "ussd": "NGURUWE (ASF): Dharura! Funga banda, usisafirishe/kuchinja, ripoti kwa daktari.", "drug": "Hakuna tiba maalum; biosecurity na ripoti"},
            {"code": "PIG_CSF", "name": "Classical Swine Fever", "symptoms": "Homa, kupoteza hamu, msongamano wa dalili", "ussd": "NGURUWE (CSF): Tenga mara moja, zuia wageni na ripoti kwa afisa mifugo.", "drug": "Karantini + chanjo kwa ushauri"},
            {"code": "PIG_ERYSIPELAS", "name": "Erysipelas", "symptoms": "Mabaka yenye umbo la tofali/almasi ngozini", "ussd": "NGURUWE (Erysipelas): Tenga na muite daktari wa mifugo kwa matibabu ya haraka.", "drug": "Dawa ya daktari + chanjo ya kinga"},
            {"code": "PIG_MANGE", "name": "Upele / Utitiri (Sarcoptic Mange)", "symptoms": "Kujikuna sana, ngozi kuwa ngumu", "ussd": "NGURUWE (Mange): Safisha banda na tumia dawa ya vimelea kwa ushauri wa daktari.", "drug": "Ivermectin/Acaricide kwa daktari"},
            {"code": "PIG_IRON_DEF", "name": "Upungufu wa Madini ya Chuma (Vitoto)", "symptoms": "Kupauka, udhaifu kwa nguruwe wadogo", "ussd": "NGURUWE (Chuma): Fuata ratiba ya virutubisho vya chuma kwa vitoto na daktari.", "drug": "Iron dextran (kwa ushauri wa daktari)"},
            {"code": "PIG_SCOURS", "name": "Kuhara kwa Nguruwe (Neonatal/Post-weaning)", "symptoms": "Kuhara majimaji, upungufu wa maji mwilini", "ussd": "NGURUWE (Kuhara): Weka joto, maji safi/ORS na kagua lishe ya kuachisha.", "drug": "Electrolytes + ushauri wa daktari"},
            {"code": "PIG_PRRS_RESP", "name": "Maambukizi ya Njia ya Hewa", "symptoms": "Kukohoa, kupumua kwa shida, kutupa mimba", "ussd": "NGURUWE (Hewa): Punguza msongamano, boresha hewa na muite daktari.", "drug": "Biosecurity + tiba ya daktari"},
        ],
    },
    "6": {
        "animal_type": "Sungura",
        "disease": "Mafua / Kuhara au Upele",
        "ussd": "SUNGURA: Tenga mwenye dalili, weka kizimba kikavu na safi, toa majani makavu na wasiliana na daktari.",
        "sms": "MFUGAJI DIGITAL (SUNGURA): Tenga wagonjwa, kausha kizimba, epuka majani mabichi kupita kiasi na muone daktari.",
        "drug": "Electrolyte/virutubisho na dawa kwa ushauri wa daktari",
        "diseases": [
            {"code": "RABBIT_SNUFFLES", "name": "Snuffles (Mafua ya Sungura)", "symptoms": "Kupiga chafya, makamasi puani", "ussd": "SUNGURA (Snuffles): Tenga mara moja, boresha hewa na muite daktari.", "drug": "Usafi + dawa ya daktari"},
            {"code": "RABBIT_COCCIDIOSIS", "name": "Coccidiosis ya Sungura", "symptoms": "Kuvimba tumbo, kuhara, kukonda", "ussd": "SUNGURA (Coccidiosis): Safisha vizimba, weka maji safi na fuata daktari.", "drug": "Anticoccidial kwa ushauri"},
            {"code": "RABBIT_EAR_MITE", "name": "Utitiri wa Masikioni (Ear Canker)", "symptoms": "Kutingisha kichwa, magamba ndani ya sikio", "ussd": "SUNGURA (Masikio): Usichokonoe kwa vitu vikali; tumia dawa ya daktari.", "drug": "Ear acaricide kwa ushauri"},
            {"code": "RABBIT_BLOAT", "name": "Kujaa Gesi / Tumbo (Bloat)", "symptoms": "Tumbo kujaa sana, kukataa kula", "ussd": "SUNGURA (Bloat): Ondoa majani mabichi, weka majani makavu/maji na muite daktari.", "drug": "Huduma ya dharura ya daktari"},
            {"code": "RABBIT_RHD", "name": "RHD (VHD)", "symptoms": "Vifo vya ghafla, kutokwa damu kidogo", "ussd": "SUNGURA (RHD): Tenga kundi zima, disinfekti kali na ripoti kwa daktari.", "drug": "Karantini kali + chanjo ikipatikana"},
        ],
    },
    "7": {
        "animal_type": "Bata",
        "disease": "Maambukizi ya Maji / Kupumua",
        "ussd": "BATA: Tenga wagonjwa, safisha vyombo vya maji kila siku, boresha uingizaji hewa na wasiliana na daktari.",
        "sms": "MFUGAJI DIGITAL (BATA): Tenga wagonjwa, weka maji safi, epuka msongamano na wasiliana na Agro-vet/daktari.",
        "drug": "Multivitamin na matibabu kwa ushauri wa daktari",
        "diseases": [
            {"code": "DUCK_PLAGUE", "name": "Duck Plague (Enteritis)", "symptoms": "Kuhara maji/damu, kuvimba kichwa, vifo", "ussd": "BATA (Plague): Tenga mara moja, zuia kuingia kwenye bwawa la pamoja na ripoti.", "drug": "Karantini + chanjo kwa ushauri"},
            {"code": "DUCK_CHOLERA", "name": "Fowl Cholera", "symptoms": "Homa, midomo/ulimi mweusi, vifo vya ghafla", "ussd": "BATA (Cholera): Safisha mazingira, tenga wagonjwa na muite daktari.", "drug": "Tiba ya daktari + usafi"},
            {"code": "DUCK_BOTULISM", "name": "Botulism (Limberneck)", "symptoms": "Kupooza shingo/miguu baada ya kula uchafu", "ussd": "BATA (Botulism): Ondoa mzoga/uchafu kwenye eneo na weka maji safi.", "drug": "Huduma ya msaada ya daktari"},
            {"code": "DUCK_RESP", "name": "Maambukizi ya Kupumua", "symptoms": "Kukoroma, macho kutoa machozi", "ussd": "BATA (Kupumua): Punguza msongamano na wasiliana na Agro-vet/daktari.", "drug": "Multivitamin + ushauri wa daktari"},
        ],
    },
    "8": {
        "animal_type": "Punda",
        "disease": "Majeraha / Uchovu au Maambukizi",
        "ussd": "PUNDA: Pumzisha mnyama, safisha majeraha kwa usafi, weka maji safi na wasiliana na daktari wa mifugo.",
        "sms": "MFUGAJI DIGITAL (PUNDA): Simamisha kazi mara moja, safisha jeraha bila uchafu na muite daktari wa mifugo.",
        "drug": "Antiseptic/huduma ya jeraha kwa ushauri wa daktari",
        "diseases": [
            {"code": "DONKEY_HARNESS_WOUND", "name": "Majeraha ya Tandiko / Kamba", "symptoms": "Michubuko, uvimbe mgongoni au mabegani", "ussd": "PUNDA (Jeraha): Ondoa mzigo/tandiko, safisha kwa maji safi na muite daktari.", "drug": "Antiseptic + kurekebisha tandiko"},
            {"code": "DONKEY_COLIC", "name": "Maumivu ya Tumbo (Colic)", "symptoms": "Kujigaragaza, kutokula, kuhema", "ussd": "PUNDA (Colic): Dharura! Zuia asile sana na muite daktari wa mifugo haraka.", "drug": "Huduma ya dharura ya daktari"},
            {"code": "DONKEY_WORMS", "name": "Minyoo na Upungufu wa Damu", "symptoms": "Kukonda, ufizi mweupe, udhaifu", "ussd": "PUNDA (Minyoo): Fanya uchunguzi wa kinyesi na fuata dawa ya daktari.", "drug": "Anthelmintic kwa maelekezo"},
            {"code": "DONKEY_LUNGWORM", "name": "Lungworm / Kikohozi", "symptoms": "Kikohozi kikali, kupumua kwa shida", "ussd": "PUNDA (Lungworm): Tenga na mifugo mingine na muite daktari wa mifugo.", "drug": "Tiba ya daktari"},
        ],
    },
}

def get_species_fallback(animal_code, symptom_code=""):
    a_key = str(animal_code).strip()
    s_key = str(symptom_code).strip()
    entry = SPECIES_CATALOG.get(a_key) or {}
    diseases = entry.get("diseases") or []

    selected = None
    if s_key.isdigit():
        idx = int(s_key) - 1
        if 0 <= idx < len(diseases):
            selected = diseases[idx]
    if selected is None and s_key:
        for d in diseases:
            if str(d.get("code", "")).upper() == s_key.upper():
                selected = d
                break

    animal_type = entry.get("animal_type", "Mifugo")
    if selected:
        disease_name = selected.get("name") or entry.get("disease") or animal_type
        ussd_text = selected.get("ussd") or entry.get("ussd") or ""
        drug_text = selected.get("drug") or entry.get("drug") or ""
        sms_text = (
            f"MFUGAJI DIGITAL ({animal_type.upper()} - {disease_name}): "
            f"{ussd_text} Dawa: {drug_text}."
        )
        return {
            "animal_type": animal_type,
            "disease": disease_name,
            "ussd": ussd_text,
            "sms": sms_text,
            "drug": drug_text,
            "code": selected.get("code", ""),
        }

    return {
        "animal_type": animal_type,
        "disease": entry.get("disease", animal_type),
        "ussd": entry.get("ussd", "Tenga mnyama mgonjwa na wasiliana na daktari wa mifugo."),
        "sms": entry.get("sms", "Tenga mnyama mgonjwa na wasiliana na daktari wa mifugo."),
        "drug": entry.get("drug", ""),
    }
