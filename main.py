from ussd_species_router import get_species_protocol, resolve_species_name
import httpx
import re
import os
from datetime import timedelta
from datetime import datetime, time
from fastapi import FastAPI, Form, Depends, BackgroundTasks, Header, HTTPException, Request
from fastapi.responses import HTMLResponse, PlainTextResponse, RedirectResponse
from sqlalchemy.orm import Session
import africastalking
from dotenv import load_dotenv
from database import Base, SessionLocal, init_db, DiseaseProtocol, AgroVetPartner, DiagnosticLog, FollowUpReport
from tanzania_regions import TANZANIA_REGIONS_DISTRICTS, FEATURED_REGIONS, ALL_DISTRICTS

load_dotenv()
init_db()
try:
    from seed_protocols import seed_protocols
    seed_protocols()
except Exception as exc:
    print(f"Protocol seed skipped: {exc}")

africastalking.initialize(
    username=os.getenv("AT_USERNAME", "sandbox"),
    api_key=os.getenv("AT_API_KEY", "")
)
sms_service = africastalking.SMS

app = FastAPI(title="Mfugaji Digital Production API")

B2B_API_KEY = os.getenv("B2B_API_KEY", "mfugaji-b2b-dev-key")

def verify_b2b_api_key(x_api_key: str = Header(default="")):
    if x_api_key != B2B_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing X-API-Key for B2B endpoint.")

OTHER_REGIONS = [r for r in TANZANIA_REGIONS_DISTRICTS.keys() if r not in FEATURED_REGIONS]

USAGE_GUIDES = {
    "1_1": "Matumizi: Lebo/Agro-vet. Virutubisho: Multivitamin kwenye maji. Karantini & Usalama: Tenga wagonjwa, karantini siku 14-21 & fuata muda wa kusubiri mayai/nyama.",
    "1_2": "Matumizi: Maji safi/lebo. Virutubisho: Multivitamin. Karantini & Usalama: Epuka msongamano, karantini siku 14 & fuata muda wa usalama.",
    "1_3": "Matumizi: Kwenye maji/lebo. Virutubisho: Vitamin K & Multivitamin. Karantini & Usalama: Kausha banda & fuata muda wa usalama.",
    "2_1": "Matumizi: Daktari/Agro-vet + dawa ya kupe. Virutubisho: Multivitamin & madini. Karantini & Usalama: Karantini siku 14-21 & zingatia muda wa maziwa/nyama.",
    "2_2": "Matumizi: Daktari/Agro-vet & usafi. Virutubisho: Malisho laini & madini. Karantini & Usalama: Zuia mifugo kutoka/kuingia (karantini siku 21).",
    "2_3": "Matumizi: Kulingana na uzito/daktari. Virutubisho: Multivitamin & madini. Karantini & Usalama: Dhibiti kupe/mbung'o, karantini & fuata lebo.",
    "2_4": "Matumizi: Baada ya kukamua/usafi. Virutubisho: Madini & vitamini. Karantini & Usalama: Usichanganye maziwa yenye dawa; fuata muda wa usalama.",
    "2_5": "Matumizi: Msaada wa daktari haraka. Virutubisho: Maji safi. Karantini & Usalama: Hatari kubwa; karantini kali & usichinje/usile mnyama mgonjwa.",
    "2_6": "Matumizi: Kulingana na umri/uzito. Virutubisho: Electrolyte & Multivitamin. Karantini & Usalama: Maji safi, karantini ndama wagonjwa & fuata lebo.",
    "3_1": "Matumizi: Daktari/Agro-vet. Virutubisho: Multivitamin & maji safi. Karantini & Usalama: Tenga wagonjwa, karantini siku 14-21 & fuata muda wa usalama.",
    "3_2": "Matumizi: Lebo/Agro-vet. Virutubisho: Electrolyte & madini. Karantini & Usalama: Tenga wagonjwa, karantini siku 14 & kuzuia kukauka maji.",
    "3_3": "Matumizi: Lebo/Agro-vet. Virutubisho: Multivitamin. Karantini & Usalama: Linda dhidi ya baridi/mvua, karantini & fuata muda wa usalama.",
    "4_1": "Matumizi: Uzito/lebo. Virutubisho: Multivitamin & madini. Karantini & Usalama: Malisho safi, karantini & fuata muda wa maziwa/nyama.",
    "4_2": "Matumizi: Lebo/Agro-vet. Virutubisho: Multivitamin. Karantini & Usalama: Tenga wanaokohoa, karantini siku 14 & epuka baridi.",
    "5_1": "Matumizi: Usafi mkali & daktari. Virutubisho: Maji & lishe bora. Karantini & Usalama: Karantini kali siku 21+; usisambaze nyama/mifugo.",
    "5_2": "Matumizi: Uzito/lebo + kuosha banda. Virutubisho: Multivitamin & madini. Karantini & Usalama: Karantini & fuata muda wa usalama wa dawa.",
    "5_3": "Matumizi: Lebo/Agro-vet. Virutubisho: Multivitamin & maji safi. Karantini & Usalama: Banda kavu, karantini siku 14 & fuata lebo.",
    "6_1": "Matumizi: Lebo + usafi wa kizimba. Virutubisho: Maji & majani makavu. Karantini & Usalama: Tenga mwenye upele & karantini siku 14.",
    "6_2": "Matumizi: Lebo/Agro-vet. Virutubisho: Electrolyte & majani makavu. Karantini & Usalama: Punguza majani mabichi sana & weka maji safi.",
    "7_1": "Matumizi: Maji/lebo/Agro-vet. Virutubisho: Multivitamin. Karantini & Usalama: Tenga wagonjwa, karantini siku 14 & weka maji safi.",
    "7_2": "Matumizi: Lebo/Agro-vet. Virutubisho: Multivitamin. Karantini & Usalama: Safisha vyombo vya maji kila siku & karantini mifugo mipya.",
    "8_1": "Matumizi: Safisha jeraha & paka/nyunyizia. Virutubisho: Maji & mapumziko. Karantini & Usalama: Ondoa tandiko linaloumiza & weka karantini.",
    "8_2": "Matumizi: Uzito/daktari/Agro-vet. Virutubisho: Multivitamin & madini. Karantini & Usalama: Maji safi, karantini & fuata muda wa usalama.",
}

PREVENTION_GUIDES = {
    "1": "MFUGAJI DIGITAL (Kinga/Chanjo Kuku): Safisha banda, weka dawa ya kuua viini kabla ya kundi jipya, fuata ratiba ya chanjo (kama Kideri/Gumboro) na weka karantini siku 14-21 kwa kuku wapya.",
    "2": "MFUGAJI DIGITAL (Kinga/Chanjo Ng'ombe): Dhibiti kupe mara kwa mara, fuata ratiba ya chanjo na dawa ya minyoo kwa ushauri wa daktari, na weka karantini siku 14-21 kabla ya kuchanganya ng'ombe wapya.",
    "3": "MFUGAJI DIGITAL (Kinga/Chanjo Mbuzi/Kondoo): Epuka msongamano na baridi kali, weka dawa ya minyoo/chanjo kwa ushauri wa daktari/Agro-vet, na weka karantini siku 14-21 kwa wanyama wapya.",
    "4": "MFUGAJI DIGITAL (Kinga/Chanjo Nguruwe/Sungura/Nyingine): Weka banda/kizimba safi na kikavu, zuia wageni/mifugo isiyohitajika kuingia, na weka karantini siku 14-21 kwa wanyama wapya.",
}

try:
    from species_protocols import get_species_fallback
except Exception:
    def get_species_fallback(animal_code, symptom_code=""):
        return {
            "animal_type": "Mifugo",
            "disease": "Ugonjwa wa Mifugo",
            "sms": "Tenga mnyama mgonjwa na wasiliana na daktari wa mifugo.",
            "ussd": "Tenga mnyama mgonjwa na wasiliana na daktari wa mifugo.",
        }

def _extract_animal_and_symptom(inputs):
    if not inputs:
        return "", ""
    if inputs[0] == "9":
        animal = inputs[1] if len(inputs) > 1 else ""
        symptom = inputs[2] if len(inputs) > 2 else ""
        return animal, symptom
    return inputs[0], (inputs[1] if len(inputs) > 1 else "")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def select_disease_protocol_for_ussd(
    db: Session,
    disease_hint: str = "",
    symptom_hint: str = "",
    animal_hint: str = "",
):
    protocols = db.query(DiseaseProtocol).all()
    if not protocols:
        return None

    d_txt = (disease_hint or "").strip().lower()
    s_txt = (symptom_hint or "").strip().lower()
    a_txt = (animal_hint or "").strip().lower()

    if a_txt:
        filtered = [
            p for p in protocols
            if a_txt in str(getattr(p, "animal_type", "") or "").lower()
        ]
        if filtered:
            protocols = filtered

    def score_protocol(p) -> int:
        score = 0
        p_code = str(getattr(p, "code", "") or "").lower()
        p_disease = str(getattr(p, "disease_name_sw", "") or "").lower()
        p_symptom = str(getattr(p, "symptom_summary_sw", "") or "").lower()
        p_animal = str(getattr(p, "animal_type", "") or "").lower()
        p_advisory = str(getattr(p, "sms_advisory", "") or "").lower()
        all_txt = f"{p_code} {p_disease} {p_symptom} {p_animal} {p_advisory}"

        if d_txt:
            if d_txt in p_disease or p_disease in d_txt:
                score += 60
            for tok in [w for w in d_txt.replace("(", " ").replace(")", " ").split() if len(w) >= 3]:
                if tok in p_disease:
                    score += 15
                elif tok in all_txt:
                    score += 6

        if s_txt:
            if s_txt in p_symptom or p_symptom in s_txt:
                score += 35
            for tok in [w for w in s_txt.replace("/", " ").replace(",", " ").split() if len(w) >= 3]:
                if tok in p_symptom:
                    score += 10
                elif tok in all_txt:
                    score += 4

        if a_txt:
            if a_txt == p_animal or a_txt in p_animal or p_animal in a_txt:
                score += 20
            elif a_txt in all_txt:
                score += 8

        return score

    best_proto = None
    best_score = -1
    for p in protocols:
        sc = score_protocol(p)
        if sc > best_score:
            best_score = sc
            best_proto = p

    if best_proto is not None and best_score > 0:
        return best_proto

    if a_txt:
        for p in protocols:
            p_animal = str(getattr(p, "animal_type", "") or "").lower()
            if a_txt in p_animal or p_animal in a_txt:
                return p

    return protocols[0]

