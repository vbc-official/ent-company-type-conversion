#!/usr/bin/env python3
"""Python runner and input validator for ent-company-type-conversion."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "013",
  "slug": "ent-company-type-conversion",
  "title": "Chuyển đổi loại hình doanh nghiệp (TNHH sang Cổ phần và ngược lại)",
  "description": "Hướng dẫn quy trình chuyển đổi loại hình doanh nghiệp giữa Công ty TNHH 1TV, Công ty TNHH 2TV và Công ty Cổ phần (hoặc từ DNTN sang TNHH/CTCP), bảo đảm kế thừa liên tục mã số thuế, hợp đồng và nghĩa vụ thuế.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Loại hình hiện tại và loại hình đích",
      "detail": "Xác định rõ cặp chuyển đổi (TNHH 1TV <-> TNHH 2TV <-> Cổ phần, hoặc DNTN -> TNHH/CTCP)."
    },
    {
      "field": "Lý do và phương thức chuyển đổi",
      "detail": "Do chuyển nhượng vốn, tiếp nhận thành viên/cổ đông mới, hay chuyển đổi không thay đổi chủ sở hữu."
    },
    {
      "field": "Danh sách thành viên/cổ đông mới",
      "detail": "Thông tin pháp lý và tỷ lệ sở hữu vốn của tất cả các bên sau chuyển đổi."
    },
    {
      "field": "Tình trạng thuế và hóa đơn",
      "detail": "Mã số thuế hiện tại, tình trạng quyết toán thuế và hóa đơn điện tử đang sử dụng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định phương án chuyển đổi và cơ cấu quản trị mới",
      "actions": [
        "Lập phương án chuyển đổi (kết hợp nhận vốn góp mới hoặc chuyển nhượng vốn hiện hữu nếu có).",
        "Thiết kế lại cơ cấu tổ chức quản trị và Điều lệ mới phù hợp với loại hình doanh nghiệp đích."
      ]
    },
    {
      "stepTitle": "Thông qua Quyết định chuyển đổi và ký giao dịch vốn",
      "actions": [
        "Tổ chức họp và ban hành Quyết định chuyển đổi loại hình doanh nghiệp của Chủ sở hữu / HĐTV / ĐHĐCĐ.",
        "Hoàn tất Hợp đồng chuyển nhượng vốn (và kê khai thuế chuyển nhượng nếu phát sinh) hoặc biên bản góp vốn bổ sung."
      ]
    },
    {
      "stepTitle": "Soạn thảo và nộp hồ sơ đăng ký chuyển đổi",
      "actions": [
        "Chuẩn bị Giấy đề nghị đăng ký doanh nghiệp (theo loại hình mới), Điều lệ công ty mới, Danh sách thành viên/cổ đông mới và hồ sơ chuyển nhượng/góp vốn kèm theo.",
        "Nộp hồ sơ trực tuyến trong thời hạn luật định (10 ngày kể từ ngày hoàn thành chuyển đổi hoặc 15 ngày đối với trường hợp TNHH 2TV chỉ còn 1 thành viên)."
      ]
    },
    {
      "stepTitle": "Nhận Giấy chứng nhận ĐKDN mới và khắc lại con dấu",
      "actions": [
        "Nhận Giấy chứng nhận ĐKDN với mã số doanh nghiệp giữ nguyên và loại hình doanh nghiệp mới.",
        "Thực hiện khắc lại con dấu pháp nhân mới (vì tên loại hình trên con dấu đã thay đổi từ TNHH sang Cổ phần hoặc ngược lại)."
      ]
    },
    {
      "stepTitle": "Đồng bộ hóa đơn, ngân hàng, đối tác và kế toán",
      "actions": [
        "Cập nhật tên loại hình mới trên hóa đơn điện tử, chữ ký số, tài khoản ngân hàng, bảo hiểm xã hội và các giấy phép con.",
        "Thông báo kế thừa hợp đồng kinh tế, hợp đồng lao động với đối tác và người lao động (mã số thuế không đổi)."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc kế thừa toàn bộ: Công ty chuyển đổi đương nhiên kế thừa toàn bộ các quyền và lợi ích hợp pháp, chịu trách nhiệm về các khoản nợ, gồm cả nợ thuế, hợp đồng lao động và các nghĩa vụ khác của công ty được chuyển đổi.",
    "Thời hạn bắt buộc khi TNHH 2TV còn 1 thành viên hoặc CTCP còn dưới 3 cổ đông: Phải làm thủ tục chuyển đổi loại hình trong vòng 15 ngày kể từ ngày hoàn thành việc chuyển nhượng/giảm số lượng thành viên.",
    "Quy tắc quyết toán thuế: Trường hợp chuyển đổi loại hình có kế thừa toàn bộ nghĩa vụ thuế thì không bắt buộc quyết toán thuế trước khi chuyển đổi (trừ trường hợp chuyển đổi từ doanh nghiệp nhà nước hoặc doanh nghiệp có yếu tố đặc thù theo luật thuế)."
  ],
  "pitfalls": [
    "Nộp hồ sơ thay đổi thành viên nhưng quên tích chọn và nộp bộ biểu mẫu chuyển đổi loại hình khi số lượng thành viên giảm xuống 1 hoặc tăng lên thành Cổ phần.",
    "Quên khắc lại con dấu khi đổi từ 'Công ty TNHH' sang 'Công ty Cổ phần' (hoặc ngược lại), dẫn đến sử dụng dấu sai tên doanh nghiệp.",
    "Chưa thực hiện kê khai thuế chuyển nhượng vốn (20% hoặc 0,1%) trước khi nộp hồ sơ chuyển đổi có kèm chuyển nhượng."
  ],
  "checklist": [
    "Nghị quyết/Quyết định và Biên bản họp thông qua việc chuyển đổi loại hình doanh nghiệp.",
    "Giấy đề nghị đăng ký doanh nghiệp và Điều lệ công ty theo loại hình mới.",
    "Danh sách thành viên/cổ đông mới và hồ sơ giao dịch vốn (chuyển nhượng/góp thêm).",
    "Checklist đồng bộ con dấu, hóa đơn điện tử, chữ ký số, ngân hàng và giấy phép con."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
