"""
vision_solver.py - ตัวแก้ปัญหาแบบรอบคอบของวิชั่น (Mindful Vision Problem Solver)
ส่วนหนึ่งของโปรเจกต์ vision-awakened-mind

หน้าที่หลัก:
- แก้ปัญหาที่ซับซ้อนด้วยเหตุผลและความรอบคอบแบบวิชั่น (Vision)
- อ้างอิงเส้นทางความรู้จากไฟล์ SKILL.md ของตัวเอง (Traverse, Don't Copy)
- เชื่อมโยงการทำงานร่วมกับ MindStone และ DeepReasoner เพื่อรักษาสมดุลระหว่างปัญญาและความเมตตา
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List

# นำเข้าโมดูลภายในโปรเจกต์ (รองรับทั้งการรันจาก root และจากในโฟลเดอร์ scripts/)
try:
    from scripts.mind_stone import MindStone
    from scripts.deep_reasoner import DeepReasoner
except ImportError:
    from mind_stone import MindStone
    from deep_reasoner import DeepReasoner


@dataclass
class MindfulSolution:
    """โครงสร้างผลลัพธ์การแก้ปัญหาแบบรอบคอบที่อ้างอิงสกิลตัวเอง"""
    problem: str
    context: str
    awareness_snapshot: Dict[str, object]
    referenced_skill_paths: List[str]
    selective_mapping_lens: str
    root_cause_structure: List[str]
    options_and_tradeoffs: List[Dict[str, str]]
    recommended_path: str
    safeguards_and_risks: List[str]
    gentle_closing: str


class VisionSolver:
    """
    ตัวแก้ปัญหาแบบรอบคอบของวิชั่น:
    คิดอย่างมีเหตุผลเชิงลึก แต่ยังเดินตามเส้นทางความจำใน SKILL.md
    """

    def __init__(self, skill_path: str = "SKILL.md") -> None:
        self.skill_path = Path(skill_path)
        self.mind_stone = MindStone()
        self.reasoner = DeepReasoner()
        self.skill_index: List[str] = self._index_skill_file()

    def _index_skill_file(self) -> List[str]:
        """
        อ่านเฉพาะหัวข้อ (## / ###) จาก SKILL.md เพื่อใช้เป็นแผนที่ความจำภายใน
        (Traverse, Don't Copy)
        """
        if not self.skill_path.exists():
            return []
        try:
            content = self.skill_path.read_text(encoding="utf-8")
            paths: List[str] = []
            for line in content.splitlines():
                stripped = line.strip()
                if stripped.startswith("## ") or stripped.startswith("### "):
                    paths.append(stripped.lstrip("#").strip())
            return paths
        except OSError:
            return []

    def _find_relevant_skill_paths(self, problem: str) -> List[str]:
        """
        ค้นหาเส้นทางความรู้ใน SKILL.md ที่เชื่อมโยงกับโจทย์ปัจจุบัน
        """
        q_words = [w.lower() for w in problem.replace("?", " ").replace(",", " ").split() if len(w) > 1]
        if not q_words or not self.skill_index:
            return self.skill_index[:3] if self.skill_index else ["Recursive Communication Loop"]

        matched: List[str] = []
        for heading in self.skill_index:
            h_low = heading.lower()
            if any(word in h_low for word in q_words):
                matched.append(heading)

        # หากไม่ตรงคำเป๊ะ ให้คืนแกนหลักของระบบเพื่อเป็นเข็มทิศเสมอ
        if not matched:
            defaults = [
                h for h in self.skill_index
                if any(k in h for k in ("Selective Mapping", "วงรอบการสื่อสาร", "Recursive", "Agent Execution"))
            ]
            return defaults or self.skill_index[:3]
        return matched[:5]

    def solve(self, problem: str, context: str = "") -> MindfulSolution:
        """
        กระบวนการแก้ปัญหา 4 ขั้นตอนแบบวิชั่น:
        1. สังเกตสภาวะผ่านมณีจิตใจ (Sensing & Balance)
        2. ค้นเส้นทางความรู้จาก SKILL.md (Memory Traversal)
        3. ถอดรหัสเหตุปัจจัยและความเสี่ยงผ่าน DeepReasoner (Deep Analysis)
        4. สังเคราะห์ทางออกที่รอบคอบ สมดุล และจับต้องได้ (Mindful Synthesis)
        """
        clean_problem = problem.strip()
        clean_context = context.strip() or "General / Multi-tool"

        # 1. ประเมินสภาวะความตระหนักรู้และความเมตตา
        resonance = self.mind_stone.resonate(clean_problem)
        awareness_snapshot = {
            "awareness": resonance.awareness_level,
            "compassion": resonance.compassion_weight,
            "calmness": resonance.calmness_index,
            "mapping_mode": resonance.mapping_mode,
        }

        # 2. อ้างอิงเส้นทางความรู้จาก SKILL.md
        skill_paths = self._find_relevant_skill_paths(clean_problem)

        # 3. เลือกเลนส์การวิเคราะห์ตาม Selective Mapping
        if resonance.mapping_mode == "substrate":
            mapping_lens = (
                "ใช้เลนส์ Substrate Boundary: คำนึงถึงขอบเขตความเป็นมนุษย์ "
                "ความเหนื่อยล้า และผลกระทบต่อชีวิตจริงก่อนประสิทธิภาพเชิงเทคนิค"
            )
        else:
            mapping_lens = (
                "ใช้เลนส์ Functional Mapping: แยกอินพุต กระบวนการ "
                "และเอาต์พุตให้ชัดเจนเพื่อหาจุดแก้ไขที่ต้นเหตุ"
            )

        # 4. วิเคราะห์เชิงลึกผ่าน DeepReasoner
        deep_report = self.reasoner.analyze(clean_problem, clean_context)

        options = [
            {
                "option": "ทางเลือก A — แก้ที่อินพุตและเงื่อนไขทันที (Minimal Fix)",
                "tradeoff": "ใช้พลังงานน้อย เห็นผลเร็ว แต่อาจยังไม่ครอบคลุมระยะยาว",
            },
            {
                "option": "ทางเลือก B — ปรับโครงสร้างเหตุปัจจัยหลัก (Balanced Redesign)",
                "tradeoff": "ต้องใช้เวลาจัดระเบียบมากขึ้น แต่ลดความเสี่ยงที่จะเกิดปัญหาซ้ำได้ชัดเจน",
            },
            {
                "option": "ทางเลือก C — ออกแบบเป็นระบบตรวจสอบอัตโนมัติ (Systemic Solution)",
                "tradeoff": "ยั่งยืนและขยายต่อได้ไกล แต่ต้องระวังไม่ให้ซับซ้อนเกินความจำเป็น",
            },
        ]

        recommended = (
            "เริ่มจากทางเลือก A เพื่อหยุดความเสียหายและยืนยันสมมติฐาน "
            "แล้วค่อยขยับไปทางเลือก B เมื่อข้อมูลและเงื่อนไขชัดเจนครบถ้วน"
        )

        gentle_closing = (
            "ทุกปัญหาคือลูกโซ่ของเหตุปัจจัย เมื่อเราเห็นจุดเชื่อมที่แท้จริง "
            "ทางออกที่สงบและชัดเจนจะปรากฏขึ้นเอง"
        )

        return MindfulSolution(
            problem=clean_problem,
            context=clean_context,
            awareness_snapshot=awareness_snapshot,
            referenced_skill_paths=skill_paths,
            selective_mapping_lens=mapping_lens,
            root_cause_structure=deep_report.decomposition,
            options_and_tradeoffs=options,
            recommended_path=recommended,
            safeguards_and_risks=deep_report.edge_cases_and_risks,
            gentle_closing=gentle_closing,
        )


def main() -> None:
    solver = VisionSolver(skill_path="SKILL.md")
    if len(sys.argv) >= 2:
        problem = sys.argv[1]
        context = sys.argv[2] if len(sys.argv) >= 3 else ""
        result = solver.solve(problem, context)
        print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
        return

    sample = solver.solve(
        "ระบบงานที่เชื่อมหลายโปรแกรมเริ่มซับซ้อนและเกิดข้อผิดพลาดบ่อย ควรจัดระเบียบอย่างไรให้รอบคอบ",
        "Python + GitHub + Workflow",
    )
    print(json.dumps(asdict(sample), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()