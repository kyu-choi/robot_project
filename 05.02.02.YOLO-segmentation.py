import cv2
import numpy as np
from ultralytics import YOLO

# 인스턴스별 고정 색상 팔레트 (최대 100개 객체)
np.random.seed(42)
COLORS = np.random.randint(0, 255, size=(100, 3), dtype=np.uint8)


def overlay_masks(frame, result, alpha=0.45):
    """세그멘테이션 마스크를 프레임 위에 반투명으로 오버레이"""
    if result.masks is None:
        return frame

    h, w = frame.shape[:2]
    overlay = frame.copy()

    # masks.data: (N, mask_h, mask_w) — 0/1 이진 마스크 (GPU → CPU)
    masks = result.masks.data.cpu().numpy()

    for i, mask in enumerate(masks):
        # 마스크를 원본 프레임 크기로 리사이즈
        mask_resized = cv2.resize(mask, (w, h), interpolation=cv2.INTER_NEAREST)
        color = COLORS[i % len(COLORS)].tolist()   # 인스턴스 인덱스로 색상 결정
        overlay[mask_resized > 0.5] = color

    return cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)


def draw_labels(frame, result):
    """바운딩 박스와 클래스 레이블 그리기"""
    if result.boxes is None:
        return frame

    names = result.names
    for box, cls_id, conf in zip(
        result.boxes.xyxy.cpu().numpy(),
        result.boxes.cls.cpu().numpy().astype(int),
        result.boxes.conf.cpu().numpy(),
    ):
        x1, y1, x2, y2 = box.astype(int)
        color = COLORS[cls_id % len(COLORS)].tolist()
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        label = f"{names[cls_id]} {conf:.2f}"
        cv2.putText(frame, label, (x1, y1 - 6),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2)
    return frame


def segmentation_pipeline():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("카메라를 열 수 없습니다.")
        return

    # -seg 모델: detection + instance segmentation
    model = YOLO("yolov8n-seg.pt")

    print("실행 중... 'q' 키로 종료")
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # conf=0.4: 신뢰도 40% 이상만 표시, verbose=False: 콘솔 로그 억제
        results = model.predict(frame, conf=0.4, verbose=False)

        for r in results:
            frame = overlay_masks(frame, r)   # 마스크 반투명 오버레이
            frame = draw_labels(frame, r)     # 박스 + 레이블

        cv2.imshow("YOLOv8 Segmentation", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


segmentation_pipeline()
