#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="021"
SKILL_SLUG="ent-copyright-software-registration"
REPO_URL="https://github.com/vbc-official/ent-copyright-software-registration.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin Tác phẩm" "Tên tác phẩm, loại hình (Chương trình máy tính, Tác phẩm mỹ thuật ứng dụng, Tác phẩm viết...), ngày hoàn thành và tình trạng công bố."
  printf '  - %s: %s\n' "Thông tin Tác giả & Chủ sở hữu" "CCCD của các tác giả trực tiếp sáng tạo; Giấy chứng nhận ĐKDN nếu công ty là Chủ sở hữu quyền tác giả."
  printf '  - %s: %s\n' "Căn cứ xác lập quyền sở hữu" "Quyết định giao việc (nếu nhân viên tạo ra theo nhiệm vụ) hoặc Hợp đồng thuê sáng tạo/chuyển nhượng quyền tác giả kèm biên bản nghiệm thu."
  printf '  - %s: %s\n' "Bản sao tác phẩm" "Với phần mềm: mã nguồn (định dạng PDF in 25 trang đầu và 25 trang cuối nếu quá dài) + giao diện chính + đĩa CD/USB lưu trữ."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Tờ khai đăng ký quyền tác giả theo mẫu Thông tư 08/2023/TT-BVHTTDL."
  printf '%s\n' "2. [ ] Mẫu Quyết định giao việc / Hợp đồng giao quyền sở hữu và Văn bản cam đoan của tác giả."
  printf '%s\n' "3. [ ] Hướng dẫn đóng quyển 02 bản sao tác phẩm (mã nguồn/hình ảnh) và lưu trữ phương tiện điện tử."
  printf '%s\n' "4. [ ] Checklist kiểm tra hồ sơ trước khi nộp Cục Bản quyền tác giả."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
