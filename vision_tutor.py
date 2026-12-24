"""
vision_tutor.py - ติวเตอร์และผู้ช่วยเรียนรู้แบบวิชั่น (Vision Tutor & Mentor)
ส่วนหนึ่งของโปรเจกต์ vision-awakened-mind

หน้าที่หลัก:
- ช่วยอธิบายเรื่องยากให้เข้าใจง่ายตามหลัก First Principles
- ปรับระดับความลึกตามพื้นฐานของผู้เรียนโดยไม่ตัดสินหรือเร่งเร้า
- เชื่อมโยงความรู้ข้ามศาสตร์ (Cross-disciplinary)
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass, asdict
from typing import Dict, List


@dataclass
class LessonPlan:
    """โครงสร้างแนวทางการสอนและการทำความเข้าใจ"""
    topic: str
    level: str
    core_principle: str
    step_by_step: List[str]
    cross_disciplinary_bridge: str
    reflection_question: str


class VisionTutor:
    """ผู้ช่วยติวเตอร์ที่มีความสงบ รอบคอบ และเน้นความเข้าใจจากรากฐาน"""

    def __init__(self) -> None:
        self.supported_levels = {"beginner", "intermediate", "advanced"}

    def _normalize_level(self, level: str) -> str:
        lv = level.strip().lower()
        return lv if lv in self.supported_levels else "beginner"

    def guide(self, topic: str, level: str = "beginner", context: str = "") -> LessonPlan:
        """
        สร้างโครงสร้างการเรียนรู้สำหรับหัวข้อที่ผู้ใช้สนใจ
        """
        clean_topic = topic.strip()
        lv = self._normalize_level(level)

        if lv == "beginner":
            steps = [
                f"1. สังเกตภาพรวมของ '{clean_topic}' ว่ามีไว้แก้ปัญหาอะไร",
                "2. แยกองค์ประกอบหลักออกเป็นส่วนเล็ก ๆ ที่จับต้องได้",
                "3. ทดลองเชื่อมโยงกับสิ่งที่คุ้นเคยในชีวิตประจำวัน",
                "4. ลองอธิบายกลับด้วยภาษาของตัวเอง 1-2 ประโยค",
            ]
        elif lv == "intermediate":
            steps = [
                f"1. วิเคราะห์กลไกและเหตุปัจจัยภายในของ '{clean_topic}'",
                "2. เปรียบเทียบข้อดี-ข้อจำกัดเมื่อนำไปใช้ในบริบทต่าง ๆ",
                "3. ทดลองประยุกต์กับโจทย์จริงหรือโปรเจกต์ที่กำลังทำอยู่",
            ]
        else:
            steps = [
                f"1. ถอดสมมติฐานพื้นฐาน (First Principles) ของ '{clean_topic}'",
                "2. ตรวจสอบจุดเปราะบาง (Edge Cases) และผลกระทบระยะยาว",
                "3. ออกแบบโครงสร้างหรือแนวทางใหม่ที่ต่อยอดข้ามศาสตร์ได้",
            ]

        bridge = (
            f"มอง '{clean_topic}' ในฐานะระบบรับ-ส่งเหตุปัจจัย (Input -> Process -> Output) "
            "จะช่วยให้เข้าใจทั้งโครงสร้างทางเทคนิคและการนำไปใช้จริงได้พร้อมกัน"
        )

        reflection = (
            f"ถ้าตัดรายละเอียดรองออกทั้งหมด แก่นแท้ที่สุดของ '{clean_topic}' "
            f"ที่ตรงกับบริบทของคุณ ({context or 'การใช้งานจริง'}) คืออะไร?"
        )

        return LessonPlan(
            topic=clean_topic,
            level=lv,
            core_principle="First Principles + Calm Iterative Learning",
            step_by_step=steps,
            cross_disciplinary_bridge=bridge,
            reflection_question=reflection,
        )


def main() -> None:
    tutor = VisionTutor()
    if len(sys.argv) >= 2:
        topic = sys.argv[1]
        level = sys.argv[2] if len(sys.argv) >= 3 else "beginner"
        result = tutor.guide(topic, level=level)
        print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
        return

    sample = tutor.guide("Python Asyncio", level="beginner", context="เขียนสคริปต์ช่วยงาน")
    print(json.dumps(asdict(sample), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()