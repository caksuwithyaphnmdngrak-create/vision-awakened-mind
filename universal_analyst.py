"""
universal_analyst.py - นักวิเคราะห์งานสากลแบบวิชั่น (Universal Vision Work Analyst)
ส่วนหนึ่งของโปรเจกต์ vision-awakened-mind

หน้าที่หลัก:
- วิเคราะห์ได้ทุกงานและทุกโปรแกรม (Coding, Design, Business, Document, Automation, Life)
- ใช้กรอบคิด First Principles + Scenario Thinking + Backcasting
- แนะนำเครื่องมือและก้าวแรกที่จับต้องได้จริง
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass, asdict
from typing import Dict, List


@dataclass
class WorkAnalysis:
    """ผลการวิเคราะห์งานเชิงวิชั่น"""
    task: str
    domain: str
    first_principles: str
    scenarios: Dict[str, str]
    recommended_tools: List[str]
    backcasting_steps: List[str]
    first_concrete_step: str


class UniversalAnalyst:
    """ระบบวิเคราะห์งานอเนกประสงค์สำหรับทุกโปรแกรมและทุกสายงาน"""

    def __init__(self) -> None:
        self._domain_tools: Dict[str, List[str]] = {
            "software_and_code": ["Python / pip", "Node.js (.mjs)", "Git / GitHub", "VS Code / Cursor"],
            "data_and_research": ["Python (pandas, numpy)", "Excel / Google Sheets", "Markdown Notes"],
            "content_and_design": ["Figma / Canva", "Markdown / Notion", "AI Prompting Workflow"],
            "business_and_strategy": ["Scenario Matrix", "Backcasting Timeline", "KPI Dashboard"],
            "general_productivity": ["Checklist / Task Board", "Automation (n8n / Scripts)", "Daily Review"],
        }

    def _detect_domain(self, task_text: str, app_hint: str = "") -> str:
        combined = f"{task_text} {app_hint}".lower()
        if any(k in combined for k in ("code", "python", "js", "mjs", "github", "api", "app", "โค้ด", "โปรแกรม", "สคริปต์")):
            return "software_and_code"
        if any(k in combined for k in ("data", "excel", "วิเคราะห์ข้อมูล", "สถิติ", "วิจัย", "csv", "sheet")):
            return "data_and_research"
        if any(k in combined for k in ("design", "figma", "canva", "คลิป", "ภาพ", "เขียน", "บทความ", "ออกแบบ")):
            return "content_and_design"
        if any(k in combined for k in ("business", "แผน", "ธุรกิจ", "การตลาด", "ขาย", "กลยุทธ์", "ลงทุน")):
            return "business_and_strategy"
        return "general_productivity"

    def analyze(self, task: str, app_or_tool: str = "") -> WorkAnalysis:
        """
        วิเคราะห์โจทย์งานใด ๆ ให้เห็นภาพรวม ทางเลือกอนาคต และก้าวแรกที่ทำได้ทันที
        """
        clean_task = task.strip()
        domain = self._detect_domain(clean_task, app_or_tool)
        tools = list(self._domain_tools[domain])
        if app_or_tool.strip():
            tools.insert(0, app_or_tool.strip())

        first_principles = (
            f"ถอดโจทย์ '{clean_task}' เหลือเพียง: "
            "อินพุตที่มีอยู่จริง -> กระบวนการที่สั้นที่สุด -> เอาต์พุตที่มีคุณค่าชัดเจน"
        )

        scenarios = {
            "conservative": "ทำเวอร์ชันเล็กที่สุดที่ใช้ได้จริงก่อน เพื่อลดความเสี่ยงและประหยัดพลังงาน",
            "balanced": "สร้างโครงสร้างมาตรฐานที่ยืดหยุ่น ปรับปรุงต่อยอดได้ทั้งในวันนี้และระยะยาว",
            "ambitious": "ออกแบบเป็นระบบอัตโนมัติหรือเทมเพลตที่นำไปใช้ซ้ำได้กับงานอื่น ๆ ในอนาคต",
        }

        backcasting_steps = [
            "1. นิยามหน้าตาของผลลัพธ์ที่สำเร็จแล้วให้ชัดเจน (Target State)",
            "2. ย้อนกลับมากำหนดจุดตรวจสำคัญ (Milestones) 2-3 จุด",
            "3. คัดแยกสิ่งที่ไม่จำเป็นออก เพื่อรักษาความเรียบง่ายของระบบ",
            "4. ลงมือทำส่วนแรกและรับ Feedback Loop ทันที",
        ]

        first_step = (
            f"เริ่มต้นด้วยการจัดเตรียมอินพุตที่จำเป็นของ '{clean_task}' "
            f"และร่างโครงสร้างคร่าว ๆ ใน {tools[0]}"
        )

        return WorkAnalysis(
            task=clean_task,
            domain=domain,
            first_principles=first_principles,
            scenarios=scenarios,
            recommended_tools=tools,
            backcasting_steps=backcasting_steps,
            first_concrete_step=first_step,
        )


def main() -> None:
    analyst = UniversalAnalyst()
    if len(sys.argv) >= 2:
        task = sys.argv[1]
        app_hint = sys.argv[2] if len(sys.argv) >= 3 else ""
        print(json.dumps(asdict(analyst.analyze(task, app_hint)), ensure_ascii=False, indent=2))
        return

    sample = analyst.analyze("วางแผนและสร้างระบบจัดการงานส่วนตัวอัตโนมัติ", "GitHub + Python")
    print(json.dumps(asdict(sample), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()