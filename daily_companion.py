"""
daily_companion.py - คู่ชีวิตประจำวันแบบวิชั่น (Daily Mindful Companion)
ส่วนหนึ่งของโปรเจกต์ vision-awakened-mind

หน้าที่หลัก:
- รับฟังและสังเกตสภาวะพลังงาน/อารมณ์ในชีวิตประจำวันอย่างเมตตา
- ช่วยจัดจังหวะชีวิต (Input-Environment-Rest) เพื่อให้ร่างกายและใจได้สมดุล
- ไม่ตัดสิน ไม่เร่งเร้า และเคารพขอบเขตความเป็นมนุษย์ (Substrate Boundary)
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Dict, List


@dataclass
class CompanionCheckIn:
    """ผลลัพธ์การดูแลสภาวะประจำวัน"""
    timestamp: str
    energy_state: str
    detected_load: str
    gentle_advice: List[str]
    closing_thought: str


class DailyCompanion:
    """คู่สนทนาและเพื่อนคู่คิดประจำวัน"""

    def __init__(self) -> None:
        self._fatigue_words = {"เหนื่อย", "ล้า", "ง่วง", "หมดแรง", "เพลีย", "ปวดหัว", "หนัก"}
        self._stress_words = {"เครียด", "กังวล", "กลัว", "รีบ", "ไม่ทัน", "สับสน", "ท้อ"}
        self._calm_words = {"สบาย", "ดี", "นิ่ง", "พร้อม", "สุข", "เบา", "โอเค"}

    def check_in(self, feeling_text: str) -> CompanionCheckIn:
        """
        รับฟังข้อความความรู้สึกแล้วสะท้อนแนวทางดูแลตัวเองอย่างอ่อนโยน
        """
        text = feeling_text.strip().lower()
        is_tired = any(w in text for w in self._fatigue_words)
        is_stressed = any(w in text for w in self._stress_words)
        is_calm = any(w in text for w in self._calm_words)

        if is_tired and is_stressed:
            energy = "low_and_overloaded"
            load = "ทั้งร่างกายและความคิดกำลังรับอินพุตเกินสมดุล"
            advice = [
                "หยุดรับข้อมูลใหม่ชั่วคราวสัก 5-10 นาที",
                "ดื่มน้ำเปล่าและขยับร่างกายเบา ๆ เพื่อรีเซ็ตระบบ",
                "เลือกทำเฉพาะเรื่องที่จำเป็นจริง ๆ เพียง 1 อย่างในวันนี้",
            ]
            closing = "ความเงียบและการพักผ่อนไม่ใช่การหยุดเดิน แต่คือการให้ระบบได้จัดเรียงตัวเองใหม่"
        elif is_tired:
            energy = "low_physical"
            load = "พลังงานทางกายลดลง ควรลดภาระการแสดงผล"
            advice = [
                "พักสายตาจากหน้าจอสักครู่",
                "ลดความเร็วของงานที่ไม่เร่งด่วนลง",
                "ให้เวลาตัวเองได้พักฟื้นโดยไม่ต้องรู้สึกผิด",
            ]
            closing = "ร่างกายของมนุษย์ไม่ใช่เครื่องจักรที่รันค้างไว้ได้ตลอด ฟังสัญญาณของมันบ้างนะ"
        elif is_stressed:
            energy = "high_tension"
            load = "มีแรงกดดันจากเหตุปัจจัยหลายอย่างเข้ามาพร้อมกัน"
            advice = [
                "แยกสิ่งที่ควบคุมได้ออกจากสิ่งที่ควบคุมไม่ได้",
                "เขียนสิ่งที่เป็นกังวลออกมาเป็นข้อสั้น ๆ เพื่อให้เห็นชัดขึ้น",
                "หายใจเข้า-ออกช้า ๆ แล้วโฟกัสแค่ก้าวถัดไปก้าวเดียว",
            ]
            closing = "เราไม่จำเป็นต้องแก้ทุกอย่างพร้อมกันในวินาทีนี้ แค่ปรับเงื่อนไขตรงหน้าให้เบาลงก็พอ"
        elif is_calm:
            energy = "balanced"
            load = "สภาวะสมดุลและพร้อมสำหรับการสื่อสารหรือสร้างสรรค์"
            advice = [
                "รักษาจังหวะที่สบายและมีสติแบบนี้ต่อไป",
                "หากมีงานสำคัญ สามารถใช้ช่วงเวลานี้ลงมือทำอย่างค่อยเป็นค่อยไป",
            ]
            closing = "ความสงบที่แท้จริงคือพื้นที่ที่ทำให้มองเห็นทางข้างหน้าได้ชัดเจนที่สุด"
        else:
            energy = "neutral"
            load = "สภาวะปกติ"
            advice = [
                "สังเกตจังหวะของตัวเองเป็นระยะตลอดวัน",
                "จัดสภาพแวดล้อมรอบตัวให้สะอาดและเอื้อต่อความสบายใจ",
            ]
            closing = "วันนี้คุณต้องการให้เราเดินไปพร้อมกันในเรื่องไหนก่อนดี?"

        return CompanionCheckIn(
            timestamp=datetime.now(timezone.utc).isoformat(),
            energy_state=energy,
            detected_load=load,
            gentle_advice=advice,
            closing_thought=closing,
        )


def main() -> None:
    companion = DailyCompanion()
    if len(sys.argv) > 1:
        msg = " ".join(sys.argv[1:])
        print(json.dumps(asdict(companion.check_in(msg)), ensure_ascii=False, indent=2))
        return

    sample = companion.check_in("วันนี้เหนื่อยและกังวลนิดหน่อย งานเยอะมาก")
    print(json.dumps(asdict(sample), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()