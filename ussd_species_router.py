from sqlalchemy.orm import Session
from database import DiseaseProtocol

SPECIES_BY_CODE = {
    "1": "Kuku",
    "2": "Ng'ombe",
    "3": "Mbuzi",
    "4": "Kondoo",
    "5": "Nguruwe",
    "6": "Sungura",
    "7": "Bata",
    "8": "Punda",
}

SPECIES_FALLBACK_ADVICE = {
    "Kuku": "Tenga kuku wagonjwa, safisha mabanda, weka maji safi na wasiliana na daktari wa mifugo.",
    "Ng'ombe": "Tenga ng'ombe kivulini, zuia mchanganyiko wa kundi, weka maji safi na wasiliana na daktari wa mifugo.",
    "Mbuzi": "Tenga mbuzi wagonjwa, kausha banda, epuka msongamano na wasiliana na daktari wa mifugo.",
    "Kondoo": "Tenga kondoo wagonjwa, kagua minyoo/kupe na wasiliana na daktari wa mifugo.",
    "Nguruwe": "Tenga nguruwe wagonjwa, weka karantini kali na wasiliana na daktari wa mifugo.",
    "Sungura": "Tenga sungura, weka kizimba kikavu na wasiliana na daktari wa mifugo.",
    "Bata": "Tenga bata wagonjwa, safisha vyombo vya maji na wasiliana na daktari wa mifugo.",
    "Punda": "Pumzisha mnyama, safisha majeraha kama yapo na wasiliana na daktari wa mifugo.",
}

def resolve_species_name(animal_code: str) -> str:
    return SPECIES_BY_CODE.get(str(animal_code).strip(), "Mifugo")

def get_species_protocol(
    db: Session,
    animal_code: str,
    symptom_code: str,
    fallback_selector=None,
):
    expected_species = resolve_species_name(animal_code)
    code_key = f"{animal_code}_{symptom_code}"

    # 1. Jaribu mechi kamili ya code + species
    rows = db.query(DiseaseProtocol).all()
    for p in rows:
        p_code = (getattr(p, "code", "") or "").strip()
        p_animal = (getattr(p, "animal_type", "") or "").strip().lower()
        if p_code == code_key and expected_species.lower() in p_animal:
            return p

    # 2. Kama haipo, jaribu selector iliyopo lakini chuja species strictly
    if fallback_selector is not None:
        candidate = fallback_selector(
            db,
            animal_hint=expected_species,
            symptom_hint=symptom_code,
        )
        if candidate:
            c_animal = (getattr(candidate, "animal_type", "") or "").strip().lower()
            if expected_species.lower() in c_animal:
                return candidate

    return None
