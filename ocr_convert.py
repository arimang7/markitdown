import os
import sys
import warnings
import fitz  # PyMuPDF

# ffmpeg 관련 pydub RuntimeWarning 무시 설정 (오디오 처리가 필요 없는 경우 안전함)
warnings.filterwarnings("ignore", category=RuntimeWarning, module="pydub")

# Windows 터미널에서 한국어/특수기호(Unicode) 출력 시 발생하는 cp949 인코딩 에러 방지
sys.stdout.reconfigure(encoding='utf-8')

from dotenv import load_dotenv
from markitdown import MarkItDown
from openai import OpenAI

# Load variables from .env
load_dotenv()

if len(sys.argv) < 2:
    print("사용법: python ocr_convert.py <변환할_파일_경로> [저장할_결과_파일명]")
    print("예시: python ocr_convert.py example.jpg")
    print("예시: python ocr_convert.py example.jpg output.md")
    sys.exit(1)

target_file = sys.argv[1]
output_file = sys.argv[2] if len(sys.argv) >= 3 else None

raw_base_url = os.environ.get("GEMINI_BASE_URL", "")
# OpenAI 호환 클라이언트에 맞도록 잘못된 base_url 자동 수정
fixed_base_url = raw_base_url.replace("/v1beta/models", "/v1beta/openai/") if "/models" in raw_base_url else raw_base_url

# Initialize OpenAI client with Gemini Base URL and API Key
client = OpenAI(
    api_key=os.environ.get("GEMINI_API_KEY"),
    base_url=fixed_base_url
)

gemini_model = os.environ.get("GEMINI_MODEL", "").strip('"')

prompt_text = (
    "Extract all textual content from the document and format it in Markdown. "
    "Crucially, if you encounter any flowcharts, diagrams, or visual structures, "
    "you MUST translate them into standard Mermaid.js syntax inside a ```mermaid code block. "
    "Ensure the flowchart logic and text are preserved perfectly.\n"
    "CRITICAL MERMAID SYNTAX RULES: \n"
    "1. Do not use empty square brackets for subgraphs (e.g., AVOID `subgraph Name [ ]`). Just use `subgraph Name`.\n"
    "2. Node labels MUST be enclosed in double quotes if they contain spaces or special characters (e.g., `A[\"Text with (parentheses)\"]`).\n"
    "3. NEVER use escaped double quotes (\\\") inside node labels. If you need quotes inside a label, use single quotes (') instead."
)

md = MarkItDown(llm_client=client, llm_model=gemini_model, llm_prompt=prompt_text)

try:
    content = ""
    # PDF일 경우 텍스트 번역뿐만 아니라 다이어그램의 완벽한 비전 OCR 인식을 위해 이미지로 변환 후 처리
    if target_file.lower().endswith('.pdf'):
        print("PDF 문서를 이미지로 렌더링하여 정밀 비전 분석을 시작합니다... (시간이 다소 소요될 수 있습니다)")
        doc = fitz.open(target_file)
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            pix = page.get_pixmap(dpi=150) # 가독성 좋은 해상도
            temp_image_path = f"temp_page_{page_num}.png"
            pix.save(temp_image_path)
            
            print(f"[{page_num + 1}/{len(doc)}] 페이지 분석 중...")
            page_result = md.convert(temp_image_path)
            content += f"\n\n<!-- PAGE {page_num + 1} -->\n\n" + page_result.text_content
            
            # 임시 이미지 정리
            if os.path.exists(temp_image_path):
                os.remove(temp_image_path)
        doc.close()
    else:
        result = md.convert(target_file)
        content = result.text_content
    
    if output_file:
        # 직접 파이썬 내부에서 utf-8 인코딩으로 파일에 쓰기 (한글 깨짐 완벽 방지)
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"변환 완료! 결과가 {output_file} 에 저장되었습니다.")
    else:
        # 출력 파일이 안주어졌을 경우 터미널에 표시
        print(content)
except Exception as e:
    # 에러 출력은 stderr 로 보냅니다 (리다이렉션 시 파일에 에러 메시지가 섞이지 않도록)
    sys.stderr.reconfigure(encoding='utf-8')
    print(f"파일 변환 중 오류가 발생했습니다: {e}", file=sys.stderr)