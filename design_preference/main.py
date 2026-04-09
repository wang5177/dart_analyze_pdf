"""
디자인 선호도 모듈 - 메인 실행 파일
설계서 전체 파이프라인 참조

실행 흐름:
1. 플랫폼 선택 (쿠팡 / 네이버 / 자사몰)
2. 이미지 업로드 (A/B/C 세트)
3. 중복 판별
4. 이미지 전처리 (리사이즈 + 분할)
5. LLM 추출
"""

import os
import json
from image_processor import process_thumbnail, process_detail_page
from duplicate_checker import check_set_duplicates, format_report
from extractor import extract_thumbnail, extract_detail_sections, PLATFORMS


def run_pipeline(
    platform: str,
    sets: dict[str, dict],
    model: str = "gemini",
    api_key: str = "",
) -> dict:
    """
    전체 파이프라인 실행.

    sets 구조 예시:
    {
        "A": {
            "thumbnail": "path/to/a_thumb.jpg",
            "details": ["path/to/a_detail1.jpg", "path/to/a_detail2.jpg"]
        },
        "B": {
            "thumbnail": "path/to/b_thumb.jpg",
            "details": []
        }
    }

    반환: 세트별 추출 결과 딕셔너리
    """

    # ── 1단계: 중복 판별 ────────────────────────────────────
    print("\n[1단계] 중복 판별 중...")

    thumb_map = {}
    for set_name, set_data in sets.items():
        if set_data.get("thumbnail"):
            thumb_map[f"{set_name}-썸네일"] = set_data["thumbnail"]

    dup_results = check_set_duplicates(thumb_map)
    report = format_report(dup_results)
    print(report)

    if dup_results:
        print("\n⚠️  위 내용을 확인하고 계속 진행하려면 Enter를 누르세요.")
        input()

    # ── 2단계: 이미지 전처리 + LLM 추출 ────────────────────
    print("\n[2단계] 이미지 전처리 및 추출 중...")
    results = {}

    for set_name, set_data in sets.items():
        print(f"\n  세트 {set_name} 처리 중...")
        set_result = {}

        # 썸네일 처리
        thumb_path = set_data.get("thumbnail")
        if thumb_path:
            print(f"    썸네일 리사이즈 중...")
            thumb_img = process_thumbnail(thumb_path)

            print(f"    썸네일 LLM 추출 중...")
            thumb_json = extract_thumbnail(
                img=thumb_img,
                platform=platform,
                model=model,
                api_key=api_key,
            )
            set_result["thumbnail"] = thumb_json
            print(f"    완료: {list(thumb_json.keys())[:3]}... 등 {len(thumb_json)}개 항목")

        # 상세페이지 처리
        detail_paths = set_data.get("details", [])
        if detail_paths:
            all_slices = []
            for detail_path in detail_paths:
                print(f"    상세페이지 분할 중: {os.path.basename(detail_path)}")
                slices = process_detail_page(detail_path)
                all_slices.extend(slices)

            print(f"    총 {len(all_slices)}개 조각 추출 중...")
            detail_jsons = extract_detail_sections(
                imgs=all_slices,
                model=model,
                api_key=api_key,
            )
            set_result["details"] = detail_jsons

        results[set_name] = set_result

    return results


# ─── 테스트 실행 (API 키 없이 구조만 확인) ──────────────────
if __name__ == "__main__":
    print("=== 디자인 선호도 모듈 ===")
    print(f"지원 플랫폼: {PLATFORMS}")
    print("\n실제 실행하려면 API 키가 필요합니다.")
    print("예시 코드:")
    print("""
  from main import run_pipeline

  results = run_pipeline(
      platform="coupang",
      sets={
          "A": {
              "thumbnail": "images/a_thumb.jpg",
              "details": ["images/a_detail1.jpg"],
          }
      },
      model="gemini",
      api_key="YOUR_GEMINI_API_KEY",
  )

  import json
  print(json.dumps(results, ensure_ascii=False, indent=2))
  """)
