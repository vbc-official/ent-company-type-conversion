import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
