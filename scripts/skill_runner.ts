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