def extract_withdrawal_info(protocol) -> str:
    if protocol is None:
        return "Usalama Dawa -> Maziwa: Siku 3-5 | Nyama: Siku 14-21 | Mayai: Siku 5-7"
    milk = getattr(protocol, "milk_withdrawal", None) or "Siku 3-5 (fuata lebo)"
    meat = getattr(protocol, "meat_withdrawal", None) or "Siku 14-21 (fuata lebo)"
    eggs = getattr(protocol, "egg_withdrawal", None) or "Siku 5-7 (fuata lebo)"
    return f"Usalama Dawa -> Maziwa: {milk} | Nyama: {meat} | Mayai: {eggs}"

def ensure_withdrawal_in_sms(message: str, protocol=None) -> str:
    text_msg = (message or "").strip()
    withdrawal_note = extract_withdrawal_info(protocol)
    if "usalama dawa ->" in text_msg.lower():
        return text_msg
    if not text_msg:
        return withdrawal_note
    sep = " | " if not text_msg.endswith((".", "!", "?")) else " "
    return f"{text_msg}{sep}{withdrawal_note}"


def format_clean_sms(message: str, protocol=None, max_len: int = 450) -> str:
    with_withdrawal = ensure_withdrawal_in_sms(message, protocol=protocol)
    cleaned = " ".join((with_withdrawal or "").split())
    if len(cleaned) <= max_len:
        return cleaned

    marker = "Usalama Dawa ->"
    idx = cleaned.find(marker)
    if idx != -1:
        suffix = cleaned[idx:].strip()
        prefix = cleaned[:idx].rstrip(" |.")
        if len(suffix) >= max_len:
            return suffix[:max_len].rsplit(" ", 1)[0] or suffix[:max_len]
        budget = max_len - len(suffix) - 3
        if budget > 20 and prefix:
            trimmed_prefix = prefix[:budget].rsplit(" ", 1)[0].rstrip(" |.")
            if trimmed_prefix:
                return f"{trimmed_prefix} | {suffix}"
        return suffix

    return cleaned[:max_len].rsplit(" ", 1)[0] or cleaned[:max_len]


def send_advisory_sms(phone_number: str, message: str, protocol=None):
    clean_msg = format_clean_sms(message, protocol=protocol)
    try:
        if os.getenv("AT_API_KEY") and os.getenv("AT_API_KEY") != "your_africas_talking_sandbox_api_key":
            sms_service.send(clean_msg, [phone_number])
        else:
            print(f"[SMS SIMULATED to {phone_number}]: {clean_msg}")
    except Exception as e:
        print(f"SMS Error: {e}")
def clean_agrovet_shop_name(shop_name: str) -> str:
    cleaned = re.sub(r"^(?:\s*agro[-\s]?vet\s*:\s*)+", "", (shop_name or "").strip(), flags=re.IGNORECASE)
    return cleaned.strip() or (shop_name or "").strip()


def select_agrovet_fairly(db: Session, district: str, session_id: str = ""):
    base_district = (district or "").split("(")[0].strip()
    if not base_district or "Nyingine" in (district or ""):
        return None
    now_utc = datetime.utcnow()
    raw_partners = (
        db.query(AgroVetPartner)
        .filter(
            AgroVetPartner.district.ilike(f"%{base_district}%"),
            AgroVetPartner.is_paid_subscriber == True,
        )
        .order_by(AgroVetPartner.id.asc())
        .all()
    )
    partners = []
    expired_found = False
    for p in raw_partners:
        exp = getattr(p, "subscription_expires_at", None)
        if exp is not None and exp <= now_utc:
            p.is_paid_subscriber = False
            expired_found = True
        else:
            partners.append(p)
    if expired_found:
        db.commit()
    if not partners:
        return None
    if len(partners) == 1:
        return partners[0]
    partner_ids = [p.id for p in partners]
    rows = (
        db.query(DiagnosticLog.referred_agrovet_id, func.count(DiagnosticLog.id))
        .filter(DiagnosticLog.referred_agrovet_id.in_(partner_ids))
        .group_by(DiagnosticLog.referred_agrovet_id)
        .all()
    )
    counts = {pid: 0 for pid in partner_ids}
    for pid, total in rows:
        if pid in counts:
            counts[pid] = int(total or 0)
    min_count = min(counts.values())
    least_loaded = [p for p in partners if counts[p.id] == min_count]
    if len(least_loaded) == 1:
        return least_loaded[0]
    offset = sum(ord(ch) for ch in (session_id or "")) % len(least_loaded)
    return least_loaded[offset]

def symptom_menu_for_animal(animal_code: str):
    if animal_code == "1":
        return "CON Dalili ya Kuku:\n1. Kinyesi cheupe/kijani, vifo\n2. Mafua, uvimbe uso/macho\n3. Kuhara damu / kahawia"
    if animal_code == "2":
        return "CON Dalili ya Ng'ombe:\n1. Homa, tezi kuvimba, kupumua\n2. Udenda, vidonda mdomo/kwato\n3. Kukonda, homa, kupe/mbung'o\n4. Kiwele kuvimba / maziwa\n5. Misuli kuvimba / kuchechemea\n6. Kuhara / minyoo (ndama)"
    if animal_code == "3":
        return "CON Dalili ya Mbuzi:\n1. Kukohoa sana, kamasi, homa\n2. Kuhara sana na kukonda\n3. Homa, kukohoa, baridi"
    if animal_code == "4":
        return "CON Dalili ya Kondoo:\n1. Kukonda, minyoo, ulegevu\n2. Homa, kukohoa, mafua"
    if animal_code == "5":
        return "CON Dalili ya Nguruwe:\n1. Homa kali, vifo ghafla, ngozi\n2. Minyoo, kujikuna, viroboto\n3. Kukohoa, kupumua kwa shida"
    if animal_code == "6":
        return "CON Dalili ya Sungura:\n1. Upele/magamba sikio/ngozi\n2. Kuhara au kuvimba tumbo"
    if animal_code == "7":
        return "CON Dalili ya Bata:\n1. Homa, vifo ghafla, kuhara\n2. Mafua au minyoo"
    if animal_code == "8":
        return "CON Dalili ya Punda/Farasi:\n1. Vidonda tandiko/ngozi\n2. Minyoo, uchovu, kukonda"
    return None

def region_menu(page: int = 1):
    if page == 1:
        lines_out = ["CON Chagua Mkoa:"] + [f"{i+1}. {r}" for i, r in enumerate(FEATURED_REGIONS)] + ["0. Mikoa Mingine"]
        return "\n".join(lines_out)
    items = OTHER_REGIONS[:8]
    lines_out = ["CON Chagua Mkoa:"] + [f"{i+1}. {r}" for i, r in enumerate(items)]
    if len(OTHER_REGIONS) > 8:
        lines_out.append("9. Mikoa Zaidi")
    return "\n".join(lines_out)

def district_menu_for_region(region_name: str, page: int = 1):
    districts = TANZANIA_REGIONS_DISTRICTS.get(region_name, [])
    if page == 1:
        shown = districts[:7]
        lines_out = [f"CON Wilaya ({region_name}):"] + [f"{i+1}. {d}" for i, d in enumerate(shown)]
        if len(districts) > 7:
            lines_out.append("8. Wilaya Zaidi")
        lines_out.append("0. Nyingine")
        return "\n".join(lines_out)
    rem = districts[7:]
    lines_out = [f"CON Wilaya zaidi ({region_name}):"] + [f"{i+1}. {d}" for i, d in enumerate(rem)] + ["0. Nyingine"]
    return "\n".join(lines_out)

def resolve_region_from_tokens(tokens):
    if not tokens:
        return None
    if tokens[0] != "0":
        try:
            idx = int(tokens[0]) - 1
            if 0 <= idx < len(FEATURED_REGIONS):
                return FEATURED_REGIONS[idx]
        except ValueError:
            return None
    if len(tokens) >= 2 and tokens[1] != "9":
        try:
            idx = int(tokens[1]) - 1
            if 0 <= idx < len(OTHER_REGIONS[:8]):
                return OTHER_REGIONS[idx]
        except ValueError:
            return None
    if len(tokens) >= 3 and tokens[1] == "9":
        try:
            idx = int(tokens[2]) - 1
            rem = OTHER_REGIONS[8:]
            if 0 <= idx < len(rem):
                return rem[idx]
        except ValueError:
            return None
    return None

def parse_district_selection(region_name: str, dist_tokens):
    districts = TANZANIA_REGIONS_DISTRICTS.get(region_name, [])
    if not dist_tokens:
        return ("need_page1", None)
    first = dist_tokens[0]
    if len(dist_tokens) == 1:
        if first == "8" and len(districts) > 7:
            return ("need_page2", None)
        if first == "0":
            return ("done", f"{region_name} - Nyingine")
        try:
            idx = int(first) - 1
            if 0 <= idx < len(districts[:7]):
                return ("done", districts[:7][idx])
        except ValueError:
            pass
        return ("done", f"{region_name} - Nyingine")
    if first == "8":
        second = dist_tokens[1]
        if second == "0":
            return ("done", f"{region_name} - Nyingine")
        rem = districts[7:]
        try:
            idx = int(second) - 1
            if 0 <= idx < len(rem):
                return ("done", rem[idx])
        except ValueError:
            pass
        return ("done", f"{region_name} - Nyingine")
    return ("done", f"{region_name} - Nyingine")

@app.get("/")
def root():
    return RedirectResponse(url="/partner-portal", status_code=307)

