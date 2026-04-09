"""
이미지 중복 판별 모듈
설계서 4번 참조

역할:
- pHash(인지 해시) 기반으로 이미지 유사도 계산
- LLM 토큰 사용 없음, 순수 룰베이스 처리
- 유사도 98% 이상 → 동일, 90~98% → 확인 필요, 90% 미만 → 별개

pHash란?
  이미지를 작은 흑백 버전으로 줄인 뒤 "비트 지문"을 만듦.
  두 지문이 얼마나 다른지(해밍 거리)로 유사도를 계산함.
  픽셀이 조금 달라도 같은 사진은 비슷한 해시가 나옴.
"""

import imagehash
from PIL import Image
from dataclasses import dataclass
from enum import Enum


# ─── 유사도 임계값 (설계서 4-2) ───────────────────────────
IDENTICAL_THRESHOLD = 98    # 98% 이상 → 동일 이미지
SIMILAR_THRESHOLD = 90      # 90~98% → 유사 (시안 가능성)
# ──────────────────────────────────────────────────────────

# pHash 해시 크기: 숫자가 클수록 정밀하지만 느림. 8이 표준.
HASH_SIZE = 8
MAX_HASH_DISTANCE = HASH_SIZE * HASH_SIZE  # 최대 해밍 거리 (64)


class SimilarityLevel(Enum):
    """유사도 판정 결과"""
    IDENTICAL = "identical"     # 동일 이미지 (캡처 중복, 실수)
    SIMILAR = "similar"         # 유사 이미지 (시안 비교 가능성)
    DIFFERENT = "different"     # 별개 이미지


@dataclass
class DuplicateResult:
    """두 이미지 비교 결과"""
    image_a: str            # 이미지 A 경로 또는 이름
    image_b: str            # 이미지 B 경로 또는 이름
    similarity: float       # 유사도 0.0 ~ 1.0 (1.0 = 완전 동일)
    similarity_pct: float   # 유사도 백분율 (0 ~ 100)
    level: SimilarityLevel  # 판정 결과


def compute_hash(image_path: str) -> imagehash.ImageHash:
    """이미지 파일로부터 pHash를 계산합니다."""
    img = Image.open(image_path).convert("RGB")
    return imagehash.phash(img, hash_size=HASH_SIZE)


def compute_similarity(hash_a: imagehash.ImageHash, hash_b: imagehash.ImageHash) -> float:
    """
    두 해시의 유사도를 0.0 ~ 1.0 사이 값으로 반환합니다.

    해밍 거리(hamming_distance): 두 해시에서 다른 비트 수
    거리가 0 → 완전 동일 → 유사도 1.0
    거리가 MAX → 완전 다름 → 유사도 0.0
    """
    distance = hash_a - hash_b  # imagehash의 빼기 연산 = 해밍 거리
    similarity = 1.0 - (distance / MAX_HASH_DISTANCE)
    return round(max(0.0, min(1.0, similarity)), 4)


def classify_similarity(similarity: float) -> SimilarityLevel:
    """유사도 수치를 판정 결과로 변환합니다."""
    pct = similarity * 100
    if pct >= IDENTICAL_THRESHOLD:
        return SimilarityLevel.IDENTICAL
    elif pct >= SIMILAR_THRESHOLD:
        return SimilarityLevel.SIMILAR
    else:
        return SimilarityLevel.DIFFERENT


def compare_images(path_a: str, name_a: str, path_b: str, name_b: str) -> DuplicateResult:
    """두 이미지를 비교하여 DuplicateResult를 반환합니다."""
    hash_a = compute_hash(path_a)
    hash_b = compute_hash(path_b)
    similarity = compute_similarity(hash_a, hash_b)
    level = classify_similarity(similarity)

    return DuplicateResult(
        image_a=name_a,
        image_b=name_b,
        similarity=similarity,
        similarity_pct=round(similarity * 100, 1),
        level=level,
    )


def check_set_duplicates(image_map: dict[str, str]) -> list[DuplicateResult]:
    """
    여러 이미지를 한 번에 비교합니다.

    image_map: {"이름": "파일경로"} 형태의 딕셔너리
    예시: {"A-썸네일": "a_thumb.jpg", "B-썸네일": "b_thumb.jpg"}

    반환: 모든 쌍의 비교 결과 리스트 (동일/유사한 것만 포함)
    """
    names = list(image_map.keys())
    paths = list(image_map.values())
    results = []

    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            result = compare_images(
                path_a=paths[i], name_a=names[i],
                path_b=paths[j], name_b=names[j],
            )
            # 별개 이미지는 리포트에서 제외 (이상 있는 것만 보여줌)
            if result.level != SimilarityLevel.DIFFERENT:
                results.append(result)

    return results


def format_report(results: list[DuplicateResult]) -> str:
    """
    설계서 4-3 형식으로 리포트 문자열을 만듭니다.

    이상 없으면 "확인 사항 없음" 반환.
    """
    if not results:
        return "업로드 완료. 중복/유사 이미지 없음."

    lines = ["업로드 완료. 확인 사항이 있습니다."]
    for r in results:
        if r.level == SimilarityLevel.IDENTICAL:
            lines.append(
                f"  - {r.image_a}와 {r.image_b}: 유사도 {r.similarity_pct}% → 캡처 중복으로 보입니다."
            )
        elif r.level == SimilarityLevel.SIMILAR:
            lines.append(
                f"  - {r.image_a}와 {r.image_b}: 유사도 {r.similarity_pct}% → 시안 비교 맞나요? 아니면 실수인가요?"
            )

    return "\n".join(lines)


# ─── 간단 테스트 ───────────────────────────────────────────
if __name__ == "__main__":
    import sys

    if len(sys.argv) < 3:
        print("사용법: python duplicate_checker.py <이미지1> <이미지2> [이미지3 ...]")
        print("예시:   python duplicate_checker.py a.jpg b.jpg c.jpg")
        sys.exit(1)

    paths = sys.argv[1:]
    image_map = {f"이미지{i+1}": p for i, p in enumerate(paths)}

    print("\n[중복 판별 실행 중...]")
    results = check_set_duplicates(image_map)
    print(format_report(results))

    if results:
        print("\n상세 결과:")
        for r in results:
            print(f"  {r.image_a} vs {r.image_b}: {r.similarity_pct}% ({r.level.value})")
