#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="013"
SKILL_SLUG="ent-company-type-conversion"
REPO_URL="https://github.com/vbc-official/ent-company-type-conversion.git"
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
  printf '  - %s: %s\n' "Loại hình hiện tại và loại hình đích" "Xác định rõ cặp chuyển đổi (TNHH 1TV <-> TNHH 2TV <-> Cổ phần, hoặc DNTN -> TNHH/CTCP)."
  printf '  - %s: %s\n' "Lý do và phương thức chuyển đổi" "Do chuyển nhượng vốn, tiếp nhận thành viên/cổ đông mới, hay chuyển đổi không thay đổi chủ sở hữu."
  printf '  - %s: %s\n' "Danh sách thành viên/cổ đông mới" "Thông tin pháp lý và tỷ lệ sở hữu vốn của tất cả các bên sau chuyển đổi."
  printf '  - %s: %s\n' "Tình trạng thuế và hóa đơn" "Mã số thuế hiện tại, tình trạng quyết toán thuế và hóa đơn điện tử đang sử dụng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Nghị quyết/Quyết định và Biên bản họp thông qua việc chuyển đổi loại hình doanh nghiệp."
  printf '%s\n' "2. [ ] Giấy đề nghị đăng ký doanh nghiệp và Điều lệ công ty theo loại hình mới."
  printf '%s\n' "3. [ ] Danh sách thành viên/cổ đông mới và hồ sơ giao dịch vốn (chuyển nhượng/góp thêm)."
  printf '%s\n' "4. [ ] Checklist đồng bộ con dấu, hóa đơn điện tử, chữ ký số, ngân hàng và giấy phép con."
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
