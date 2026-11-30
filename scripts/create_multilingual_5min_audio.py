"""Generate a three-voice Hindi/Marathi/English discussion, exactly five minutes."""
import asyncio
import hashlib
import json
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts" / "multilingual_5min_20261017"
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0,str(OUT / "_tts_runtime"))
import edge_tts
VOICES = {
    "SPEAKER_00": ("hi-IN-MadhurNeural", "Hindi"),
    "SPEAKER_01": ("mr-IN-AarohiNeural", "Marathi"),
    "SPEAKER_02": ("en-IN-PrabhatNeural", "English"),
}
KNOWN = "Harbor Inventory Demo"
UNKNOWN = ["BhashaBridge Learning Studio", "ArogyaRoute Rural Shuttle"]
TURNS = [
    ("SPEAKER_00", KNOWN, "Harbor Inventory Demo हमारा मौजूदा गोदाम प्रोजेक्ट है। आज स्टॉक मिलान और मैनेजर की मंजूरी तय करें। पुराने फैसलों का रिकॉर्ड भी सुरक्षित रहना चाहिए।"),
    ("SPEAKER_01", KNOWN, "हो, प्रत्यक्ष मोजणी आणि स्क्रीनवरील संख्या जुळली पाहिजे. फरक असल्यास माल पाठवण्यापूर्वी कारण दाखवूया. बदल करणारी व्यक्ती आणि मंजुरी ऑडिट नोंदीत ठेवूया."),
    ("SPEAKER_02", KNOWN, "Agreed. Keep PostgreSQL. Failed reconciliation remains a release blocker, and stock adjustments require manager approval. These decisions belong to our existing inventory project."),

    ("SPEAKER_00", KNOWN, "इसी गोदाम प्रोजेक्ट में सीएसवी डिलीवरी पहले प्रीव्यू में खुले। गलत पंक्तियाँ साफ दिखें। प्रीव्यू से असली स्टॉक अपने आप नहीं बदलना चाहिए।"),
    ("SPEAKER_01", KNOWN, "मी प्रीव्यूचा नमुना तयार करते. चुकीचा उत्पादन क्रमांक आणि दुबार पावती वेगळी दाखवू. इंटरनेट तुटल्यावर पुन्हा प्रयत्न केल्यास दुबार नोंद होणार नाही, हे तपासूया."),
    ("SPEAKER_02", KNOWN, "The preview should show valid rows, rejected rows, and the stock difference. Approval and import must create one traceable audit entry, without duplicate transactions."),

    ("SPEAKER_00", UNKNOWN[0], "अब नया विचार है, BhashaBridge Learning Studio। हिंदी बोलने वाले लोग मराठी बातचीत सीखेंगे और अभ्यास रिकॉर्ड करेंगे। यह अलग ऐप है; प्रोजेक्ट अभी बना नहीं है।"),
    ("SPEAKER_01", UNKNOWN[0], "प्रौढ विद्यार्थ्यांपासून सुरुवात करूया. दुकानात विचारणे आणि प्रवास असे लहान धडे ठेवू. रेकॉर्डिंग करण्यापूर्वी परवानगी विचारू. शिक्षकाला पाठवायचे की नाही, हे विद्यार्थी ठरवतील."),
    ("SPEAKER_02", UNKNOWN[0], "A downloaded lesson should work offline. Learners can record, replay, and request teacher feedback. Keep this education concept separate from warehouse requirements."),

    ("SPEAKER_00", UNKNOWN[0], "भाषा ऐप में पहले फोन पर अभ्यास चले; आवाज सर्वर पर भेजना जरूरी नहीं। तीस हजार का बजट सिर्फ प्रस्ताव है। रिकॉर्डिंग कितने दिन रखें, यह खुला सवाल है।"),
    ("SPEAKER_01", UNKNOWN[0], "जुनी रेकॉर्डिंग हटवण्याचा स्पष्ट पर्याय हवा. उच्चाराचा गुण दाखवण्याआधी शिक्षकांचा अभिप्राय घेऊया. धड्यांचा नमुना मी तयार करते. बाह्य सेवा किंवा खर्च अजून मंजूर नाही."),
    ("SPEAKER_02", UNKNOWN[0], "Record retention and teacher capacity remain open. The thirty-thousand-rupee proposal is unapproved. BhashaBridge Learning Studio stays an uninitialized project idea until explicitly created."),

    ("SPEAKER_00", UNKNOWN[1], "दूसरा नया विचार है, ArogyaRoute Rural Shuttle। गाँव से क्लिनिक तक साझा गाड़ी की बुकिंग होगी। यह इलाज की सलाह नहीं देता। यह प्रोजेक्ट भी अभी शुरू नहीं हुआ।"),
    ("SPEAKER_01", UNKNOWN[1], "फोनवरून किंवा साध्या संदेशातून जागा मागता आली पाहिजे. तीन गावांचे मार्ग पाहूया. चढण्याचे ठिकाण आणि वेळ स्पष्ट हवी. व्हीलचेअरची सोय वाहनात आहे का, तेही पडताळूया."),
    ("SPEAKER_02", UNKNOWN[1], "The prototype needs booking requests, available seats, pickup points, and cancellation notices. No operator, launch date, or spending commitment has been approved."),

    ("SPEAKER_00", UNKNOWN[1], "गाड़ी की बुकिंग में मेडिकल रिपोर्ट नहीं रखनी है। सिर्फ जरूरी संपर्क जानकारी लें। ड्राइवर को अपनी यात्रा की सूची दिखे, बाकी यात्रियों का पूरा रिकॉर्ड नहीं।"),
    ("SPEAKER_01", UNKNOWN[1], "मी क्लिनिकचे वेळापत्रक आणि वाहनाची उपलब्धता गोळा करते. बुकिंग रद्द केल्यावर जागा पुन्हा उपलब्ध झाली पाहिजे. माहिती पाहण्याचे अधिकार वेगळे लिहूया. पुरवठादार आणि खर्च अजून ठरलेले नाहीत."),
    ("SPEAKER_02", UNKNOWN[1], "Keep contact access limited by role. ArogyaRoute Rural Shuttle remains unknown. Its transport requirements must stay separate from inventory and language-learning context."),

    ("SPEAKER_00", KNOWN, "वापस Harbor Inventory Demo पर आएँ। मोंगो डीबी में बदलने का सुझाव इस रिलीज के लिए स्वीकार नहीं है। पोस्टग्रे एसक्यूएल रहेगा। दूसरे दोनों विचार अलग हैं।"),
    ("SPEAKER_01", KNOWN, "ठीक आहे. गोदामासाठी डेटाबेस बदलणार नाही. मी सीएसवी प्रीव्यू आणि दुबार आयात रोखण्याची तपासणी पूर्ण करते. भाषा शिकवणे किंवा वाहन बुकिंग या कामात जोडायचे नाही."),
    ("SPEAKER_02", KNOWN, "Confirmed: retain PostgreSQL and reject the MongoDB migration for this release. Reconciliation and manager approval remain gates. The two new concepts have separate questions and records."),

    ("SPEAKER_00", KNOWN, "अंतिम सार: Harbor Inventory Demo की मंजूर मेमोरी में सिर्फ उसके प्रमाणित फैसले जाएँ। नए विचारों की बातचीत सुरक्षित रखें, लेकिन उन्हें पुराने प्रोजेक्ट में न मिलाएँ।"),
    ("SPEAKER_01", UNKNOWN[0], "BhashaBridge Learning Studio चा धड्यांचा नमुना मी तयार करेन. रेकॉर्डिंगची मुदत आणि तीस हजारांचा प्रस्ताव अजून खुले आहेत. स्पष्ट परवानगी मिळाल्यावरच नवीन प्रकल्प तयार करूया."),
    ("SPEAKER_02", UNKNOWN[1], "For ArogyaRoute Rural Shuttle, gather schedules and check accessibility first. Keep it reviewable as unknown. Preserve the discussion, distinguish proposals from approvals, and show project boundaries clearly."),
]


