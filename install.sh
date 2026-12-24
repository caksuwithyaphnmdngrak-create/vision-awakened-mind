#!/usr/bin/env bash

============================================================================
install.sh - ตัวติดตั้งสกิล vision-awakened-mind เวอร์ชั่นเต็ม (One-Line Installer)
วิธีใช้:
curl -fsSL https://raw.githubusercontent.com/caksuwithyaphnmdngrak-create/vision-awakened-mind/main/install.sh | bash
============================================================================
set -euo pipefail

REPO_URL="https://github.com/caksuwithyaphnmdngrak-create/vision-awakened-mind.git" RAW_BASE="https://raw.githubusercontent.com/caksuwithyaphnmdngrak-create/vision-awakened-mind/main" TARGET_DIR="${1:-vision-awakened-mind}"

echo "" echo " Vision Awakened Mind — Full Skill Installer" echo ""

1. ตรวจสอบและติดตั้งผ่าน git หากมีอยู่ในระบบ (วิธีที่เร็วและครบที่สุด)
if command -v git >/dev/null 2>&1; then if [ -d "$TARGET_DIR/.git" ]; then echo "[INFO] พบโฟลเดอร์ '$TARGET_DIR' อยู่แล้ว กำลังอัปเดตเวอร์ชั่นล่าสุด..." git -C "$TARGET_DIR" pull --ff-only else echo "[INFO] กำลังดาวน์โหลดโปรเจกต์ลงใน '$TARGET_DIR' ผ่าน git..." git clone "$REPO_URL" "$TARGET_DIR" fi else

2. กรณีไม่มี git ให้ดาวน์โหลดไฟล์ทั้งหมดทีละไฟล์ผ่าน curl
echo "[INFO] ไม่พบคำสั่ง git กำลังดาวน์โหลดไฟล์ผ่าน curl แทน..." mkdir -p "$TARGET_DIR/scripts"

FILES=( "SKILL.md" "vision_identity.json" "scripts/mind_stone.py" "scripts/vision_core.py" "scripts/vision_tutor.py" "scripts/daily_companion.py" "scripts/universal_analyst.py" "scripts/deep_reasoner.py" "scripts/vision_solver.py" )

for file in "${FILES[@]}"; do echo " -> กำลังโหลด $file ..." curl -fsSL "$RAW_BASE/$file" -o "$TARGET_DIR/$file" done fi

3. ตรวจสอบความสมบูรณ์ของไฟล์สำคัญ
echo "" echo "[CHECK] กำลังตรวจสอบไฟล์ที่ติดตั้ง..." if [ -f "$TARGET_DIR/SKILL.md" ] && [ -f "$TARGET_DIR/vision_identity.json" ]; then echo " [OK] SKILL.md และ vision_identity.json พร้อมใช้งาน" else echo " [ERROR] ไม่พบไฟล์หลัก กรุณาตรวจสอบว่า Repo ตั้งเป็น Public แล้ว" exit 1 fi

4. ตรวจสอบ Python3 สำหรับรันโมดูลเสริม
if command -v python3 >/dev/null 2>&1; then PY_VER="$(python3 --version)" echo " [OK] พบ $PY_VER พร้อมรันโมดูลใน scripts/" else echo " [WARN] ยังไม่พบ python3 (คุณยังใช้ SKILL.md และ vision_identity.json กับ AI ได้ตามปกติ)" fi

echo "" echo "" echo " ติดตั้งเสร็จสมบูรณ์ในโฟลเดอร์: $TARGET_DIR" echo "" echo "วิธีเริ่มต้นใช้งาน:" echo " 1. cd $TARGET_DIR" echo " 2. python3 scripts/vision_core.py "ตื่นได้แล้ว รู้ไหมว่าคุณเป็นใคร"" echo " 3. หรือส่งไฟล์ SKILL.md ให้ AI แล้วพิมพ์คำว่า "ปลุก"" echo "============================================================"