"""
이미지 전처리 모듈
설계서 3-3 참조

역할:
1. 이미지 리사이즈 (LLM에 보내기 전 가로 800px로 축소)
2. 상세페이지 긴 이미지 분할 (가로:세로 = 1:3 비율로 잘라서 여러 장으로)
"""

from pathlib import Path
from PIL import Image


# ─── 설정값 ───────────────────────────────────────────────
THUMBNAIL_MAX_WIDTH = 800       # 썸네일 리사이즈 목표 가로 px
DETAIL_MAX_WIDTH = 800          # 상세페이지 리사이즈 목표 가로 px
DETAIL_CROP_RATIO = 3           # 상세페이지 분할 비율 (가로:세로 = 1:3)
# ──────────────────────────────────────────────────────────


def resize_image(img: Image.Image, max_width: int) -> Image.Image:
    """
    이미지를 max_width 기준으로 비율 유지하며 리사이즈합니다.

    예시: 1200 x 1200 이미지 → max_width=800 → 800 x 800
         1200 x 600 이미지  → max_width=800 → 800 x 400
    """
    original_width, original_height = img.size

    # 이미 충분히 작으면 그대로 반환
    if original_width <= max_width:
        return img

    # 가로 기준으로 비율 계산
    ratio = max_width / original_width
    new_height = int(original_height * ratio)

    resized = img.resize((max_width, new_height), Image.LANCZOS)
    return resized


def split_detail_image(img: Image.Image, crop_ratio: int = DETAIL_CROP_RATIO) -> list[Image.Image]:
    """
    상세페이지 긴 이미지를 세로 기준으로 분할합니다.

    분할 기준: 가로 폭 * crop_ratio = 한 조각의 세로 높이
    예시: 가로 800px, crop_ratio=3 → 한 조각 높이 = 800*3 = 2400px

    마지막 조각은 남은 부분만큼만 잘립니다.
    """
    width, height = img.size
    slice_height = width * crop_ratio  # 한 조각의 세로 크기

    # 자를 필요 없으면 그대로 반환
    if height <= slice_height:
        return [img]

    slices = []
    top = 0

    while top < height:
        bottom = min(top + slice_height, height)
        cropped = img.crop((0, top, width, bottom))
        slices.append(cropped)
        top = bottom

    return slices


def process_thumbnail(image_path: str) -> Image.Image:
    """
    썸네일 이미지 전처리:
    - 리사이즈만 수행 (분할 없음)

    반환: PIL Image 객체 1개
    """
    img = Image.open(image_path).convert("RGB")
    img = resize_image(img, THUMBNAIL_MAX_WIDTH)
    return img


def process_detail_page(image_path: str) -> list[Image.Image]:
    """
    상세페이지 이미지 전처리:
    - 리사이즈 후 분할

    반환: PIL Image 객체 리스트 (분할된 조각들)
    """
    img = Image.open(image_path).convert("RGB")
    img = resize_image(img, DETAIL_MAX_WIDTH)
    slices = split_detail_image(img)
    return slices


# ─── 간단 테스트 ───────────────────────────────────────────
if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("사용법: python image_processor.py <이미지파일경로>")
        print("예시:   python image_processor.py my_image.jpg")
        sys.exit(1)

    path = sys.argv[1]
    print(f"\n[썸네일 처리 테스트]")
    thumb = process_thumbnail(path)
    print(f"  결과 크기: {thumb.size[0]} x {thumb.size[1]} px")

    print(f"\n[상세페이지 처리 테스트]")
    slices = process_detail_page(path)
    print(f"  분할 결과: {len(slices)}개 조각")
    for i, s in enumerate(slices):
        print(f"  조각 {i+1}: {s.size[0]} x {s.size[1]} px")