def run(command):
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        raise RuntimeError(result.stderr.decode("utf-8", errors="replace")[-2500:])


async def synthesize(index, speaker, text):
    target = OUT / f"turn_{index:02d}.mp3"
    fingerprint = hashlib.sha256((VOICES[speaker][0]+text).encode("utf-8")).hexdigest()
    fingerprint_file=OUT / f"turn_{index:02d}.sha256"
    if not target.exists() or target.stat().st_size < 1000 or not fingerprint_file.exists() or fingerprint_file.read_text()!=fingerprint:
        await edge_tts.Communicate(text, VOICES[speaker][0], rate="+0%").save(str(target))
        fingerprint_file.write_text(fingerprint)
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(target), "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", str(OUT / f"turn_{index:02d}.wav")])
    print(f"Synthesized turn {index+1}/{len(TURNS)}", flush=True)


async def main():
    metadata = {"synthetic": True, "known_project": KNOWN, "unknown_projects": UNKNOWN, "speakers": {key:{"voice":value[0],"primary_language":value[1]} for key,value in VOICES.items()}, "entries":[{"index":index,"speaker":speaker,"project":project,"language":VOICES[speaker][1],"text":text} for index,(speaker,project,text) in enumerate(TURNS)]}
    (OUT / "discussion.json").write_text(json.dumps(metadata,ensure_ascii=False,indent=2),encoding="utf-8")
    # Limit concurrent requests to the speech service.
    for start in range(0,len(TURNS),2):
        await asyncio.gather(*(synthesize(index,TURNS[index][0],TURNS[index][2]) for index in range(start,min(start+2,len(TURNS)))))
    raw = []
    for index in range(len(TURNS)):
        with wave.open(str(OUT / f"turn_{index:02d}.wav"),"rb") as audio:
            raw.append(audio.readframes(audio.getnframes()))
    original_seconds = sum(map(len,raw))/96000
    gap_frames = int(0.65*48000)
    target_frames = 300*48000
    speech_frames = target_frames-gap_frames*len(TURNS)
    tempo = original_seconds/(speech_frames/48000)
    if not 0.75 <= tempo <= 1.35:
        raise RuntimeError(f"Speech pacing would be unnatural: tempo={tempo:.3f}. Revise the dialogue instead.")
    rendered=[]
    for index in range(len(TURNS)):
        adjusted=OUT/f"adjusted_{index:02d}.wav"
        run(["ffmpeg","-hide_banner","-loglevel","error","-y","-i",str(OUT/f"turn_{index:02d}.wav"),"-af",f"atempo={tempo:.9f}","-ar","48000","-ac","1","-c:a","pcm_s16le",str(adjusted)])
        with wave.open(str(adjusted),"rb") as audio:
            rendered.append(audio.readframes(audio.getnframes()))
    # Account for the resampler's sub-second rounding using the last pause,
    # preserving every spoken sample instead of cutting off dialogue.
    available_gap_bytes=target_frames*2-sum(map(len,rendered))
    if available_gap_bytes<0:
        raise RuntimeError("Rendered speech exceeds target; do not truncate it")
    ordinary_gap=(available_gap_bytes//len(TURNS)//2)*2
    cursor=0
    output=OUT/"meeting_5min_hindi_marathi_english.wav"
    with wave.open(str(output),"wb") as audio:
        audio.setnchannels(1);audio.setsampwidth(2);audio.setframerate(48000)
        for index,pcm in enumerate(rendered):
            metadata["entries"][index]["start_seconds"]=cursor/96000
            audio.writeframes(pcm);cursor+=len(pcm)
            metadata["entries"][index]["end_seconds"]=cursor/96000
            gap=ordinary_gap if index<len(rendered)-1 else target_frames*2-cursor
            audio.writeframes(bytes(gap));cursor+=gap
    run(["ffmpeg","-hide_banner","-loglevel","error","-y","-i",str(output),"-c:a","libmp3lame","-b:a","160k",str(OUT/"meeting_5min_hindi_marathi_english.mp3")])
    metadata["audio"]={"duration_seconds":300,"sample_rate":48000,"channels":1,"bits_per_sample":16,"original_speech_seconds":original_seconds,"tempo_factor":tempo,"pauses_seconds":available_gap_bytes/96000}
    (OUT/"discussion.json").write_text(json.dumps(metadata,ensure_ascii=False,indent=2),encoding="utf-8")
    def stamp(seconds):
        return f"{int(seconds)//60:02d}:{int(seconds)%60:02d}"
    transcript="Synthetic discussion — 3 voices; Hindi, Marathi, English\nKnown: "+KNOWN+"\nUnknown concepts: "+", ".join(UNKNOWN)+"\n\n"
    transcript+="\n\n".join(f"[{stamp(entry['start_seconds'])}] {entry['speaker']} ({entry['language']})\n{entry['text']}" for entry in metadata["entries"])
    (OUT/"transcript.txt").write_text(transcript+"\n",encoding="utf-8")
    print(json.dumps(metadata["audio"]),flush=True)


asyncio.run(main())
