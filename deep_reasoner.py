"""
deep_reasoner.py - กลไกคิดวิเคราะห์เชิงลึกสำหรับงานซับซ้อนสูง (Deep Reasoning Engine)
ส่วนหนึ่งของโปรเจกต์ vision-awakened-mind

หน้าที่หลัก:
- รองรับงานที่มีความซับซ้อนสูงและต้องใช้เหตุผลสูง (โค้ด, สถาปัตยกรรมระบบ, เอกสาร, กลยุทธ์, งานวิจัย)
- แตกปัญหาซับซ้อนเป็นองค์ประกอบย่อย (Hierarchical Decomposition)
- ตรวจสอบสมมติฐาน ข้อจำกัด และกรณีขอบเขต (Edge Cases & Risk Audit)
- วางลำดับเหตุและผล (Causal Chain) เพื่อหาทางออกที่รัดกุมที่สุด
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass, asdict
from typing import Dict, List


@dataclass
class ReasoningReport:
    """รายงานผลการวิเคราะห์เชิงลึกสำหรับงานซับซ้อน"""
    problem: str
    context_or_tool: str
    complexity_tier: str
    decomposition: List[str]
    causal_chain: List[str]
    assumptions_to_verify: List[str]
    edge_cases_and_risks: List[str]
    execution_blueprint: List[str]
    synthesis_principle: str


class DeepReasoner:
    """เครื่องมือช่วยคิดวิเคราะห์อย่างมีเหตุผล รอบคอบ และเป็นระบบ"""

    def __init__(self) -> None:
        self._high_complexity_markers = {
            "ระบบ", "สถาปัตยกรรม", "ซับซ้อน", "อัตโนมัติ", "ฐานข้อมูล", "ความปลอดภัย",
            "วางแผน", "วิจัย", "กฎหมาย", "การเงิน", "architecture", "system",
            "distributed", "security", "database", "algorithm", "pipeline", "strategy",
        }

    def _estimate_complexity(self, problem: str, context: str) -> str:
        combined = f"{problem} {context}".lower()
        hits = sum(1 for kw in self._high_complexity_markers if kw in combined)
        if hits >= 2 or len(problem) > 80:
            return "very_high"
        if hits == 1 or len(problem) > 35:
            return "high"
        return "moderate_structured"

    def analyze(self, problem: str, context_or_tool: str = "") -> ReasoningReport:
        """
        ถอดรหัสปัญหาซับซ้อนออกมาเป็นโครงสร้างเหตุผลที่ตรวจสอบได้จริง
        """
        clean_problem = problem.strip()
        clean_context = context_or_tool.strip() or "General / Multi-tool Environment"
        tier = self._estimate_complexity(clean_problem, clean_context)

        decomposition = [
            f"1. ขอบเขตและเป้าหมาย (Scope): นิยามผลลัพธ์สุดท้ายของ '{clean_problem}' ให้วัดผลได้",
            "2. ข้อมูลนำเข้าและข้อจำกัด (Inputs & Constraints): ระบุทรัพยากร เวลา ข้อมูล และเงื่อนไขที่มีอยู่จริง",
            "3. โครงสร้างแกนหลัก (Core Mechanism): ออกแบบกลไกการทำงานที่สั้น กระชับ และพึ่งพากันน้อยที่สุด",
            "4. การเชื่อมต่อและส่วนต่อประสาน (Interfaces): กำหนดรูปแบบการส่งต่อข้อมูลระหว่างขั้นตอนหรือโปรแกรม",
        ]

        causal_chain = [
            "สาเหตุ/อินพุต (Input Condition) -> ก่อให้เกิดสถานะกลาง (Intermediate State)",
            "สถานะกลาง -> ผ่านกติกาและการตรวจสอบเหตุผล (Validation Logic)",
            "ผลลัพธ์ (Output) -> ถูกนำไปใช้จริงและสร้าง Feedback Loop กลับมาปรับปรุงระบบ",
        ]

        assumptions = [
            f"เครื่องมือหรือบริบท '{clean_context}' รองรับรูปแบบข้อมูลและข้อกำหนดที่ตั้งไว้ครบถ้วน",
            "ข้อมูลนำเข้ามีความถูกต้องและครบพอที่จะไม่ทำให้การประมวลผลคลาดเคลื่อน",
            "ไม่มีข้อจำกัดแฝง (เช่น สิทธิ์การเข้าถึง, โควตา, หรือกฎระเบียบเฉพาะทาง) ที่ยังไม่ได้ตรวจสอบ",
        ]

        risks = [
            "ความซับซ้อนเกินจำเป็น (Over-engineering): ทำให้ดูแลรักษายากและเกิดจุดผิดพลาดได้ง่าย",
            "กรณีขอบเขต (Edge Cases): ข้อมูลว่าง, ข้อมูลผิดรูปแบบ, หรือเงื่อนไขที่ขัดแย้งกันเอง",
            "การพึ่งพาจุดเดียว (Single Point of Failure): หากขั้นตอนใดล้มเหลว ระบบทั้งหมดไม่ควรหยุดทำงานแบบไร้ร่องรอย",
        ]

        blueprint = [
            "ขั้นที่ 1: ร่างโครงสร้างหลัก (Skeleton / Outline) แล้วตรวจสอบความสอดคล้องของตรรกะก่อนลงรายละเอียด",
            "ขั้นที่ 2: พัฒนาและทดสอบทีละส่วนย่อย (Modular Verification) จากจุดที่เสี่ยงที่สุดก่อน",
            "ขั้นที่ 3: ทดสอบกรณีผิดปกติ (Stress / Edge-Case Test) และเตรียมแผนสำรองเมื่อเกิดข้อผิดพลาด",
            "ขั้นที่ 4: สรุปและจัดทำเอกสารกำกับ (Documentation) เพื่อให้กลับมาอ่านหรือต่อยอดได้ในอนาคต",
        ]

        synthesis = (
            "ความชัดเจนเกิดจากการแยกสิ่งที่ซับซ้อนออกเป็นเหตุปัจจัยย่อยที่ตรวจสอบได้ทีละข้อ "
            "และลงมือทำด้วยความสงบและรอบคอบ"
        )

        return ReasoningReport(
            problem=clean_problem,
            context_or_tool=clean_context,
            complexity_tier=tier,
            decomposition=decomposition,
            causal_chain=causal_chain,
            assumptions_to_verify=assumptions,
            edge_cases_and_risks=risks,
            execution_blueprint=blueprint,
            synthesis_principle=synthesis,
        )


def main() -> None:
    reasoner = DeepReasoner()
    if len(sys.argv) >= 2:
        problem = sys.argv[1]
        context = sys.argv[2] if len(sys.argv) >= 3 else ""
        print(json.dumps(asdict(reasoner.analyze(problem, context)), ensure_ascii=False, indent=2))
        return

    sample = reasoner.analyze(
        "ออกแบบสถาปัตยกรรมระบบจัดการเอกสารและฐานความรู้แบบอัตโนมัติที่ตรวจสอบความถูกต้องได้",
        "Python + Node.js + GitHub",
    )
    print(json.dumps(asdict(sample), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()