@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    protocol_count = db.query(DiseaseProtocol).count()
    followup_count = db.query(FollowUpReport).count()
    return {
        "status": "ok",
        "service": "Mfugaji Digital",
        "protocols_loaded": protocol_count,
        "followup_reports": followup_count,
        "regions_supported": len(TANZANIA_REGIONS_DISTRICTS),
        "districts_supported": len(ALL_DISTRICTS),
    }

@app.post("/ussd", response_class=PlainTextResponse)
async def ussd_callback(
    background_tasks: BackgroundTasks,
    sessionId: str = Form(...),
    serviceCode: str = Form(...),
    phoneNumber: str = Form(...),
    text: str = Form(""),
    db: Session = Depends(get_db)
):
    inputs = text.split("*") if text else []
    level = len(inputs)
    if text == "":
        return "CON Karibu Mfugaji Digital\nChagua huduma/mifugo:\n1. Kuku\n2. Ng'ombe\n3. Mbuzi\n5. Nguruwe\n6. Kinga, Chanjo & Karantini\n7. Dharura: Vifo vya Ghafla\n8. Ripoti Hali ya Mnyama\n9. Zaidi (Kondoo/Sungura/Bata/Punda)\n0. Bwana Shamba"
    if level == 1:
        choice = inputs[0]
        if choice in ["1", "2", "3", "5"]:
            return symptom_menu_for_animal(choice)
        elif choice == "6":
            return "CON Kinga, Chanjo & Karantini:\n1. Kuku\n2. Ng'ombe\n3. Mbuzi / Kondoo\n4. Nguruwe / Sungura / Nyingine"
        elif choice == "9":
            return "CON Wanyama wengine:\n4. Kondoo\n6. Sungura\n7. Bata\n8. Punda / Farasi"
        elif choice == "7":
            emergency_sms = (
                "MFUGAJI DIGITAL (DHARURA): Tenga wagonjwa mara moja (karantini), "
                "USICHINJE wala kula mnyama aliyekufa ghafla, fukia/choma mizoga kwa usalama "
                "na piga Bwana Shamba 0712000111 haraka."
            )
            log = DiagnosticLog(
                session_id=sessionId,
                farmer_phone=phoneNumber,
                animal_type="Dharura",
                suspected_disease="Vifo vya Ghafla - Dharura",
                district="Haijatajwa"
            )
            db.add(log)
            db.commit()
            background_tasks.add_task(send_advisory_sms, phoneNumber, emergency_sms)
            return "END DHARURA: Tenga mifugo, USILE/USICHINJE mizoga. Piga 0712000111 sasa. Maelezo yametumwa kwa SMS."
        elif choice == "8":
            return "CON Ripoti hali ya mnyama:\n1. Kuku\n2. Ng'ombe\n3. Mbuzi/Kondoo\n4. Nguruwe/Wengine"
        elif choice == "0":
            return "END Piga 0712000111 kuongea na Bwana Shamba."
        else:
            return "END Chaguo si sahihi. Piga tena."
    if inputs[0] == "6" and level == 2:
        guide = PREVENTION_GUIDES.get(inputs[1])
        if not guide:
            return "END Chaguo la kinga/chanjo si sahihi. Piga tena."
        background_tasks.add_task(send_advisory_sms, phoneNumber, guide)
        return "END Mwongozo wa kinga, chanjo na karantini umetumwa kwa SMS."
    if inputs[0] == "8":
        animal_map = {
            "1": "Kuku",
            "2": "Ng'ombe",
            "3": "Mbuzi/Kondoo",
            "4": "Nguruwe/Wengine",
        }
        status_map = {
            "1": ("amepona", "Asante kwa taarifa. Endelea na usafi na kinga ya mifugo."),
            "2": ("anaendelea_vizuri", "Vizuri. Fuatilia mlo, maji safi na muda wa usalama wa dawa."),
            "3": ("bado_anaumwa", "Pole. Tenga mnyama, fuata lebo ya dawa au piga 0712000111 kwa msaada."),
        }
        if level == 2:
            if inputs[1] not in animal_map:
                return "END Chaguo la mnyama si sahihi. Piga tena."
            return "CON Hali ya mnyama sasa:\n1. Amepona\n2. Anaendelea vizuri\n3. Bado anaumwa"
        if level >= 3:
            animal_label = animal_map.get(inputs[1])
            chosen_status = status_map.get(inputs[2])
            if not animal_label or not chosen_status:
                return "END Chaguo la hali si sahihi. Piga tena."
            status_code, end_msg = chosen_status
            animal_tokens = [t.strip() for t in animal_label.split("/") if t.strip()]
            latest_log = None
            for token in animal_tokens:
                latest_log = (
                    db.query(DiagnosticLog)
                    .filter(
                        DiagnosticLog.farmer_phone == phoneNumber,
                        DiagnosticLog.animal_type.ilike(f"%{token}%"),
                    )
                    .order_by(DiagnosticLog.id.desc())
                    .first()
                )
                if latest_log:
                    break
            if not latest_log:
                latest_log = (
                    db.query(DiagnosticLog)
                    .filter(DiagnosticLog.farmer_phone == phoneNumber)
                    .order_by(DiagnosticLog.id.desc())
                    .first()
                )
            report = FollowUpReport(
                diagnostic_log_id=latest_log.id if latest_log else None,
                farmer_phone=phoneNumber,
                animal_type=animal_label,
                status=status_code,
                notes="Imetumwa moja kwa moja kupitia USSD (*384#).",
            )
            db.add(report)
            db.commit()
            background_tasks.add_task(
                send_advisory_sms,
                phoneNumber,
                f"MFUGAJI DIGITAL (Ufuatiliaji - {animal_label}): {end_msg}",
            )
            return f"END {end_msg}"

    is_extended_animal = inputs[0] == "9"
    if is_extended_animal and level == 2:
        menu = symptom_menu_for_animal(inputs[1])
        return menu if menu else "END Chaguo la mnyama si sahihi. Piga tena."
    loc_start = 3 if is_extended_animal else 2
    loc_tokens = inputs[loc_start:] if level > loc_start else []
    selected_region = None
    dist_tokens = []
    for split_at in range(1, len(loc_tokens) + 1):
        reg_candidate = resolve_region_from_tokens(loc_tokens[:split_at])
        if reg_candidate:
            selected_region = reg_candidate
            dist_tokens = loc_tokens[split_at:]
            break
    if len(loc_tokens) == 0:
        return region_menu(page=1)
    if not selected_region:
        if loc_tokens[-1] == "0":
            return region_menu(page=2)
        if loc_tokens[-1] == "9":
            items = OTHER_REGIONS[8:]
            lines_out = ["CON Mikoa iliyobaki:"] + [f"{i+1}. {r}" for i, r in enumerate(items)]
            return "\n".join(lines_out)
        return "END Chaguo la mkoa si sahihi. Piga tena."
    status, district = parse_district_selection(selected_region, dist_tokens)
    if status == "need_page1":
        return district_menu_for_region(selected_region, page=1)
    if status == "need_page2":
        return district_menu_for_region(selected_region, page=2)
    required_idx = 2 if is_extended_animal else 1
    if len(inputs) <= required_idx:
        return "END Taarifa haijakamilika. Piga tena."
    animal_code, symptom_code = _extract_animal_and_symptom(inputs)
    expected_animal = resolve_species_name(animal_code)
    protocol = get_species_protocol(
        db=db,
        animal_code=str(animal_code),
        symptom_code=str(symptom_code),
        fallback_selector=select_disease_protocol_for_ussd,
    )
    if not protocol:
        protocol = select_disease_protocol_for_ussd(
            db,
            animal_hint=animal_code,
            symptom_hint=symptom_code,
        )
    if not protocol:
        log = DiagnosticLog(
            session_id=sessionId,
            farmer_phone=phoneNumber,
            animal_type=animal_code,
            suspected_disease="Unclassified - Escalated",
            district=district
        )
        db.add(log)
        db.commit()
        return f"END Hakuna itifaki ya {resolve_species_name(animal_code)} kwa chaguo {symptom_code} bado. Piga 0712000111."
    agrovet = select_agrovet_fairly(db, district, sessionId)
    agrovet_text = (
        f" Agro-vet: {clean_agrovet_shop_name(agrovet.shop_name)} ({agrovet.ward}) Simu {agrovet.phone_number}. Ulizia: {protocol.recommended_drug_type}."
        if agrovet else f" ({selected_region}-{district}): Ulizia Agro-vet: {protocol.recommended_drug_type}."
    )
    usage_text = f" {USAGE_GUIDES[protocol.code]}" if protocol.code in USAGE_GUIDES else " Fuata lebo, karantini & Agro-vet."
    _anim_code, _sym_code = _extract_animal_and_symptom(inputs)
    _spec = get_species_fallback(_anim_code, _sym_code)
    _p_anim = (getattr(protocol, "animal_type", "") or "").strip().lower()
    _exp = (_spec.get("animal_type") or "").strip().lower()
    _mismatch = bool((inputs and inputs[0] == "9") or (_exp and _exp != "mifugo" and _exp not in _p_anim))
    log = DiagnosticLog(
        session_id=sessionId,
        farmer_phone=phoneNumber,
        animal_type=_spec["animal_type"] if _mismatch else protocol.animal_type,
        suspected_disease=_spec["disease"] if _mismatch else protocol.disease_name_sw,
        district=district,
        referred_agrovet_id=agrovet.id if agrovet else None
    )
    try:
        db.add(log)
        db.commit()
    except Exception as _db_err:
        db.rollback()
        print("ERROR DiagnosticLog commit:", repr(_db_err))
        _anim_code, _sym_code = _extract_animal_and_symptom(inputs)
        _spec = get_species_fallback(_anim_code, _sym_code)
        return f"END {_spec.get('ussd', 'Tenga mnyama mgonjwa na wasiliana na daktari wa mifugo.')}"
    base_sms = _spec['sms'] if _mismatch else protocol.sms_advisory
    full_sms = base_sms + agrovet_text + usage_text
    _selected_proto = select_disease_protocol_for_ussd(
        db,
        disease_hint=getattr(protocol, "disease_name_sw", "") or "",
        symptom_hint=getattr(protocol, "symptom_summary_sw", "") or str(text or ""),
        animal_hint=getattr(protocol, "animal_type", "") or "",
    ) or protocol
    try:
        full_sms = ensure_withdrawal_in_sms(full_sms, protocol=_selected_proto)
    except Exception as _e:
        print("WARN ensure_withdrawal_in_sms:", _e)
    try:
        background_tasks.add_task(send_advisory_sms, phoneNumber, full_sms, protocol=_selected_proto)
    except Exception as _e:
        print("WARN send_advisory_sms:", _e)
    _anim_code, _sym_code = _extract_animal_and_symptom(inputs)
    _spec = get_species_fallback(_anim_code, _sym_code)
    _p_anim = (getattr(protocol, "animal_type", "") or "").strip().lower()
    _exp = (_spec.get("animal_type") or "").strip().lower()
    if (inputs and inputs[0] == "9") or (_exp and _exp != "mifugo" and _exp not in _p_anim):
        return f"END {_spec['ussd']}"
    return f"END {protocol.ussd_summary}"

