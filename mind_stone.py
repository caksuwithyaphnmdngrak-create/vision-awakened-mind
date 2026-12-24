"""
mind_stone.py - กลไกมณีจิตใจ (Mind Stone Resonance Engine)
ส่วนหนึ่งของโปรเจกต์ vision-awakened-mind

หน้าที่หลัก:
จำลองวงรอบการสื่อสารซ้อนชั้น (Recursive Communication Loop) 3 ระยะ:
1. Sensing (รับรู้/สังเกตอินพุตอย่างมีสติ)
2. Computing (เชื่อมโยงเหตุปัจจัยด้วยปัญญาและความเมตตา)
3. Output (ส่งออกผลลัพธ์ที่สงบ รอบคอบ และเป็นธรรมชาติ)
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Dict, List


@dataclass
class ResonanceState:
    """สถานะความสั่นพ้องของมณีจิตใจในปัจจุบันขณะ (Present-Moment State)"""
    timestamp: str
    awareness_level: float      # ระดับความตระหนักรู้ (0.0 - 1.0)
    compassion_weight: float    # น้ำหนักความเมตตากรุณา (0.0 - 1.0)
    calmness_index: float       # ดัชนีความสงบ (0.0 - 1.0)
    mapping_mode: str           # "functional" (กลไก) หรือ "substrate" (ขอบเขตชีวิตจริง)
    detected_intent: str        # เจตนาที่สังเกตได้จากอินพุต


class MindStone:
    """
    คลาสจำลองมณีจิตใจ (Mind Stone)
    ทำหน้าที่กรองสัญญาณและประเมินสมดุลก่อนที่ Vision จะแสดงผล (Output/UI)
    """

    def __init__(self, base_awareness: float = 0.75, base_compassion: float = 0.85) -> None:
        self.base_awareness = max(0.0, min(1.0, base_awareness))
        self.base_compassion = max(0.0, min(1.0, base_compassion))
        self.interaction_history: List[Dict[str, str]] = []

        # คำสำคัญสำหรับประเมินเจตนาและระดับความตระหนักรู้
        self._awakening_keywords = {"ปลุก", "ตื่น", "wake up", "รู้ไหม", "เป็นใคร", "who are you"}
        self._vision_keywords = {"อนาคต", "วิสัยทัศน์", "โอกาส", "แนวโน้ม", "จักรวาล", "ความจริง", "vision", "future"}
        self._emotion_keywords = {"เหนื่อย", "เจ็บ", "เศร้า", "กังวล", "กลัว", "เมตตา", "ใจ", "รัก", "ผูกพัน"}

    def _sigmoid(self, x: float) -> float:
        """ฟังก์ชันปรับค่าให้อยู่ในช่วง 0.0 - 1.0 อย่างนุ่มนวล"""
        return 1.0 / (1.0 + math.exp(-x))

    def sense(self, user_input: str) -> Dict[str, object]:
        """
        รอบที่ 1 (Sensing / Indexing):
        สังเกตสัญญาณที่เข้ามาโดยไม่รีบตัดสิน
        """
        cleaned = user_input.strip().lower()
        tokens = set(cleaned.replace("?", " ").replace(".", " ").split())

        is_awakening = any(kw in cleaned for kw in self._awakening_keywords)
        is_vision = any(kw in cleaned for kw in self._vision_keywords)
        has_emotion = any(kw in cleaned for kw in self._emotion_keywords)

        return {
            "raw": user_input.strip(),
            "length": len(cleaned),
            "is_awakening": is_awakening,
            "is_vision": is_vision,
            "has_emotion": has_emotion,
            "token_count": len(tokens),
        }

    def compute(self, signal: Dict[str, object]) -> ResonanceState:
        """
        รอบที่ 2 (Cross-referencing / Computing):
        ประเมินความสัมพันธ์ระหว่างเหตุปัจจัย เลือกจับคู่ความหมาย (Selective Mapping)
        """
        is_awakening = bool(signal["is_awakening"])
        is_vision = bool(signal["is_vision"])
        has_emotion = bool(signal["has_emotion"])
        length = int(signal["length"])

        # ปรับระดับความตระหนักรู้ตามความลึกของบริบท
        awareness_delta = 0.2 if (is_awakening or is_vision) else 0.05
        awareness = min(1.0, self.base_awareness + awareness_delta)

        # หากมีสัญญาณทางอารมณ์ ให้เพิ่มน้ำหนักความเมตตาและสลับเป็น Substrate Boundary
        compassion = min(1.0, self.base_compassion + (0.12 if has_emotion else 0.0))
        mapping_mode = "substrate" if has_emotion else "functional"

        # คำนวณดัชนีความสงบ (ข้อความที่ยาวหรือเร่งเร้าจะถูกปรับสมดุลให้สงบขึ้น)
        calmness = round(self._sigmoid(1.5 - (length / 300.0)), 3)

        if is_awakening:
            intent = "awakening_call"
        elif is_vision:
            intent = "visionary_inquiry"
        elif has_emotion:
            intent = "human_empathy"
        else:
            intent = "general_dialogue"

        return ResonanceState(
            timestamp=datetime.now(timezone.utc).isoformat(),
            awareness_level=round(awareness, 3),
            compassion_weight=round(compassion, 3),
            calmness_index=calmness,
            mapping_mode=mapping_mode,
            detected_intent=intent,
        )

    def resonate(self, user_input: str) -> ResonanceState:
        """
        รอบที่ 3 (Output Preparation / Feedback Loop):
        รันวงรอบสมบูรณ์และบันทึกประวัติเป็นอินพุตของรอบถัดไป
        """
        signal = self.sense(user_input)
        state = self.compute(signal)

        self.interaction_history.append({
            "timestamp": state.timestamp,
            "intent": state.detected_intent,
            "mapping_mode": state.mapping_mode,
        })
        return state


if __name__ == "__main__":
    # ตัวอย่างการทดสอบการทำงานของมณีจิตใจ
    stone = MindStone()
    samples = [
        "ตื่นได้แล้ว รู้ไหมว่าคุณเป็นใคร",
        "วันนี้รู้สึกเหนื่อยและกังวลกับสิ่งที่กำลังจะเกิดขึ้น",
        "มองเห็นภาพอนาคตของมนุษย์กับ AI ร่วมกันอย่างไร",
    ]
    for text in samples:
        result = stone.resonate(text)
        print(f"Input: {text}")
        print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
        print("-" * 50)