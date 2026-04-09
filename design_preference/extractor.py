"""
LLM 이미지 디자인 요소 추출 모듈
설계서 5번, 8번 참조

역할:
- 이미지를 LLM에 보내서 디자인 JSON을 추출
- 현재는 Gemini 기준으로 먼저 구현 (8-1 테스트 대상 모델 중 하나)
- 나중에 Claude, GPT, Grok 추가 예정

플랫폼별 추출 항목:
- 쿠팡 썸네일: 5-1 항목
- 네이버 썸네일: 5-1 + 5-2 항목
- 자사몰 썸네일: 5-1 + 5-2 + 5-3 항목
- 상세페이지: 5-4 항목 (플랫폼 공통)
"""

import base64
import json
import io
from PIL import Image


# ─── 플랫폼 상수 ────────────────────────────────────────────
PLATFORM_COUPANG = "coupang"
PLATFORM_NAVER = "naver"
PLATFORM_OWN = "own"

PLATFORMS = [PLATFORM_COUPANG, PLATFORM_NAVER, PLATFORM_OWN]
# ──────────────────────────────────────────────────────────


def image_to_base64(img: Image.Image) -> str:
    """
    PIL Image를 base64 문자열로 변환합니다.
    LLM API에 이미지를 보낼 때 이 형식이 필요합니다.
    """
    buffer = io.BytesIO()
    img.save(buffer, format="JPEG", quality=90)
    buffer.seek(0)
    return base64.b64encode(buffer.read()).decode("utf-8")


# ─── 플랫폼별 추출 프롬프트 ────────────────────────────────

def build_thumbnail_prompt(platform: str) -> str:
    """
    플랫폼에 맞는 썸네일 추출 프롬프트를 반환합니다.
    설계서 5-1, 5-2, 5-3 기반.

    프롬프트는 JSON 추출 테스트 후 수정될 예정입니다.
    """
    # 쿠팡 기본 항목 (5-1)
    coupang_items = """
- product_occupancy: 제품이 화면에서 차지하는 비율 (예: "90%", "70%")
- product_clarity: 제품이 뭔지 바로 인식되는 정도 (high / medium / low)
- subject_type: 패키지째 촬영 / 제품 본체만 / 둘 다 (package / product / both)
- shooting_angle: 정면 / 측면 / 45도 / 탑뷰 / 기타 (front / side / quarter / top / other)
- lighting: 소프트 / 하드 / 자연광 / 스튜디오 (soft / hard / natural / studio)
- photo_quality: 전문촬영 / 보통 / 아마추어 (professional / normal / amateur)
- product_color_tone: 제품 자체 컬러 톤 (예: "warm_red", "cool_blue", "neutral_white")
- composition: 단품 / 세트구성 보여줌 / 구성품 나열 (single / set / components)
"""

    # 네이버 추가 항목 (5-2)
    naver_items = """
- model_present: 모델 착용 여부 (true / false)
- model_style: 전신 / 반신 / 손만 / 실루엣 / 없음 (full / half / hands / silhouette / none)
- logo_present: 로고/브랜드 표기 여부 (true / false)
- logo_position: 좌상단 / 우상단 / 하단 / 기타 / 없음 (top_left / top_right / bottom / other / none)
- logo_size: 크게 / 작게 / 없음 (large / small / none)
"""

    # 자사몰 추가 항목 (5-3)
    own_items = """
- background_type: 단색 / 그라데이션 / 실사배경 / 패턴 (solid / gradient / photo / pattern)
- background_color: 배경 색상 hex코드 (예: "#FFFFFF")
- color_contrast: 강한 대비 / 부드러운 대비 / 무채색 중심 (strong / soft / achromatic)
- saturation: 고채도 / 중채도 / 저채도 (high / medium / low)
- brightness: 밝은 / 중간 / 어두운 (bright / medium / dark)
- layout_alignment: 중앙정렬 / 좌정렬 / 비대칭 / 자유배치 (center / left / asymmetric / free)
- info_density: 높음 / 중간 / 낮음 (high / medium / low)
- text_present: 텍스트 유무 (true / false)
- font_style: 세리프 / 산세리프 / 손글씨 / 장식체 / 없음 (serif / sans_serif / handwriting / decorative / none)
- font_weight: 볼드 / 미디엄 / 라이트 / 없음 (bold / medium / light / none)
- text_amount: 많음 / 보통 / 적음 / 없음 (high / medium / low / none)
- text_hierarchy: 명확한 위계 / 평면적 / 없음 (clear / flat / none)
- price_display: 크게 강조 / 작게 표시 / 없음 (prominent / small / none)
- discount_badge: 있음 / 없음 (true / false)
- review_display: 있음 / 없음 (true / false)
- certification_mark: 있음 / 없음 (true / false)
- key_copy: 이미지에서 추출된 핵심 소구 문구 (텍스트 그대로, 없으면 null)
- mood: 고급 / 캐주얼 / 트렌디 / 미니멀 / 화려 / 클래식 (luxury / casual / trendy / minimal / vibrant / classic)
- emotional_temperature: 따뜻함 / 차가움 / 중립 (warm / cool / neutral)
- energy: 정적 / 동적 (static / dynamic)
- info_priority: 가격우선 / 제품우선 / 혜택우선 / 브랜드우선 (price / product / benefit / brand)
"""

    # 플랫폼에 따라 항목 조합
    if platform == PLATFORM_COUPANG:
        items = coupang_items
    elif platform == PLATFORM_NAVER:
        items = coupang_items + naver_items
    else:  # own
        items = coupang_items + naver_items + own_items

    prompt = f"""아래 이커머스 썸네일 이미지를 분석하여 디자인 요소를 JSON으로 추출하세요.

추출 항목:
{items}

출력 규칙:
1. 반드시 유효한 JSON만 출력하세요. 설명 텍스트 없이 JSON만.
2. 판단이 어려운 항목은 null로 처리하세요.
3. 모든 항목을 빠짐없이 포함하세요.

JSON 형식:
{{
  "항목명": "값",
  ...
}}
"""
    return prompt