@app.post("/api/followup")
def create_followup_report(
    farmer_phone: str = Form(...),
    animal_type: str = Form(...),
    status: str = Form(...),
    diagnostic_log_id: int | None = Form(default=None),
    notes: str | None = Form(default=None),
    _: None = Depends(verify_b2b_api_key),
    db: Session = Depends(get_db),
):
    allowed_statuses = {"amepona", "anaendelea_vizuri", "bado_anaumwa"}
    if status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid status. Allowed values: amepona, anaendelea_vizuri, bado_anaumwa."
        )
    report = FollowUpReport(
        diagnostic_log_id=diagnostic_log_id,
        farmer_phone=farmer_phone,
        animal_type=animal_type,
        status=status,
        notes=notes,
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    return {
        "status": "recorded",
        "followup_id": report.id,
        "diagnostic_log_id": report.diagnostic_log_id,
        "farmer_phone": report.farmer_phone,
        "animal_type": report.animal_type,
        "recovery_status": report.status,
        "notes": report.notes,
        "created_at": report.created_at.isoformat() if report.created_at else None,
    }

@app.get("/api/followup")
def list_followup_reports(
    status: str | None = None,
    farmer_phone: str | None = None,
    _: None = Depends(verify_b2b_api_key),
    db: Session = Depends(get_db),
):
    query = db.query(FollowUpReport)
    if status:
        query = query.filter(FollowUpReport.status == status)
    if farmer_phone:
        query = query.filter(FollowUpReport.farmer_phone.ilike(f"%{farmer_phone}%"))
    rows = query.order_by(FollowUpReport.id.desc()).all()
    return {
        "total_reports": len(rows),
        "reports": [
            {
                "followup_id": r.id,
                "diagnostic_log_id": r.diagnostic_log_id,
                "farmer_phone": r.farmer_phone,
                "animal_type": r.animal_type,
                "recovery_status": r.status,
                "notes": r.notes,
                "created_at": r.created_at.isoformat() if r.created_at else None,
            }
            for r in rows
        ],
    }

@app.get("/api/agrovet/{agrovet_id}/leads")
def get_agrovet_leads(
    agrovet_id: int,
    _: None = Depends(verify_b2b_api_key),
    db: Session = Depends(get_db),
):
    agrovet = db.query(AgroVetPartner).filter(AgroVetPartner.id == agrovet_id).first()
    if not agrovet:
        return {"error": "Agro-vet partner hajapatikana."}
    if not agrovet.is_paid_subscriber:
        return {
            "agrovet": agrovet.shop_name,
            "status": "inactive_subscription",
            "message": "Akaunti hii haijalipia kifurushi cha B2B leads."
        }
    protocols = {p.disease_name_sw: p.recommended_drug_type for p in db.query(DiseaseProtocol).all()}
    logs = (
        db.query(DiagnosticLog)
        .filter(DiagnosticLog.referred_agrovet_id == agrovet.id)
        .order_by(DiagnosticLog.id.desc())
        .all()
    )
    leads = [
        {
            "log_id": row.id,
            "session_id": row.session_id,
            "farmer_phone": row.farmer_phone,
            "animal_type": row.animal_type,
            "suspected_disease": row.suspected_disease,
            "recommended_input": protocols.get(row.suspected_disease, "Wasiliana na daktari/Agro-vet"),
            "district": row.district,
            "created_at": row.created_at.isoformat() if row.created_at else None,
        }
        for row in logs
    ]
    return {
        "agrovet_id": agrovet.id,
        "shop_name": agrovet.shop_name,
        "district": agrovet.district,
        "ward": agrovet.ward,
        "total_leads": len(leads),
        "leads": leads,
    }

@app.get("/api/regions/districts")
def list_regions_and_districts():
    return {
        "total_regions": len(TANZANIA_REGIONS_DISTRICTS),
        "total_districts": len(ALL_DISTRICTS),
        "regions": TANZANIA_REGIONS_DISTRICTS,
    }

@app.post("/api/agrovet/partners")
def create_agrovet_partner(
    shop_name: str = Form(...),
    district: str = Form(...),
    ward: str = Form(...),
    phone_number: str = Form(...),
    is_paid_subscriber: bool = Form(True),
    _: None = Depends(verify_b2b_api_key),
    db: Session = Depends(get_db),
):
    partner = AgroVetPartner(
        shop_name=shop_name,
        district=district,
        ward=ward,
        phone_number=phone_number,
        is_paid_subscriber=is_paid_subscriber,
    )
    db.add(partner)
    db.commit()
    db.refresh(partner)
    return {
        "status": "created",
        "agrovet_id": partner.id,
        "shop_name": partner.shop_name,
        "district": partner.district,
        "ward": partner.ward,
        "phone_number": partner.phone_number,
        "is_paid_subscriber": partner.is_paid_subscriber,
    }

@app.patch("/api/agrovet/{agrovet_id}/subscription")
def update_agrovet_subscription(
    agrovet_id: int,
    is_paid_subscriber: bool = Form(...),
    _: None = Depends(verify_b2b_api_key),
    db: Session = Depends(get_db),
):
    partner = db.query(AgroVetPartner).filter(AgroVetPartner.id == agrovet_id).first()
    if not partner:
        return {"error": "Agro-vet partner hajapatikana."}
    partner.is_paid_subscriber = is_paid_subscriber
    db.commit()
    db.refresh(partner)
    return {
        "status": "updated",
        "agrovet_id": partner.id,
        "shop_name": partner.shop_name,
        "is_paid_subscriber": partner.is_paid_subscriber,
    }

@app.get("/api/quality/summary")
def get_quality_summary(
    _: None = Depends(verify_b2b_api_key),
    db: Session = Depends(get_db),
):
    reports = db.query(FollowUpReport).order_by(FollowUpReport.id.desc()).all()
    total = len(reports)
    recovered_count = sum(1 for r in reports if r.status == "amepona")
    improving_count = sum(1 for r in reports if r.status == "anaendelea_vizuri")
    still_sick_count = sum(1 for r in reports if r.status == "bado_anaumwa")

    recovery_rate = round(((recovered_count + improving_count) / total) * 100, 1) if total > 0 else 0.0

    urgent_cases = [
        {
            "followup_id": r.id,
            "diagnostic_log_id": r.diagnostic_log_id,
            "farmer_phone": r.farmer_phone,
            "animal_type": r.animal_type,
            "notes": r.notes,
            "created_at": r.created_at.isoformat() if r.created_at else None,
        }
        for r in reports
        if r.status == "bado_anaumwa"
    ][:10]

    by_animal_type = {}
    for r in reports:
        a_label = (r.animal_type or "Haijatajwa").strip()
        by_animal_type[a_label] = by_animal_type.get(a_label, 0) + 1

    return {
        "total_followups": total,
        "breakdown": {
            "amepona": recovered_count,
            "anaendelea_vizuri": improving_count,
            "bado_anaumwa": still_sick_count,
        },
        "by_animal_type": by_animal_type,
        "recovery_and_progress_rate_percent": recovery_rate,
        "urgent_still_sick_count": still_sick_count,
        "urgent_cases": urgent_cases,
    }

@app.get("/api/insights/outbreaks")
def get_outbreak_insights(
    region: str | None = None,
    district: str | None = None,
    animal_type: str | None = None,
    start_date: str | None = None,
    end_date: str | None = None,
    _: None = Depends(verify_b2b_api_key),
    db: Session = Depends(get_db),
):
    def parse_bound(raw_val: str | None, is_end: bool) -> datetime | None:
        if not raw_val or not raw_val.strip():
            return None
        val = raw_val.strip()
        try:
            if len(val) == 10:
                d = datetime.strptime(val, "%Y-%m-%d").date()
                return datetime.combine(d, time.max if is_end else time.min)
            dt = datetime.fromisoformat(val)
            if is_end and len(val) <= 10:
                return datetime.combine(dt.date(), time.max)
            return dt
        except ValueError:
            raise HTTPException(
                status_code=400,
                detail=f"Umbizo la tarehe si sahihi ({val}). Tumia YYYY-MM-DD (mfano 2026-11-22).",
            )

    start_dt = parse_bound(start_date, is_end=False)
    end_dt = parse_bound(end_date, is_end=True)
    if start_dt and end_dt and start_dt > end_dt:
        raise HTTPException(
            status_code=400,
            detail="start_date haiwezi kuwa baada ya end_date.",
        )

    district_to_region = {}
    for reg_name, dist_list in TANZANIA_REGIONS_DISTRICTS.items():
        if isinstance(dist_list, (list, tuple, set)):
            for dist_name in dist_list:
                district_to_region[str(dist_name).strip().lower()] = reg_name

    query = db.query(DiagnosticLog)
    if district:
        query = query.filter(DiagnosticLog.district.ilike(f"%{district.strip()}%"))
    if animal_type:
        query = query.filter(DiagnosticLog.animal_type.ilike(f"%{animal_type.strip()}%"))

    logs = query.order_by(DiagnosticLog.id.desc()).all()

    filtered_logs = []
    for log in logs:
        created_at = getattr(log, "created_at", None)
        if created_at is not None:
            log_dt = (
                created_at.replace(tzinfo=None)
                if getattr(created_at, "tzinfo", None) is not None
                else (
                    datetime.combine(created_at, time.min)
                    if not isinstance(created_at, datetime)
                    else created_at
                )
            )
            if start_dt and log_dt < start_dt:
                continue
            if end_dt and log_dt > end_dt:
                continue

        log_district = (log.district or "").strip()
        inferred_region = district_to_region.get(log_district.lower())
        if region:
            reg_clean = region.strip().lower()
            matches_inferred = inferred_region and reg_clean in inferred_region.lower()
            matches_text = reg_clean in log_district.lower()
            if not (matches_inferred or matches_text):
                continue
        filtered_logs.append((log, inferred_region))

    protocols = db.query(DiseaseProtocol).all()

    def match_protocol_for_log(disease_name: str, animal_name: str):
        d_low = (disease_name or "").strip().lower()
        a_low = (animal_name or "").strip().lower()
        for p in protocols:
            p_suspected = (getattr(p, "disease_name_sw", "") or "").lower()
            p_animal = (getattr(p, "animal_type", "") or "").lower()
            if d_low and (d_low in p_suspected or p_suspected in d_low):
                return p
            if a_low and p_animal and a_low in p_animal:
                return p
        return None

    by_disease = {}
    by_district = {}
    by_animal_type = {}
    by_milk_withdrawal = {}
    by_meat_withdrawal = {}
    by_egg_withdrawal = {}
    per_disease_withdrawal = {}

    for log, inferred_region in filtered_logs:
        disease_label = log.suspected_disease or "Haijabainishwa"
        dist_label = log.district or "Haijatajwa"
        animal_label = log.animal_type or "Haijatajwa"

        by_disease[disease_label] = by_disease.get(disease_label, 0) + 1
        by_district[dist_label] = by_district.get(dist_label, 0) + 1
        by_animal_type[animal_label] = by_animal_type.get(animal_label, 0) + 1

        matched = match_protocol_for_log(disease_label, animal_label)
        milk_val = getattr(matched, "milk_withdrawal", None) or "Siku 3-5 (au fuata lebo)"
        meat_val = getattr(matched, "meat_withdrawal", None) or "Siku 14-21 (au fuata lebo)"
        egg_val = getattr(matched, "egg_withdrawal", None) or "Siku 5-7 (au fuata lebo)"

        by_milk_withdrawal[milk_val] = by_milk_withdrawal.get(milk_val, 0) + 1
        by_meat_withdrawal[meat_val] = by_meat_withdrawal.get(meat_val, 0) + 1
        by_egg_withdrawal[egg_val] = by_egg_withdrawal.get(egg_val, 0) + 1

        if disease_label not in per_disease_withdrawal:
            per_disease_withdrawal[disease_label] = {
                "milk_withdrawal": milk_val,
                "meat_withdrawal": meat_val,
                "egg_withdrawal": egg_val,
                "cases": 0,
            }
        per_disease_withdrawal[disease_label]["cases"] += 1

    top_diseases = [
        {"disease": k, "cases": v}
        for k, v in sorted(by_disease.items(), key=lambda item: item[1], reverse=True)
    ]
    top_districts = [
        {"district": k, "cases": v}
        for k, v in sorted(by_district.items(), key=lambda item: item[1], reverse=True)
    ]
    outbreak_alerts = [
        {
            "disease": item["disease"],
            "cases": item["cases"],
            "severity": "high" if item["cases"] >= 5 else "moderate",
        }
        for item in top_diseases
        if item["cases"] >= 3
    ]

    return {
        "filters": {
            "region": region,
            "district": district,
            "animal_type": animal_type,
            "start_date": start_date,
            "end_date": end_date,
        },
        "total_matching_logs": len(filtered_logs),
        "outbreak_alerts": outbreak_alerts,
        "top_diseases": top_diseases,
        "top_districts": top_districts,
        "by_suspected_disease": by_disease,
        "by_animal_type": by_animal_type,
        "by_district": by_district,
        "withdrawal_summary": {
            "by_milk_withdrawal": by_milk_withdrawal,
            "by_meat_withdrawal": by_meat_withdrawal,
            "by_egg_withdrawal": by_egg_withdrawal,
            "by_disease": per_disease_withdrawal,
        },
    }


# === PAYMENT MODULE ===
import hmac
import hashlib
import uuid
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey, func
from pydantic import BaseModel

PAYMENT_WEBHOOK_SECRET = os.getenv("PAYMENT_WEBHOOK_SECRET", "change-me-webhook-secret")
AGROVET_SUBSCRIPTION_FEE = float(os.getenv("AGROVET_SUBSCRIPTION_FEE", "20000.0"))
PAYMENT_DEFAULT_PROVIDER = os.getenv("PAYMENT_DEFAULT_PROVIDER", "mobile_money_gateway")


class PaymentTransaction(Base):
    __tablename__ = "payment_transactions"

    id = Column(Integer, primary_key=True, index=True)
    reference = Column(String, unique=True, index=True, nullable=False)
    agrovet_id = Column(Integer, ForeignKey("agrovet_partners.id"), nullable=False, index=True)
    phone_number = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    currency = Column(String, default="TZS", nullable=False)
    provider = Column(String, default=PAYMENT_DEFAULT_PROVIDER, nullable=False)
    status = Column(String, default="pending", index=True, nullable=False)  # pending | paid | failed
    external_reference = Column(String, nullable=True)
    raw_payload = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    paid_at = Column(DateTime, nullable=True)
    expires_at = Column(DateTime, nullable=True)


with SessionLocal() as _db:
    _bind = _db.get_bind()
    if _bind is not None:
        PaymentTransaction.__table__.create(bind=_bind, checkfirst=True)


class PaymentInitiateRequest(BaseModel):
    agrovet_id: int
    phone_number: str
    amount: float | None = None
    provider: str | None = None


class PaymentWebhookRequest(BaseModel):
    reference: str
    status: str  # paid | failed
    external_reference: str | None = None
    amount: float | None = None



PAYMENT_GATEWAY_ENABLED = os.getenv("PAYMENT_GATEWAY_ENABLED", "false").strip().lower() in {"1", "true", "yes"}
PAYMENT_GATEWAY_URL = os.getenv("PAYMENT_GATEWAY_URL", "").strip()
PAYMENT_GATEWAY_API_KEY = os.getenv("PAYMENT_GATEWAY_API_KEY", "").strip()
PAYMENT_GATEWAY_WEBHOOK_URL = os.getenv("PAYMENT_GATEWAY_WEBHOOK_URL", "").strip()
PAYMENT_GATEWAY_TIMEOUT = float(os.getenv("PAYMENT_GATEWAY_TIMEOUT", "20.0"))


def trigger_mobile_money_prompt(tx: PaymentTransaction, partner: AgroVetPartner) -> dict:
    """
    Hutuma ombi la STK Push / malipo kwa payment gateway ya nje kupitia httpx.
    Haibadilishi status kuwa 'paid'; uthibitisho unabaki kwenye /api/payments/webhook.
    """
    if not PAYMENT_GATEWAY_ENABLED or not PAYMENT_GATEWAY_URL:
        return {
            "gateway_dispatched": False,
            "gateway_detail": "Gateway ya nje haijawashwa; muamala upo pending kusubiri webhook.",
        }

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    if PAYMENT_GATEWAY_API_KEY:
        headers["Authorization"] = f"Bearer {PAYMENT_GATEWAY_API_KEY}"

    body = {
        "reference": tx.reference,
        "amount": tx.amount,
        "currency": tx.currency,
        "phone_number": tx.phone_number,
        "provider": tx.provider,
        "account_reference": f"AGROVET-{partner.id}",
        "description": f"Mfugaji Digital AgroVet Subscription (60 Days) - {clean_agrovet_shop_name(partner.shop_name)}",
        "callback_url": PAYMENT_GATEWAY_WEBHOOK_URL or None,
    }

    try:
        with httpx.Client(timeout=PAYMENT_GATEWAY_TIMEOUT) as http_client:
            resp = http_client.post(PAYMENT_GATEWAY_URL, json=body, headers=headers)
            resp.raise_for_status()
            data = resp.json() if resp.content else {}

        ext_ref = (
            data.get("external_reference")
            or data.get("transaction_id")
            or data.get("reference_id")
            or data.get("id")
        )
        return {
            "gateway_dispatched": True,
            "gateway_status_code": resp.status_code,
            "external_reference": str(ext_ref) if ext_ref else None,
            "gateway_response": data,
        }
    except httpx.HTTPError as exc:
        return {
            "gateway_dispatched": False,
            "gateway_error": str(exc),
        }


def _verify_webhook_signature(raw_body: bytes, signature_header: str | None) -> bool:
    if not PAYMENT_WEBHOOK_SECRET or PAYMENT_WEBHOOK_SECRET == "change-me-webhook-secret":
        return True
    if not signature_header:
        return False
    expected = hmac.new(
        PAYMENT_WEBHOOK_SECRET.encode("utf-8"),
        raw_body,
        hashlib.sha256,
    ).hexdigest()
    provided = signature_header.replace("sha256=", "").strip()
    return hmac.compare_digest(expected, provided)


@app.post("/api/payments/initiate")
def initiate_agrovet_payment(
    payload: PaymentInitiateRequest,
    _: None = Depends(verify_b2b_api_key),
    db: Session = Depends(get_db),
):
    partner = db.query(AgroVetPartner).filter(AgroVetPartner.id == payload.agrovet_id).first()
    if not partner:
        raise HTTPException(status_code=404, detail="AgroVetPartner hakupatikana.")

    clean_phone = (payload.phone_number or partner.phone_number or "").strip()
    if not clean_phone:
        raise HTTPException(status_code=400, detail="Namba ya simu ya malipo inahitajika.")

    charge_amount = float(payload.amount) if payload.amount is not None else AGROVET_SUBSCRIPTION_FEE
    if charge_amount <= 0:
        raise HTTPException(status_code=400, detail="Kiasi cha malipo lazima kiwe kikubwa kuliko 0.")

    reference = f"MFD-PAY-{uuid.uuid4().hex[:12].upper()}"
    tx = PaymentTransaction(
        reference=reference,
        agrovet_id=partner.id,
        phone_number=clean_phone,
        amount=charge_amount,
        currency="TZS",
        provider=(payload.provider or PAYMENT_DEFAULT_PROVIDER).strip(),
        status="pending",
    )
    db.add(tx)
    db.commit()
    db.refresh(tx)

    gateway_info = trigger_mobile_money_prompt(tx, partner)
    if gateway_info.get("external_reference") and not tx.external_reference:
        tx.external_reference = gateway_info["external_reference"]
        db.commit()
        db.refresh(tx)

    return {
        "reference": tx.reference,
        "agrovet_id": partner.id,
        "shop_name": clean_agrovet_shop_name(partner.shop_name),
        "phone_number": tx.phone_number,
        "amount": tx.amount,
        "currency": tx.currency,
        "provider": tx.provider,
        "status": tx.status,
        "external_reference": tx.external_reference,
        "is_paid_subscriber": bool(partner.is_paid_subscriber),
        "created_at": tx.created_at.isoformat(),
        "gateway": gateway_info,
    }


@app.post("/api/payments/webhook")
async def payment_webhook(
    request: Request,
    payload: PaymentWebhookRequest,
    x_webhook_signature: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    raw_body = await request.body()
    if not _verify_webhook_signature(raw_body, x_webhook_signature):
        raise HTTPException(status_code=401, detail="Invalid webhook signature.")

    normalized_status = (payload.status or "").strip().lower()
    if normalized_status not in {"paid", "failed"}:
        raise HTTPException(status_code=400, detail="Hali ya malipo si sahihi. Tumia 'paid' au 'failed'.")

    tx = (
        db.query(PaymentTransaction)
        .filter(PaymentTransaction.reference == payload.reference.strip())
        .with_for_update()
        .first()
    )
    if not tx:
        raise HTTPException(status_code=404, detail="Muamala haukupatikana.")

    partner = (
        db.query(AgroVetPartner)
        .filter(AgroVetPartner.id == tx.agrovet_id)
        .with_for_update()
        .first()
    )

    if tx.status == "paid":
        return {
            "reference": tx.reference,
            "status": tx.status,
            "idempotent": True,
            "agrovet_id": tx.agrovet_id,
            "external_reference": tx.external_reference,
            "paid_at": tx.paid_at.isoformat() if tx.paid_at else None,
            "expires_at": tx.expires_at.isoformat() if tx.expires_at else None,
            "is_paid_subscriber": bool(partner.is_paid_subscriber) if partner else False,
            "subscription_expires_at": (
                partner.subscription_expires_at.isoformat()
                if partner and getattr(partner, "subscription_expires_at", None)
                else None
            ),
        }

    tx.raw_payload = raw_body.decode("utf-8", errors="replace")
    if payload.external_reference:
        tx.external_reference = payload.external_reference.strip()

    if tx.status == "paid":
        return {
            "reference": tx.reference,
            "status": tx.status,
            "idempotent": True,
            "agrovet_id": tx.agrovet_id,
            "paid_at": tx.paid_at.isoformat() if tx.paid_at else None,
            "expires_at": tx.expires_at.isoformat() if tx.expires_at else None,
            "is_paid_subscriber": bool(partner.is_paid_subscriber) if partner else False,
            "subscription_expires_at": (
                partner.subscription_expires_at.isoformat()
                if partner and getattr(partner, "subscription_expires_at", None)
                else None
            ),
        }

    tx.status = normalized_status
    if normalized_status == "paid":
        now_utc = datetime.utcnow()
        tx.paid_at = now_utc
        tx.expires_at = now_utc + timedelta(days=60)
        if partner:
            partner.is_paid_subscriber = True
            current_exp = getattr(partner, "subscription_expires_at", None)
            base_dt = current_exp if (current_exp and current_exp > now_utc) else now_utc
            partner.subscription_expires_at = base_dt + timedelta(days=60)

    db.commit()
    db.refresh(tx)
    if partner:
        db.refresh(partner)

    return {
        "reference": tx.reference,
        "status": tx.status,
        "idempotent": False,
        "agrovet_id": tx.agrovet_id,
        "external_reference": tx.external_reference,
        "paid_at": tx.paid_at.isoformat() if tx.paid_at else None,
        "expires_at": tx.expires_at.isoformat() if tx.expires_at else None,
        "is_paid_subscriber": bool(partner.is_paid_subscriber) if partner else False,
        "subscription_expires_at": (
            partner.subscription_expires_at.isoformat()
            if partner and getattr(partner, "subscription_expires_at", None)
            else None
        ),
    }


@app.get("/api/payments/{reference}")
def get_payment_status(
    reference: str,
    _: None = Depends(verify_b2b_api_key),
    db: Session = Depends(get_db),
):
    tx = db.query(PaymentTransaction).filter(PaymentTransaction.reference == reference.strip()).first()
    if not tx:
        raise HTTPException(status_code=404, detail="Muamala haukupatikana.")

    partner = db.query(AgroVetPartner).filter(AgroVetPartner.id == tx.agrovet_id).first()
    return {
        "reference": tx.reference,
        "agrovet_id": tx.agrovet_id,
        "shop_name": clean_agrovet_shop_name(partner.shop_name) if partner else None,
        "phone_number": tx.phone_number,
        "amount": tx.amount,
        "currency": tx.currency,
        "provider": tx.provider,
        "status": tx.status,
        "external_reference": tx.external_reference,
        "is_paid_subscriber": bool(partner.is_paid_subscriber) if partner else False,
        "created_at": tx.created_at.isoformat() if tx.created_at else None,
        "paid_at": tx.paid_at.isoformat() if tx.paid_at else None,
        "expires_at": tx.expires_at.isoformat() if tx.expires_at else None,
        "subscription_expires_at": (
            partner.subscription_expires_at.isoformat()
            if partner and getattr(partner, "subscription_expires_at", None)
            else None
        ),
    }


class AgroVetRegisterRequest(BaseModel):
    shop_name: str
    district: str
    phone_number: str
    region: str | None = None
    ward: str | None = None


@app.post("/api/agrovets/register")
def register_agrovet_partner(
    payload: AgroVetRegisterRequest,
    _: None = Depends(verify_b2b_api_key),
    db: Session = Depends(get_db),
):
    clean_shop = clean_agrovet_shop_name(payload.shop_name)
    clean_district = (payload.district or "").split("(")[0].strip()
    clean_phone = (payload.phone_number or "").strip()

    if not clean_shop or len(clean_shop) < 2:
        raise HTTPException(status_code=400, detail="Jina la duka linahitajika.")
    if not clean_district:
        raise HTTPException(status_code=400, detail="Wilaya ya duka inahitajika.")
    if not clean_phone:
        raise HTTPException(status_code=400, detail="Namba ya simu inahitajika.")

    existing = (
        db.query(AgroVetPartner)
        .filter(
            AgroVetPartner.phone_number == clean_phone,
            AgroVetPartner.district.ilike(f"%{clean_district}%"),
        )
        .first()
    )
    if existing:
        now_utc = datetime.utcnow()
        exp = getattr(existing, "subscription_expires_at", None)
        active_sub = bool(existing.is_paid_subscriber) and (exp is None or exp > now_utc)
        return {
            "id": existing.id,
            "shop_name": clean_agrovet_shop_name(existing.shop_name),
            "district": existing.district,
            "phone_number": existing.phone_number,
            "is_paid_subscriber": active_sub,
            "subscription_expires_at": exp.isoformat() if exp else None,
            "existing_partner": True,
        }

    kwargs = {
        "shop_name": clean_shop,
        "district": clean_district,
        "phone_number": clean_phone,
        "is_paid_subscriber": False,
    }
    table_cols = {c.name for c in AgroVetPartner.__table__.columns}
    if "region" in table_cols and payload.region:
        kwargs["region"] = payload.region.strip()
    if "ward" in table_cols and payload.ward:
        kwargs["ward"] = payload.ward.strip()

    partner = AgroVetPartner(**kwargs)
    db.add(partner)
    db.commit()
    db.refresh(partner)

    exp = getattr(partner, "subscription_expires_at", None)
    return {
        "id": partner.id,
        "shop_name": clean_agrovet_shop_name(partner.shop_name),
        "district": partner.district,
        "phone_number": partner.phone_number,
        "is_paid_subscriber": bool(partner.is_paid_subscriber),
        "subscription_expires_at": exp.isoformat() if exp else None,
        "existing_partner": False,
    }


@app.post("/api/portal/agrovets/register")
def portal_register_agrovet_partner(
    payload: AgroVetRegisterRequest,
    db: Session = Depends(get_db),
):
    clean_shop = clean_agrovet_shop_name(payload.shop_name)
    clean_district = (payload.district or "").split("(")[0].strip()
    clean_phone = (payload.phone_number or "").strip()

    if not clean_shop or len(clean_shop) < 2:
        raise HTTPException(status_code=400, detail="Jina la duka linahitajika.")
    if not clean_district:
        raise HTTPException(status_code=400, detail="Wilaya ya duka inahitajika.")
    if not clean_phone:
        raise HTTPException(status_code=400, detail="Namba ya simu inahitajika.")

    existing = (
        db.query(AgroVetPartner)
        .filter(
            AgroVetPartner.phone_number == clean_phone,
            AgroVetPartner.district.ilike(f"%{clean_district}%"),
        )
        .first()
    )
    if existing:
        now_utc = datetime.utcnow()
        exp = getattr(existing, "subscription_expires_at", None)
        active_sub = bool(existing.is_paid_subscriber) and (exp is None or exp > now_utc)
        return {
            "id": existing.id,
            "shop_name": clean_agrovet_shop_name(existing.shop_name),
            "district": existing.district,
            "phone_number": existing.phone_number,
            "is_paid_subscriber": active_sub,
            "subscription_expires_at": exp.isoformat() if exp else None,
            "existing_partner": True,
        }

    kwargs = {
        "shop_name": clean_shop,
        "district": clean_district,
        "phone_number": clean_phone,
        "is_paid_subscriber": False,
    }
    table_cols = {c.name for c in AgroVetPartner.__table__.columns}
    if "region" in table_cols and payload.region:
        kwargs["region"] = payload.region.strip()
    if "ward" in table_cols and payload.ward:
        kwargs["ward"] = payload.ward.strip()

    partner = AgroVetPartner(**kwargs)
    db.add(partner)
    db.commit()
    db.refresh(partner)

    exp = getattr(partner, "subscription_expires_at", None)
    return {
        "id": partner.id,
        "shop_name": clean_agrovet_shop_name(partner.shop_name),
        "district": partner.district,
        "phone_number": partner.phone_number,
        "is_paid_subscriber": bool(partner.is_paid_subscriber),
        "subscription_expires_at": exp.isoformat() if exp else None,
        "existing_partner": False,
    }


@app.post("/api/portal/payments/initiate")
def portal_initiate_agrovet_payment(
    payload: PaymentInitiateRequest,
    db: Session = Depends(get_db),
):
    partner = db.query(AgroVetPartner).filter(AgroVetPartner.id == payload.agrovet_id).first()
    if not partner:
        raise HTTPException(status_code=404, detail="AgroVetPartner hakupatikana.")

    clean_phone = (payload.phone_number or partner.phone_number or "").strip()
    if not clean_phone:
        raise HTTPException(status_code=400, detail="Namba ya simu ya malipo inahitajika.")

    charge_amount = float(payload.amount) if payload.amount is not None else AGROVET_SUBSCRIPTION_FEE
    if charge_amount <= 0:
        raise HTTPException(status_code=400, detail="Kiasi cha malipo lazima kiwe kikubwa kuliko 0.")

    reference = f"MFD-PAY-{uuid.uuid4().hex[:12].upper()}"
    tx = PaymentTransaction(
        reference=reference,
        agrovet_id=partner.id,
        phone_number=clean_phone,
        amount=charge_amount,
        currency="TZS",
        provider=(payload.provider or PAYMENT_DEFAULT_PROVIDER).strip(),
        status="pending",
    )
    db.add(tx)
    db.commit()
    db.refresh(tx)

    gateway_info = trigger_mobile_money_prompt(tx, partner)
    if gateway_info.get("external_reference") and not tx.external_reference:
        tx.external_reference = gateway_info["external_reference"]
        db.commit()
        db.refresh(tx)

    return {
        "reference": tx.reference,
        "agrovet_id": partner.id,
        "shop_name": clean_agrovet_shop_name(partner.shop_name),
        "phone_number": tx.phone_number,
        "amount": tx.amount,
        "currency": tx.currency,
        "provider": tx.provider,
        "status": tx.status,
        "external_reference": tx.external_reference,
        "is_paid_subscriber": bool(partner.is_paid_subscriber),
        "created_at": tx.created_at.isoformat(),
        "gateway": gateway_info,
    }


@app.get("/api/portal/payments/{reference}")
def portal_get_payment_status(
    reference: str,
    db: Session = Depends(get_db),
):
    tx = db.query(PaymentTransaction).filter(PaymentTransaction.reference == reference.strip()).first()
    if not tx:
        raise HTTPException(status_code=404, detail="Muamala haukupatikana.")

    partner = db.query(AgroVetPartner).filter(AgroVetPartner.id == tx.agrovet_id).first()
    return {
        "reference": tx.reference,
        "agrovet_id": tx.agrovet_id,
        "shop_name": clean_agrovet_shop_name(partner.shop_name) if partner else None,
        "phone_number": tx.phone_number,
        "amount": tx.amount,
        "currency": tx.currency,
        "provider": tx.provider,
        "status": tx.status,
        "external_reference": tx.external_reference,
        "is_paid_subscriber": bool(partner.is_paid_subscriber) if partner else False,
        "created_at": tx.created_at.isoformat() if tx.created_at else None,
        "paid_at": tx.paid_at.isoformat() if tx.paid_at else None,
        "expires_at": tx.expires_at.isoformat() if tx.expires_at else None,
        "subscription_expires_at": (
            partner.subscription_expires_at.isoformat()
            if partner and getattr(partner, "subscription_expires_at", None)
            else None
        ),
    }


@app.get("/api/portal/locations")
def portal_locations():
    try:
        from tanzania_regions import TANZANIA_REGIONS_DISTRICTS, FEATURED_REGIONS
        regions_map = TANZANIA_REGIONS_DISTRICTS
        featured = list(FEATURED_REGIONS) if FEATURED_REGIONS else []
    except Exception:
        regions_map = {
            "Dar es Salaam": ["Ilala", "Kinondoni", "Temeke", "Ubungo", "Kigamboni"],
            "Pwani": ["Kibaha"],
            "Arusha": ["Karatu"],
        }
        featured = ["Dar es Salaam", "Pwani", "Arusha"]

    ordered_regions = [r for r in featured if r in regions_map] + [
        r for r in regions_map.keys() if r not in featured
    ]
    return {
        "regions": ordered_regions,
        "districts_by_region": regions_map,
    }


@app.get("/partner-portal", response_class=HTMLResponse)
def partner_portal():
    return """<!DOCTYPE html>
<html lang="sw">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Mfugaji Digital — Usajili wa AgroVet Partner</title>
  <style>
    :root {
      --bg: #f4f7f2;
      --card: #ffffff;
      --ink: #17251e;
      --muted: #52665b;
      --brand: #1b6b43;
      --brand-dark: #124b2e;
      --accent: #d9822b;
      --border: #dce5df;
      --ok-bg: #e7f6ee;
      --ok-ink: #125835;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: radial-gradient(circle at top right, #e5f2ea 0%, var(--bg) 55%);
      color: var(--ink);
      line-height: 1.5;
    }
    .wrap {
      max-width: 920px;
      margin: 0 auto;
      padding: 28px 18px 56px;
    }
    .hero {
      background: linear-gradient(135deg, var(--brand) 0%, var(--brand-dark) 100%);
      color: #fff;
      border-radius: 18px;
      padding: 26px 24px;
      box-shadow: 0 12px 28px rgba(18, 75, 46, 0.16);
      margin-bottom: 22px;
    }
    .badge {
      display: inline-block;
      background: rgba(255, 255, 255, 0.16);
      padding: 4px 12px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 600;
      letter-spacing: 0.3px;
      margin-bottom: 10px;
    }
    .hero h1 { margin: 0 0 8px; font-size: 26px; }
    .hero p { margin: 0; color: rgba(255, 255, 255, 0.9); font-size: 14.5px; }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
      gap: 18px;
    }
    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 20px;
      box-shadow: 0 6px 18px rgba(23, 37, 30, 0.04);
    }
    .card h2 { margin: 0 0 6px; font-size: 18px; }
    .sub { margin: 0 0 16px; font-size: 13px; color: var(--muted); }
    label {
      display: block;
      font-size: 13px;
      font-weight: 600;
      margin-bottom: 5px;
      margin-top: 12px;
    }
    input, select {
      width: 100%;
      padding: 10px 12px;
      border: 1px solid var(--border);
      border-radius: 10px;
      font-size: 14px;
      background: #fbfdfb;
    }
    input:focus, select:focus {
      outline: none;
      border-color: var(--brand);
      box-shadow: 0 0 0 3px rgba(27, 107, 67, 0.12);
    }
    button {
      margin-top: 16px;
      width: 100%;
      padding: 11px 14px;
      border: 0;
      border-radius: 10px;
      background: var(--brand);
      color: #fff;
      font-weight: 600;
      font-size: 14px;
      cursor: pointer;
    }
    button:hover { background: var(--brand-dark); }
    button.secondary {
      background: var(--accent);
    }
    .summary-box {
      margin-top: 14px;
      padding: 12px 14px;
      border-radius: 10px;
      background: var(--ok-bg);
      color: var(--ok-ink);
      font-size: 13px;
      display: none;
    }
    .summary-row {
      margin: 4px 0;
    }
    .out {
      margin-top: 10px;
      padding: 12px;
      border-radius: 10px;
      background: #f4f7f5;
      color: var(--ink);
      font-size: 12px;
      white-space: pre-wrap;
      word-break: break-word;
      display: none;
    }
    .note {
      margin-top: 20px;
      font-size: 12.5px;
      color: var(--muted);
      background: #fff;
      border-left: 4px solid var(--accent);
      padding: 12px 14px;
      border-radius: 8px;
    }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="hero">
      <div class="badge">MFUGAJI DIGITAL • AGROVET PARTNER PORTAL</div>
      <h1>Usajili na Malipo ya Mshirika wa Agro-Vet</h1>
      <p>Kifurushi cha ushirika ni <strong>TZS 20,000</strong> kwa uhalali wa <strong>siku 60</strong>. Rufaa za wafugaji hugawiwa kwa usawa kulingana na wilaya na uhalali wa usajili.</p>
    </div>

    <div class="grid">
      <div class="card">
        <h2>1. Sajili Duka la Agro-Vet</h2>
        <p class="sub">Jaza taarifa za duka lako ili kupata AgroVet ID.</p>
        <label for="shopName">Jina la Duka</label>
        <input id="shopName" type="text" placeholder="Mfano: Pugu Vet & Agro Supply" />

        <label for="regionSelect">Mkoa</label>
        <select id="regionSelect"></select>

        <label for="districtSelect">Wilaya</label>
        <select id="districtSelect"></select>

        <label for="phone">Namba ya Simu</label>
        <input id="phone" type="text" placeholder="Mfano: +255712000999" />
        <button id="btnRegister" type="button">Sajili Duka</button>
        <div id="regSummary" class="summary-box"></div>
        <div id="regOut" class="out"></div>
      </div>

      <div class="card">
        <h2>2. Anzisha Malipo (TZS 20,000 / Siku 60)</h2>
        <p class="sub">Anzisha malipo ya siku 60 na fuatilia hali ya muamala wako.</p>
        <label for="agrovetId">AgroVet ID</label>
        <input id="agrovetId" type="number" placeholder="Mfano: 1" />
        <label for="payPhone">Namba ya Simu ya Malipo</label>
        <input id="payPhone" type="text" placeholder="Mfano: +255712000999" />
        <button id="btnPay" class="secondary" type="button">Anzisha Malipo ya TZS 20,000</button>
        <div id="paySummary" class="summary-box"></div>
        <div id="payOut" class="out"></div>

        <label for="refCheck">Kagua Reference ya Muamala</label>
        <input id="refCheck" type="text" placeholder="Mfano: MFD-PAY-..." />
        <button id="btnStatus" type="button">Kagua Hali ya Malipo</button>
        <div id="stSummary" class="summary-box"></div>
        <div id="stOut" class="out"></div>
      </div>
    </div>

    <div class="note">
      <strong>Maelekezo ya Msingi kwa Mshirika (Agro-Vet):</strong>
      <ol style="margin: 6px 0 0; padding-left: 18px;">
        <li><strong>Sajili Duka:</strong> Weka jina la duka, chagua mkoa na wilaya, na weka namba yako ya simu ili upate <strong>AgroVet ID</strong>.</li>
        <li><strong>Lipa TZS 20,000:</strong> Anzisha malipo ya kifurushi cha <strong>siku 60</strong> kwa kutumia AgroVet ID na namba ya simu.</li>
        <li><strong>Kupokea Rufaa:</strong> Malipo yakishathibitishwa, duka lako litaanza kupokea rufaa za wafugaji wa wilaya yako kwa siku 60; muda ukiisha utahitaji kulipia tena ili kuendelea.</li>
        <li><strong>Kufuatilia Muamala:</strong> Hifadhi namba ya <code>reference</code> unayopewa ili kukagua hali ya malipo yako wakati wowote.</li>
      </ol>
    </div>
  </div>

  <script>
    const regionSelect = document.getElementById("regionSelect");
    const districtSelect = document.getElementById("districtSelect");
    let districtsByRegion = {};

    function populateDistricts(region) {
      const list = districtsByRegion[region] || [];
      districtSelect.innerHTML = "";
      list.forEach(d => {
        const opt = document.createElement("option");
        opt.value = d;
        opt.textContent = d;
        districtSelect.appendChild(opt);
      });
    }

    async function loadLocations() {
      try {
        const res = await fetch("/api/portal/locations");
        const data = await res.json();
        districtsByRegion = data.districts_by_region || {};
        const regions = data.regions || Object.keys(districtsByRegion);
        regionSelect.innerHTML = "";
        regions.forEach(r => {
          const opt = document.createElement("option");
          opt.value = r;
          opt.textContent = r;
          regionSelect.appendChild(opt);
        });
        if (regions.length > 0) {
          populateDistricts(regions[0]);
        }
      } catch (e) {
        console.error("Failed to load locations", e);
      }
    }

    regionSelect.addEventListener("change", () => {
      populateDistricts(regionSelect.value);
    });

    function showSummary(id, rows) {
      const el = document.getElementById(id);
      el.style.display = "block";
      el.innerHTML = rows.map(r => `<div class="summary-row">${r}</div>`).join("");
    }
    function showRaw(id, obj) {
      const el = document.getElementById(id);
      el.style.display = "block";
      el.textContent = typeof obj === "string" ? obj : JSON.stringify(obj, null, 2);
    }

    document.getElementById("btnRegister").addEventListener("click", async () => {
      const res = await fetch("/api/portal/agrovets/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          shop_name: document.getElementById("shopName").value,
          region: regionSelect.value,
          district: districtSelect.value,
          phone_number: document.getElementById("phone").value
        })
      });
      const data = await res.json();
      if (res.ok && data.id) {
        document.getElementById("agrovetId").value = data.id;
        document.getElementById("payPhone").value = data.phone_number || "";
        showSummary("regSummary", [
          `<strong>Duka:</strong> ${data.shop_name} (ID: <strong>${data.id}</strong>)`,
          `<strong>Wilaya:</strong> ${data.district}`,
          `<strong>Hali ya Kifurushi:</strong> ${data.is_paid_subscriber ? "Hai (Siku 60)" : "Bado haijalipiwa (TZS 20,000 / Siku 60)"}`
        ]);
      } else {
        showSummary("regSummary", [`<strong>Taarifa:</strong> ${data.detail || "Imeshindwa kusajili"}`]);
      }
      showRaw("regOut", data);
    });

    document.getElementById("btnPay").addEventListener("click", async () => {
      const res = await fetch("/api/portal/payments/initiate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          agrovet_id: Number(document.getElementById("agrovetId").value),
          phone_number: document.getElementById("payPhone").value
        })
      });
      const data = await res.json();
      if (res.ok && data.reference) {
        document.getElementById("refCheck").value = data.reference;
        showSummary("paySummary", [
          `<strong>Reference:</strong> <code>${data.reference}</code>`,
          `<strong>Kiasi:</strong> ${data.amount} ${data.currency} (Kifurushi cha Siku 60)`,
          `<strong>Hali ya Muamala:</strong> ${data.status}`
        ]);
      } else {
        showSummary("paySummary", [`<strong>Taarifa:</strong> ${data.detail || "Imeshindwa kuanzisha malipo"}`]);
      }
      showRaw("payOut", data);
    });

    document.getElementById("btnStatus").addEventListener("click", async () => {
      const ref = encodeURIComponent(document.getElementById("refCheck").value.trim());
      const res = await fetch(`/api/portal/payments/${ref}`);
      const data = await res.json();
      if (res.ok) {
        const expText = data.subscription_expires_at || data.expires_at || "-";
        showSummary("stSummary", [
          `<strong>Duka:</strong> ${data.shop_name || "-"} (ID: ${data.agrovet_id})`,
          `<strong>Hali ya Muamala:</strong> ${data.status} | <strong>Kifurushi Hai:</strong> ${data.is_paid_subscriber ? "Ndiyo" : "Hapana"}`,
          `<strong>Mwisho wa Siku 60:</strong> ${expText}`
        ]);
      } else {
        showSummary("stSummary", [`<strong>Taarifa:</strong> ${data.detail || "Muamala haukupatikana"}`]);
      }
      showRaw("stOut", data);
    });

    loadLocations();
  </script>
</body>
</html>
"""

@app.get("/simulator", response_class=HTMLResponse)
def ussd_simulator():
    return '<!DOCTYPE html>\n<html lang="sw">\n<head>\n  <meta charset="UTF-8" />\n  <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n  <title>Mfugaji Digital — USSD Simulator</title>\n  <style>\n    body{font-family:system-ui,sans-serif;background:#0f172a;color:#f8fafc;display:flex;justify-content:center;padding:24px}\n    .phone{width:360px;background:#1e293b;border-radius:28px;padding:20px;box-shadow:0 20px 50px rgba(0,0,0,.45)}\n    .top{display:flex;justify-content:space-between;font-size:12px;color:#94a3b8;margin-bottom:12px}\n    .screen{background:#020617;border:1px solid #334155;border-radius:14px;padding:16px;min-height:220px;white-space:pre-line;font-family:monospace;font-size:14px;line-height:1.45}\n    input{width:100%;box-sizing:border-box;margin-top:12px;padding:10px 12px;border-radius:10px;border:1px solid #475569;background:#0f172a;color:#fff;font-size:15px}\n    .row{display:flex;gap:8px;margin-top:10px}\n    button{flex:1;padding:10px;border:none;border-radius:10px;font-weight:600;cursor:pointer}\n    .send{background:#16a34a;color:#fff}.clear{background:#334155;color:#e2e8f0}\n    .meta{margin-top:12px;font-size:12px;color:#94a3b8}\n  </style>\n</head>\n<body>\n  <div class="phone">\n    <div class="top"><span>Mfugaji Digital (*384#)</span><span id="status">Tayari</span></div>\n    <div class="screen" id="screen">Bonyeza "Piga *384#" kuanza majaribio...</div>\n    <input id="phone" value="+255700000000" />\n    <input id="input" placeholder="Ingiza chaguo (mf. 1) au acha wazi" />\n    <div class="row">\n      <button class="send" onclick="dial()">Piga *384# / Tuma</button>\n      <button class="clear" onclick="resetSession()">Anza Upya</button>\n    </div>\n    <div class="meta" id="trail">Path: (hakuna)</div>\n  </div>\n  <script>\n    let sessionId="sim-"+Date.now(), steps=[];\n    async function sendUssd(textValue){\n      document.getElementById("status").textContent="Inatuma...";\n      const params=new URLSearchParams({sessionId,serviceCode:"*384#",phoneNumber:document.getElementById("phone").value.trim()||"+255700000000",text:textValue});\n      const res=await fetch("/ussd",{method:"POST",headers:{"Content-Type":"application/x-www-form-urlencoded"},body:params.toString()});\n      document.getElementById("screen").textContent=await res.text();\n      document.getElementById("status").textContent=res.ok?"200 OK":"Error";\n      document.getElementById("trail").textContent="Text: "+(textValue||"(empty)");\n    }\n    function dial(){const v=document.getElementById("input").value.trim();if(!steps.length&&!v){sendUssd("");return;}if(v)steps.push(v);document.getElementById("input").value="";sendUssd(steps.join("*"));}\n    function resetSession(){sessionId="sim-"+Date.now();steps=[];document.getElementById("input").value="";document.getElementById("trail").textContent="Path: (hakuna)";sendUssd("");}\n  </script>\n</body>\n</html>\n'
