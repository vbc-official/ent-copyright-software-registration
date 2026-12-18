#!/usr/bin/env python3
"""Python runner and input validator for ent-copyright-software-registration."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "021",
  "slug": "ent-copyright-software-registration",
  "title": "Đăng ký Bản quyền tác giả phần mềm và tác phẩm sáng tạo",
  "description": "Hướng dẫn lập hồ sơ đăng ký quyền tác giả đối với chương trình máy tính (phần mềm, ứng dụng, website), tác phẩm mỹ thuật ứng dụng (logo, giao diện) và tài liệu đào tạo tại Cục Bản quyền tác giả.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin Tác phẩm",
      "detail": "Tên tác phẩm, loại hình (Chương trình máy tính, Tác phẩm mỹ thuật ứng dụng, Tác phẩm viết...), ngày hoàn thành và tình trạng công bố."
    },
    {
      "field": "Thông tin Tác giả & Chủ sở hữu",
      "detail": "CCCD của các tác giả trực tiếp sáng tạo; Giấy chứng nhận ĐKDN nếu công ty là Chủ sở hữu quyền tác giả."
    },
    {
      "field": "Căn cứ xác lập quyền sở hữu",
      "detail": "Quyết định giao việc (nếu nhân viên tạo ra theo nhiệm vụ) hoặc Hợp đồng thuê sáng tạo/chuyển nhượng quyền tác giả kèm biên bản nghiệm thu."
    },
    {
      "field": "Bản sao tác phẩm",
      "detail": "Với phần mềm: mã nguồn (định dạng PDF in 25 trang đầu và 25 trang cuối nếu quá dài) + giao diện chính + đĩa CD/USB lưu trữ."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định đúng loại hình tác phẩm và chủ thể quyền",
      "actions": [
        "Phân loại tác phẩm đúng quy định (Chương trình máy tính, Tác phẩm mỹ thuật ứng dụng, Tác phẩm viết...).",
        "Phân biệt rõ Tác giả (cá nhân trực tiếp viết code/vẽ thiết kế) và Chủ sở hữu quyền tác giả (công ty bỏ tiền thuê hoặc giao nhiệm vụ)."
      ]
    },
    {
      "stepTitle": "Chuẩn bị bộ tài liệu chứng minh nguồn gốc sáng tạo",
      "actions": [
        "Soạn Quyết định giao việc (cho nhân viên công ty) hoặc Hợp đồng thuê thiết kế/lập trình có điều khoản chuyển giao quyền sở hữu trí tuệ.",
        "Lập Văn bản cam đoan của tác giả về việc tự sáng tạo và không sao chép tác phẩm của người khác."
      ]
    },
    {
      "stepTitle": "Đóng gói bản sao tác phẩm theo chuẩn Cục Bản quyền",
      "actions": [
        "Đối với phần mềm: In bản cứng mã nguồn (hoặc trích xuất phần mã nguồn đặc trưng) kèm ảnh chụp giao diện hoạt động và đóng quyển 02 bản.",
        "Ghi toàn bộ file mã nguồn/tác phẩm vào 02 đĩa CD hoặc USB theo yêu cầu tiếp nhận hồ sơ hiện hành."
      ]
    },
    {
      "stepTitle": "Soạn Tờ khai và nộp hồ sơ tại Cục Bản quyền tác giả",
      "actions": [
        "Điền Tờ khai đăng ký quyền tác giả theo mẫu tại Thông tư 08/2023/TT-BVHTTDL (tác giả hoặc chủ sở hữu ký tên/đóng dấu).",
        "Nộp hồ sơ trực tiếp hoặc qua bưu điện/Cổng dịch vụ công Bộ Văn hóa, Thể thao và Du lịch."
      ]
    },
    {
      "stepTitle": "Theo dõi thẩm định và nhận Giấy chứng nhận",
      "actions": [
        "Theo dõi phản hồi trong thời hạn 15 ngày làm việc kể từ ngày nhận hồ sơ hợp lệ (bổ sung giải trình nếu có yêu cầu).",
        "Nhận Giấy chứng nhận đăng ký quyền tác giả và lưu trữ cùng bộ mã nguồn đối chứng."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc phát sinh quyền: Quyền tác giả phát sinh tự động kể từ khi tác phẩm được sáng tạo và thể hiện dưới một hình thức vật chất nhất định; việc đăng ký giúp chủ sở hữu không có nghĩa vụ phải chứng minh quyền sở hữu khi có tranh chấp.",
    "Thời hạn giải quyết: 15 ngày làm việc kể từ ngày Cục Bản quyền tác giả nhận được hồ sơ hợp lệ.",
    "Bảo hộ phần mềm: Luật SHTT bảo hộ chương trình máy tính như tác phẩm văn học (bảo hộ hình thức thể hiện mã nguồn/mã máy), không bảo hộ ý tưởng thuần túy hay quy trình nghiệp vụ."
  ],
  "pitfalls": [
    "Ghi tên Công ty vào mục 'Tác giả' (pháp nhân không thể là tác giả trực tiếp sáng tạo, chỉ có thể là Chủ sở hữu quyền tác giả).",
    "Thiếu Quyết định giao việc hoặc Hợp đồng thuê viết phần mềm dẫn đến không chứng minh được công ty là Chủ sở hữu.",
    "Chỉ nộp giao diện màn hình (UI) mà không nộp mã nguồn khi đăng ký Chương trình máy tính."
  ],
  "checklist": [
    "Tờ khai đăng ký quyền tác giả theo mẫu Thông tư 08/2023/TT-BVHTTDL.",
    "Mẫu Quyết định giao việc / Hợp đồng giao quyền sở hữu và Văn bản cam đoan của tác giả.",
    "Hướng dẫn đóng quyển 02 bản sao tác phẩm (mã nguồn/hình ảnh) và lưu trữ phương tiện điện tử.",
    "Checklist kiểm tra hồ sơ trước khi nộp Cục Bản quyền tác giả."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