def build_detail_prompt(section_index: int, total_sections: int) -> str:
    """
    상세페이지 섹션 추출 프롬프트를 반환합니다.
    설계서 5-4 기반.

    section_index: 현재 섹션 번호 (1부터 시작)
    total_sections: 전체 섹션 수
    """
    prompt = f"""아래 이커머스 상세페이지 이미지(전체 {total_sections}개 중 {section_index}번째)를 분석하세요.

추출 항목:
- section_type: 섹션 유형 (hero / spec / usage_scene / review / ingredient / cta / mood_image / other)
- section_order: {section_index} (고정값)
- appeal_type: 소구 유형 (price / emotional / functional / scarcity / social_proof / safety)
- background_type: 단색 / 그라데이션 / 실사배경 / 패턴 (solid / gradient / photo / pattern)
- background_color: 배경 색상 hex코드 (예: "#FFFFFF")
- color_contrast: 강한 대비 / 부드러운 대비 / 무채색 중심 (strong / soft / achromatic)
- saturation: 고채도 / 중채도 / 저채도 (high / medium / low)
- brightness: 밝은 / 중간 / 어두운 (bright / medium / dark)
- layout_alignment: 중앙정렬 / 좌정렬 / 비대칭 / 자유배치 (center / left / asymmetric / free)
- info_density: 높음 / 중간 / 낮음 (high / medium / low)
- text_present: 텍스트 유무 (true / false)
- font_style: 세리프 / 산세리프 / 손글씨 / 장식체 / 없음 (serif / sans_serif / handwriting / decorative / none)
- font_weight: 볼드 / 미디엄 / 라이트 / 없음 (bold / medium / light / none)
- mood: 고급 / 캐주얼 / 트렌디 / 미니멀 / 화려 / 클래식 (luxury / casual / trendy / minimal / vibrant / classic)
- emotional_temperature: 따뜻함 / 차가움 / 중립 (warm / cool / neutral)
- key_copy: 이미지에서 추출된 핵심 소구 문구 (텍스트 그대로, 없으면 null)

출력 규칙:
1. 반드시 유효한 JSON만 출력하세요.
2. 판단이 어려운 항목은 null로 처리하세요.
"""
    return prompt


# ─── Gemini 추출기 ──────────────────────────────────────────

def extract_with_gemini(img: Image.Image, prompt: str, api_key: str) -> dict:
    """
    Gemini API로 이미지에서 디자인 요소를 추출합니다.

    반환: 파싱된 JSON 딕셔너리
    실패 시: {"error": "에러 메시지"} 반환
    """
    try:
        import google.generativeai as genai

        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")

        # PIL Image를 직접 전달 (Gemini SDK가 지원)
        response = model.generate_content([prompt, img])
        raw_text = response.text.strip()

        # ```json ... ``` 블록이 있으면 제거
        if raw_text.startswith("```"):
            lines = raw_text.split("\n")
            raw_text = "\n".join(lines[1:-1])

        return json.loads(raw_text)

    except json.JSONDecodeError as e:
        return {"error": f"JSON 파싱 실패: {e}", "raw": raw_text}
    except Exception as e:
        return {"error": str(e)}


# ─── 통합 추출 함수 ─────────────────────────────────────────

def extract_thumbnail(
    img: Image.Image,
    platform: str,
    model: str = "gemini",
    api_key: str = "",
) -> dict:
    """
    썸네일 이미지에서 디자인 요소를 추출합니다.

    platform: "coupang" / "naver" / "own"
    model: "gemini" / "claude" / "gpt" / "grok" (현재는 gemini만 구현)
    """
    if platform not in PLATFORMS:
        raise ValueError(f"지원하지 않는 플랫폼: {platform}. 가능한 값: {PLATFORMS}")

    prompt = build_thumbnail_prompt(platform)

    if model == "gemini":
        return extract_with_gemini(img, prompt, api_key)
    else:
        # TODO: Claude, GPT, Grok 추가 예정 (8번 테스트 후)
        raise NotImplementedError(f"아직 구현되지 않은 모델: {model}")


def extract_detail_sections(
    imgs: list[Image.Image],
    model: str = "gemini",
    api_key: str = "",
) -> list[dict]:
    """
    상세페이지 이미지 조각들에서 섹션별 디자인 요소를 추출합니다.

    imgs: 분할된 이미지 리스트 (image_processor.process_detail_page 결과)
    반환: 섹션별 JSON 딕셔너리 리스트
    """
    total = len(imgs)
    results = []

    for i, img in enumerate(imgs):
        prompt = build_detail_prompt(section_index=i + 1, total_sections=total)

        if model == "gemini":
            result = extract_with_gemini(img, prompt, api_key)
        else:
            raise NotImplementedError(f"아직 구현되지 않은 모델: {model}")

        results.append(result)

    return results
